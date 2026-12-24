# Changelog

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/image_server/blob/main/CHANGELOG.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/image_server/blob/main/CHANGELOG.ja.md)

## v0.0.6 (2026-12-24)

- bugfix
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.0.5 (2026-12-22)

- Python ファイルを直接実行するときに、`python` で選ばれた Python を使う。
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.0.4 (2026-12-22)

- パッケージの `__version__` と `version.py` の `version()` で、
  インストールした配布物の版を取得できる。版番号は pyproject.toml で管理する。
  DeviceProxy Factory はインストール時に依存として導入される。
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

- `ImageStreamDeviceClass` の同期・非同期 gRPC クライアントを登録した。
  共通 DeviceProxy から名前で選択でき、型は `install-pyi.py` で更新できる。
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.0.0

### Added

- 初回リリース
- ImageStreamCtrl
- ImageStreamGrpcService
- ImageStreamClient
- GUI Viewer
- Local Viewer
- run_image_server
- make_pyi
- OpenCV と gRPC を分離したアーキテクチャ
- カメラSDK差し替えを前提としたテンプレート設計
