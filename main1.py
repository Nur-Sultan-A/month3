import flet as ft
from datetime import datetime


def main(page: ft.Page):
    page.title = "Моё первое приложение!"

    page.theme_mode = ft.ThemeMode.DARK

    greeting_text = ft.Text("Hello world!")
    greeting_history = []
    history_text = ft.Text("historya privetstviy:")
    
    # def update_history():
    #     history_controls = [ft.Text('istorya privetstviy:')]


    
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

            timestamp = datetime.now().strftime("%H:%M:%S")

            greeting_history.append(f' {timestamp} - Name: {name} - {age} age')
            history_text.value = "historya privetstviy:\n" + "\n".join(greeting_history)
            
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


    
    def sort_by_name(e):
        greeting_history.sort(
        key=lambda x: x.split("Name: ")[1].split(" - ")[0].lower()
        if "Name:" in x else x
        )
        history_text.value = "historya privetstviy:\n" + "\n".join(greeting_history)
        page.update()

    

    def clear_history(_):
        greeting_history.clear()
        history_text.value = "historya privetstviy:"
        page.update()


    name_input = ft.TextField(label='Введите ваше имя', on_submit=one_button_click)
    age_input = ft.TextField(label='Введите ваш возраст', on_submit=one_button_click)

    theme_button = ft.IconButton(icon=ft.Icons.BRIGHTNESS_7, on_click=theme_button_click)
    name_button = ft.ElevatedButton('send', on_click=one_button_click)
    sort_button = ft.ElevatedButton("Sort A-Z", on_click=sort_by_name)
    clear_button = ft.IconButton(icon=ft.Icons.CLEAR, on_click=clear_history)    
    # name_button_text = ft.TextButton('send')
    # name_button_icon = ft.IconButton(icon=ft.Icons.SEND)


    # page.add(greeting_text, name_input, age_input, name_button, theme_button, clear_button, history_text)
    page.add(greeting_text, name_input, age_input,
             ft.Row([name_button, theme_button, clear_button], alignment=ft.MainAxisAlignment.SPACE_EVENLY),
             ft.Row([history_text], alignment=ft.MainAxisAlignment.START),
             ft.Row([sort_button], alignment=ft.MainAxisAlignment.CENTER)
             )


ft.app(target=main)
