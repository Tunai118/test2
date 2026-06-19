import flet as ft
import db.queries as q
from db.main_db import init_db


def main_page(page: ft.Page):
    page.title = "Список покупок"

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    filter_type = "all"

    name_input = ft.TextField(label="Товар")
    qty_input = ft.TextField(label="Количество", value="1")

    items_column = ft.Column()
    counter_text = ft.Text("Куплено: 0")

    def keep_focus():
        name_input.focus()

    def load_items():
        items_column.controls.clear()

        items = q.get_items(filter_type)

        for item in items:
            item_id, name, qty, is_bought = item
            checkbox = ft.Checkbox(label=f"{name} x{qty}", value=bool(is_bought), on_change=lambda e, i=item_id: toggle(i, e.control.value))
            row = ft.Row([checkbox, ft.IconButton(icon=ft.Icons.DELETE, on_click=lambda e, i=item_id: delete(i))])
            items_column.controls.append(row)

        counter_text.value = f"Куплено: {q.count_bought()}"
        page.update()

        keep_focus()

    def add_item(e):
        if name_input.value:
            try:
                qty = int(qty_input.value)
            except:
                qty = 1

            q.add_item(name_input.value, qty)
            name_input.value = ""
            qty_input.value = "1"
            load_items()

        keep_focus()

    name_input.on_submit = add_item
    qty_input.on_submit = add_item

    def toggle(item_id, value):
        q.toggle_item(item_id, 1 if value else 0)
        load_items()

    def delete(item_id):
        q.delete_item(item_id)
        load_items()

    def set_filter(f):
        nonlocal filter_type
        filter_type = f
        load_items()

    add_btn = ft.ElevatedButton("Добавить", on_click=add_item)

    filter_row = ft.Row([
        ft.TextButton("Все", on_click=lambda e: set_filter("all")),
        ft.TextButton("Купленные", on_click=lambda e: set_filter("bought")),
        ft.TextButton("Не купленные", on_click=lambda e: set_filter("not_bought")),])

    page.add(
        ft.Text("Список покупок", size=25), name_input, qty_input, add_btn, filter_row, counter_text, items_column)

    load_items()


init_db()
ft.run(main_page)