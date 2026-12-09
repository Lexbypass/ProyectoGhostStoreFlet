from pathlib import Path

import flet as ft

from frontend.store import build_store


def main(page: ft.Page):
    build_store(page)


if __name__ == "__main__":
    ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir=str(Path(__file__).parent / "assets"))
