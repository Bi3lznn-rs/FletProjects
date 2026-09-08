import flet as ft


class Tarefa(ft.Row):
    """Representa um item 'tarefa' da lista.

    Contém um Checkbox (concluída ou não) e um Text com a descrição.
    Quando o checkbox é marcado, o texto fica tachado.
    """

    def __init__(self, descricao: str, on_delete):
        super().__init__()
        self.on_delete = on_delete

        # Texto da tarefa
        self.texto = ft.Text(
            value=descricao,
            size=16,
            expand=True,
        )

        # Checkbox que indica se a tarefa foi concluída
        self.checkbox = ft.Checkbox(
            value=False,
            on_change=self.status_changed,
        )

        # Botão para remover a tarefa (extra)
        self.btn_delete = ft.IconButton(
            icon=ft.Icons.DELETE_OUTLINE,
            tooltip="Remover tarefa",
            on_click=self.delete_clicked,
        )

        self.alignment = ft.MainAxisAlignment.START
        self.vertical_alignment = ft.CrossAxisAlignment.CENTER
        self.controls = [
            self.checkbox,
            self.texto,
            self.btn_delete,
        ]

    def status_changed(self, e):
        """Chamado quando o checkbox é marcado/desmarcado."""
        concluida = self.checkbox.value
        if concluida:
            self.texto.style = ft.TextStyle(
                decoration=ft.TextDecoration.LINE_THROUGH,
                color=ft.Colors.GREY,
            )
        else:
            self.texto.style = None
        self.update()

    def delete_clicked(self, e):
        self.on_delete(self)


def main(page: ft.Page):
    page.title = "ToDo"
    page.vertical_alignment = ft.MainAxisAlignment.START
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.padding = 20
    page.window_width = 500
    page.window_height = 650

    titulo = ft.Text(
        value="Minhas Tarefas",
        size=24,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER,
    )

    # Lista contendo todas as tarefas criadas
    lista_tarefas = ft.Column(
        spacing=5,
        scroll=ft.ScrollMode.AUTO,
        expand=True,
    )

    # Campo de texto que recebe a descrição da tarefa
    campo_tarefa = ft.TextField(
        label="Descrição da tarefa",
        hint_text="Ex: Passear com o cachorro",
        expand=True,
        autofocus=True,
    )

    def remover_tarefa(tarefa: Tarefa):
        lista_tarefas.controls.remove(tarefa)
        page.update()

    def adicionar_tarefa(e):
        descricao = campo_tarefa.value.strip() if campo_tarefa.value else ""
        if descricao:
            tarefa = Tarefa(descricao, on_delete=remover_tarefa)
            lista_tarefas.controls.append(tarefa)
            campo_tarefa.value = ""
            campo_tarefa.focus()
            page.update()
        else:
            # Não insere tarefa vazia, apenas devolve o foco ao campo
            campo_tarefa.focus()
            page.update()

    # Enter no campo também adiciona a tarefa
    campo_tarefa.on_submit = adicionar_tarefa

    # Botão que captura o texto e insere na lista como objeto "tarefa"
    btn_adicionar = ft.ElevatedButton(
        "Adicionar",
        icon=ft.Icons.ADD,
        on_click=adicionar_tarefa,
    )

    linha_entrada = ft.Row(
        controls=[
            campo_tarefa,
            btn_adicionar,
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
    )

    page.add(
        titulo,
        ft.Divider(),
        linha_entrada,
        ft.Divider(),
        lista_tarefas,
    )


if __name__ == "__main__":
    ft.app(target=main)
