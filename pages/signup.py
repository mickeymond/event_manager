from nicegui import ui, html


@ui.page("/signup")
def show_signup_page():
    with ui.row().classes("w-full h-screen m-0 p-0 gap-0"):
        with ui.column().classes(
            "bg-[url(/assets/images/signup-bg.png)] bg-cover bg-center h-full w-2/5 flex flex-col justify-center items-center"
        ):
            with ui.column().classes("flex flex-col justify-around items-center h-1/4"):
                ui.label("Welcome Back").classes("text-[40px] text-white")
                ui.label(
                    "To keep connected with us provide us with your information"
                ).classes("text-[16px] text-white")
                ui.button("Signup").props("color=pink")
        with ui.column().classes(
            "h-full w-3/5 flex flex-col justify-center items-center"
        ):
            with ui.column().classes("bg-pink h-[90%] w-[80%]"):
                with html.p():
                    html.span("Event")
                    html.span("Hive")
                ui.label("Create an account").classes("text-4xl").style("color:white")
