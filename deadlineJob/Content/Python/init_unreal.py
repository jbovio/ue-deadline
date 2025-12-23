import sys
import unreal
import os

# Ruta absoluta del plugin
plugin_root = unreal.Paths.convert_relative_path_to_full(
    unreal.Paths.project_plugins_dir() + "deadlineJob/"
)

scripts_path = os.path.join(plugin_root, "Scripts")

if scripts_path not in sys.path:
    sys.path.append(scripts_path)
    unreal.log("[deadlineJob] Scripts path añadido automáticamente: " + scripts_path)


def main():

    script_menu = get_script_menu()
    if not script_menu:
        unreal.log_warning("Unable to find Steamroller Tools menu")
        return


    sceneSetup_entry = unreal.ToolMenuEntry(name='ShotSetup.Open',
                                            type=unreal.MultiBlockType.MENU_ENTRY,
                                            insert_position=unreal.ToolMenuInsert("",
                                                                                  unreal.ToolMenuInsertType.DEFAULT))
    
    sceneSetup_entry.set_label('SRS Deadline')
    typ = unreal.ToolMenuStringCommandType.PYTHON

    python_command = 'import importlib, open_ui; importlib.reload(open_ui); open_ui.open_deadline_ui()'

    sceneSetup_entry.set_string_command(typ, "", python_command)

    script_menu.add_section('Deadline','SRS Deadline', insert_type = unreal.ToolMenuInsertType.FIRST)
    
    script_menu.add_menu_entry('Deadline', sceneSetup_entry)

    menus = unreal.ToolMenus.get()
    menus.refresh_all_widgets()


def get_script_menu():
    """
    Attempts to find the Steamroller tools menu other wise returns None
    """
    menus = unreal.ToolMenus.get()

    script_menu = menus.find_menu("LevelEditor.MainMenu.Steamroller")

    if script_menu:
        return script_menu
    else:
        main_menu = menus.find_menu("LevelEditor.MainMenu")
        if not main_menu:
            unreal.log_warning('Failed to find the main menu!')
            return None

        script_menu = main_menu.add_sub_menu(main_menu.get_name(), 'PythonTools', "Steamroller", "Steamroller")

        return script_menu


if __name__ == "__main__":
    main()