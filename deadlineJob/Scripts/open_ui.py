import unreal

def open_deadline_ui():

    
    widget_path = "/deadlineJob/UI/WBP_DeadlineUI.WBP_DeadlineUI"
    
    widget_class = unreal.load_object(None, widget_path)

    if not widget_class:
        unreal.log_error(f"[deadlineJob] No se encontró el widget en: {widget_path}")
        return

    subsystem = unreal.get_editor_subsystem(unreal.EditorUtilitySubsystem)
    subsystem.spawn_and_register_tab(widget_class)

    unreal.log("[deadlineJob] UI de Deadline abierta correctamente.")


# import unreal

# def open_deadline_ui():
#     # Ruta base del asset (sin el sufijo .WBP_... ni _C)
#     asset_path = "/deadlineJob/UI/WBP_DeadlineUI"

#     # 1) Cargar el asset de Blueprint
#     widget_asset = unreal.EditorAssetLibrary.load_asset(asset_path)
#     if not widget_asset:
#         unreal.log_error(f"[deadlineJob] No se encontró el asset en: {asset_path}")
#         return

#     # 2) Asegurar que sea un Editor Utility Widget Blueprint
#     if isinstance(widget_asset, unreal.EditorUtilityWidgetBlueprint):
#         # Compilar para refrescar la GeneratedClass
#         try:
#             unreal.KismetEditorUtilities.compile_blueprint(widget_asset)
#         except Exception:
#             try:
#                 unreal.BlueprintEditorLibrary.compile_blueprint(widget_asset)
#             except Exception as e:
#                 unreal.log_warning(f"[deadlineJob] No se pudo compilar el Blueprint: {e}")

#         # 3) Abrir la pestaña del Editor usando el blueprint (NO la clase generada)
#         subsystem = unreal.get_editor_subsystem(unreal.EditorUtilitySubsystem)
#         subsystem.spawn_and_register_tab(widget_asset)
#         unreal.log("[deadlineJob] UI de Deadline (Editor Utility) abierta y recargada correctamente.")
#         return

#     # Si no es un Editor Utility Widget, informar claramente el problema
#     asset_type = type(widget_asset).__name__
#     unreal.log_error(
#         f"[deadlineJob] El asset en '{asset_path}' es de tipo '{asset_type}', no un EditorUtilityWidgetBlueprint. "
#         "EditorUtilitySubsystem sólo puede abrir Editor Utility Widgets. "
#         "Crea un Editor Utility Widget (padre: EditorUtilityWidget) o mueve la lógica del WBP dentro de uno."
#     )

def on_test_button_pressed():
    unreal.log("[deadlineJob] ¡Botón de prueba presionado desde open_ui.py!")