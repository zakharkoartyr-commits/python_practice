import tkinter as tk
import webbrowser


def open_url(url):
    webbrowser.open(url)


window = tk.Tk()
window.title ('Dark Triad')
window.geometry("450x450")
window.config(bg='#121214')

TikTok = tk.Button(
    window,
    font='BRAGGADOCIO 40',
    text = 'TikTok',
    bg = '#1E1E24',
    fg = '#25F4EE',
    activebackground = '#66CDAA',
    activeforeground = '#E0FFFF',#
    cursor = 'hand2',
    command=lambda:open_url('https://www.tiktok.com')
)
TikTok.pack(
    fill = 'x',
    padx = 100,
    pady = 30
)


Youtube = tk.Button(
    window,
    text = 'YouTube',
    font='BRAGGADOCIO 40',
    bg = '#1E1E24',
    fg = 'red',
    activebackground = '#E0FFFF',
    activeforeground = 'red',
    cursor = 'hand2',
    command=lambda:open_url('https://www.youtube.com')
)
Youtube.pack(
    fill = 'x',
    padx = 100,
)

#для інстаграму
def create_instagram_button(parent, url):
    # Компактні розміри під текст (як на зображенні)
    btn_w = 260
    btn_h = 102

    canvas = tk.Canvas(
        parent,
        width=btn_w,
        height=btn_h,
        highlightthickness=0,
        bg='#121214',
        cursor='hand2'
    )

    # 5 точних кольорів вертикальних смуг з фото
    colors = ['#6B2A90', '#B62C6E', '#E02D53', '#F21D1D', '#FF8A00']
    step = btn_w / len(colors)

    # Малюємо 5 блоків без внутрішніх ліній (outline="")
    for i, color in enumerate(colors):
        canvas.create_rectangle(
            i * step, 0,
            (i + 1) * step, btn_h,
            fill=color,
            outline=""
        )

    # Великий шрифт, що займає майже всю висоту плашки
    canvas.create_text(
        btn_w / 2, btn_h / 2,
        text='Instagram',
        font=('Arial', 32, 'bold'),
        fill='#FFFFFF'
    )

    # Клік по кнопці
    canvas.bind("<Button-1>", lambda e: webbrowser.open(url))

    return canvas

insta_btn = create_instagram_button(window, 'https://www.instagram.com')
insta_btn.pack(
    fill = 'x',
    padx = 100,
    pady = 30
)

window.mainloop()