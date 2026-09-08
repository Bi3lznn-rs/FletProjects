import flet as ft

def main(page: ft.Page):
    # ------------- Event Listeners
    def close_dialog(e):
        page.pop_dialog()
        page.update()
        
    def on_click_send(e):
        value = input_txt.value
        try:
            int_value = int(value)
            output_txt = ft.Text(value = '')
            
            if (int_value % 2 == 0):
                output_txt.value = (f'{int_value} é Par')
            else:
                output_txt.value = (f'{int_value} é Impar')
                
            output_col.controls.insert(0, output_txt)
            
        except ValueError:
            if (value.strip() == ''):
                dialog.content.value = 'O campo está vazio'
            else:
                dialog.content.value = f"'{value}' não e um número inteiro"
                
            page.show_dialog(dialog)
        input_txt.value = ''
        page.update()
    
    # ------------- Widgets
    dialog = ft.AlertDialog(
        title = ft.Text('Erro!'),
        content = ft.Text('Mensagem Erro!'),
        actions = [
            ft.TextButton('Fechar', on_click = close_dialog)
        ]
    )
    
    input_txt = ft.TextField(
        expand = True,
        hint_text = 'Digite um número inteiro...',
        on_submit= on_click_send
    )
    
    input_btn = ft.IconButton(
        icon = ft.Icons.SEND,
        on_click = on_click_send
    )
    
    # ------------- Layout
    input_row = ft.Row(
        controls = [input_txt, input_btn]
    )
    
    output_col = ft.Column(
        expand = True,
        horizontal_alignment = ft.CrossAxisAlignment.STRETCH,
        spacing = 0,
        scroll = ft.ScrollMode.AUTO,
        controls = []
    )
    
    main_col = ft.Column(
        expand = True,
        controls = [input_row, output_col]
    )
    
    # ------------- Página
    page.title = 'ParOuImparApp'
    page.add(main_col)

if __name__ == "__main__":
    ft.run(main)
