import flet as ft

def main(page: ft.Page):

    page.title = "TaskFlow Mobile"
    page.theme_mode = "dark"

    campo = ft.TextField(hint_text="Digite uma tarefa...")
    lista = ft.Column()
    contador = ft.Text("Total: 0 tarefas")

    def adicionar(e):
        if campo.value:

            lista.controls.append(
                ft.Checkbox(label=campo.value)
            )

            contador.value = f"Total: {len(lista.controls)} tarefas"

            campo.value = ""
            page.update()

    page.add(
        ft.Text(
            "TaskFlow",
            size=30,
            weight="bold"
        ),

        contador,

        ft.Row([
            campo,
            ft.IconButton(
                icon=ft.Icons.ADD,
                on_click=adicionar
            )
        ]),

        lista
    )

ft.run(main)