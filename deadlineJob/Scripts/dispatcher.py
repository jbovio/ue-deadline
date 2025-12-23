# dispatcher.py
import unreal
import construct

class EventDispatcher:

    def __init__(self):
        self._events = {}
        self._initialized = False

    def register(self, name, func):
        self._events[name] = func
        unreal.log(f"[deadlineJob] Evento registrado: {name}")

    def _initialize_if_needed(self):
        if not self._initialized:
            try:
                import ui_events  # ← IMPORTA AUTOMÁTIAMENTE tus eventos
                unreal.log("[deadlineJob] ui_events.py cargado automáticamente.")
            except Exception as e:
                unreal.log_warning(f"[deadlineJob] No se pudo cargar ui_events.py: {e}")
            self._initialized = True

    def dispatch(self, name, *args, **kwargs):
        # Auto-load de ui_events en primer dispatch
        self._initialize_if_needed()

        if name in self._events:
            unreal.log(f"[deadlineJob] Ejecutando evento Python: {name}")
            return self._events[name](*args, **kwargs)

        unreal.log_warning(f"[deadlineJob] Evento '{name}' NO registrado.")

    def fill_projects(self):
        # Cargar widget
        asset_path = "/deadlineJob/UI/WBP_DeadlineUI"
        widget_asset = unreal.EditorAssetLibrary.load_asset(asset_path)
        widget_instance = widget_asset.get_created_widget()

        if not widget_instance:
            unreal.log_warning("[deadlineJob] No widget instance found.")
            return

        construct.fill_project_combo(widget_instance)



# Dispatcher global
dispatcher = EventDispatcher()
