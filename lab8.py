import math
from tkinter import *
from tkinter.messagebox import askyesno

# Именованная константа — количество секторов
SECTORS_COUNT = 6

def read_data(filename, count):
    """Чтение наименований и процентов из текстового файла."""
    names = []
    percents = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(";")
            names.append(parts[0].strip())
            percents.append(float(parts[1].strip()))
            if len(names) == count:
                break
    return names, percents

def draw_pie_chart(cv, cx, cy, radius, count, percents, names):
    """Процедура построения секторной диаграммы с заголовком и подписями."""
    colors = ["#4E79A7", "#F28E2B", "#E15759", "#76B7B2", "#59A14F", "#EDC948", "#B07AA1"]

    # Заголовок диаграммы
    cv.create_text(
        cx, cy - radius - 55,
        text="Лидеры мирового рынка ПК (доля рынка в 1996 г., %)",
        font=("Arial", 14, "bold"),
        fill="darkblue"
    )

    start_angle = 0.0
    for i in range(count):
        # Вычисляем угол сектора в градусах
        extent_angle = (percents[i] / 100.0) * 360.0
        color = colors[i % len(colors)]

        # Рисуем сектор
        cv.create_arc(
            cx - radius, cy - radius,
            cx + radius, cy + radius,
            start=start_angle,
            extent=extent_angle,
            fill=color,
            outline="white",
            width=2,
            style=PIESLICE
        )

        # Вычисляем угол середины сектора (в радианах) для размещения подписи
        mid_angle_rad = math.radians(start_angle + extent_angle / 2.0)

        # Координаты точки на краю сектора и точки выноски текста
        x_edge = cx + radius * math.cos(mid_angle_rad)
        y_edge = cy - radius * math.sin(mid_angle_rad)  # минус, т.к. ось Y в Tkinter направлена вниз

        label_dist = radius + 35
        x_text = cx + label_dist * math.cos(mid_angle_rad)
        y_text = cy - label_dist * math.sin(mid_angle_rad)

        # Линия-выноска от края сектора к подписи
        cv.create_line(x_edge, y_edge, x_text, y_text, fill="gray", width=1)

        # Выравнивание текста в зависимости от стороны (слева или справа от центра)
        text_anchor = W if math.cos(mid_angle_rad) >= 0 else E
        offset_x = 5 if math.cos(mid_angle_rad) >= 0 else -5

        cv.create_text(
            x_text + offset_x, y_text,
            text=f"{names[i]} ({percents[i]}%)",
            font=("Arial", 10, "bold"),
            anchor=text_anchor,
            fill="black"
        )

        start_angle += extent_angle

def on_exit():
    if askyesno("Выход", "Завершить работу программы?"):
        root.destroy()

# --- Основная программа ---
root = Tk()
root.title("Лабораторная работа №8 — Вариант 12 (Секторная диаграмма)")
root.protocol("WM_DELETE_WINDOW", on_exit)
root.resizable(False, False)

# Масштабирование окна относительно размеров экрана (75%)
kp = 0.75
max_x = int(root.winfo_screenwidth() * kp)
max_y = int(root.winfo_screenheight() * kp)

cv = Canvas(root, width=max_x, height=max_y, bg="white")
cv.pack()

# Кнопка выхода
btn_exit = Button(root, text="Выход", width=15, bg="#ddd", command=on_exit)
btn_exit.pack(pady=8)

# Читаем данные из файла
names_arr, percents_arr = read_data("lab8_in.txt", SECTORS_COUNT)

# Координаты центра и радиус диаграммы зависят от размеров холста
center_x = max_x / 2
center_y = max_y / 2 + 15
chart_radius = min(max_x, max_y) * 0.30

# Вызов процедуры построения диаграммы
draw_pie_chart(cv, center_x, center_y, chart_radius, SECTORS_COUNT, percents_arr, names_arr)

root.mainloop()