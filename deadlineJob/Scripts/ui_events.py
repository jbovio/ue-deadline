# ui_events.py
from dispatcher import dispatcher
import unreal
import construct

def on_test_button():
    unreal.log("[deadlineJob] ¡Python recibió click del test_button!")

def fill_projects():
    unreal.log("[deadlineJob] Enviando proyectos a Blueprint...")
    return construct.get_project_list()

def get_project_list_string():
    # Convertir lista → string
    return " ".join(construct.get_project_list())


# registrar
dispatcher.register("test_button", on_test_button)
dispatcher.register("fill_projects", fill_projects)
dispatcher.register("get_project_list_string", get_project_list_string)