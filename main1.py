import flet as ft
from datetime import datetime


def main(page: ft.Page):
    page.title = "Моё первое приложение!"

    page.theme_mode = ft.ThemeMode.DARK

    greeting_text = ft.Text("Hello world!")
    name_input = ft.TextField(label='Введите ваше имя')
    age_input = ft.TextField(label='Введите ваш возраст')
    
    
    def one_button_click(_):
        # print(name_input)
        name = name_input.value.strip()
        age = age_input.value.strip()
        
        print(age)
        print(name)

        if name:
            print(greeting_text)
            greeting_text.value = f"Hello, {name}!"
            name_input.value = None
            print(greeting_text)
            
        else:
            print("nothing entered")
            greeting_text.value = 'pls enter valid name'

        if age.isdigit():
            greeting_text.value += f" You are {age} years old."
            age_input.value = None
        else:
            greeting_text.value += " and valid age."
        page.update()

        now = datetime.now()
        hour = now.hour

        if 6 <= hour < 12:
            greeting = "good morning!"
        elif 12 <= hour < 18:
            greeting = "good afternoon!"
        elif 18 <= hour < 24:
            greeting = "good evening!"
        else:
            greeting = "good night!"
        
        time_format = now.strftime("%Y-%m-%d %H:%M-%S")

        greeting_text.value = f"{time_format} - {greeting}, {name}! Ur {age} age."
        page.update()

    
    def theme_button_click(_):
        if page.theme_mode == ft.ThemeMode.LIGHT:
            page.theme_mode = ft.ThemeMode.DARK
            theme_button.icon = ft.Icons.BRIGHTNESS_7
        else:
            page.theme_mode = ft.ThemeMode.LIGHT
            theme_button.icon = ft.Icons.BRIGHTNESS_7
        page.update()

    
    theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_7, on_click=theme_button_click)
    name_button = ft.ElevatedButton('send', on_click=one_button_click)
    # name_button_text = ft.TextButton('send')
    # name_button_icon = ft.IconButton(icon=ft.Icons.SEND)


    page.add(greeting_text, name_input, age_input, name_button, theme_button)


ft.app(target=main)
