import flet as ft

EMOJIS = ['😀', '😇', '🥰', '😍', '🫥']
IDX = 0

def main (page: ft.Page):
    # configuração da página
    page.title = 'EmojiApp'
    page.vertical_alignment = ft.MainAxisAlignment.CENTER  
    
    # meus elementos (controls)
    input = ft.Text(value = EMOJIS[0], size=100)
    
    def refresh_click (e):
        global IDX
        IDX = (IDX + 1) % len(EMOJIS)
        input.value =  EMOJIS[IDX]
        # IDX += 1
        # if IDX == 5:
        #     IDX = 0
        
    btn = ft.IconButton(ft.Icons.REFRESH, on_click=refresh_click)
    row = ft.Row(
        alignment = ft.MainAxisAlignment.CENTER,
        controls = [
            input,
            btn
            ],
    )
    
    # adicionando meus elementos na page
    page.add(row)
    
if __name__ == '__main__':
    ft.run(main)