from __future__ import annotations

import reflex as rx
from reflex_ant_design.data_display import Table
from reflex_ant_design.data_entry import Upload
from reflex_ant_design.navigation import Menu, Tabs


class _S(rx.State):
    @rx.event
    def on_info(self, value: str):
        pass


def _render_text(component) -> str:
    return str(component.render())


def test_tabs_on_tab_click_single_arg():
    tabs = Tabs.create(
        items=[],
        active_key="a",
        on_tab_click=_S.on_info,
        on_change=_S.on_info,
        on_edit=_S.on_info,
    )
    text = _render_text(tabs)
    assert "onTabClick:((_key) =>" in text
    assert "[_key]" in text


def test_tabs_on_change_single_arg():
    tabs = Tabs.create(items=[], active_key="a", on_change=_S.on_info)
    text = _render_text(tabs)
    assert "onChange:((_active_key) =>" in text
    assert "[_active_key]" in text


def test_tabs_on_edit_two_args():
    tabs = Tabs.create(items=[], active_key="a", on_edit=_S.on_info)
    text = _render_text(tabs)
    assert "(_target_key, _action)" in text
    assert "[_target_key, _action]" in text


def test_menu_select_single_arg():
    menu = Menu.create(
        items=[],
        on_select=_S.on_info,
        on_deselect=_S.on_info,
        on_open_change=_S.on_info,
        on_click=_S.on_info,
    )
    text = _render_text(menu)
    assert "onSelect:((_info) =>" in text
    assert "[_info]" in text


def test_table_on_change_four_args():
    table = Table.create(columns=[], data_source=[], on_change=_S.on_info)
    text = _render_text(table)
    assert "(_pagination, _filters, _sorter, _extra)" in text
    assert "[_pagination, _filters, _sorter, _extra]" in text


def test_upload_handlers_single_arg():
    upload = Upload.create(on_change=_S.on_info, on_remove=_S.on_info, on_preview=_S.on_info)
    text = _render_text(upload)
    assert "onChange:((_info) =>" in text
    assert "onRemove:((_file) =>" in text
    assert "onPreview:((_file) =>" in text


def test_event_fields_declared_on_classes():
    assert "on_tab_click" in Tabs._fields
    assert "on_select" in Menu._fields
    assert "on_change" in Table._fields
    assert "on_change" in Upload._fields
