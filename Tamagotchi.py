#ПОЖАлУЙСТА НЕ СУДИТЕ СТРОГО, ВСЮ ЧАСТЬ СО ЗВУКОМ И ГИФКАМИ ДЕЛАЛ 40 МИНУТ, НОРМАЛЬНО СДЕЛАТЬ НЕ ХВАТИЛО ВРЕМЕНИ
from tkinter.ttk import *
from tkinter import *
from PIL import Image, ImageTk, ImageSequence
import time
from random import *
from winsound import *
from threading import Thread
import pygame

water = 0
happy = 0
toilet = 0
is_alife = False
is_cat = True
play_gif = True
pygame.mixer.init()
window = Tk()
window.overrideredirect(True)
window.resizable(False, False)
window.title("Питомец")
w = window.winfo_screenwidth()
h = window.winfo_screenheight()
w_center = w // 2
h_center = h // 2
imgs = 175
imgss = 150
main_w = w_center - imgs
main_h = h_center - imgss
window.geometry(f'{imgs+5}x{imgss+40}+{main_w+imgs//2}+{main_h+imgss//2-42}')
window.configure(bg='white') 

image_window = Toplevel()
image_window.overrideredirect(True)
image_window.attributes('-transparentcolor', 'black')  

size_img = 512
image_w = w_center - size_img  
image_h = h_center - size_img  
image_window.geometry(f'{w_center*2}x{h_center*2}')
image_window.resizable(False, False)
overlay_image = Image.open("Tamagochi.png") 
overlay_image = overlay_image.resize((size_img, size_img), Image.Resampling.LANCZOS)
if overlay_image.mode != 'RGBA':
    overlay_image = overlay_image.convert('RGBA')
    
overlay_photo = ImageTk.PhotoImage(overlay_image)
image_label = Label(image_window, image=overlay_photo, bg='black')
image_label.pack(fill=BOTH, expand=True)
image_label.image = overlay_photo 
image_window.resizable(False, False)
container = Frame(window)  
container.pack(fill="both", expand=True)    
knowledge_screen = Frame(container)  
main_screen = Frame(container)
loading_screen = Frame(container)
rip_img = None
gif_frames = []
for frame in (knowledge_screen, main_screen):  
    frame.grid(row=0, column=0, sticky='nsew')  
for frame in (loading_screen, main_screen):  
    frame.grid(row=0, column=0, sticky='nsew')

def playsound(x, volume=1):
    sound = pygame.mixer.Sound(x)
    sound.set_volume(volume)
    sound.play()
    return 0

def feed():
    global toilet,is_alife,water,happy,life
    if is_alife == False:
        return 0
    p1 = Thread(target=playsound, args=("eating.mp3",), daemon=True)
    p1.start()
    life += 10
    toilet -= 10
    progress['value'] = life
    if water > 50 and toilet > 30 and happy > 50 and life > 40 and life - 10 <= 40:
        gif_stop()
        set_another_gif("cat_base_anim.gif")
        gif_play()

def drink():
    global toilet,is_alife,water,happy,life
    if is_alife == False:
        return 0
    p1 = Thread(target=playsound, args=("drinking.mp3",), daemon=True)
    p1.start()
    water += 10
    toilet -= 10
    progress2['value'] = water
    if water > 50 and toilet > 30 and happy > 50 and life > 40 and water - 10 <= 50:
        gif_stop()
        set_another_gif("cat_base_anim.gif")
        gif_play()

def play():
    global toilet,is_alife,water,happy,life
    if is_alife == False:
        return 0
    p1 = Thread(target=playsound, args=("yay.mp3",), daemon=True)
    p1.start()
    happy += 25
    progress4['value'] = happy
    if water > 50 and toilet > 30 and happy > 50 and life > 40 and happy - 25 <= 50:
        gif_stop()
        set_another_gif("cat_base_anim.gif")
        gif_play()

def toulet():
    global toilet,is_alife,water,happy,life
    if is_alife == False:
        return 0
    toilet += 100
    
    p1 = Thread(target=playsound, args=("toilet.mp3",), daemon=True)
    p1.start()
    
    if water > 50 and toilet > 30 and happy > 50 and life > 40 and toilet - 100 <= 30:
        gif_stop()
        set_another_gif("cat_base_anim.gif")
        gif_play()
    toilet = 251
    progress3['value'] = toilet

def show_frame(frame):  
    frame.tkraise()

def check_life2():
    global life, water, happy, toilet, is_alife
    is_alife = True
    life = 120
    toilet = 120
    water = 120
    happy = 120
    gif_play()
    set_another_gif("cat_base_anim.gif")
    animate_gif()
    label6.config(text='Живой')
    window.after(500, loading)

def check_life():
    global life, water, happy, toilet, is_alife, rip_img

    life -= 0.1
    water -= 0.18
    happy -= 0.05
    toilet -= 0.3

    progress['value'] = life
    progress2['value'] = water
    progress3['value'] = toilet
    progress4['value'] = happy
    
    if is_alife == False:
        label6.config(text='Мёртв')
        gif_stop()
        set_another_gif("rip.jpg")
        gif_play()
    elif 39.8 < life < 40:
        gif_stop()
        set_another_gif("eat_anim.gif")
        gif_play()
    elif 29.4 < toilet < 30 or 49.4 < happy < 50:
        gif_stop()
        set_another_gif("play_anim.gif")
        gif_play()
    elif 49.28 < water < 50:
        gif_stop()
        set_another_gif("play_anim.gif")
        gif_play()
    
    
    if toilet <= 1:
        happy -= 0.25

    if life <= 1:
        life = 0
        water = 0
        happy = 0
        toilet = 0
        is_alife = False
        label6.config(text='Мёртв')
        gif_stop()
        set_another_gif("rip.jpg")
        gif_play()
    elif water <= 1:
        life = 0
        water = 0
        happy = 0
        toilet = 0
        is_alife = False
        label6.config(text='Мёртв')
        gif_stop()
        set_another_gif("rip.jpg")
        gif_play()
    elif happy <= 1:
        life = 0
        water = 0
        happy = 0
        toilet = 0
        is_alife = False
        label6.config(text='Мёртв')
        gif_stop()
        set_another_gif("rip.jpg")
        gif_play()
    else:
        window.after(100, check_life)
        
    current_time = int(time.time())
    with open('memory.txt', 'w') as file:
        file.write(str(current_time)+'\n'+str(life)+'\n'+str(water)+'\n'+str(toilet)+'\n'+str(happy)+'\n'+str(is_alife))
    
    progress['value'] = life
    progress2['value'] = water
    progress3['value'] = toilet
    progress4['value'] = happy

def reset():
    global life, toilet, water, happy, is_alife, is_cat
    life = 120
    toilet = 120
    water = 120
    happy = 120
    is_cat = True
    is_alife = False
    gif_stop()
    show_frame(loading_screen)
    window.after(100, check_life2)

def exits():
    global life, water, toilet, happy, is_alife
    image_window.destroy() 
    window.destroy()
    current_time = int(time.time())
    
    with open('memory.txt', 'w') as file:
        file.write(str(current_time)+'\n'+str(life)+'\n'+str(water)+'\n'+str(toilet)+'\n'+str(happy)+'\n'+str(is_alife))

    quit()

def weardrop():
    pass

icons_ar = [ 
    ImageTk.PhotoImage(Image.open('knowledge_icon.png').resize((35,35))), 
    ImageTk.PhotoImage(Image.open('food_icon.png').resize((35,35))), 
    ImageTk.PhotoImage(Image.open('toilet_icon.png').resize((35,35))),
    ImageTk.PhotoImage(Image.open('play_icon.png').resize((35,35))),
    ImageTk.PhotoImage(Image.open('water_icon.png').resize((35,35))),
    ImageTk.PhotoImage(Image.open('exit_icon.png').resize((35,35)))
]

gif_image = Image.open("cat_base_anim.gif")
new_size = (100, 100)

for frame in ImageSequence.Iterator(gif_image):
    resized_frame = frame.resize(new_size, Image.Resampling.LANCZOS)
    photo = ImageTk.PhotoImage(resized_frame.convert('RGBA'))
    gif_frames.append(photo)

gif_label = Label(main_screen)
gif_label.grid(row=2, column=1)

def animate_gif(idx=0):
    global play_gif
    if not play_gif or not gif_frames:
        return
    if idx >= len(gif_frames):
        idx = 0
    gif_label.config(image=gif_frames[idx])
    window.after(40, animate_gif, (idx + 1) % len(gif_frames))

def gif_play():
    global play_gif
    play_gif = True

def gif_stop():
    global play_gif, gif_frames
    gif_frames = []
    play_gif = False

def set_another_gif(name):
    global gif_frames
    gif_frames = []
    try:
        for frame in ImageSequence.Iterator(Image.open(name)):
            resized_frame = frame.resize(new_size, Image.Resampling.LANCZOS)
            photo = ImageTk.PhotoImage(resized_frame.convert('RGBA'))
            gif_frames.append(photo)
    except FileNotFoundError:
        print(f"Файл {name} не найден")

buttons_ar = []
buttons_ar.append(Button(main_screen, image=icons_ar[0], command=lambda: show_frame(knowledge_screen), bd=0, highlightthickness=0))
buttons_ar[0].image = icons_ar[0]
buttons_ar[0].grid(row=1, column=0)

buttons_ar.append(Button(main_screen, image=icons_ar[1], command=lambda: feed(), bd=0, highlightthickness=0))
buttons_ar[1].image = icons_ar[1]
buttons_ar[1].grid(row=1, column=1)

buttons_ar.append(Button(main_screen, image=icons_ar[2], command=lambda: toulet(), bd=0, highlightthickness=0))
buttons_ar[2].image = icons_ar[2]
buttons_ar[2].grid(row=1, column=2)

buttons_ar.append(Button(main_screen, image=icons_ar[3], command=lambda: play(), bd=0, highlightthickness=0))
buttons_ar[3].image = icons_ar[3]
buttons_ar[3].grid(row=3, column=0)

buttons_ar.append(Button(main_screen, image=icons_ar[4], command=lambda: drink(), bd=0, highlightthickness=0))
buttons_ar[4].image = icons_ar[4]
buttons_ar[4].grid(row=3, column=1)

buttons_ar.append(Button(main_screen, image=icons_ar[5], command=lambda: exits(), bd=0, highlightthickness=0))
buttons_ar[5].image = icons_ar[5]
buttons_ar[5].grid(row=3, column=2)

back_img = ImageTk.PhotoImage(Image.open('back_icon.png').resize((25,25)))
back_button = Button(knowledge_screen, image=back_img, command=lambda: show_frame(main_screen), bd=0, highlightthickness=0)
back_button.grid(row=0, column=3)

life = 100

label = Label(knowledge_screen, font=("TkDefaultFont", 7), fg="black")
label.grid(row=2, column=0)
label.config(text='Голод:')

label2 = Label(knowledge_screen, font=("TkDefaultFont", 7), fg="black")
label2.grid(row=3, column=0)
label2.config(text='Жажда:')

label3 = Label(knowledge_screen, font=("TkDefaultFont", 7), fg="black")
label3.grid(row=4, column=0)
label3.config(text='Потребности:')

label4 = Label(knowledge_screen, font=("TkDefaultFont", 7), fg="black")
label4.grid(row=5, column=0)
label4.config(text='Радость:')

label5 = Label(knowledge_screen, font=("TkDefaultFont", 7), fg="black")
label5.grid(row=6, column=0)
label5.config(text='Статус:')

label6 = Label(knowledge_screen, font=("TkDefaultFont", 7), fg="black")
label6.grid(row=6, column=1)
label6.config(text='Живой')

label7 = Label(knowledge_screen, font=("TkDefaultFont", 7), fg="black")
label7.grid(row=7, column=0)
label7.config(text='Звёрек:')

label8 = Label(knowledge_screen, font=("TkDefaultFont", 7), fg="black")
label8.grid(row=7, column=1)
label8.config(text='Кот')

reset_button = Button(knowledge_screen, text='RESET', height=1, width=7, command=lambda: reset())
reset_button.grid(row=8, column=1)

progress = Progressbar(knowledge_screen, value=life, maximum=100, length=90)
progress.grid(row=2, column=1)
progress2 = Progressbar(knowledge_screen, value=water, maximum=100, length=90)
progress2.grid(row=3, column=1)
progress3 = Progressbar(knowledge_screen, value=toilet, maximum=100, length=90)
progress3.grid(row=4, column=1)
progress4 = Progressbar(knowledge_screen, value=happy, maximum=100, length=90)
progress4.grid(row=5, column=1)

hw_load = 0

def start_load():
    global life, water, toilet, happy, is_alife
    current_time = int(time.time())
    file_path = 'memory.txt'
    try:
        with open(file_path, 'r') as file:
            datas = file.read().split('\n')
            
        life = float(datas[1]) - (current_time - int(datas[0])) * 1
        water = float(datas[2]) - (current_time - int(datas[0])) * 1.8
        toilet = float(datas[3]) - (current_time - int(datas[0])) * 3
        happy = float(datas[4]) - (current_time - int(datas[0])) * 0.5
        is_alife = datas[5] == 'True'
        
    except:
        current_time = int(time.time())
        with open(file_path, 'w') as file:
            file.write(str(current_time)+'\n'+str(life)+'\n'+str(water)+'\n'+str(toilet)+'\n'+str(happy)+'\n'+str(is_alife))
        water = 100
        happy = 100
        toilet = 100
        is_alife = True
        life = 100
        
    loading()

def loading():
    global hw_load
    progress5['value'] = hw_load
    hw_load += randint(1, 10)
    if hw_load > 100:
        hw_load = 0
        show_frame(main_screen)
        window.after(101, animate_gif)
        window.after(100, check_life)
        progress5['value'] = hw_load
        return
    window.after(500, loading)

label10 = Label(loading_screen, font=("TkDefaultFont", 7), fg="black")
label10.grid(row=1, column=1)
label10.config(text='Загрузка...')

nt = ImageTk.PhotoImage(Image.open("nothing.png").resize((10,10)))
nothing3 = Label(loading_screen, image=ImageTk.PhotoImage(Image.open("nothing.png").resize((58,58))))
nothing3.grid(row=0, column=1)
nothing = Label(loading_screen, image=nt)
nothing.grid(row=1, column=0)
nothing2 = Label(loading_screen, image=nt)
nothing2.grid(row=1, column=2)
progress5 = Progressbar(loading_screen, value=hw_load, maximum=100, length=150)
progress5.grid(row=2, column=1)

show_frame(loading_screen)
window.after(500, start_load)

window.mainloop()
