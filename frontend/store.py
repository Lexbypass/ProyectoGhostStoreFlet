import flet as ft


NAVY = "#07142F"
NAV = "#142A52"
BLUE = "#0759EB"
INK = "#10192A"
MUTED = "#455367"
BORDER = "#CCD5E2"
WHITE = "#FFFFFF"
CORAL = "#FF656B"

CATEGORIES = [
    ("Componentes de PC", ft.Icons.MEMORY),
    ("Laptops", ft.Icons.LAPTOP),
    ("Monitores", ft.Icons.MONITOR),
    ("Periféricos", ft.Icons.KEYBOARD),
    ("Audio y streaming", ft.Icons.HEADPHONES),
    ("Gaming", ft.Icons.SPORTS_ESPORTS),
    ("Redes", ft.Icons.CABLE),
    ("Almacenamiento", ft.Icons.STORAGE),
    ("Accesorios", ft.Icons.SETTINGS),
]

PRODUCTS = [
    ("grafica", "Tarjeta gráfica RTX", "RTX 4070 · 12 GB GDDR6X", "₡399.900", "₡456.900", "-12%"),
    ("monitor", "Monitor 165 Hz", '27″ Full HD IPS · 1 ms', "₡134.900", "₡158.900", "-15%"),
    ("ssd", "SSD NVMe 1 TB", "M.2 PCIe 4.0 · 7.000 MB/s", "₡68.900", "₡83.900", "-18%"),
    ("teclado", "Teclado mecánico", "Switches mecánicos · RGB", "₡32.900", "₡36.900", "-10%"),
    ("laptop", "Laptop gamer", "Core i7 · RTX 4060 · 16 GB", "₡779.900", "₡899.900", "-13%"),
]


def label(value, size=14, color=INK, bold=False):
    return ft.Text(value, size=size, color=color, weight=ft.FontWeight.BOLD if bold else None)


def text_icon(value, icon, color=INK, size=14):
    return ft.Row(
        [ft.Icon(icon, size=19, color=color), label(value, size, color, True)],
        spacing=7,
        tight=True,
    )


def visual_button(value, icon, primary=False, expand=False):
    return ft.Container(
        content=ft.Row(
            [ft.Icon(icon, size=18, color=WHITE if primary else INK),
             label(value, 14, WHITE if primary else INK, True)],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=7,
            tight=True,
        ),
        height=36,
        padding=ft.Padding.symmetric(horizontal=12),
        bgcolor=BLUE if primary else WHITE,
        border=None if primary else ft.Border.all(1, BORDER),
        border_radius=6,
        expand=expand,
    )


def header():
    search = ft.Row(
        [
            ft.TextField(
                hint_text="Buscá por producto o marca",
                prefix_icon=ft.Icons.SEARCH,
                read_only=True,
                expand=True,
                height=42,
                text_size=14,
                bgcolor="#F5F7FB",
                border_color=BORDER,
                border_radius=6,
                content_padding=8,
            ),
            ft.Container(
                content=ft.Icon(ft.Icons.SEARCH, size=22, color=WHITE),
                width=48, height=42, bgcolor=BLUE, border_radius=6,
            ),
        ],
        spacing=4,
    )
    return ft.Column(
        [
            ft.Container(
                ft.Row(
                    [text_icon("Envíos a todo Costa Rica", ft.Icons.LOCAL_SHIPPING_OUTLINED, WHITE, 12),
                     text_icon("Ayuda", ft.Icons.HELP_OUTLINE, WHITE, 12)],
                    alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                ),
                bgcolor=NAV, padding=ft.Padding.symmetric(horizontal=24, vertical=8),
            ),
            ft.Container(
                ft.ResponsiveRow(
                    [
                        ft.Container(ft.Row([
                            ft.Icon(ft.Icons.BOLT, color="#2493FF", size=31),
                            ft.Text(spans=[
                                ft.TextSpan("Tech", ft.TextStyle(color=WHITE)),
                                ft.TextSpan("Store", ft.TextStyle(color="#2493FF")),
                            ], size=30, weight=ft.FontWeight.BOLD, italic=True),
                        ], spacing=4), col={"xs": 12, "md": 3}),
                        ft.Container(search, col={"xs": 12, "md": 6}),
                        ft.Container(ft.Row(
                            [text_icon("Mi cuenta", ft.Icons.PERSON_OUTLINE, WHITE, 13),
                             text_icon("Carrito  0", ft.Icons.SHOPPING_CART_OUTLINED, WHITE, 13)],
                            wrap=True, spacing=14,
                        ), col={"xs": 12, "md": 3}),
                    ],
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                    run_spacing=10,
                ),
                bgcolor=NAVY, padding=ft.Padding.symmetric(horizontal=24, vertical=14),
            ),
            ft.Container(
                ft.Row([
                    text_icon("Categorías", ft.Icons.MENU, WHITE),
                    *[label(item, 14, WHITE, True)
                      for item in ("Componentes", "Laptops", "Monitores", "Periféricos")],
                    text_icon("Ofertas", ft.Icons.LOCAL_OFFER_OUTLINED, CORAL),
                ], spacing=24, wrap=True, run_spacing=8),
                bgcolor=NAV, padding=ft.Padding.symmetric(horizontal=24, vertical=11),
            ),
        ],
        spacing=0,
    )


def categories():
    rows = [
        ft.Container(label("Categorías", 17, WHITE, True), bgcolor=NAV, padding=12),
    ]
    for name, icon in CATEGORIES:
        rows.append(ft.Container(
            ft.Row(
                [ft.Icon(icon, size=18, color=INK),
                 ft.Text(name, size=13, color=INK, expand=True),
                 ft.Icon(ft.Icons.CHEVRON_RIGHT, color=MUTED, size=16)],
                spacing=8,
            ),
            padding=ft.Padding.symmetric(horizontal=12, vertical=8),
            border=ft.Border(bottom=ft.BorderSide(1, "#E6EBF2")),
        ))
    return ft.Container(
        ft.Column(rows, spacing=0),
        bgcolor="#F7F9FC", border=ft.Border.all(1, BORDER),
        border_radius=8, clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        col={"xs": 12, "lg": 2},
    )


def hero():
    copy = ft.Column(
        [
            label("Armá tu PC gamer", 33, WHITE, True),
            label("Componentes de alto rendimiento y asesoría local.", 15, "#DFE9FF"),
            ft.Row([visual_button("Ver componentes", ft.Icons.CHEVRON_RIGHT, primary=True)]),
        ],
        spacing=12,
        alignment=ft.MainAxisAlignment.CENTER,
    )
    return ft.Container(
        ft.ResponsiveRow(
            [
                ft.Container(copy, padding=24, col={"xs": 12, "md": 5}),
                ft.Container(
                    ft.Image(src="images/banner.jpg", fit=ft.BoxFit.COVER,
                             width=float("inf"), height=258),
                    col={"xs": 12, "md": 7},
                ),
            ],
            spacing=0, run_spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor="#091A48", border_radius=8, clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )


def product_card(product):
    image, name, details, price, old_price, discount = product
    return ft.Container(
        ft.Column(
            [
                ft.Row([
                    ft.Container(label(discount, 11, WHITE, True),
                                 bgcolor="#C92E43", border_radius=4, padding=4),
                    ft.Icon(ft.Icons.FAVORITE_BORDER, color=INK, size=19),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Image(src=f"images/{image}.jpg", height=112, width=float("inf"),
                         fit=ft.BoxFit.CONTAIN),
                ft.Container(ft.Text(name, size=14, color=INK, weight=ft.FontWeight.BOLD,
                                     max_lines=2), height=36),
                ft.Container(ft.Text(details, size=11, color=MUTED, max_lines=2), height=30),
                ft.Row([
                    label(price, 15, INK, True),
                    ft.Text(old_price, style=ft.TextStyle(size=11, color=MUTED,
                                                        decoration=ft.TextDecoration.LINE_THROUGH)),
                ], spacing=6, wrap=True, run_spacing=2),
                visual_button("Agregar", ft.Icons.SHOPPING_CART_OUTLINED, primary=True),
            ],
            spacing=6,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
        padding=10, bgcolor=WHITE, border=ft.Border.all(1, BORDER), border_radius=8,
        col={"xs": 15, "sm": 10, "lg": 6},
    )


def catalog():
    return ft.Container(
        ft.Column(
            [
                hero(),
                ft.Row([
                    label("Ofertas de la semana", 24, INK, True),
                    ft.Row([
                        visual_button("Filtrar", ft.Icons.FILTER_LIST),
                        visual_button("Ordenar", ft.Icons.SWAP_VERT),
                    ], tight=True),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN, wrap=True),
                ft.ResponsiveRow(
                    [product_card(product) for product in PRODUCTS],
                    columns=30, spacing=10, run_spacing=10,
                ),
            ],
            spacing=14,
        ),
        col={"xs": 12, "lg": 10},
    )


def services():
    items = [
        ("Envíos nacionales", "A todo Costa Rica", ft.Icons.LOCAL_SHIPPING_OUTLINED),
        ("Garantía", "Respaldo en tus productos", ft.Icons.VERIFIED_USER_OUTLINED),
        ("Soporte", "Asesoría y posventa", ft.Icons.HEADSET_MIC),
    ]
    return ft.Container(
        ft.ResponsiveRow([
            ft.Container(
                ft.Row([
                    ft.Icon(icon, size=29, color=NAV),
                    ft.Column([label(title, 15, INK, True), label(subtitle, 12, MUTED)], spacing=2),
                ], alignment=ft.MainAxisAlignment.CENTER),
                col={"xs": 12, "sm": 4},
            )
            for title, subtitle, icon in items
        ], run_spacing=12),
        bgcolor=WHITE, border=ft.Border.all(1, BORDER), border_radius=8, padding=14,
    )


def build_store(page: ft.Page):
    page.title = "TechStore | Computación y Gaming"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(font_family="Roboto")
    page.bgcolor = "#E9EEF5"
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO
    page.add(
        header(),
        ft.Container(
            ft.Column([
                ft.ResponsiveRow([categories(), catalog()], spacing=14, run_spacing=14),
                services(),
            ], spacing=16),
            padding=16,
        ),
    )
