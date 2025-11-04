# gui.py
import customtkinter as ctk
from tkcalendar import Calendar
from task_manager import TaskManager
from datetime import datetime

class ToDoApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("📝 To-Do List Moderna")
        self.geometry("480x600")
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("green")

        self.manager = TaskManager()
        self.selected_date = datetime.now().strftime("%d/%m/%Y")

        # --- Entrada de tarefa ---
        self.input_frame = ctk.CTkFrame(self)
        self.input_frame.pack(padx=10, pady=10, fill="x")

        self.task_entry = ctk.CTkEntry(self.input_frame, placeholder_text="Digite uma nova tarefa...")
        self.task_entry.pack(side="left", fill="x", expand=True, padx=(0, 5))

        # --- Prioridade ---
        self.priority_var = ctk.StringVar(value="Média")
        self.priority_menu = ctk.CTkOptionMenu(
            self.input_frame,
            values=["Alta", "Média", "Baixa"],
            variable=self.priority_var,
            width=100
        )
        self.priority_menu.pack(side="left", padx=(0, 5))

        # --- Seletor de data ---
        self.date_frame = ctk.CTkFrame(self)
        self.date_frame.pack(padx=10, pady=(0, 10), fill="x")

        self.date_label = ctk.CTkLabel(self.date_frame, text=f"📅 Data: {self.selected_date}")
        self.date_label.pack(side="left", padx=(0, 5))

        self.date_button = ctk.CTkButton(self.date_frame, text="Selecionar Data", command=self.open_calendar)
        self.date_button.pack(side="left", padx=(0, 5))

        self.add_button = ctk.CTkButton(self.date_frame, text="Adicionar", command=self.add_task)
        self.add_button.pack(side="right")

        # --- Lista de tarefas ---
        self.task_frame = ctk.CTkScrollableFrame(self, label_text="Tarefas")
        self.task_frame.pack(padx=10, pady=(5, 10), fill="both", expand=True)

        self.update_task_list()

    # 🗓️ Abre o calendário em uma janela moderna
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

    # Atualiza a data selecionada
    def select_date(self):
        self.selected_date = self.calendar.get_date()
        self.date_label.configure(text=f"📅 Data: {self.selected_date}")
        self.cal_window.destroy()

    # Adiciona tarefa
    def add_task(self):
        task_text = self.task_entry.get().strip()
        priority = self.priority_var.get()
        date = self.selected_date

        if task_text:
            self.manager.add_task(task_text, priority, date)
            self.task_entry.delete(0, "end")
            self.update_task_list()

    # Remove tarefa
    def remove_task(self, index):
        self.manager.remove_task(index)
        self.update_task_list()

    # Atualiza lista visual
    def update_task_list(self):
        for widget in self.task_frame.winfo_children():
            widget.destroy()

        for i, task_data in enumerate(self.manager.get_tasks()):
            task_text = task_data["task"]
            priority = task_data["priority"]
            date = task_data["date"]

            color = self.get_priority_color(priority)

            task_row = ctk.CTkFrame(self.task_frame)
            task_row.pack(fill="x", pady=4, padx=4)

            label = ctk.CTkLabel(
                task_row,
                text=f"{task_text} ({priority}) — {date}",
                text_color=color
            )
            label.pack(side="left", padx=5)

            remove_btn = ctk.CTkButton(task_row, text="Remover", width=80, command=lambda i=i: self.remove_task(i))
            remove_btn.pack(side="right", padx=5)

    def get_priority_color(self, priority):
        if priority == "Alta":
            return "#FF5555"
        elif priority == "Média":
            return "#FFD700"
        else:
            return "#7CFC00"

