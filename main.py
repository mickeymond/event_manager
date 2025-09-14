from nicegui import ui, app
import os
from pages.home import show_home_page
from pages.signin import show_signin_page
from pages.signup import show_signup_page
from pages.event import show_event_page
from pages.college import show_college_page
from pages.create_event import show_create_event_page
from pages.not_found import show_not_found_page

app.add_static_files("/assets", os.path.join(os.getcwd(), "assets"))


ui.run()
