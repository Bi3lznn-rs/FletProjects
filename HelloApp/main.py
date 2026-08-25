import flet as ft

def main(page: ft.Page):
    #Muda o titulo da janela no web e do app no mobile
    page.title = 'HelloApp'
    # Alinha os elementos inseridos a partir do centro da página
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    # Cria um componente visual de texto
    text = ft.Text(
        value = 'Hello World!!',
        text_align = ft.TextAlign.CENTER,
        width = 900
        )
    # metodo add adiciona elementos (controls) dentro da página
    # para ser mostrado na tela.
    page.add(text)
    
if __name__ == '__main__':
    # ft.app cria o objeto page = Page()
    # o objeto page é enviado para a função target (main)
    # Para se preenchido
    ft.app(target=main)