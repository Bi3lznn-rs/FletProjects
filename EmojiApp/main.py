import flet as ft

EMOJIS = ['😀', '😇', '🥰', '😍', '🫥']
IDX = 0

def main (page: ft.Page):
    # configuração da página
    page.title = 'EmojiApp'
    page.vertical_alignment = ft.MainAxisAlignment.CENTER  
    
    # meus elementos (controls)
    input = ft.Text(value = EMOJIS[0], size=100, margin=60)
    
    def refresh_click (e):
        global IDX
        btn = e.control
        
        if btn.icon == ft.Icons.ARROW_RIGHT_SHARP:
            IDX = IDX + 1
            
        else:
            IDX = IDX - 1    
            
        IDX = IDX % len(EMOJIS)
        input.value =  EMOJIS[IDX]
        # IDX += 1
        # if IDX == 5:
        #     IDX = 0
        
    btn_right = ft.IconButton(ft.Icons.ARROW_RIGHT_SHARP, on_click=refresh_click, icon_size=100)
    btn_left = ft.IconButton(ft.Icons.ARROW_LEFT_SHARP, on_click=refresh_click, icon_size=100)
    
    row = ft.Row(
        alignment = ft.MainAxisAlignment.CENTER,
        controls = [
            btn_left,
            input,
            btn_right
            ],
    )
    
    
    # adicionando meus elementos na page
    page.add(row)
    
if __name__ == '__main__':
    ft.run(main)