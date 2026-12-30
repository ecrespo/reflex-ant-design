# Changelog

All notable changes to this project are documented here. The format is based on
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and this project
adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.2] - 2026-12-29

### Changed

- Promoted package development status from Alpha (`3 - Alpha`) to **Beta**
  (`4 - Beta`) in PyPI classifiers and `README.md`.

## [0.3.1] - 2026-12-29

### Added

- `Select.on_open_change` event handler for Ant Design v6 compatibility
  (`on_dropdown_visible_change` kept as deprecated alias for v5).
- `rel` prop on `Button`, `FloatButton`, and `Typography.Link`.
- CI Dependabot configuration and automated PyPI release workflow using Trusted
  Publishing (OIDC).

### Changed

- CI workflow hardened with explicit `permissions: { contents: read }`,
  SHA-pinned Node 24-compatible GitHub Actions, `uv sync --frozen`,
  `ruff format --check`, `twine check`, wheel smoke tests, `pip-audit`, and
  Python 3.14 in the test matrix.
- Upgraded locked dependencies (`python-multipart>=0.0.37` for CVE-2026-154999,
  `urllib3>=2.8.1`, `docutils>=0.23.1` for CVE-2026-144963 / CVE-2026-144966)
  and raised build-system minimum to `setuptools>=84.1.0`.
- Synchronized `README.md`, `docs/guides/compatibility.md`, and SDD technical
  design docs with `0.3.x` / `Reflex >= 0.12.1` / `antd@^6.7.5`.
- Narrowed metadata fallback exception in `__init__.py` to
  `PackageNotFoundError`.

### Fixed

- `SearchInput.on_search` now forwards the search string directly instead of
  reading `e.target.value` on a string.
- `App.component` prop type corrected to `Var[str | bool]` (HTML tag name or
  `False`).
- `Menu.on_select`, `Menu.on_deselect`, and `Menu.on_click` now project
  JSON-serializable fields (`key`, `keyPath`, `selectedKeys`), stripping
  circular `domEvent` / React `item` references.
- `ColorPicker.on_change_complete` now extracts hex strings via
  `toHexString()`.
- `Calendar` events now emit clean ISO-8601 strings via `toISOString()` instead
  of `JSON.stringify()`.

### Security

- Validated `icon(name)` against a strict PascalCase identifier regex
  (`^[A-Z][A-Za-z0-9]*$`) to prevent JS/JSX/import injection and unbounded
  dynamic class cache growth.
- Rejected dangerous literal URI schemes (`javascript:`, `data:`, `vbscript:`)
  on `Upload.action` and documented `with_credentials` cookie-leakage risks.

## [0.3.0] - 2026-12-29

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

[0.3.2]: https://github.com/ecrespo/reflex-ant-design/releases/tag/v0.3.2
[0.3.1]: https://github.com/ecrespo/reflex-ant-design/releases/tag/v0.3.1
[0.3.0]: https://github.com/ecrespo/reflex-ant-design/releases/tag/v0.3.0
[0.2.0]: https://github.com/ecrespo/reflex-ant-design/releases/tag/v0.2.0
[0.1.0]: https://github.com/ecrespo/reflex-ant-design/releases/tag/v0.1.0
