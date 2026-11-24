"""v1.1.0 / 2026-11-24 14:27 JST: create or inspect the user ZIP using committed Git data."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SAMPLES = {'01_base_130.wav', '03_gentle.wav', '04_hello_base.wav', '06_hello_happy.wav'}


def git(*args):
    p = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True)
    if p.returncode:
        raise ValueError('Git command failed: ' + args[0])
    return p.stdout


def unpack(data):
    with zipfile.ZipFile(io.BytesIO(data)) as z:
        if z.testzip() is not None:
            raise ValueError('ZIP CRC check failed')
        entries = [i for i in z.infolist() if not i.is_dir()]
        names = [i.filename for i in entries]
        if len(names) != len(set(names)):
            raise ValueError('Duplicate ZIP paths')
        for name in names:
            if not name.startswith('MakoTalk/') or '..' in name.split('/') or '\\' in name:
                raise ValueError('Unexpected ZIP path')
        return {i.filename[len('MakoTalk/'):]: z.read(i) for i in entries}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--ref', required=True, help='Published tag; HEAD is allowed for a candidate with --version')
    parser.add_argument('--version', help='Required for a candidate ref such as HEAD')
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--output', type=Path, help='Create a new ZIP; refuse to overwrite')
    group.add_argument('--check', type=Path, help='Inspect an existing ZIP without modifying it')
    args = parser.parse_args()
    if args.ref.startswith('-'):
        raise ValueError('Invalid ref')
    commit = git('rev-parse', '--verify', args.ref + '^{commit}').decode().strip()
    tag = re.fullmatch(r'(?:refs/tags/)?v(\d+\.\d+\.\d+)', args.ref)
    if not tag and not args.version:
        raise ValueError('A candidate ref requires --version')
    expected = tag[1] if tag else args.version
    if tag and args.version and args.version != expected:
        raise ValueError('Requested version differs from tag')
    properties = git('show', commit + ':library.properties').decode('utf-8')
    changelog = git('show', commit + ':CHANGELOG.md').decode('utf-8')
    version = re.search(r'^version=(\S+)', properties, re.M)
    first = re.search(r'^##\s+(\d+\.\d+\.\d+)\b', changelog, re.M)
    if not version or not first or version[1] != expected or first[1] != expected:
        raise ValueError('Tag/request, library.properties and first CHANGELOG version must agree')
    canonical = git('archive', '--format=zip', '--prefix=MakoTalk/', commit)
    reference = unpack(canonical)
    tree = set(git('ls-tree', '-r', '--name-only', commit).decode('utf-8').splitlines())
    roots = {'README.md', 'CHANGELOG.md', 'LICENSE', 'NOTICE.md', 'library.properties'}
    for name, content in reference.items():
        if name not in roots and not name.startswith(('src/', 'voices/', 'LICENSES/', 'examples/', 'docs/')):
            raise ValueError('Unexpected distribution file: ' + name)
        if content != git('show', commit + ':' + name):
            raise ValueError('Archive content differs from Git: ' + name)
    if 'LICENSES/CC-BY-4.0.md' in tree:
        raise ValueError('Obsolete CC BY license description must not exist')
    legacy_spdx = [n for n in sorted(tree) if n.startswith('src/')
                   and b'SPDX-License-Identifier: CC-BY-4.0' in git('show', commit + ':' + n)]
    if legacy_spdx:
        raise ValueError('Legacy CC BY SPDX remains in src/: ' + ', '.join(legacy_spdx))
    wavs = {n for n in reference if n.endswith('.wav')}
    if wavs != {'docs/samples/voice_tuning/' + n for n in SAMPLES}:
        raise ValueError('The distribution must contain exactly the four approved WAVs')
    required = roots | {'voices/default/NOTICE.md',
        'docs/samples/voice_tuning/CREDIT.txt', 'examples/MinimalSpeak/MinimalSpeak.ino',
        'examples/ExpressiveSpeak/ExpressiveSpeak.ino'}
    if not required <= reference.keys():
        raise ValueError('Required distribution files are missing')
    supplied = args.check.read_bytes() if args.check else canonical
    contents = unpack(supplied)
    if contents != reference:
        raise ValueError('ZIP file paths or contents differ from git archive')
    if args.output:
        with args.output.open('xb') as f:
            f.write(supplied)
    report = {'passed': True, 'ref': args.ref, 'commit': commit, 'version': expected,
        'acceptance': 'CRC and every file path/content must match git archive; container bytes may differ',
        'container_bytes_identical': supplied == canonical, 'all_file_contents_identical': True, 'obsolete_cc_by_file_absent': True,
        'no_cc_by_spdx_in_src': True,
        'included_files': sorted(contents), 'excluded_files': sorted(tree - contents.keys()),
        'zip_bytes': len(supplied), 'zip_sha256': hashlib.sha256(supplied).hexdigest(),
        'file_sha256': {n: hashlib.sha256(b).hexdigest() for n, b in sorted(contents.items())}}
    print(json.dumps(report, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError, zipfile.BadZipFile) as exc:
        print('Failed: ' + str(exc), file=sys.stderr)
        sys.exit(1)
