# gui.py
import customtkinter as ctk
from tkcalendar import Calendar
from task_manager import TaskManager
from datetime import datetime


class ToDoApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("📝 To-Do List Moderna")
        self.geometry("520x670")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("green")

        self.manager = TaskManager()
        self.selected_date = datetime.now().strftime("%d/%m/%Y")

        # ===== HEADER =====
        self.header = ctk.CTkFrame(self, corner_radius=10)
        self.header.pack(fill="x", pady=(10, 5), padx=10)

        self.title_label = ctk.CTkLabel(
            self.header,
            text="📝 To-Do List Moderna",
            font=("Arial Rounded MT Bold", 20)
        )
        self.title_label.pack(side="left", padx=10, pady=10)

        self.theme_switch = ctk.CTkSwitch(
            self.header,
            text="🌙 Modo Escuro",
            command=self.toggle_theme,
            onvalue="Dark",
            offvalue="Light"
        )
        self.theme_switch.select()
        self.theme_switch.pack(side="right", padx=10, pady=10)

        # ===== INPUTS =====
        self.input_frame = ctk.CTkFrame(self, corner_radius=10)
        self.input_frame.pack(padx=10, pady=5, fill="x")

        self.task_entry = ctk.CTkEntry(
            self.input_frame,
            placeholder_text="Digite uma nova tarefa..."
        )
        self.task_entry.pack(side="left", fill="x", expand=True, padx=(10, 5), pady=10)

        self.priority_var = ctk.StringVar(value="Média")
        self.priority_menu = ctk.CTkOptionMenu(
            self.input_frame,
            values=["Alta", "Média", "Baixa"],
            variable=self.priority_var,
            width=100
        )
        self.priority_menu.pack(side="left", padx=5, pady=10)

        self.date_button = ctk.CTkButton(
            self.input_frame, text="📅 Data", width=80,
            command=self.open_calendar, hover_color="#27AE60"
        )
        self.date_button.pack(side="left", padx=5, pady=10)

        self.add_button = ctk.CTkButton(
            self.input_frame, text="➕ Adicionar",
            command=self.add_task, hover_color="#2ECC71"
        )
        self.add_button.pack(side="left", padx=(5, 10), pady=10)

        # ===== FILTROS =====
        self.filter_var = ctk.StringVar(value="Todas")
        self.filter_btn = ctk.CTkSegmentedButton(
            self, values=["Todas", "Alta", "Concluídas"],
            variable=self.filter_var, command=self.update_task_list
        )
        self.filter_btn.pack(padx=10, pady=5, fill="x")

        # ===== BUSCA =====
        self.search_var = ctk.StringVar()
        self.search_entry = ctk.CTkEntry(
            self,
            placeholder_text="🔎 Buscar tarefa...",
            textvariable=self.search_var
        )
        self.search_entry.pack(padx=10, pady=5, fill="x")
        self.search_var.trace("w", lambda *args: self.update_task_list())

        # ===== LISTA DE TAREFAS =====
        self.task_frame = ctk.CTkScrollableFrame(self, label_text="Tarefas (0/0 concluídas)")
        self.task_frame.pack(padx=10, pady=(5, 10), fill="both", expand=True)

        # ===== BOTÃO LIMPAR CONCLUÍDAS =====
        self.clear_done_btn = ctk.CTkButton(
            self, text="🧹 Remover concluídas", command=self.clear_done,
            hover_color="#E74C3C"
        )
        self.clear_done_btn.pack(pady=5)

        # ===== INICIALIZA =====
        self.update_theme_colors()
        self.update_task_list()

    # === Alternar tema ===
    def toggle_theme(self):
        current = ctk.get_appearance_mode()

        if current == "Dark":
            ctk.set_appearance_mode("light")
            self.theme_switch.deselect()
            self.theme_switch.configure(text="☀️ Modo Claro")
        else:
            ctk.set_appearance_mode("dark")
            self.theme_switch.select()
            self.theme_switch.configure(text="🌙 Modo Escuro")

        # Atualiza as cores do layout
        self.update_theme_colors()
        self.update_task_list()

    # === Atualiza cores dos frames conforme o tema ===
    def update_theme_colors(self):
        mode = ctk.get_appearance_mode()
        if mode == "Dark":
            header_color = "#1E1E1E"
            bg_color = "#101010"
        else:
            header_color = "#F0F0F0"
            bg_color = "#FFFFFF"

        self.configure(fg_color=bg_color)
        self.header.configure(fg_color=header_color)
        self.input_frame.configure(fg_color=header_color)
        self.task_frame.configure(fg_color=bg_color)
        self.clear_done_btn.configure(fg_color=header_color)

    # === Abre calendário ===
    def open_calendar(self):
        self.cal_window = ctk.CTkToplevel(self)
        self.cal_window.title("Selecionar Data")
        self.cal_window.geometry("300x300")

        self.calendar = Calendar(
            self.cal_window,
            selectmode="day",
            date_pattern="dd/mm/yyyy",
            background="black",
            foreground="white",
            headersbackground="gray20",
            normalbackground="gray25",
            weekendbackground="gray30",
            weekendforeground="white",
            bordercolor="gray40"
        )
        self.calendar.pack(pady=20)

        confirm_btn = ctk.CTkButton(self.cal_window, text="Confirmar", command=self.select_date)
        confirm_btn.pack(pady=10)

    def select_date(self):
        self.selected_date = self.calendar.get_date()
        self.cal_window.destroy()

    # === Adiciona tarefa ===
    def add_task(self):
        task_text = self.task_entry.get().strip()
        priority = self.priority_var.get()
        date = self.selected_date

        if not task_text:
            return

        self.manager.add_task(task_text, priority, date)
        self.task_entry.delete(0, "end")
        self.update_task_list()

        msg = ctk.CTkLabel(self, text="✅ Tarefa adicionada!", text_color="lightgreen")
        msg.pack()
        self.after(1500, msg.destroy)

    # === Marca/desmarca concluída ===
    def toggle_done(self, index):
        self.manager.toggle_done(index)
        self.update_task_list()

    # === Remove tarefa ===
    def remove_task(self, index):
        self.manager.remove_task(index)
        self.update_task_list()

    # === Limpa concluídas ===
    def clear_done(self):
        self.manager.clear_done()
        self.update_task_list()

    # === Atualiza lista visual ===
    def update_task_list(self, *_):
        for widget in self.task_frame.winfo_children():
            widget.destroy()

        tasks = self.manager.get_tasks()
        filtro = self.filter_var.get()
        query = self.search_var.get().lower()

        # Aplica filtros
        if filtro == "Alta":
            tasks = [t for t in tasks if t["priority"] == "Alta"]
        elif filtro == "Concluídas":
            tasks = [t for t in tasks if t.get("done", False)]

        if query:
            tasks = [t for t in tasks if query in t["task"].lower()]

        total = len(self.manager.get_tasks())
        concluidas = len([t for t in self.manager.get_tasks() if t.get("done")])
        self.task_frame._label.configure(text=f"Tarefas ({concluidas}/{total} concluídas)")

        for i, task_data in enumerate(tasks):
            task_text = task_data["task"]
            priority = task_data["priority"]
            date = task_data["date"]
            done = task_data.get("done", False)

            color = self.get_priority_color(priority)
            font_style = ("Arial", 13, "overstrike") if done else ("Arial", 13)

            # Dias restantes
            try:
                dias = (datetime.strptime(date, "%d/%m/%Y") - datetime.now()).days
                if dias > 0:
                    extra = f"({dias} dias restantes)"
                elif dias == 0:
                    extra = "(Hoje!)"
                else:
                    extra = "(Atrasada)"
            except ValueError:
                extra = ""

            task_row = ctk.CTkFrame(self.task_frame, corner_radius=8)
            task_row.pack(fill="x", pady=4, padx=4)

            cb = ctk.CTkCheckBox(
                task_row,
                text=f"{task_text} ({priority}) — {date} {extra}",
                text_color=color,
                font=font_style,
                command=lambda i=i: self.toggle_done(i)
            )
            cb.pack(side="left", fill="x", expand=True, padx=5)

            if done:
                cb.select()

            remove_btn = ctk.CTkButton(
                task_row, text="🗑️", width=40,
                command=lambda i=i: self.remove_task(i),
                hover_color="#C0392B"
            )
            remove_btn.pack(side="right", padx=5)

    def get_priority_color(self, priority):
        mode = ctk.get_appearance_mode()
        if priority == "Alta":
            return "#FF4D4D" if mode == "Dark" else "#B22222"
        elif priority == "Média":
            return "#FFD700" if mode == "Dark" else "#DAA520"
        else:
            return "#7CFC00" if mode == "Dark" else "#228B22"

