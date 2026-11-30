
import os
import shutil
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
import re

DOWNLOADS = Path.home() / "Downloads"

TEMP_EXTENSIONS = (
    ".crdownload",
    ".part",
    ".tmp",
    ".download"
)


def move_files():
    if not DOWNLOADS.exists():
        messagebox.showerror(
            "Ошибка",
            f"Папка не найдена:\n{DOWNLOADS}"
        )
        return

    files = [
        p for p in DOWNLOADS.iterdir()
        if p.is_file()
        and not p.name.lower().endswith(TEMP_EXTENSIONS)
    ]

    if not files:
        messagebox.showinfo(
            "Загрузки",
            "Новых файлов для перемещения нет."
        )
        return

    # Определяем следующий номер папки
    numbers = []

    for p in DOWNLOADS.iterdir():
        if p.is_dir():
            match = re.fullmatch(r"Папка_(\d+)", p.name)
            if match:
                numbers.append(int(match.group(1)))

    next_number = max(numbers, default=0) + 1
    destination = DOWNLOADS / f"Папка_{next_number}"

    try:
        destination.mkdir()
    except OSError as e:
        messagebox.showerror("Ошибка", str(e))
        return

    moved = 0
    errors = []

    for file in files:
        try:
            target = destination / file.name

            # Не перезаписываем существующие файлы
            if target.exists():
                errors.append(file.name)
                continue

            shutil.move(str(file), str(target))
            moved += 1

        except OSError:
            errors.append(file.name)

    if moved == 0:
        try:
            destination.rmdir()
        except OSError:
            pass

    result = f"Перемещено файлов: {moved}"

    if moved:
        result += f"\nСоздана папка: {destination.name}"

    if errors:
        result += "\n\nНе удалось переместить:\n"
        result += "\n".join(errors[:10])

    messagebox.showinfo("Результат", result)


root = tk.Tk()
root.title("Менеджер загрузок")
root.geometry("440x260")
root.resizable(False, False)

root.configure(bg="#202938")

title = tk.Label(
    root,
    text="МЕНЕДЖЕР ЗАГРУЗОК",
    font=("Segoe UI", 17, "bold"),
    bg="#202938",
    fg="white"
)
title.pack(pady=(25, 10))

subtitle = tk.Label(
    root,
    text="Сортировка файлов в отдельные папки",
    font=("Segoe UI", 10),
    bg="#202938",
    fg="#bdc8d8"
)
subtitle.pack(pady=5)

button = tk.Button(
    root,
    text="РАЗОБРАТЬ ЗАГРУЗКИ",
    font=("Segoe UI", 12, "bold"),
    bg="#2878e5",
    fg="white",
    activebackground="#1762c5",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=move_files,
    width=25,
    height=2
)
button.pack(pady=25)

path_label = tk.Label(
    root,
    text=f"Папка: {DOWNLOADS}",
    font=("Segoe UI", 8),
    bg="#202938",
    fg="#aab6c8",
    wraplength=400
)
path_label.pack(pady=5)

root.mainloop()
