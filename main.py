"""
TKINTER UI BUILDER - V1.1
أداة تعليمية لبناء واجهات Tkinter بصرياً وتوليد كود Python.
Educational visual builder for Tkinter interfaces.
"""

import json
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, colorchooser
from code_generator import generate_python_code

APP_NAME = "TKINTER UI BUILDER"
APP_VERSION = "1.4"

BG = "#202328"          # خلفية البرنامج الرمادية | Main gray application background
PANEL = "#292e34"       # لون اللوحات | Panel background
PANEL_2 = "#343a42"     # لون الحقول والأزرار | Input and button background
CANVAS = "#777c82"      # مساحة التصميم الرمادية | Gray design workspace
PREVIEW_BG = "#eef0f2"  # خلفية معاينة التطبيق النهائي | Final app preview background
GREEN = "#16c79a"       # اللون الأخضر الأساسي | Main green color
GREEN_DARK = "#0e8f70"  # الأخضر الداكن | Dark green color
TEXT = "#edf0f2"        # لون النصوص الرئيسية | Main text color
MUTED = "#b0b7bf"       # نصوص ثانوية منخفضة التباين | Muted secondary text
BORDER = "#454c55"      # حدود الأقسام | Panel borders


class TkinterUIBuilder:
    """الكلاس الرئيسي اللي يدير المصمم | Main class controlling the builder."""

    POSITIONS = {
        "Top Left": (0.03, 0.04, "nw"),
        "Top Center": (0.50, 0.04, "n"),
        "Top Right": (0.97, 0.04, "ne"),
        "Left Center": (0.03, 0.50, "w"),
        "Center": (0.50, 0.50, "center"),
        "Right Center": (0.97, 0.50, "e"),
        "Bottom Left": (0.03, 0.96, "sw"),
        "Bottom Center": (0.50, 0.96, "s"),
        "Bottom Right": (0.97, 0.96, "se"),
    }

    def __init__(self, root):
        self.root = root
        self.root.title(f"{APP_NAME}  |  v{APP_VERSION}")
        self.root.geometry("1500x850")
        self.root.minsize(1180, 700)
        self.root.configure(bg=BG)

        self.widgets = []
        self.selected_index = None
        self.next_id = 1
        self._drag_data = None

        self.app_title = tk.StringVar(value="My Application")
        self.app_width = tk.StringVar(value="700")
        self.app_height = tk.StringVar(value="500")
        self.app_bg = tk.StringVar(value="#777c82")  # لون خلفية التطبيق الناتج | Generated app background

        self._configure_styles()
        self._build_header()
        self._build_workspace()
        self._build_statusbar()
        self._refresh_design()
        self._refresh_preview()

    def _configure_styles(self):
        """تجهيز شكل عناصر ttk | Configure ttk widget styles."""
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Builder.TCombobox",
            fieldbackground=PANEL_2,
            background=PANEL_2,
            foreground=TEXT,
            arrowcolor=GREEN,
            bordercolor=BORDER,
            padding=5
        )
        style.map(
            "Builder.TCombobox",
            fieldbackground=[("readonly", PANEL_2)],
            foreground=[("readonly", TEXT)]
        )

    def _build_header(self):
        """إنشاء الشريط العلوي | Build the top header."""
        header = tk.Frame(self.root, bg=BG)
        header.pack(fill="x", padx=16, pady=(12, 8))

        tk.Label(
            header, text="TKINTER UI BUILDER",
            bg=BG, fg=GREEN, font=("Segoe UI", 20, "bold")
        ).pack(side="left")

        tk.Label(
            header, text="Visual Python GUI Designer",
            bg=BG, fg=MUTED, font=("Segoe UI", 9)
        ).pack(side="left", padx=14, pady=(7, 0))

        actions = [
            ("NEW", self.new_project, PANEL_2),
            ("OPEN", self.open_project, PANEL_2),
            ("SAVE", self.save_project, PANEL_2),
            ("GENERATE PYTHON", self.export_python, GREEN_DARK),
        ]
        for label, callback, color in actions:
            tk.Button(
                header, text=label, command=callback,
                bg=color, fg="white", activebackground=GREEN,
                activeforeground="white", relief="flat",
                padx=12, pady=7, cursor="hand2",
                font=("Segoe UI", 8, "bold")
            ).pack(side="right", padx=3)

    def _build_workspace(self):
        """تقسيم الشاشة: أدوات، تصميم، خصائص، ومعاينة أقصى اليمين | Split screen into toolbox, editor, properties and rightmost preview."""
        workspace = tk.Frame(self.root, bg=BG)
        workspace.pack(fill="both", expand=True, padx=14, pady=4)

        self.toolbox = tk.Frame(
            workspace, bg=PANEL, width=155,
            highlightbackground=BORDER, highlightthickness=1
        )
        self.toolbox.pack(side="left", fill="y", padx=(0, 8))
        self.toolbox.pack_propagate(False)

        self.editor_panel = tk.Frame(
            workspace, bg=BG,
            highlightbackground=BORDER, highlightthickness=1
        )
        self.editor_panel.pack(side="left", fill="both", expand=True, padx=4)

        # لوحة الخصائص داخل مساحة قابلة للتمرير عشان تظهر كل الخيارات حتى لو الشاشة صغيرة.
        # Scrollable properties panel keeps every option reachable on smaller screens.
        self.properties_container = tk.Frame(
            workspace, bg=PANEL, width=240,
            highlightbackground=BORDER, highlightthickness=1
        )
        self.properties_container.pack(side="left", fill="y", padx=8)
        self.properties_container.pack_propagate(False)

        self.properties_canvas = tk.Canvas(
            self.properties_container, bg=PANEL, highlightthickness=0, bd=0
        )
        self.properties_scrollbar = ttk.Scrollbar(
            self.properties_container, orient="vertical", command=self.properties_canvas.yview
        )
        self.properties_canvas.configure(yscrollcommand=self.properties_scrollbar.set)
        # أزرار سهم واضحة للأعلى والأسفل بجانب شريط التمرير.
        # Visible Up/Down arrow buttons beside the scrollbar.
        scroll_controls = tk.Frame(self.properties_container, bg=PANEL)
        scroll_controls.pack(side="right", fill="y")
        tk.Button(scroll_controls, text="▲", command=lambda: self.properties_canvas.yview_scroll(-3, "units"),
                  bg=PANEL_2, fg=TEXT, activebackground=GREEN_DARK, relief="flat",
                  width=2, cursor="hand2").pack(side="top", fill="x")
        self.properties_scrollbar.pack(in_=scroll_controls, side="top", fill="y", expand=True)
        tk.Button(scroll_controls, text="▼", command=lambda: self.properties_canvas.yview_scroll(3, "units"),
                  bg=PANEL_2, fg=TEXT, activebackground=GREEN_DARK, relief="flat",
                  width=2, cursor="hand2").pack(side="bottom", fill="x")
        self.properties_canvas.pack(side="left", fill="both", expand=True)

        self.properties_panel = tk.Frame(self.properties_canvas, bg=PANEL)
        self.properties_window = self.properties_canvas.create_window(
            (0, 0), window=self.properties_panel, anchor="nw"
        )
        self.properties_panel.bind("<Configure>", self._update_properties_scrollregion)
        self.properties_canvas.bind("<Configure>", self._resize_properties_content)
        self.properties_canvas.bind_all("<MouseWheel>", self._scroll_properties_mousewheel)

        self.preview_panel = tk.Frame(
            workspace, bg=PANEL, width=270,
            highlightbackground=BORDER, highlightthickness=1
        )
        self.preview_panel.pack(side="right", fill="y", padx=(4, 0))
        self.preview_panel.pack_propagate(False)

        self._build_toolbox()
        self._build_editor()
        self._build_properties()
        self._build_final_preview()

    def _update_properties_scrollregion(self, event=None):
        self.properties_canvas.configure(scrollregion=self.properties_canvas.bbox("all"))

    def _resize_properties_content(self, event):
        self.properties_canvas.itemconfigure(self.properties_window, width=event.width)

    def _scroll_properties_mousewheel(self, event):
        # مرر لوحة الخصائص فقط إذا كان مؤشر الماوس فوقها.
        # Scroll the properties panel only while the pointer is over it.
        x, y = self.root.winfo_pointerxy()
        hovered = self.root.winfo_containing(x, y)
        if hovered and (hovered == self.properties_canvas or str(hovered).startswith(str(self.properties_panel))):
            self.properties_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

    def _build_toolbox(self):
        """إنشاء مكتبة العناصر | Build the widget toolbox."""
        tk.Label(
            self.toolbox, text="WIDGETS", bg=PANEL, fg=GREEN,
            font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=12, pady=(14, 8))

        tk.Label(
            self.toolbox, text="اضغط لإضافة عنصر\nClick to add",
            bg=PANEL, fg=MUTED, justify="left",
            font=("Segoe UI", 8)
        ).pack(anchor="w", padx=12, pady=(0, 10))

        for title, kind in [
            ("Button", "Button"), ("Label", "Label"),
            ("Entry", "Entry"), ("Checkbox", "Checkbutton"),
            ("Dropdown", "Combobox"), ("Frame", "Frame")
        ]:
            tk.Button(
                self.toolbox, text=f"+  {title}",
                command=lambda k=kind: self.add_widget(k),
                bg=PANEL_2, fg=TEXT, activebackground=GREEN_DARK,
                activeforeground="white", relief="flat",
                anchor="w", padx=10, pady=8, cursor="hand2",
                font=("Segoe UI", 9)
            ).pack(fill="x", padx=8, pady=3)

        tk.Label(
            self.toolbox,
            text="حدد العنصر من مساحة التصميم لتعديل خصائصه.",
            bg=PANEL, fg=MUTED, justify="left", wraplength=125,
            font=("Segoe UI", 8)
        ).pack(side="bottom", anchor="w", padx=12, pady=12)

    def _build_editor(self):
        """إنشاء مساحة التصميم الرمادية في المنتصف | Build the gray central design workspace."""
        top = tk.Frame(self.editor_panel, bg=BG)
        top.pack(fill="x", padx=12, pady=(10, 7))

        tk.Label(
            top, text="DESIGN WORKSPACE", bg=BG, fg=TEXT,
            font=("Segoe UI", 11, "bold")
        ).pack(side="left")

        tk.Label(
            top, text="حدد العناصر وعدّل أماكنها",
            bg=BG, fg=MUTED, font=("Segoe UI", 8)
        ).pack(side="right")

        self.design_outer = tk.Frame(self.editor_panel, bg="#656a70")
        self.design_outer.pack(fill="both", expand=True, padx=12, pady=(0, 12))

        # مساحة التصميم نفسها بلون رمادي مريح | The actual design surface uses a soft gray.
        self.design_surface = tk.Frame(
            self.design_outer, bg=CANVAS,
            highlightbackground="#aeb3b8", highlightthickness=1
        )
        self.design_surface.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.94, relheight=0.94)

        self.design_surface.bind("<Configure>", lambda event: self._refresh_design())
        self.root.bind_all("<Left>", lambda event: self._nudge_selected(-1, 0, event))
        self.root.bind_all("<Right>", lambda event: self._nudge_selected(1, 0, event))
        self.root.bind_all("<Up>", lambda event: self._nudge_selected(0, -1, event))
        self.root.bind_all("<Down>", lambda event: self._nudge_selected(0, 1, event))

    def _build_properties(self):
        """إنشاء لوحة خصائص العنصر والنافذة | Build widget and window properties."""
        tk.Label(
            self.properties_panel, text="PROPERTIES",
            bg=PANEL, fg=GREEN, font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=12, pady=(13, 10))

        self._section_label("WINDOW SETTINGS")
        self._field_label("Application title")
        self.title_entry = self._entry(self.app_title)
        self.title_entry.bind("<KeyRelease>", lambda event: self._refresh_preview())

        size_row = tk.Frame(self.properties_panel, bg=PANEL)
        size_row.pack(fill="x", padx=10, pady=(4, 7))

        width_col = tk.Frame(size_row, bg=PANEL)
        width_col.pack(fill="x", pady=2)
        tk.Label(width_col, text="Width", bg=PANEL, fg=TEXT, font=("Segoe UI", 8)).pack(anchor="w")
        self.width_entry = self._entry(self.app_width, parent=width_col)
        self.width_entry.bind("<KeyRelease>", lambda event: self._refresh_preview())

        height_col = tk.Frame(size_row, bg=PANEL)
        height_col.pack(fill="x", pady=2)
        tk.Label(height_col, text="Height", bg=PANEL, fg=TEXT, font=("Segoe UI", 8)).pack(anchor="w")
        self.height_entry = self._entry(self.app_height, parent=height_col)
        self.height_entry.bind("<KeyRelease>", lambda event: self._refresh_preview())

        tk.Button(
            self.properties_panel, text="APPLY WINDOW SIZE",
            command=self.apply_window_settings,
            bg=PANEL_2, fg=TEXT, relief="flat",
            activebackground=GREEN_DARK, cursor="hand2"
        ).pack(fill="x", padx=10, pady=(0, 6), ipady=5)

        self._field_label("Application background HEX")
        self._entry(self.app_bg)
        tk.Button(self.properties_panel, text="Choose app background",
                  command=self.choose_app_background, bg=PANEL_2, fg=TEXT,
                  relief="flat", activebackground=GREEN_DARK, cursor="hand2").pack(
                  fill="x", padx=10, pady=(0, 8), ipady=4)

        self._section_label("SELECTED WIDGET")
        self.type_value = tk.Label(
            self.properties_panel, text="No selection",
            bg=PANEL_2, fg=MUTED, anchor="w", padx=7, pady=6
        )
        self.type_value.pack(fill="x", padx=10, pady=(0, 7))

        self._field_label("Name")
        self.property_name = tk.StringVar()
        self._entry(self.property_name)

        self._field_label("Text")
        self.property_text = tk.StringVar()
        self._entry(self.property_text)

        self._field_label("Position")
        self.property_position = tk.StringVar(value="Center")
        self.position_combo = ttk.Combobox(
            self.properties_panel, textvariable=self.property_position,
            values=list(self.POSITIONS.keys()), state="readonly",
            style="Builder.TCombobox", font=("Segoe UI", 8)
        )
        self.position_combo.pack(fill="x", padx=10, pady=(0, 7))

        self._field_label("Background HEX")
        self.property_bg = tk.StringVar()
        self._entry(self.property_bg)

        tk.Button(
            self.properties_panel, text="Choose color",
            command=self.choose_background,
            bg=PANEL_2, fg=TEXT, relief="flat",
            activebackground=GREEN_DARK, cursor="hand2"
        ).pack(fill="x", padx=10, pady=(0, 7), ipady=4)

        self._field_label("Text color HEX")
        self.property_fg = tk.StringVar()
        self._entry(self.property_fg)
        tk.Button(self.properties_panel, text="Choose text color",
                  command=self.choose_text_color, bg=PANEL_2, fg=TEXT,
                  relief="flat", activebackground=GREEN_DARK, cursor="hand2").pack(
                  fill="x", padx=10, pady=(0, 7), ipady=4)

        self._field_label("Font size")
        self.property_font_size = tk.StringVar(value="11")
        self._entry(self.property_font_size)

        tk.Button(
            self.properties_panel, text="APPLY WIDGET CHANGES",
            command=self.apply_properties,
            bg=GREEN_DARK, fg="white", activebackground=GREEN,
            relief="flat", padx=6, pady=8, cursor="hand2",
            font=("Segoe UI", 8, "bold")
        ).pack(fill="x", padx=10, pady=(10, 5))

        tk.Button(
            self.properties_panel, text="DELETE SELECTED",
            command=self.delete_selected,
            bg="#713c46", fg="white", activebackground="#8a3c4b",
            relief="flat", padx=6, pady=7, cursor="hand2",
            font=("Segoe UI", 8, "bold")
        ).pack(fill="x", padx=10, pady=3)

    def _build_final_preview(self):
        """إنشاء المعاينة النهائية بشكل مستقل أقصى اليمين | Build a separate final preview on the far right."""
        tk.Label(
            self.preview_panel, text="LIVE PREVIEW",
            bg=PANEL, fg=GREEN, font=("Segoe UI", 11, "bold")
        ).pack(anchor="w", padx=12, pady=(13, 4))

        tk.Label(
            self.preview_panel, text="الشكل النهائي التقريبي\nFinal window preview",
            bg=PANEL, fg=MUTED, justify="left",
            font=("Segoe UI", 8)
        ).pack(anchor="w", padx=12, pady=(0, 10))

        self.preview_info = tk.Label(
            self.preview_panel, text="700 × 500",
            bg=PANEL_2, fg=TEXT, font=("Consolas", 9),
            padx=7, pady=6
        )
        self.preview_info.pack(fill="x", padx=10, pady=(0, 9))

        self.preview_window = tk.Frame(
            self.preview_panel, bg=PREVIEW_BG,
            highlightbackground="#aeb4bb", highlightthickness=1
        )
        self.preview_window.pack(fill="both", expand=True, padx=10, pady=(0, 12))

        self.preview_titlebar = tk.Frame(self.preview_window, bg="#d8dce0", height=27)
        self.preview_titlebar.pack(fill="x")
        self.preview_titlebar.pack_propagate(False)

        self.preview_title = tk.Label(
            self.preview_titlebar, text="My Application",
            bg="#d8dce0", fg="#30343a",
            font=("Segoe UI", 8, "bold"), anchor="w"
        )
        self.preview_title.pack(fill="both", padx=8)

        self.preview_content = tk.Frame(self.preview_window, bg=PREVIEW_BG, padx=8, pady=8)
        self.preview_content.pack(fill="both", expand=True)

    def _section_label(self, text):
        tk.Label(
            self.properties_panel, text=text,
            bg=PANEL, fg=GREEN, font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", padx=10, pady=(8, 4))

    def _field_label(self, text):
        tk.Label(
            self.properties_panel, text=text,
            bg=PANEL, fg=TEXT, font=("Segoe UI", 8)
        ).pack(anchor="w", padx=10, pady=(4, 2))

    def _entry(self, variable, parent=None):
        parent = parent or self.properties_panel
        entry = tk.Entry(
            parent, textvariable=variable,
            bg=PANEL_2, fg=TEXT, insertbackground=GREEN,
            relief="flat", font=("Segoe UI", 9)
        )
        entry.pack(fill="x", padx=10 if parent == self.properties_panel else 0, pady=(0, 5), ipady=5)
        return entry

    def _build_statusbar(self):
        self.status = tk.Label(
            self.root, text="Ready  |  أضف عنصر من القائمة ثم حدد مكانه",
            bg=BG, fg=MUTED, anchor="w", font=("Segoe UI", 8)
        )
        self.status.pack(fill="x", padx=18, pady=(4, 9))

    def add_widget(self, kind):
        """إضافة عنصر جديد | Add a new widget."""
        defaults = {
            "Button": ("Button", "Click Me", GREEN_DARK, "#ffffff"),
            "Label": ("Label", "New Label", CANVAS, "#202328"),
            "Entry": ("Entry", "Enter text...", "#f4f5f6", "#202328"),
            "Checkbutton": ("Checkbutton", "Enable option", CANVAS, "#202328"),
            "Combobox": ("Combobox", "Choose option", "#f4f5f6", "#202328"),
            "Frame": ("Frame", "Frame", "#c5c9cd", "#202328"),
        }
        name, text, bg, fg = defaults[kind]
        item = {
            "id": self.next_id,
            "type": kind,
            "name": f"{name.lower()}_{self.next_id}",
            "text": text,
            "bg": bg,
            "fg": fg,
            "font_size": 11,
            "position": "Center",
            "options": ["Option 1", "Option 2", "Option 3"],
            "x": 0.50, "y": 0.50, "event_code": ""
        }
        self.next_id += 1
        self.widgets.append(item)
        self.selected_index = len(self.widgets) - 1
        self._refresh_design()
        self._refresh_preview()
        self._load_properties()
        self.status.config(text=f"Added {kind}")

    def _make_widget(self, parent, item, preview=False):
        """إنشاء عنصر واجهة من بياناته | Create a visual widget from its data."""
        kind = item["type"]
        font = ("Segoe UI", max(6, min(48, int(item.get("font_size", 11)))))
        bg, fg, text = item["bg"], item["fg"], item["text"]

        if kind == "Button":
            return tk.Button(parent, text=text, bg=bg, fg=fg, relief="flat",
                             activebackground=GREEN, font=font, padx=10, pady=4)
        if kind == "Label":
            return tk.Label(parent, text=text, bg=bg, fg=fg, font=font)
        if kind == "Entry":
            entry = tk.Entry(parent, bg=bg, fg=fg, insertbackground=GREEN, relief="flat", font=font)
            entry.insert(0, text)
            return entry
        if kind == "Checkbutton":
            return tk.Checkbutton(parent, text=text, bg=bg, fg=fg, selectcolor="#d9dde0",
                                  activebackground=bg, activeforeground=GREEN, font=font)
        if kind == "Combobox":
            combo = ttk.Combobox(parent, values=item.get("options", []), state="readonly", font=font)
            combo.set(text)
            return combo
        return tk.Frame(parent, bg=bg, width=110 if preview else 160, height=35)

    def _place_widget(self, widget, item):
        # استخدم الإحداثيات الحرة إذا توفرت، وإلا حوّل مكان V1.1 القديم | Free coordinates, with backward compatibility.
        if "x" in item and "y" in item:
            x = max(0.02, min(0.98, float(item.get("x", 0.5))))
            y = max(0.03, min(0.97, float(item.get("y", 0.5))))
            widget.place(relx=x, rely=y, anchor="center")
        else:
            x, y, anchor = self.POSITIONS.get(item.get("position", "Center"), self.POSITIONS["Center"])
            widget.place(relx=x, rely=y, anchor=anchor)

    def _drag_start(self, event, index):
        self.selected_index = index
        self._load_properties()
        self._refresh_preview()
        self.status.config(text=f"Selected: {self.widgets[index]['name']} — drag to move")
        target = event.widget
        wrapper = target if target.master is self.design_surface else target.master
        self._drag_data = {"index": index, "x": event.x_root, "y": event.y_root,
                           "wrapper": wrapper}

    def _drag_motion(self, event):
        if not self._drag_data:
            return
        index = self._drag_data["index"]
        if index >= len(self.widgets):
            return
        width = max(1, self.design_surface.winfo_width())
        height = max(1, self.design_surface.winfo_height())
        local_x = event.x_root - self.design_surface.winfo_rootx()
        local_y = event.y_root - self.design_surface.winfo_rooty()
        x = max(0.02, min(0.98, local_x / width))
        y = max(0.03, min(0.97, local_y / height))
        self.widgets[index]["x"] = round(x, 4)
        self.widgets[index]["y"] = round(y, 4)
        self.widgets[index]["position"] = "Custom"
        wrapper = self._drag_data.get("wrapper")
        if wrapper is not None and wrapper.winfo_exists():
            self._place_widget(wrapper, self.widgets[index])
        self._refresh_preview()
        self.status.config(text="اسحب العنصر للمكان المطلوب | Drag to move")

    def _drag_end(self, event):
        # لا نعيد إنشاء العنصر بعد أول نقرة حتى لا نلغي الدبل كليك.
        # Keep the widget alive after click so the double-click event can fire.
        if self._drag_data:
            self._drag_data = None
            self._refresh_preview()
            self._load_properties()

    def _nudge_selected(self, dx, dy, event=None):
        # الأسهم تحرك العنصر المحدد، وShift يزيد مقدار الحركة | Arrow keys move selected widget; Shift = larger step.
        if self.selected_index is None:
            return
        focus = self.root.focus_get()
        if focus is not None and focus is not self.root and not str(focus).startswith(str(self.design_surface)):
            return
        step = 0.04 if event and (event.state & 0x0001) else 0.01
        item = self.widgets[self.selected_index]
        item["x"] = max(0.02, min(0.98, float(item.get("x", 0.5)) + dx * step))
        item["y"] = max(0.03, min(0.97, float(item.get("y", 0.5)) + dy * step))
        item["position"] = "Custom"
        self._refresh_design()
        self._refresh_preview()
        return "break"

    def edit_widget_event(self, index):
        # نافذة الحدث بتصميم مرن: مساحة الكود تتمدد والأزرار تبقى مثبتة بالأسفل.
        # Responsive event editor: code area expands while Save/Close stay fixed at the bottom.
        item = self.widgets[index]
        kind = item.get("type", "Widget")
        event_names = {
            "Button": "عند الضغط على الزر | Button command",
            "Checkbutton": "عند تغيير حالة Checkbox | Checkbox command",
            "Combobox": "عند اختيار قيمة | Combobox selection",
            "Entry": "عند الكتابة داخل الحقل | Entry key release",
            "Label": "عند الضغط على النص | Label click",
            "Frame": "عند الضغط داخل الإطار | Frame click",
        }
        dialog = tk.Toplevel(self.root)
        dialog.title(f"Event Editor — {item.get('name', kind)}")
        dialog.geometry("700x560")
        dialog.minsize(560, 420)
        dialog.configure(bg=BG)
        dialog.transient(self.root)

        tk.Label(dialog, text=event_names.get(kind, "Widget event"), bg=BG, fg=GREEN,
                 font=("Segoe UI", 12, "bold")).pack(anchor="w", padx=16, pady=(14, 5))
        tk.Label(dialog, text="اكتب أوامر Python التي تبيها تنفذ عند وقوع الحدث.\nتقدر تستخدم event واسم العنصر الظاهر في خانة Name. لا تكتب def أو command بنفسك.",
                 bg=BG, fg=TEXT, justify="left", font=("Segoe UI", 9)).pack(anchor="w", padx=16, pady=(0, 8))

        editor_frame = tk.Frame(dialog, bg=BG)
        editor_frame.pack(fill="both", expand=True, padx=16, pady=6)
        editor_frame.rowconfigure(0, weight=1)
        editor_frame.columnconfigure(0, weight=1)
        editor = tk.Text(editor_frame, bg="#151a20", fg="#dce6ed", insertbackground=GREEN,
                         font=("Consolas", 10), relief="flat", undo=True, wrap="none")
        editor.grid(row=0, column=0, sticky="nsew")
        editor_scroll = ttk.Scrollbar(editor_frame, orient="vertical", command=editor.yview)
        editor_scroll.grid(row=0, column=1, sticky="ns")
        editor.configure(yscrollcommand=editor_scroll.set)
        editor.insert("1.0", item.get("event_code", ""))

        example = "messagebox.showinfo('Hello', 'Button clicked!')" if kind == "Button" else "print('Event triggered')"
        tk.Label(dialog, text=f"مثال: {example}", bg=BG, fg=MUTED,
                 font=("Consolas", 8)).pack(anchor="w", padx=16, pady=(2, 6))

        def save_event():
            item["event_code"] = editor.get("1.0", "end-1c")
            self._refresh_design()
            self._refresh_preview()
            self.status.config(text=f"Event code saved for {item.get('name', kind)}")
            dialog.destroy()

        # شريط الأزرار مستقل ومثبت أسفل النافذة ولا يدخل ضمن مساحة التمرير.
        # Fixed bottom action bar is outside the expandable editor area.
        buttons = tk.Frame(dialog, bg=PANEL, padx=12, pady=10)
        buttons.pack(side="bottom", fill="x", padx=16, pady=(4, 14))
        tk.Button(buttons, text="CLOSE", command=dialog.destroy, bg=PANEL_2, fg=TEXT,
                  activebackground="#454c55", relief="flat", padx=20, pady=8,
                  cursor="hand2").pack(side="right")
        tk.Button(buttons, text="SAVE EVENT", command=save_event, bg=GREEN_DARK, fg="white",
                  activebackground=GREEN, relief="flat", padx=20, pady=8,
                  cursor="hand2").pack(side="right", padx=(0, 8))
        dialog.bind("<Control-s>", lambda event: save_event())
        editor.focus_set()

    def _refresh_design(self):
        """إعادة رسم العناصر وربط السحب والدبل كليك | Redraw with drag and double-click handlers."""
        if not hasattr(self, "design_surface") or not self.design_surface.winfo_exists():
            return
        for child in self.design_surface.winfo_children():
            child.destroy()
        for index, item in enumerate(self.widgets):
            wrapper = tk.Frame(self.design_surface,
                               bg="#dce0e3" if index == self.selected_index else CANVAS,
                               padx=4, pady=4, cursor="fleur",
                               highlightbackground=GREEN if index == self.selected_index else CANVAS,
                               highlightthickness=1)
            self._place_widget(wrapper, item)
            visual = self._make_widget(wrapper, item)
            visual.pack()
            for target in (wrapper, visual):
                target.bind("<ButtonPress-1>", lambda event, i=index: self._drag_start(event, i))
                target.bind("<B1-Motion>", self._drag_motion)
                target.bind("<ButtonRelease-1>", self._drag_end)
                target.bind("<Double-Button-1>", lambda event, i=index: self.edit_widget_event(i))

    def _refresh_preview(self):
        """تحديث المعاينة المستقلة أقصى اليمين | Refresh the separate right-side preview."""
        if not hasattr(self, "preview_content") or not self.preview_content.winfo_exists():
            return
        for child in self.preview_content.winfo_children():
            child.destroy()

        app_bg = self.app_bg.get().strip() or PREVIEW_BG
        self.preview_window.configure(bg=app_bg)
        self.preview_content.configure(bg=app_bg)

        title = self.app_title.get().strip() or "Untitled Application"
        self.preview_title.config(text=title)
        try:
            width = max(200, min(2000, int(self.app_width.get())))
            height = max(150, min(1500, int(self.app_height.get())))
            self.preview_info.config(text=f"{width} × {height}")
        except ValueError:
            self.preview_info.config(text="Enter valid size")

        # المعاينة تعرض العناصر مصغرة مع احترام مواقعها | Show scaled widget positions in the preview.
        for item in self.widgets:
            wrapper = tk.Frame(self.preview_content, bg=app_bg)
            x = float(item.get("x", self.POSITIONS.get(item.get("position", "Center"), self.POSITIONS["Center"])[0]))
            y = float(item.get("y", self.POSITIONS.get(item.get("position", "Center"), self.POSITIONS["Center"])[1]))
            wrapper.place(relx=x, rely=y, anchor="center")
            visual = self._make_widget(wrapper, item, preview=True)
            visual.pack()

    def select_widget(self, index):
        self.selected_index = index
        self._refresh_design()
        self._load_properties()
        self._refresh_preview()
        self.status.config(text=f"Selected: {self.widgets[index]['name']}")

    def _load_properties(self):
        if self.selected_index is None:
            return
        item = self.widgets[self.selected_index]
        self.type_value.config(text=item["type"], fg=TEXT)
        self.property_name.set(item["name"])
        self.property_text.set(item["text"])
        self.property_bg.set(item["bg"])
        self.property_fg.set(item["fg"])
        self.property_font_size.set(str(item.get("font_size", 11)))
        self.property_position.set(item.get("position", "Center"))

    def apply_properties(self):
        """تطبيق خصائص العنصر | Apply selected widget properties."""
        if self.selected_index is None:
            messagebox.showinfo("No selection", "حدد عنصراً أولاً.")
            return
        try:
            size = int(self.property_font_size.get())
            if not 6 <= size <= 48:
                raise ValueError
            item = self.widgets[self.selected_index]
            new_bg = self.property_bg.get().strip() or item["bg"]
            new_fg = self.property_fg.get().strip() or item["fg"]
            self.root.winfo_rgb(new_bg)
            self.root.winfo_rgb(new_fg)
            item["name"] = self.property_name.get().strip() or item["name"]
            item["text"] = self.property_text.get()
            item["bg"] = new_bg
            item["fg"] = new_fg
            item["font_size"] = size
            item["position"] = self.property_position.get()
            if item["position"] in self.POSITIONS:
                item.pop("x", None)
                item.pop("y", None)
            else:
                item.setdefault("x", 0.5)
                item.setdefault("y", 0.5)
            self._refresh_design()
            self._refresh_preview()
            self._load_properties()
            self.status.config(text="Widget properties updated")
        except (ValueError, tk.TclError):
            messagebox.showerror("Invalid properties", "تأكد من حجم الخط (6 إلى 48) ومن كتابة ألوان HEX صحيحة مثل #ffffff.")

    def choose_background(self):
        color = colorchooser.askcolor(title="Choose widget background color")[1]
        if color:
            self.property_bg.set(color)

    def choose_text_color(self):
        color = colorchooser.askcolor(title="Choose widget text color")[1]
        if color:
            self.property_fg.set(color)

    def choose_app_background(self):
        color = colorchooser.askcolor(title="Choose application background",
                                      initialcolor=self.app_bg.get())[1]
        if color:
            self.app_bg.set(color)
            self._refresh_preview()
            self.status.config(text=f"Application background changed to {color}")

    def apply_window_settings(self):
        """تطبيق اسم وأبعاد نافذة التطبيق الناتجة | Apply generated app title and dimensions."""
        try:
            width = int(self.app_width.get())
            height = int(self.app_height.get())
            if not 200 <= width <= 2000 or not 150 <= height <= 1500:
                raise ValueError
            self.root.winfo_rgb(self.app_bg.get().strip())
            self._refresh_preview()
            self.status.config(text=f"Window settings: {width} × {height}")
        except (ValueError, tk.TclError):
            messagebox.showerror(
                "Invalid settings",
                "تأكد من العرض والطول، ومن لون الخلفية بصيغة HEX مثل #777c82."
            )

    def delete_selected(self):
        if self.selected_index is None:
            return
        del self.widgets[self.selected_index]
        self.selected_index = None
        self._refresh_design()
        self._refresh_preview()
        self._clear_properties()
        self.status.config(text="Selected widget deleted")

    def _clear_properties(self):
        self.type_value.config(text="No selection", fg=MUTED)
        self.property_name.set("")
        self.property_text.set("")
        self.property_bg.set("")
        self.property_fg.set("")
        self.property_font_size.set("11")
        self.property_position.set("Center")

    def new_project(self):
        if self.widgets and not messagebox.askyesno("New project", "مسح التصميم الحالي؟"):
            return
        self.widgets.clear()
        self.selected_index = None
        self.next_id = 1
        self.app_title.set("My Application")
        self.app_width.set("700")
        self.app_height.set("500")
        self.app_bg.set("#777c82")
        self._refresh_design()
        self._refresh_preview()
        self._clear_properties()
        self.status.config(text="New project created")

    def save_project(self):
        path = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON project", "*.json")],
            title="Save project"
        )
        if not path:
            return
        data = {
            "app_title": self.app_title.get(),
            "app_width": self.app_width.get(),
            "app_height": self.app_height.get(),
            "app_bg": self.app_bg.get(),
            "widgets": self.widgets
        }
        try:
            with open(path, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            self.status.config(text=f"Project saved: {path}")
        except OSError as error:
            messagebox.showerror("Save error", str(error))

    def open_project(self):
        path = filedialog.askopenfilename(
            filetypes=[("JSON project", "*.json")],
            title="Open project"
        )
        if not path:
            return
        try:
            with open(path, "r", encoding="utf-8") as file:
                data = json.load(file)
            loaded = data.get("widgets", [])
            if not isinstance(loaded, list):
                raise ValueError("Invalid project format")
            self.widgets = loaded
            self.next_id = max([item.get("id", 0) for item in loaded] + [0]) + 1
            self.selected_index = None
            self.app_title.set(data.get("app_title", "My Application"))
            self.app_width.set(str(data.get("app_width", "700")))
            self.app_height.set(str(data.get("app_height", "500")))
            self.app_bg.set(data.get("app_bg", "#777c82"))
            for item in self.widgets:
                item.setdefault("position", "Center")
                item.setdefault("event_code", "")
            self._refresh_design()
            self._refresh_preview()
            self._clear_properties()
            self.status.config(text=f"Project opened: {path}")
        except (OSError, ValueError, json.JSONDecodeError) as error:
            messagebox.showerror("Open error", str(error))

    def export_python(self):
        """تصدير التصميم إلى ملف Python | Export design to a Python file."""
        if not self.widgets:
            messagebox.showinfo("Empty design", "أضف عناصر قبل توليد الكود.")
            return
        try:
            width = int(self.app_width.get())
            height = int(self.app_height.get())
            if not 200 <= width <= 2000 or not 150 <= height <= 1500:
                raise ValueError
        except ValueError:
            messagebox.showerror("Invalid dimensions", "تأكد من العرض والطول.")
            return

        path = filedialog.asksaveasfilename(
            defaultextension=".py",
            filetypes=[("Python file", "*.py")],
            title="Export Python code"
        )
        if not path:
            return
        try:
            code = generate_python_code(
                self.widgets,
                app_title=self.app_title.get(),
                width=width,
                height=height,
                app_bg=self.app_bg.get()
            )
            with open(path, "w", encoding="utf-8") as file:
                file.write(code)
            self.status.config(text=f"Python code exported: {path}")
            messagebox.showinfo("Export complete", "تم إنشاء ملف Python بنجاح.")
        except OSError as error:
            messagebox.showerror("Export error", str(error))


if __name__ == "__main__":
    root = tk.Tk()
    app = TkinterUIBuilder(root)
    root.mainloop()
