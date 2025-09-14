from nicegui import ui
from components.navbar import show_navbar
from components.footer import show_footer
import requests
from utils.api import base_url


@ui.page("/")
def show_home_page():
    response = requests.get(url=f"{base_url}/events")
    json_data = response.json()
    # print(json_data)

    ui.query(".nicegui-content").classes("p-0 m-0")
    show_navbar()
    with ui.grid(columns=4).classes("w-[80%] mx-auto"):
        for event in json_data["data"]:
            with ui.card():
                with ui.card_section():
                    ui.label(text=event["title"])
                ui.image(source=event["flyer"])
                with ui.card_section():
                    ui.label(text=event["description"])
                with ui.card_actions():
                    with ui.link(target=f"/event?id={event["id"]}"):
                        ui.button(text="Click Me!")
    show_footer()
