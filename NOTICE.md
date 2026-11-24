# 著作権・出典・適用範囲

MakoTalk原著作者：**まこと（Makoto）**。
ソフトウェアの企業相談制等は[LICENSE](LICENSE)を確認してください。
2026-11-10、権利者の確認に基づき一般公開します。

## コードと文書

権利者所有の合成エンジン、簡易API、かな正規化、サンプル、新しい説明文書を対象として、
MakoTalk Community License 1.0で提供します。
過去に有効に与えたCC BY 4.0等の許諾を撤回するものではありません。

2.1.3から、次のファイル／部分もMakoTalk Community License 1.0へ統一しました。

- `src/MakoTalkImage.h` / `src/MakoTalkImage.cpp`
- `src/MakoTalkVoiceInfo.h`
- `src/port_store.h`
- `src/voices/default/voice_image.h`のラッパーコード部分のみ

2.1.2以前の配布物に含まれるこれらのファイルについて、すでに付与したCC BY 4.0の許諾は存続します（[LICENSE](LICENSE)第6項）。
2.1.3以降の版のこれらのファイルには、MakoTalk Community License 1.0を適用します。
著作者表示：まこと。変更履歴は[CHANGELOG.md](CHANGELOG.md)。

## 同梱音声

**音声素材：VOICEVOX:ずんだもん**。
`src/voices/default/voice_image.h`に含まれる音声データは、上記のコード用条件ではありません。
音声ごとの正本は[voice_meta.json](voices/default/voice_meta.json)、条件は[音声NOTICE](voices/default/NOTICE.md)。

同梱物は生成音声から切り出した123素片であり、VOICEVOXソフトウェア本体・モデルではありません。
同梱は権利者による規約確認・判断に基づくものです。特別な個別契約や第三者による法的認定を取得したという表示はしません。
クレジット告知やCRCは、権利処理を代行したり、元規約を変更したりするものではありません。

「辞書をMakoTalkから切り離した単体素材として配布・販売しない」という扱いは、
本プロジェクトの配布方針です。公式規約に明記された同文の禁止規定であると表示しません。
生成音声の利用・再許諾では、公式音源規約とVOICEVOX規約の条件を引き継いでください。

## 外部依存

Arduino-ESP32、ESP-IDF、Preferences、C/C++標準ライブラリ等は各原ライセンスに従います。
このリポジトリへそれらのソフトウェア本体・ビルド済みファームウェアを同梱しません。
コンパイルしたファームウェアを製品等で配布する場合は、依存物の条件も確認してください。

## 辞書データの同一性

MKTV v3のPCM：617,360サンプル、16kHz、基準F0=200Hz、123素片。
PCM SHA256：`29952d7cacd39933b5b265878b68ae6b65ea3454dc03d5a9722480f9607c81e6`。
著作区画を加える前の辞書とPCMは一致し、今回の文書整備でも変更していません。
