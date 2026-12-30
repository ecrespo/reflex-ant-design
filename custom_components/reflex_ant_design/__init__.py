"""reflex-ant-design -- Ant Design (antd) components wrapped for Reflex.

Two ways to use the library:

1. Flat factory functions::

    from reflex_ant_design import button, card, table

    button("Save", type="primary")

2. Namespaced access (mirrors Reflex's own ``rx.*`` style)::

    from reflex_ant_design import antd

    antd.button("Save", type="primary")
    antd.config_provider(
        antd.card(antd.table(columns=cols, data_source=rows)),
        theme={"token": {"colorPrimary": "#1677ff"}},
    )

Wrap your app (or a subtree) in :func:`config_provider` to set the design
tokens (theme), the default component size, and the locale.
"""

from __future__ import annotations

from .base import (
    ANTD_ICONS_VERSION,
    ANTD_VERSION,
    AntdComponent,
    App,
    ConfigProvider,
    app,
    config_provider,
)
from .data_display import (
    avatar,
    avatar_group,
    badge,
    badge_ribbon,
    calendar,
    card,
    card_grid,
    card_meta,
    carousel,
    checkable_tag,
    collapse,
    descriptions,
    empty,
    image,
    list_item,
    list_item_meta,
    list_view,
    popover,
    qr_code,
    segmented,
    statistic,
    statistic_countdown,
    table,
    tag,
    timeline,
    tooltip,
    tour,
    tree,
)
from .data_entry import (
    auto_complete,
    cascader,
    checkbox,
    checkbox_group,
    color_picker,
    date_picker,
    form,
    form_item,
    form_list,
    input,
    input_number,
    input_otp,
    mentions,
    password_input,
    radio,
    radio_button,
    radio_group,
    range_picker,
    rate,
    search_input,
    select,
    slider,
    switch,
    text_area,
    time_picker,
    transfer,
    tree_select,
    upload,
    upload_dragger,
)
from .feedback import (
    alert,
    drawer,
    modal,
    popconfirm,
    progress,
    result,
    skeleton,
    skeleton_button,
    skeleton_image,
    spin,
    watermark,
)
from .general import (
    back_top,
    button,
    float_button,
    float_button_group,
    icon,
    link,
    paragraph,
    text,
    title,
    typography,
)
from .layout import (
    col,
    content,
    divider,
    flex,
    footer,
    header,
    layout,
    row,
    sider,
    space,
    space_compact,
    splitter,
    splitter_panel,
)
from .namespace import antd
from .navigation import (
    affix,
    anchor,
    breadcrumb,
    dropdown,
    dropdown_button,
    menu,
    pagination,
    steps,
    tabs,
)

try:
    from importlib.metadata import PackageNotFoundError
    from importlib.metadata import version as _pkg_version

    __version__ = _pkg_version("reflex-ant-design")
except PackageNotFoundError:  # pragma: no cover - package metadata unavailable
    __version__ = "0.3.2"

__all__ = [
    "antd",
    "AntdComponent",
    "ConfigProvider",
    "App",
    "ANTD_VERSION",
    "ANTD_ICONS_VERSION",
    # providers
    "config_provider",
    "app",
    # general
    "button",
    "float_button",
    "float_button_group",
    "back_top",
    "icon",
    "typography",
    "title",
    "text",
    "paragraph",
    "link",
    # layout
    "divider",
    "flex",
    "row",
    "col",
    "layout",
    "header",
    "content",
    "footer",
    "sider",
    "space",
    "space_compact",
    "splitter",
    "splitter_panel",
    # navigation
    "affix",
    "anchor",
    "breadcrumb",
    "dropdown",
    "dropdown_button",
    "menu",
    "pagination",
    "steps",
    "tabs",
    # data entry
    "input",
    "text_area",
    "search_input",
    "password_input",
    "input_otp",
    "input_number",
    "checkbox",
    "checkbox_group",
    "radio",
    "radio_group",
    "radio_button",
    "select",
    "switch",
    "slider",
    "rate",
    "date_picker",
    "range_picker",
    "time_picker",
    "auto_complete",
    "cascader",
    "tree_select",
    "mentions",
    "color_picker",
    "transfer",
    "upload",
    "upload_dragger",
    "form",
    "form_item",
    "form_list",
    # data display
    "avatar",
    "avatar_group",
    "badge",
    "badge_ribbon",
    "calendar",
    "card",
    "card_meta",
    "card_grid",
    "carousel",
    "collapse",
    "descriptions",
    "empty",
    "image",
    "list_view",
    "list_item",
    "list_item_meta",
    "tooltip",
    "popover",
    "qr_code",
    "segmented",
    "statistic",
    "statistic_countdown",
    "table",
    "tag",
    "checkable_tag",
    "timeline",
    "tour",
    "tree",
    # feedback
    "alert",
    "drawer",
    "modal",
    "popconfirm",
    "progress",
    "result",
    "skeleton",
    "skeleton_button",
    "skeleton_image",
    "spin",
    "watermark",
]
