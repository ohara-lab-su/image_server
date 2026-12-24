# Changelog

[![en](https://img.shields.io/badge/lang-en-red.svg)](https://github.com/ohara-lab-su/image_server/blob/main/CHANGELOG.md)
[![ja](https://img.shields.io/badge/lang-ja-yellow.svg)](https://github.com/ohara-lab-su/image_server/blob/main/CHANGELOG.ja.md)

## v0.0.6 (2026-12-24)

- bugfix
  <!-- modified by K.NAKADA (kengo.nakada@gmail.com,kengo.nakada@mat.shimane-u.ac.jp) -->

## v0.0.5 (2026-12-22)

- Use the Python selected by `python` when running Python files directly.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.0.4 (2026-12-22)

- Exposed the installed distribution version through the package
  `__version__` and `version.py`'s `version()`. Manage the version in
  pyproject.toml.
  DeviceProxy Factory is installed as a declared dependency.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

- Registered synchronous and asynchronous gRPC clients for
  `ImageStreamDeviceClass`. Select the device by name via the shared DeviceProxy
  and update its type hints with `install-pyi.py`.
  <!-- modified by Kengo NAKADA (kengo.nakada@gmail.com) -->

## v0.0.0

### Added

- Initial release
- ImageStreamCtrl
- ImageStreamGrpcService
- ImageStreamClient
- GUI Viewer
- Local Viewer
- run_image_server
- make_pyi
- Architecture separating OpenCV and gRPC
- Template-based design allowing camera SDKs to be replaced
