from nicegui import ui, events
from components.navbar import show_navbar
import requests
from utils.api import base_url

flyer_content = None


def handle_upload(e: events.UploadEventArguments):
    global flyer_content
    flyer_content = e.content


def submit_event(data, files):
    response = requests.post(url=f"{base_url}/events", data=data, files=files)
    # print(response.json())
    if response.status_code == 200:
        ui.navigate.to("/")


@ui.page("/create_event")
def show_create_event_page():
    show_navbar()
    title = ui.input(label="Enter event title")
    description = ui.textarea(label="Enter event description")
    ui.upload(auto_upload=True, on_upload=handle_upload)
    ui.button(
        text="Submit",
        on_click=lambda: submit_event(
            data={
                "title": title.value,
                "description": description.value,
            },
            files={
                "flyer": flyer_content,
            },
        ),
    )
