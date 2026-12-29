# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2026-02-14

### Added

- Track `uv.lock` for reproducible dependency resolution (removed from
  `.gitignore`).
- Event-spec payload/arity regression tests (`tests/test_event_specs.py`).
- CI now provisions Node.js 24 LTS (`actions/setup-node@v4`) and triggers on
  pull requests targeting `develop`.

### Changed

- Require Reflex >= 0.12.1.
- Upgraded Ant Design frontend dependencies: `antd@^6.7.5` and
  `@ant-design/icons@^6.3.4`.
- `__version__` is now derived from installed package metadata
  (`importlib.metadata`) with a `0.3.0` fallback.
- Demo app no longer loads the obsolete `RadixThemesPlugin` (`plugins=[]`).

### Fixed

- `Tabs.on_tab_click` event handler arity corrected to a single argument
  (`lambda key: [key]`).

### Security

- Documented HTTPS/XSS/injection warnings for `Upload.action` (file upload
  endpoint).

## [0.2.0] - 2026-10-24

### Changed

- Require Reflex >= 0.10.0 (demo app requirements updated accordingly).
- Build now generates `.pyi` stubs with `reflex_base.utils.pyi_generator` and
  packages with `uv build`, since Reflex 0.10 removed `reflex component build`
  (Makefile `build` target and CI updated).
- Build backend requires `setuptools>=78.1.1`.

### Removed

- Python 3.10 support; the minimum is now Python 3.11 (CI matrix and
  classifiers updated).

## [0.1.0] - 2026-06-17

### Added

- Initial release wrapping the Ant Design (`antd`) component set for Reflex.
- General: Button, FloatButton (+ Group, BackTop), Typography (Title/Text/
  Paragraph/Link), and an `icon()` factory over `@ant-design/icons`.
- Layout: Divider, Flex, Grid (Row/Col), Layout (Header/Sider/Content/Footer),
  Space (+ Compact), Splitter (+ Panel).
- Navigation: Anchor, Breadcrumb, Dropdown (+ Button), Menu, Pagination, Steps,
  Tabs.
- Data Entry: Input (+ TextArea/Search/Password/OTP), InputNumber, Checkbox
  (+ Group), Radio (+ Group/Button), Select, Switch, Slider, Rate, DatePicker
  (+ RangePicker), TimePicker, AutoComplete, Cascader, TreeSelect, Mentions,
  ColorPicker, Transfer, Upload (+ Dragger), Form (+ Item/List).
- Data Display: Avatar (+ Group), Badge (+ Ribbon), Card (+ Meta/Grid),
  Carousel, Collapse, Descriptions, Empty, Image, List (+ Item/Meta), Popover,
  Tooltip, QRCode, Segmented, Statistic (+ Countdown), Table, Tag (+ Checkable),
  Timeline, Tour, Tree.
- Feedback: Alert, Drawer, Modal, Popconfirm, Progress, Result, Skeleton
  (+ Button/Image), Spin, Watermark.
- Theming via `ConfigProvider` and the `App` context wrapper.
- A flat factory API and an `antd.*` namespace.
- Demo app (`reflex_ant_design_demo`) exercising every category.
- Spec-Driven Design documentation under `docs/sdd` and usage/compatibility
  guides under `docs/guides`.

[0.3.0]: https://github.com/ecrespo/reflex-ant-design/releases/tag/v0.3.0
[0.2.0]: https://github.com/ecrespo/reflex-ant-design/releases/tag/v0.2.0
[0.1.0]: https://github.com/ecrespo/reflex-ant-design/releases/tag/v0.1.0
