import tkinter as tk
from tkinter import simpledialog
import random
import string
import keyboard
import sys
import os
import ctypes


def kill_console():
    """Полностью уничтожает консольное окно"""
    try:
        # Получаем hwnd консоли
        kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
        user32 = ctypes.WinDLL('user32', use_last_error=True)
        
        hwnd = kernel32.GetConsoleWindow()
        if not hwnd:
            return
        
        # Способ 1: FreeConsole - отсоединяет процесс от консоли
        kernel32.FreeConsole()
        
        # Способ 2: Уничтожаем окно напрямую
        user32.DestroyWindow(hwnd)
        
        # Способ 3: PostMessage WM_CLOSE
        WM_CLOSE = 0x0010
        user32.PostMessageW(hwnd, WM_CLOSE, 0, 0)
        
    except:
        pass


def hide_from_taskbar(hwnd):
    """Убирает окно из панели задач и Alt+Tab"""
    try:
        user32 = ctypes.WinDLL('user32', use_last_error=True)
        
        GWL_EXSTYLE = -20
        WS_EX_TOOLWINDOW = 0x00000080
        WS_EX_APPWINDOW = 0x00040000
        WS_EX_NOACTIVATE = 0x08000000
        
        # Получаем стиль
        style = user32.GetWindowLongW(hwnd, GWL_EXSTYLE)
        
        # Убираем из таскбара, добавляем TOOLWINDOW
        style = style & ~WS_EX_APPWINDOW
        style = style | WS_EX_TOOLWINDOW | WS_EX_NOACTIVATE
        
        user32.SetWindowLongW(hwnd, GWL_EXSTYLE, style)
        
        # Прячем
        user32.ShowWindow(hwnd, 0)  # SW_HIDE
        
    except:
        pass


def nuke_console():
    """Максимально агрессивное уничтожение консоли"""
    try:
        kernel32 = ctypes.WinDLL('kernel32', use_last_error=True)
        user32 = ctypes.WinDLL('user32', use_last_error=True)
        
        hwnd = kernel32.GetConsoleWindow()
        if not hwnd:
            return
        
        # Убираем из таскбара
        hide_from_taskbar(hwnd)
        
        # Отсоединяемся от консоли
        kernel32.FreeConsole()
        
        # Закрываем стандартные потоки
        try:
            sys.stdin.close()
            sys.stdout.close()
            sys.stderr.close()
        except:
            pass
        
        # Перенаправляем потоки в никуда
        sys.stdin = open(os.devnull, 'r')
        sys.stdout = open(os.devnull, 'w')
        sys.stderr = open(os.devnull, 'w')
        
        # Пробуем уничтожить окно
        user32.DestroyWindow(hwnd)
        
        # Отправляем WM_QUIT
        WM_QUIT = 0x0012
        user32.PostMessageW(hwnd, WM_QUIT, 0, 0)
        
    except:
        pass


class HackerTerminal:
    def __init__(self, master, x, y, width, height):
        self.master = master
        self.win = tk.Toplevel(master)
        self.win.overrideredirect(True)
        self.win.geometry(f'{width}x{height}+{x}+{y}')
        self.win.attributes('-topmost', True)
        self.win.configure(bg='black')
        self.win.protocol("WM_DELETE_WINDOW", lambda: None)

        main_frame = tk.Frame(
            self.win, bg='black',
            highlightbackground='#00ff00',
            highlightthickness=1
        )
        main_frame.pack(fill='both', expand=True)

        title_bar = tk.Frame(main_frame, bg='#003300', height=18)
        title_bar.pack(fill='x')

        titles = [
            "root@kali:~#", "admin@server:~$", "hack@matrix:~#",
            "sys@kernel:~#", "net@proxy:~$", "usr@darknet:~#",
            "0x00@mem:~#", "daemon@localhost:~$", "ghost@shell:~#",
            "cipher@node:~$", "root@mainframe:~#", "anon@tor:~$",
            "exploit@0day:~#", "packet@sniffer:~$", "crypto@hash:~#",
            "mal@ware:~$", "brute@force:~#", "sql@inject:~$",
            "buffer@overflow:~#", "zero@day:~$", "back@door:~#",
            "key@logger:~$", "root@kit:~#", "worm@spread:~$"
        ]

        tk.Label(
            title_bar, text=random.choice(titles),
            fg='#00ff00', bg='#003300',
            font=('Consolas', 7), anchor='w'
        ).pack(fill='x', padx=3)

        self.text = tk.Text(
            main_frame, bg='black', fg='#00ff00',
            font=('Consolas', 7), wrap='word',
            insertbackground='#00ff00', cursor='arrow',
            state='disabled', bd=0, padx=3, pady=2
        )
        self.text.pack(fill='both', expand=True)

        self.text.tag_configure('bright', foreground='#00ff00')
        self.text.tag_configure('dim', foreground='#008800')
        self.text.tag_configure('cyan', foreground='#00cccc')
        self.text.tag_configure('yellow', foreground='#cccc00')
        self.text.tag_configure('red', foreground='#ff3333')
        self.text.tag_configure('white', foreground='#aaaaaa')

        self.running = True
        self.shown = False
        self.line_count = 0
        self.max_lines = 50
        self.typing_active = False

        self.win.withdraw()

    def generate_hacker_line(self):
        templates = [
            lambda: f"[{random.randint(0,23):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}] Scanning port {random.randint(1,65535)}...",
            lambda: f"ssh -p {random.randint(22,9999)} root@{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}.{random.randint(1,255)}",
            lambda: f"nmap -sS -O {random.randint(10,192)}.{random.randint(0,255)}.{random.randint(0,255)}.0/24",
            lambda: f"[OK] Connection established to node #{random.randint(1,999):03d}",
            lambda: f"Decrypting block {random.randint(1000,9999)}... {''.join(random.choices('0123456789abcdef', k=16))}",
            lambda: f"0x{''.join(random.choices('0123456789ABCDEF', k=8))}: {''.join(random.choices('0123456789abcdef ', k=24))}",
            lambda: f"cat /etc/{''.join(random.choices(string.ascii_lowercase, k=random.randint(4,8)))} | grep -i password",
            lambda: f"chmod 777 /tmp/{''.join(random.choices(string.ascii_lowercase, k=6))}.sh",
            lambda: f"wget https://{''.join(random.choices(string.ascii_lowercase, k=8))}.onion/payload.bin",
            lambda: f"rm -rf /var/log/{''.join(random.choices(string.ascii_lowercase, k=5))}.log",
            lambda: f"[BRUTE] Trying password: {''.join(random.choices(string.ascii_letters + string.digits + '!@#$%', k=random.randint(8,14)))}",
            lambda: f"[INJECT] SELECT * FROM users WHERE id={random.randint(1,100)} OR 1=1--",
            lambda: f"[EXPLOIT] Buffer overflow at 0x{''.join(random.choices('0123456789ABCDEF', k=8))}",
            lambda: f"[CRACK] Hash: {''.join(random.choices('0123456789abcdef', k=32))}",
            lambda: f"[PAYLOAD] Injecting shellcode... {random.randint(1,100)}%",
            lambda: f"kernel: [{random.uniform(0, 9999):.6f}] CPU{random.randint(0,7)}: Core temp={random.randint(45,95)}C",
            lambda: f"PID {random.randint(1000,65535)} | MEM {random.randint(1,99)}% | {''.join(random.choices(string.ascii_lowercase, k=random.randint(4,10)))}",
            lambda: f"sudo iptables -A INPUT -s {random.randint(1,255)}.{random.randint(0,255)}.{random.randint(0,255)}.{random.randint(0,255)} -j DROP",
            lambda: f"[*] Encrypting channel with AES-{random.choice([128, 256])}...",
            lambda: f">>> transfer_rate: {random.randint(100,9999)} KB/s | packets: {random.randint(1000,99999)}",
            lambda: f"{''.join(random.choices('01', k=random.randint(32,48)))}",
            lambda: f"\\x{'\\x'.join(random.choices('0123456789abcdef', k=random.randint(8,16)))}",
            lambda: f"{''.join(random.choices('アイウエオカキクケコサシスセソタチツテト0123456789', k=random.randint(15,30)))}",
            lambda: f"[{'█' * (b := random.randint(1,20))}{'░' * (20-b)}] {b*5}% - {''.join(random.choices(string.ascii_lowercase, k=8))}.dat",
            lambda: f"[{random.choice(['INFO','WARN','ERR','CRIT','DBG'])}] {random.choice(['Firewall','Proxy','Daemon','Module','Handler'])} -> {random.choice(['bypassed','loaded','injected','terminated','spawned'])}",
        ]
        return random.choice(templates)()

    def get_random_tag(self):
        weights = [40, 25, 15, 10, 5, 5]
        tags = ['bright', 'dim', 'cyan', 'yellow', 'red', 'white']
        return random.choices(tags, weights=weights, k=1)[0]

    def add_line(self):
        if not self.running:
            return
        self.text.config(state='normal')
        line = self.generate_hacker_line()
        tag = self.get_random_tag()
        self.text.insert('end', line + '\n', tag)
        self.line_count += 1
        if self.line_count > self.max_lines:
            self.text.delete('1.0', '2.0')
            self.line_count -= 1
        self.text.see('end')
        self.text.config(state='disabled')

    def start_typing(self):
        if self.typing_active:
            return
        self.typing_active = True
        self._type_loop()

    def stop_typing(self):
        self.typing_active = False

    def _type_loop(self):
        if not self.running or not self.typing_active or not self.shown:
            self.typing_active = False
            return
        self.add_line()
        delay = random.randint(80, 400)
        self.master.after(delay, self._type_loop)

    def show(self):
        self.win.deiconify()
        self.win.attributes('-topmost', True)
        self.shown = True
        self.start_typing()

    def hide(self):
        self.win.withdraw()
        self.shown = False
        self.stop_typing()

    def destroy(self):
        self.running = False
        self.typing_active = False
        self.win.destroy()


class CountdownScreen:
    SCARY_MESSAGES = [
        "СИСТЕМА ЗАРАЖЕНА", "ВИРУС ОБНАРУЖЕН", "УДАЛЕНИЕ ДАННЫХ...",
        "ДОСТУП ЗАПРЕЩЁН", "КРИТИЧЕСКАЯ ОШИБКА", "ФАЙЛЫ ЗАШИФРОВАНЫ",
        "ПЕРЕДАЧА ДАННЫХ НА СЕРВЕР...", "ФОРМАТИРОВАНИЕ ДИСКА C:\\",
        "ПАРОЛИ СКОМПРОМЕТИРОВАНЫ", "КАМЕРА АКТИВИРОВАНА",
        "МИКРОФОН ВКЛЮЧЁН", "ЗАПИСЬ ЭКРАНА НАЧАЛАСЬ",
        "ДАННЫЕ ОТПРАВЛЕНЫ", "СИСТЕМА УНИЧТОЖЕНА",
        "ВОССТАНОВЛЕНИЕ НЕВОЗМОЖНО", "ВАШИ ФАЙЛЫ УДАЛЕНЫ",
        "ПЕРЕХВАТ ТРАФИКА...", "СЛЕЖКА АКТИВНА",
        "ЗАГРУЗКА ВРЕДОНОСНОГО ПО...", "ШИФРОВАНИЕ ЗАВЕРШЕНО",
        "ОТПРАВКА ДАННЫХ ТРЕТЬИМ ЛИЦАМ...", "КРИТИЧЕСКИЙ СБОЙ СИСТЕМЫ",
        "ЖЁСТКИЙ ДИСК ПОВРЕЖДЁН", "BIOS ПЕРЕЗАПИСАН",
        "ТОЧКА НЕВОЗВРАТА ПРОЙДЕНА", "ВСЕ ДАННЫЕ СКОПИРОВАНЫ",
        "УДАЛЁННЫЙ ДОСТУП ПОЛУЧЕН", "СИСТЕМА ПОД КОНТРОЛЕМ",
        "ВАШ IP РАСКРЫТ", "МЕСТОПОЛОЖЕНИЕ ОПРЕДЕЛЕНО",
    ]

    FILE_ACTIONS = ["Удаление", "Шифрование", "Отправка", "Сканирование",
                    "Копирование", "Перехват", "Инъекция", "Перезапись"]

    FILE_PATHS = ["C:\\Windows\\System32\\", "C:\\Users\\Admin\\Documents\\",
                  "C:\\Program Files\\", "C:\\Users\\Admin\\Desktop\\",
                  "D:\\Backup\\", "C:\\Users\\Admin\\Downloads\\"]

    FILE_NAMES = ["kernel32.dll", "passwords.txt", "private_key.pem",
                  "database.db", "ntoskrnl.exe", "wallet.dat",
                  "credentials.xml", "backup.zip", "bank_data.xlsx"]

    def __init__(self, master, seconds, on_close_callback=None):
        self.master = master
        self.total_seconds = seconds
        self.seconds_left = seconds
        self.running = True
        self.message_index = 0
        self.on_close_callback = on_close_callback

        self.win = tk.Toplevel(master)
        self.win.overrideredirect(True)
        self.win.attributes('-topmost', True)
        self.win.configure(bg='black')
        self.win.protocol("WM_DELETE_WINDOW", lambda: None)

        self.screen_w = self.win.winfo_screenwidth()
        self.screen_h = self.win.winfo_screenheight()
        self.win.geometry(f'{self.screen_w}x{self.screen_h}+0+0')

        self.win.focus_force()
        self.win.grab_set()

        random.shuffle(self.SCARY_MESSAGES)

        self.canvas = tk.Canvas(self.win, width=200, height=180,
                                bg='black', highlightthickness=0)
        self.canvas.place(relx=0.5, rely=0.10, anchor='center')

        self.triangle = self.canvas.create_polygon(
            100, 10, 10, 170, 190, 170, outline='#ff0000', fill='', width=4)
        self.triangle_inner = self.canvas.create_polygon(
            100, 30, 30, 160, 170, 160, outline='#ff0000', fill='', width=2)
        self.excl_line = self.canvas.create_line(
            100, 60, 100, 120, fill='#ff0000', width=8)
        self.excl_dot = self.canvas.create_oval(
            94, 135, 106, 147, fill='#ff0000', outline='#ff0000')

        self.timer_label = tk.Label(self.win, text="", fg='#ff0000',
                                    bg='black', font=('Consolas', 90, 'bold'))
        self.timer_label.place(relx=0.5, rely=0.28, anchor='center')

        self.main_label = tk.Label(self.win, text="⚠ УНИЧТОЖЕНИЕ ДАННЫХ ⚠",
                                   fg='#ff0000', bg='black',
                                   font=('Consolas', 32, 'bold'))
        self.main_label.place(relx=0.5, rely=0.42, anchor='center')

        self.scary_label = tk.Label(self.win, text="", fg='#00ff00',
                                    bg='black', font=('Consolas', 20, 'bold'))
        self.scary_label.place(relx=0.5, rely=0.50, anchor='center')

        self.progress_frame = tk.Frame(self.win, bg='black')
        self.progress_frame.place(relx=0.5, rely=0.62, anchor='center')

        self.action_label = tk.Label(self.progress_frame, text="",
                                     fg='#00ff00', bg='black',
                                     font=('Consolas', 12), anchor='w')
        self.action_label.pack(anchor='w')

        self.bar_label = tk.Label(self.progress_frame, text="", fg='#00ff00',
                                  bg='black', font=('Consolas', 14, 'bold'))
        self.bar_label.pack(anchor='w')

        self.stats_label = tk.Label(self.progress_frame, text="",
                                    fg='#888888', bg='black',
                                    font=('Consolas', 10))
        self.stats_label.pack(anchor='w')

        self.file_label = tk.Label(self.win, text="", fg='#ff6600',
                                   bg='black', font=('Consolas', 11))
        self.file_label.place(relx=0.5, rely=0.72, anchor='center')

        self.bottom_labels = []
        for rely in [0.80, 0.83, 0.86, 0.89, 0.92, 0.95]:
            lbl = tk.Label(self.win, text="", fg='#1a1a1a',
                           bg='black', font=('Consolas', 9))
            lbl.place(relx=0.5, rely=rely, anchor='center')
            self.bottom_labels.append(lbl)

        self.update_timer()
        self.blink_triangle()
        self.blink_main()
        self.update_bottom()
        self.update_file()

    def get_progress_bar(self, progress, width=40):
        filled = int(width * progress)
        return f"[{'█' * filled}{'░' * (width - filled)}]"

    def update_timer(self):
        if not self.running:
            return
        if self.seconds_left <= 0:
            self.timer_label.config(text="00:00")
            self.main_label.config(text="⚠ УНИЧТОЖЕНИЕ ЗАВЕРШЕНО ⚠")
            self.scary_label.config(text="ВСЕ ДАННЫЕ УДАЛЕНЫ", fg='#ff0000')
            self.bar_label.config(text=f"{self.get_progress_bar(1.0)} 100%", fg='#ff0000')
            self.action_label.config(text="[COMPLETED] Все операции завершены", fg='#ff0000')
            self.file_label.config(text=">>> СИСТЕМА УНИЧТОЖЕНА <<<", fg='#ff0000')
            self.master.after(5000, self.close)
            return

        mins, secs = self.seconds_left // 60, self.seconds_left % 60
        self.timer_label.config(text=f"{mins:02d}:{secs:02d}")

        progress = (self.total_seconds - self.seconds_left) / self.total_seconds
        self.bar_label.config(text=f"{self.get_progress_bar(progress)} {int(progress*100)}%",
                              fg='#00ff00' if progress < 0.5 else '#ffff00' if progress < 0.8 else '#ff0000')

        actions = ["Downloading malware.exe...", "Installing rootkit...",
                   "Encrypting files...", "Uploading to server...",
                   "Injecting payload...", "Extracting passwords..."]
        self.action_label.config(text=random.choice(actions))

        speed = random.randint(100, 9999)
        self.stats_label.config(text=f"{int(progress*1500)}MB / 1500MB | {speed} KB/s | ETA: {mins}:{secs:02d}")

        if self.seconds_left <= 10:
            self.timer_label.config(fg='#ff0000' if self.seconds_left % 2 == 0 else '#ffff00')

        self.scary_label.config(text=f">>> {self.SCARY_MESSAGES[self.message_index % len(self.SCARY_MESSAGES)]}",
                                fg=random.choice(['#ff0000', '#00ff00', '#ffff00']))
        self.message_index += 1
        self.seconds_left -= 1
        self.master.after(1000, self.update_timer)

    def update_file(self):
        if not self.running:
            return
        self.file_label.config(
            text=f"{random.choice(self.FILE_ACTIONS)}: {random.choice(self.FILE_PATHS)}{random.choice(self.FILE_NAMES)} ({random.randint(1,999)} {random.choice(['KB','MB'])})")
        self.master.after(random.randint(150, 400), self.update_file)

    def blink_triangle(self):
        if not self.running:
            return
        c = '#440000' if self.canvas.itemcget(self.triangle, 'outline') == '#ff0000' else '#ff0000'
        self.canvas.itemconfig(self.triangle, outline=c)
        self.canvas.itemconfig(self.triangle_inner, outline=c)
        self.canvas.itemconfig(self.excl_line, fill=c)
        self.canvas.itemconfig(self.excl_dot, fill=c, outline=c)
        self.master.after(300, self.blink_triangle)

    def blink_main(self):
        if not self.running:
            return
        self.main_label.config(fg='#330000' if self.main_label.cget('fg') == '#ff0000' else '#ff0000')
        self.master.after(500, self.blink_main)

    def update_bottom(self):
        if not self.running:
            return
        for lbl in self.bottom_labels:
            lbl.config(text=' '.join([''.join(random.choices('0123456789ABCDEF', k=2)) for _ in range(50)]),
                       fg=random.choice(['#1a1a1a', '#222222']))
        self.master.after(80, self.update_bottom)

    def close(self):
        if not self.running:
            return
        self.running = False
        try:
            self.win.grab_release()
            self.win.destroy()
        except:
            pass
        if self.on_close_callback:
            self.on_close_callback()


class InputDialog:
    def __init__(self, parent):
        self.result = 30
        self.win = tk.Toplevel(parent)
        self.win.configure(bg='black')
        self.win.overrideredirect(True)
        self.win.attributes('-topmost', True)

        w, h = 400, 200
        x = (self.win.winfo_screenwidth() - w) // 2
        y = (self.win.winfo_screenheight() - h) // 2
        self.win.geometry(f'{w}x{h}+{x}+{y}')

        frame = tk.Frame(self.win, bg='black', highlightbackground='#00ff00', highlightthickness=2)
        frame.pack(fill='both', expand=True, padx=2, pady=2)

        tk.Label(frame, text="[ SYSTEM INITIALIZATION ]", fg='#00ff00',
                 bg='black', font=('Consolas', 14, 'bold')).pack(pady=15)
        tk.Label(frame, text="Введите секунды для таймера:", fg='#00ff00',
                 bg='black', font=('Consolas', 11)).pack(pady=5)

        self.entry = tk.Entry(frame, fg='#00ff00', bg='#001100', font=('Consolas', 16),
                              justify='center', insertbackground='#00ff00', width=10)
        self.entry.pack(pady=10)
        self.entry.insert(0, "30")
        self.entry.select_range(0, tk.END)
        self.entry.focus_set()
        self.entry.bind('<Return>', self.on_submit)

        tk.Button(frame, text="[ START ]", fg='#00ff00', bg='#002200',
                  font=('Consolas', 12, 'bold'), command=self.on_submit).pack(pady=10)

        self.countdown = 10
        self.countdown_label = tk.Label(frame, text="", fg='#666666', bg='black', font=('Consolas', 9))
        self.countdown_label.pack()
        self.auto_close()

        self.win.grab_set()
        self.win.wait_window()

    def auto_close(self):
        if self.countdown <= 0:
            self.on_submit()
            return
        self.countdown_label.config(text=f"Авто-старт через {self.countdown} сек...")
        self.countdown -= 1
        self.win.after(1000, self.auto_close)

    def on_submit(self, event=None):
        try:
            val = int(self.entry.get())
            if val > 0:
                self.result = val
        except:
            pass
        self.win.destroy()


class HackerScreen:
    ANIMATION_DELAY = 100

    def __init__(self):
        # Сразу убиваем консоль
        nuke_console()

        self.root = tk.Tk()
        self.root.withdraw()
        self.root.protocol("WM_DELETE_WINDOW", lambda: None)

        self.visible = False
        self.running = True
        self.terminals = []
        self.animating = False
        self.countdown_active = False
        self.countdown_screen = None

        self.screen_w = self.root.winfo_screenwidth()
        self.screen_h = self.root.winfo_screenheight()

        dialog = InputDialog(self.root)
        self.countdown_seconds = dialog.result

        self.create_terminals()

        keyboard.add_hotkey('ctrl+q', self.schedule_toggle)
        keyboard.add_hotkey('ctrl+a', self.schedule_quit)
        keyboard.add_hotkey('ctrl+w', self.schedule_countdown_toggle)

        self.root.mainloop()

    def create_terminals(self):
        cols, rows, gap, margin = 6, 4, 10, 15
        usable_w = self.screen_w - margin * 2
        usable_h = self.screen_h - margin * 2
        term_w = (usable_w - gap * (cols - 1)) // cols
        term_h = (usable_h - gap * (rows - 1)) // rows

        for row in range(rows):
            for col in range(cols):
                x = margin + col * (term_w + gap)
                y = margin + row * (term_h + gap)
                self.terminals.append(HackerTerminal(self.root, x, y, term_w, term_h))

    def schedule_toggle(self):
        if self.running:
            self.root.after(0, self.toggle_visibility)

    def schedule_quit(self):
        if self.running:
            self.root.after(0, self.quit)

    def schedule_countdown_toggle(self):
        if self.running:
            self.root.after(0, self.toggle_countdown)

    def toggle_countdown(self):
        if self.countdown_active and self.countdown_screen:
            self.countdown_screen.close()
        else:
            if not self.countdown_active:
                self.countdown_active = True
                self.countdown_screen = CountdownScreen(
                    self.root, self.countdown_seconds, self.on_countdown_close)

    def on_countdown_close(self):
        self.countdown_active = False
        self.countdown_screen = None

    def toggle_visibility(self):
        if self.animating:
            return
        self.animating = True
        if self.visible:
            self.animate_hide(list(reversed(range(len(self.terminals)))), 0)
        else:
            self.animate_show(list(range(len(self.terminals))), 0)

    def animate_show(self, order, index):
        if not self.running:
            return
        if index < len(order):
            self.terminals[order[index]].show()
            self.root.after(self.ANIMATION_DELAY, self.animate_show, order, index + 1)
        else:
            self.visible = True
            self.animating = False

    def animate_hide(self, order, index):
        if not self.running:
            return
        if index < len(order):
            self.terminals[order[index]].hide()
            self.root.after(self.ANIMATION_DELAY, self.animate_hide, order, index + 1)
        else:
            self.visible = False
            self.animating = False

    def quit(self):
        if not self.running:
            return
        self.running = False
        if self.countdown_screen:
            self.countdown_screen.close()
        try:
            keyboard.unhook_all()
        except:
            pass
        for t in self.terminals:
            try:
                t.destroy()
            except:
                pass
        self.root.destroy()
        sys.exit(0)


if __name__ == '__main__':
    HackerScreen()