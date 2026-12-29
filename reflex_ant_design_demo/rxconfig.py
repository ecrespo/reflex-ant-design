"""Reflex configuration for the reflex-ant-design demo app."""

import reflex as rx

# The demo uses rx.* layout components. No plugins are required: the obsolete
# RadixThemesPlugin was removed for reflex >= 0.8.
config = rx.Config(
    app_name="reflex_ant_design_demo",
    plugins=[],
)
