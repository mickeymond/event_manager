from nicegui import ui


def show_navbar():
    with ui.row():
        ui.link("Signup", "/signup")
        ui.link("Signin", "/signin")
        ui.link("Create Event", "/create_event")
