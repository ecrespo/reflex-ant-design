from __future__ import annotations

import pytest
import reflex as rx
from reflex_ant_design.base import App
from reflex_ant_design.data_display import Calendar, Table
from reflex_ant_design.data_entry import ColorPicker, SearchInput, Select, Upload
from reflex_ant_design.general import icon
from reflex_ant_design.navigation import Menu, Tabs


class _S(rx.State):
    @rx.event
    def on_one(self, value: str):
        pass

    @rx.event
    def on_two(self, first: str, second: str):
        pass

    @rx.event
    def on_three(self, first: dict, second: dict, third: dict):
        pass


def _render_text(component) -> str:
    return str(component.render())


def test_tabs_on_tab_click_single_arg():
    tabs = Tabs.create(
        items=[],
        active_key="a",
        on_tab_click=_S.on_one,
        on_change=_S.on_one,
        on_edit=_S.on_two,
    )
    text = _render_text(tabs)
    assert "onTabClick:((_key) =>" in text
    assert '["value"] : _key' in text


def test_tabs_on_change_single_arg():
    tabs = Tabs.create(items=[], active_key="a", on_change=_S.on_one)
    text = _render_text(tabs)
    assert "onChange:((_active_key) =>" in text
    assert '["value"] : _active_key' in text


def test_tabs_on_edit_two_args():
    tabs = Tabs.create(items=[], active_key="a", on_edit=_S.on_two)
    text = _render_text(tabs)
    assert "(_target_key, _action)" in text
    assert '["first"] : _target_key' in text
    assert '["second"] : _action' in text


def test_menu_events_project_serializable_fields():
    menu = Menu.create(
        items=[],
        on_select=_S.on_one,
        on_deselect=_S.on_one,
        on_open_change=_S.on_one,
        on_click=_S.on_one,
    )
    text = _render_text(menu)
    assert "onSelect:((_info) =>" in text
    assert '_info?.["key"]' in text
    assert '_info?.["keyPath"]' in text
    assert '_info?.["selectedKeys"]' in text
    assert "onClick:((_info) =>" in text


def test_table_on_change_sends_three_payload_args():
    table = Table.create(columns=[], data_source=[], on_change=_S.on_three)
    text = _render_text(table)
    assert "(_pagination, _filters, _sorter, _extra)" in text
    assert '["first"] : _pagination' in text
    assert '["second"] : _filters' in text
    assert '["third"] : _sorter' in text


def test_search_input_on_search_forwards_value_directly():
    search = SearchInput.create(on_search=_S.on_one)
    text = _render_text(search)
    assert "onSearch:((_value) =>" in text
    assert '["value"] : _value' in text
    assert "target" not in text


def test_select_supports_v6_on_open_change():
    select = Select.create(options=[], on_open_change=_S.on_one)
    text = _render_text(select)
    assert "onOpenChange:((_open) =>" in text
    assert '["value"] : _open' in text


def test_color_picker_on_change_complete_extracts_hex():
    picker = ColorPicker.create(on_change_complete=_S.on_one)
    text = _render_text(picker)
    assert "onChangeComplete:((_value) =>" in text
    assert "toHexString" in text


def test_calendar_events_use_iso_string():
    cal = Calendar.create(
        on_change=_S.on_one,
        on_select=_S.on_one,
        on_panel_change=_S.on_two,
    )
    text = _render_text(cal)
    assert "toISOString" in text
    assert "JSON.stringify" not in text


def test_upload_handlers_single_arg():
    upload = Upload.create(on_change=_S.on_one, on_remove=_S.on_one, on_preview=_S.on_one)
    text = _render_text(upload)
    assert "onChange:((_info) =>" in text
    assert "onRemove:((_file) =>" in text
    assert "onPreview:((_file) =>" in text


@pytest.mark.parametrize(
    "bad_action",
    [
        "javascript:alert(1)",
        "JAVASCRIPT:alert(1)",
        "  data:text/html,<script>alert(1)</script>",
        "vbscript:msgbox(1)",
    ],
)
def test_upload_rejects_dangerous_literal_action_schemes(bad_action: str):
    with pytest.raises(ValueError, match=r"Unsafe Upload\.action"):
        Upload.create(action=bad_action)


def test_upload_allows_https_and_relative_actions():
    assert Upload.create(action="https://example.com/upload").render()
    assert Upload.create(action="/api/upload").render()


@pytest.mark.parametrize(
    "bad_name",
    [
        "",
        "homeOutlined",
        "HomeOutlined; alert(1)//",
        "HomeOutlined}<script>",
        "../Evil",
        "123Icon",
        "Home_Outlined",
    ],
)
def test_icon_rejects_invalid_names(bad_name: str):
    with pytest.raises(ValueError, match="Invalid Ant Design icon name"):
        icon(bad_name)


def test_app_component_accepts_tag_name_or_false():
    assert App.create(component="div").render()
    assert App.create(component=False).render()


def test_event_fields_declared_on_classes():
    assert "on_tab_click" in Tabs._fields
    assert "on_select" in Menu._fields
    assert "on_change" in Table._fields
    assert "on_change" in Upload._fields
    assert "on_open_change" in Select._fields
