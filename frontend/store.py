import flet as ft


from functools import partial

from backend.busqueda import buscar_productos, filtrar_categoria
from backend.carrito import agregar_producto, disminuir_producto, eliminar_producto, resumen_carrito
from frontend.catalogo import CATALOGO_PRODUCTOS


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

def label(value, size=14, color=INK, bold=False):
    return ft.Text(value, size=size, color=color, weight=ft.FontWeight.BOLD if bold else None)


def text_icon(value, icon, color=INK, size=14):
    return ft.Row(
        [ft.Icon(icon, size=19, color=color), label(value, size, color, True)],
        spacing=7,
        tight=True,
    )


def visual_button(value, icon, primary=False, expand=False, on_click=None):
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
        on_click=on_click,
    )


def header(cart_label, open_cart, search_field, search_products, navigate):
    search = ft.Row(
        [
            search_field,
            ft.Container(
                content=ft.Icon(ft.Icons.SEARCH, size=22, color=WHITE),
                width=48, height=42, bgcolor=BLUE, border_radius=6,
                on_click=search_products,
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
                        ft.GestureDetector(content=ft.Row([
                            # Logotipo: puedes sustituir este icono y el texto por una ft.Image.
                            ft.Icon(ft.Icons.BOLT, color="#2493FF", size=31),
                            ft.Text(spans=[
                                ft.TextSpan("Tech", ft.TextStyle(color=WHITE)),
                                ft.TextSpan("Store", ft.TextStyle(color="#2493FF")),
                            ], size=30, weight=ft.FontWeight.BOLD, italic=True),
                        ], spacing=4), col={"xs": 12, "md": 3},
                            mouse_cursor=ft.MouseCursor.CLICK,
                            on_tap=partial(navigate, None)),
                        ft.Container(search, col={"xs": 12, "md": 6}),
                        ft.Container(ft.Row(
                            [text_icon("Mi cuenta", ft.Icons.PERSON_OUTLINE, WHITE, 13),
                             ft.Container(
                                 ft.Row([ft.Icon(ft.Icons.SHOPPING_CART_OUTLINED, size=19, color=WHITE),
                                         cart_label], spacing=7, tight=True),
                                 on_click=open_cart,
                             )],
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
                    ft.Container(text_icon("Categorías", ft.Icons.MENU, WHITE),
                                 on_click=partial(navigate, None)),
                    *[ft.Container(label(item, 14, WHITE, True),
                                   on_click=partial(navigate, item))
                      for item in ("Componentes", "Laptops", "Monitores", "Periféricos")],
                    ft.Container(text_icon("Ofertas", ft.Icons.LOCAL_OFFER_OUTLINED, CORAL),
                                 on_click=partial(navigate, "Ofertas")),
                ], spacing=24, wrap=True, run_spacing=8),
                bgcolor=NAV, padding=ft.Padding.symmetric(horizontal=24, vertical=11),
            ),
        ],
        spacing=0,
    )


def categories(navigate):
    rows = []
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
            on_click=partial(navigate, name),
        ))
    return ft.Container(
        ft.Column(rows, spacing=0),
        bgcolor="#F7F9FC", border=ft.Border.all(1, BORDER),
        border_radius=8, clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        col={"xs": 12, "lg": 2},
    )


def hero(navigate):
    copy = ft.Column(
        [
            label("Armá tu PC gamer", 33, WHITE, True),
            label("Componentes de alto rendimiento y asesoría local.", 15, "#DFE9FF"),
            ft.Row([visual_button("Ver componentes", ft.Icons.CHEVRON_RIGHT, primary=True,
                                  on_click=partial(navigate, "Componentes"))]),
        ],
        spacing=12,
        alignment=ft.MainAxisAlignment.CENTER,
    )
    return ft.Container(
        ft.ResponsiveRow(
            [
                ft.Container(copy, padding=24, col={"xs": 12, "md": 5}),
                ft.Container(
                    # Banner principal: cambia src por la ruta de la imagen desde assets/.
                    ft.Image(src="images/banner.jpg", fit=ft.BoxFit.COVER,
                             width=float("inf"), height=258),
                    col={"xs": 12, "md": 7},
                ),
            ],
            spacing=0, run_spacing=0, vertical_alignment=ft.CrossAxisAlignment.CENTER,
        ),
        bgcolor="#091A48", border_radius=8, clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
    )


def format_price(amount, decimals=0):
    return "₡" + f"{amount:,.{decimals}f}".translate(str.maketrans(",.", ".,"))


def product_card(product, add_to_cart):
    badge_control = (
        ft.Container(label("En oferta", 11, WHITE, True),
                     bgcolor="#C92E43", border_radius=4, padding=4)
        if product["destacado"] else ft.Container(height=22)
    )
    prices = [label(format_price(product["precio"]), 15, INK, True)]
    if product["precio_anterior"] is not None:
        prices.append(ft.Text(
            format_price(product["precio_anterior"]),
            style=ft.TextStyle(size=11, color=MUTED, decoration=ft.TextDecoration.LINE_THROUGH),
        ))
    return ft.Container(
        ft.Column(
            [
                ft.Row([
                    badge_control,
                    ft.Icon(ft.Icons.FAVORITE_BORDER, color=INK, size=19),
                ], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Image(src=product["imagen"], height=112, width=float("inf"),
                         fit=ft.BoxFit.CONTAIN,
                         error_content=ft.Icon(ft.Icons.IMAGE_NOT_SUPPORTED_OUTLINED,
                                               size=36, color=MUTED)),
                ft.Container(ft.Text(product["nombre"], size=14, color=INK, weight=ft.FontWeight.BOLD,
                                     max_lines=2), height=36),
                ft.Container(ft.Text(product["descripcion"], size=11, color=MUTED, max_lines=2), height=30),
                ft.Row(prices, spacing=6, wrap=True, run_spacing=2),
                visual_button("Agregar", ft.Icons.SHOPPING_CART_OUTLINED, primary=True,
                              on_click=partial(add_to_cart, product["id"])),
            ],
            spacing=6,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        ),
        padding=10, bgcolor=WHITE, border=ft.Border.all(1, BORDER), border_radius=8,
        col={"xs": 15, "sm": 10, "lg": 6},
    )


def product_grid(products, add_to_cart, empty_message):
    # Ajusta col en product_card para cambiar cuántas tarjetas caben por fila.
    if not products:
        return label(empty_message, color=MUTED)
    return ft.ResponsiveRow(
        [product_card(product, add_to_cart) for product in products],
        columns=30, spacing=10, run_spacing=10,
    )


def filter_menu(navigate):
    return ft.PopupMenuButton(
        content=visual_button("Filtrar", ft.Icons.FILTER_LIST),
        padding=0,
        menu_position=ft.PopupMenuPosition.UNDER,
        bgcolor=WHITE,
        shape=ft.RoundedRectangleBorder(radius=6, side=ft.BorderSide(1, BORDER)),
        border_radius=6,
        elevation=4,
        menu_padding=4,
        items=[
            ft.PopupMenuItem(
                content=label(category), height=42,
                mouse_cursor=ft.MouseCursor.CLICK,
                on_click=partial(navigate, category),
            )
            for category in ("Componentes", "Laptops", "Monitores", "Periféricos")
        ],
    )


def catalog_heading(title, navigate, show_order=False):
    buttons = [filter_menu(navigate)]
    if show_order:
        buttons.append(visual_button("Ordenar", ft.Icons.SWAP_VERT))
    return ft.Row(
        [label(title, 24, INK, True), ft.Row(buttons, tight=True)],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN, wrap=True,
    )


def catalog_sections(add_to_cart, navigate, category=None, query=""):
    if query.strip():
        return [
            catalog_heading("Resultados de búsqueda", navigate),
            product_grid(buscar_productos(CATALOGO_PRODUCTOS, query), add_to_cart,
                         "No se encontraron productos relacionados con tu búsqueda"),
        ]
    if category:
        return [
            catalog_heading(category, navigate),
            product_grid(filtrar_categoria(CATALOGO_PRODUCTOS, category), add_to_cart,
                         "Actualmente no hay productos disponibles en esta categoría"),
        ]
    offers = [product for product in CATALOGO_PRODUCTOS if product["destacado"]]
    other_products = [product for product in CATALOGO_PRODUCTOS if not product["destacado"]]
    return [
        catalog_heading("Ofertas de la semana", navigate, show_order=True),
        product_grid(offers, add_to_cart, "No hay ofertas disponibles."),
        label("Más productos", 24, INK, True),
        product_grid(other_products, add_to_cart, "No hay productos disponibles."),
    ]


def services():
    # Estos bloques usan iconos. Para usar imágenes en su lugar, sustituye el ft.Icon.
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


def cart_controls(page):
    carrito = {}
    cart_label = label("Carrito  0", 13, WHITE, True)
    dialog = None

    async def close_cart(event):
        page.pop_dialog()

    async def open_cart(event):
        show_cart()

    async def add_to_cart(product_id, event):
        change_cart(agregar_producto, CATALOGO_PRODUCTOS, product_id)

    async def decrease(product_id, event):
        change_cart(disminuir_producto, product_id)

    async def remove(product_id, event):
        change_cart(eliminar_producto, product_id)

    def change_cart(operation, *args):
        try:
            operation(carrito, *args)
        except ValueError as error:
            show_cart(str(error))
        else:
            show_cart()

    def show_cart(message=None):
        nonlocal dialog
        articles, units, total = resumen_carrito(carrito, CATALOGO_PRODUCTOS)
        cart_label.value = f"Carrito  {units}"
        cart_label.update()

        rows = []
        if message:
            rows.append(label(message, color="#C92E43"))
        if not articles:
            rows.append(label("Tu carrito está vacío", color=MUTED))

        for product, quantity, price, subtotal in articles:
            product_id = product["id"]
            rows.append(ft.Column([
                ft.Row([
                    ft.Image(src=product["imagen"], width=52, height=52, fit=ft.BoxFit.CONTAIN),
                    ft.Column([
                        label(product["nombre"], bold=True),
                        label(f"Precio unitario {format_price(price, 2)}", 12, MUTED),
                        label(f"Subtotal {format_price(subtotal, 2)}", 13, bold=True),
                    ], spacing=4, expand=True),
                ]),
                ft.Row([
                    ft.IconButton(ft.Icons.REMOVE, tooltip="Disminuir cantidad",
                                  disabled=quantity == 1, on_click=partial(decrease, product_id)),
                    label(str(quantity), bold=True),
                    ft.IconButton(ft.Icons.ADD, tooltip="Aumentar cantidad",
                                  on_click=partial(add_to_cart, product_id)),
                    ft.IconButton(ft.Icons.DELETE_OUTLINE, tooltip="Eliminar",
                                  on_click=partial(remove, product_id)),
                ], spacing=4, wrap=True),
            ], spacing=4))

        rows.append(label(f"Total {format_price(total, 2)}", 17, bold=True))
        content = ft.Container(ft.Column(rows, tight=True, spacing=12), width=360)
        if dialog is not None and dialog.open:
            dialog.content = content
            dialog.update()
        else:
            dialog = ft.AlertDialog(
                title=label("Carrito", 20, bold=True),
                content=content, scrollable=True, bgcolor=WHITE,
                inset_padding=ft.Padding.symmetric(horizontal=16, vertical=24),
                actions=[ft.TextButton("Cerrar", on_click=close_cart)],
            )
            page.show_dialog(dialog)

    return cart_label, open_cart, add_to_cart


def build_store(page: ft.Page):
    page.title = "TechStore | Computación y Gaming"
    page.theme_mode = ft.ThemeMode.LIGHT
    page.theme = ft.Theme(font_family="Roboto")
    page.bgcolor = "#E9EEF5"
    page.padding = 0
    page.spacing = 0
    page.scroll = ft.ScrollMode.AUTO
    cart_label, open_cart, add_to_cart = cart_controls(page)
    category = None
    def render_catalog():
        sections.controls = catalog_sections(add_to_cart, navigate, category, search_field.value or "")
        sections.update()

    async def search_products(event):
        render_catalog()

    async def navigate(destination, event):
        nonlocal category
        category = destination
        search_field.value = ""
        search_field.update()
        render_catalog()
        if destination is None:
            await page.scroll_to(offset=0)

    search_field = ft.TextField(
        hint_text="Buscá por producto o marca", prefix_icon=ft.Icons.SEARCH,
        expand=True, height=42, text_size=14, bgcolor="#F5F7FB",
        border_color=BORDER, border_radius=6, content_padding=8,
        on_change=search_products, on_submit=search_products,
    )
    sections = ft.Column(catalog_sections(add_to_cart, navigate), spacing=14)
    catalog_area = ft.Container(
        ft.Column([hero(navigate), sections], spacing=14), col={"xs": 12, "lg": 10},
    )
    page.add(
        header(cart_label, open_cart, search_field, search_products, navigate),
        ft.Container(
            ft.Column([
                ft.ResponsiveRow([categories(navigate), catalog_area], spacing=14, run_spacing=14),
                services(),
            ], spacing=16),
            padding=16,
        ),
    )
