# 配布ZIPの生成・検査

Python標準ライブラリとGitを使用します。リポジトリ直下から実行してください。
既存のタグやリモートを変更する処理はありません。出力先フォルダーは先に用意します。

```sh
python tools/package_release.py --ref HEAD --version 2.1.3 --output .test-output/MakoTalk_2.1.3.zip
python tools/package_release.py --ref HEAD --version 2.1.3 --check .test-output/MakoTalk_2.1.3.zip
python tools/package_release.py --ref v2.1.3 --check .test-output/MakoTalk_2.1.3.zip
```

最後の行は、承認後にタグを作成してから実行します。公開版の生成は`--ref v2.1.3 --output 出力先`とします。
`git archive --format=zip --prefix=MakoTalk/ <参照先>`を基本とし、作業中の未コミット内容は取り込みません。
タグ名（候補では明示した版）、`library.properties`、CHANGELOG先頭の版が一致しなければ失敗します。
全ファイルの内容・パス、CRC、代表4本とクレジット、必要ファイル、除外対象を検査し、収録・除外一覧とSHA256を標準出力へ表示します。
既存ZIPは上書きしません。検査では、圧縮方法や日時などの違いによるZIP全体のバイト不一致を許容しますが、**全ファイルの内容・パス一致とCRC正常を合格条件**とします。
コンテナー全体の一致・不一致は別項目で表示し、内容一致と混同しません。
この`tools/`と`tests/`・`.github/`等は`.gitattributes`により利用者ZIPから除外します。

2.1.3以降のソフトウェア利用条件の統一を検査します。LICENSES/CC-BY-4.0.mdが参照コミット内に存在する場合、またはsrc/にCC-BY-4.0のSPDX表示が残る場合は不合格です。旧版のCC BY許諾の存続はNOTICE.mdとLICENSE第6項を参照してください。
