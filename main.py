import tkinter as tk
from tkinter import ttk, messagebox
import threading
import requests
import re

# =====================================================
# CONFIG
# =====================================================

API_URL = "https://api.pahrul.my.id/api/posts"

THEME = {
    "bg": "#0b1020",
    "card": "#151c32",
    "input": "#11182c",
    "border": "#283354",
    "text": "#f1f5ff",
    "soft": "#9aa7d1",
    "accent": "#00c2ff",
    "danger": "#ff5c7a",
    "success": "#4ade80"
}

FONT_TITLE = ("Segoe UI", 20, "bold")
FONT_NORMAL = ("Segoe UI", 10)
FONT_SMALL = ("Segoe UI", 9)
FONT_BUTTON = ("Segoe UI", 10, "bold")


# =====================================================
# API SERVICE
# =====================================================

class API:

    def get_posts(self):
        response = requests.get(API_URL, timeout=10)
        return response.status_code, response.json()

    def create_post(self, payload):
        response = requests.post(API_URL, json=payload, timeout=10)
        return response.status_code, response.json()

    def update_post(self, post_id, payload):
        response = requests.put(
            f"{API_URL}/{post_id}",
            json=payload,
            timeout=10
        )
        return response.status_code, response.json()

    def delete_post(self, post_id):
        response = requests.delete(
            f"{API_URL}/{post_id}",
            timeout=10
        )

        try:
            data = response.json()
        except:
            data = {}

        return response.status_code, data


# =====================================================
# POST CARD
# =====================================================

class PostCard(tk.Frame):

    def __init__(
        self,
        parent,
        data,
        detail_callback,
        edit_callback,
        delete_callback
    ):

        super().__init__(
            parent,
            bg=THEME["card"],
            highlightthickness=1,
            highlightbackground=THEME["border"]
        )

        self.data = data

        self.detail_callback = detail_callback
        self.edit_callback = edit_callback
        self.delete_callback = delete_callback

        self.build_ui()

    def build_ui(self):

        title = self.data.get("title", "-")
        author = self.data.get("author", "-")
        status = self.data.get("status", "draft")

        color = (
            THEME["success"]
            if status == "published"
            else "#f59e0b"
        )

        top = tk.Frame(self, bg=THEME["card"])
        top.pack(fill="x", padx=12, pady=12)

        tk.Label(
            top,
            text=title,
            bg=THEME["card"],
            fg=THEME["text"],
            font=("Segoe UI", 12, "bold"),
            wraplength=260,
            justify="left"
        ).pack(anchor="w")

        tk.Label(
            top,
            text=f"Author : {author}",
            bg=THEME["card"],
            fg=THEME["soft"],
            font=FONT_SMALL
        ).pack(anchor="w", pady=(5, 0))

        tk.Label(
            top,
            text=status.upper(),
            bg=color,
            fg="white",
            padx=10,
            pady=3,
            font=("Segoe UI", 8, "bold")
        ).pack(anchor="w", pady=10)

        # BUTTON AREA
        action = tk.Frame(self, bg=THEME["card"])
        action.pack(fill="x", padx=10, pady=(0, 12))

        tk.Button(
            action,
            text="DETAIL",
            bg=THEME["accent"],
            fg="white",
            relief="flat",
            cursor="hand2",
            command=lambda: self.detail_callback(self.data)
        ).pack(side="left", expand=True, fill="x", padx=2)

        tk.Button(
            action,
            text="EDIT",
            bg="#7c3aed",
            fg="white",
            relief="flat",
            cursor="hand2",
            command=lambda: self.edit_callback(self.data)
        ).pack(side="left", expand=True, fill="x", padx=2)

        tk.Button(
            action,
            text="DELETE",
            bg=THEME["danger"],
            fg="white",
            relief="flat",
            cursor="hand2",
            command=lambda: self.delete_callback(self.data["id"])
        ).pack(side="left", expand=True, fill="x", padx=2)


# =====================================================
# FORM WINDOW
# =====================================================

class FormWindow(tk.Toplevel):

    def __init__(self, parent, title, callback, data=None):

        super().__init__(parent)

        self.callback = callback
        self.data = data

        self.geometry("500x550")
        self.title(title)
        self.configure(bg=THEME["bg"])

        self.grab_set()

        self.build_ui()

        if data:
            self.fill_data()

    def build_ui(self):

        wrapper = tk.Frame(
            self,
            bg=THEME["card"]
        )

        wrapper.pack(fill="both", expand=True, padx=20, pady=20)

        tk.Label(
            wrapper,
            text="POST FORM",
            bg=THEME["card"],
            fg=THEME["accent"],
            font=FONT_TITLE
        ).pack(anchor="w", padx=20, pady=20)

        self.inputs = {}

        self.create_input(wrapper, "title")
        self.create_input(wrapper, "author")
        self.create_input(wrapper, "slug")

        # STATUS
        tk.Label(
            wrapper,
            text="STATUS",
            bg=THEME["card"],
            fg=THEME["soft"]
        ).pack(anchor="w", padx=20)

        self.status_var = tk.StringVar(value="draft")

        ttk.Combobox(
            wrapper,
            textvariable=self.status_var,
            values=["draft", "published"],
            state="readonly"
        ).pack(fill="x", padx=20, pady=5)

        # BODY
        tk.Label(
            wrapper,
            text="CONTENT",
            bg=THEME["card"],
            fg=THEME["soft"]
        ).pack(anchor="w", padx=20)

        self.body = tk.Text(
            wrapper,
            height=10,
            bg=THEME["input"],
            fg=THEME["text"],
            relief="flat",
            insertbackground="white"
        )

        self.body.pack(fill="both", padx=20, pady=5)

        self.error_var = tk.StringVar()

        tk.Label(
            wrapper,
            textvariable=self.error_var,
            bg=THEME["card"],
            fg=THEME["danger"]
        ).pack(anchor="w", padx=20)

        tk.Button(
            wrapper,
            text="SAVE",
            bg=THEME["accent"],
            fg="white",
            relief="flat",
            font=FONT_BUTTON,
            command=self.submit
        ).pack(fill="x", padx=20, pady=20, ipady=8)

    def create_input(self, parent, name):

        tk.Label(
            parent,
            text=name.upper(),
            bg=THEME["card"],
            fg=THEME["soft"]
        ).pack(anchor="w", padx=20)

        var = tk.StringVar()

        entry = tk.Entry(
            parent,
            textvariable=var,
            bg=THEME["input"],
            fg=THEME["text"],
            relief="flat",
            insertbackground="white"
        )

        entry.pack(fill="x", padx=20, pady=5, ipady=7)

        self.inputs[name] = var

        if name == "title":
            var.trace_add("write", self.generate_slug)

    def generate_slug(self, *_):

        if self.data:
            return

        title = self.inputs["title"].get()

        slug = re.sub(
            r'[^a-z0-9]+',
            '-',
            title.lower()
        ).strip("-")

        self.inputs["slug"].set(slug)

    def fill_data(self):

        self.inputs["title"].set(self.data.get("title", ""))
        self.inputs["author"].set(self.data.get("author", ""))
        self.inputs["slug"].set(self.data.get("slug", ""))

        self.status_var.set(
            self.data.get("status", "draft")
        )

        self.body.insert(
            "1.0",
            self.data.get("body", "")
        )

    def submit(self):

        payload = {
            "title": self.inputs["title"].get(),
            "author": self.inputs["author"].get(),
            "slug": self.inputs["slug"].get(),
            "status": self.status_var.get(),
            "body": self.body.get("1.0", "end").strip()
        }

        for key, value in payload.items():

            if not value:
                self.error_var.set(
                    f"{key} wajib diisi"
                )
                return

        self.callback(payload, self)


# =====================================================
# MAIN APP
# =====================================================

class Dashboard(tk.Tk):

    def __init__(self):

        super().__init__()

        self.api = API()

        self.title("Modern CMS Dashboard")
        self.geometry("1200x720")
        self.configure(bg=THEME["bg"])

        self.posts = []

        self.build_ui()

        self.load_posts()

    # =================================================
    # UI
    # =================================================

    def build_ui(self):

        # HEADER
        header = tk.Frame(
            self,
            bg=THEME["bg"]
        )

        header.pack(fill="x", padx=20, pady=20)

        tk.Label(
            header,
            text="CMS DASHBOARD",
            bg=THEME["bg"],
            fg=THEME["text"],
            font=FONT_TITLE
        ).pack(side="left")

        tk.Button(
            header,
            text="+ ADD POST",
            bg=THEME["accent"],
            fg="white",
            relief="flat",
            font=FONT_BUTTON,
            command=self.open_add
        ).pack(side="right", ipadx=10, ipady=5)

        # SEARCH
        self.search_var = tk.StringVar()
        self.search_var.trace_add(
            "write",
            lambda *_: self.render_posts()
        )

        tk.Entry(
            self,
            textvariable=self.search_var,
            bg=THEME["input"],
            fg=THEME["text"],
            relief="flat",
            insertbackground="white"
        ).pack(fill="x", padx=20, ipady=8)

        # CANVAS
        self.canvas = tk.Canvas(
            self,
            bg=THEME["bg"],
            highlightthickness=0
        )

        self.canvas.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        scrollbar = ttk.Scrollbar(
            self,
            orient="vertical",
            command=self.canvas.yview
        )

        scrollbar.place(
            relx=1,
            rely=0,
            relheight=1,
            anchor="ne"
        )

        self.canvas.configure(
            yscrollcommand=scrollbar.set
        )

        self.wrapper = tk.Frame(
            self.canvas,
            bg=THEME["bg"]
        )

        self.canvas.create_window(
            (0, 0),
            window=self.wrapper,
            anchor="nw"
        )

        self.wrapper.bind(
            "<Configure>",
            lambda e: self.canvas.configure(
                scrollregion=self.canvas.bbox("all")
            )
        )

    # =================================================
    # THREAD
    # =================================================

    def run_thread(self, func, callback):

        def runner():

            result = func()

            self.after(
                0,
                lambda: callback(result)
            )

        threading.Thread(
            target=runner,
            daemon=True
        ).start()

    # =================================================
    # LOAD POSTS
    # =================================================

    def load_posts(self):

        def process():
            return self.api.get_posts()

        def done(result):

            status, data = result

            if status == 200:

                self.posts = (
                    data
                    if isinstance(data, list)
                    else data.get("data", [])
                )

                self.render_posts()

            else:
                messagebox.showerror(
                    "Error",
                    f"Gagal mengambil data ({status})"
                )

        self.run_thread(process, done)

    # =================================================
    # RENDER POSTS
    # =================================================

    def render_posts(self):

        for widget in self.wrapper.winfo_children():
            widget.destroy()

        keyword = self.search_var.get().lower()

        filtered = [
            p for p in self.posts
            if keyword in p.get("title", "").lower()
        ]

        row = 0
        col = 0

        for post in filtered:

            card = PostCard(
                self.wrapper,
                post,
                self.show_detail,
                self.open_edit,
                self.delete_post
            )

            card.grid(
                row=row,
                column=col,
                padx=10,
                pady=10,
                sticky="nsew"
            )

            col += 1

            if col >= 3:
                col = 0
                row += 1

    # =================================================
    # DETAIL
    # =================================================

    def show_detail(self, data):

        win = tk.Toplevel(self)

        win.geometry("650x500")
        win.title("Detail Post")
        win.configure(bg=THEME["bg"])

        frame = tk.Frame(
            win,
            bg=THEME["card"]
        )

        frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        tk.Label(
            frame,
            text=data.get("title", ""),
            bg=THEME["card"],
            fg=THEME["text"],
            font=("Segoe UI", 18, "bold"),
            wraplength=560,
            justify="left"
        ).pack(anchor="w", padx=20, pady=20)

        tk.Label(
            frame,
            text=f"Author : {data.get('author', '-')}",
            bg=THEME["card"],
            fg=THEME["soft"]
        ).pack(anchor="w", padx=20)

        text = tk.Text(
            frame,
            bg=THEME["input"],
            fg=THEME["text"],
            relief="flat",
            wrap="word"
        )

        text.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        text.insert(
            "1.0",
            data.get("body", "")
        )

    # =================================================
    # ADD
    # =================================================

    def open_add(self):

        FormWindow(
            self,
            "Add Post",
            self.submit_add
        )

    def submit_add(self, payload, dialog):

        def process():
            return self.api.create_post(payload)

        def done(result):

            status, data = result

            if status in [200, 201]:

                dialog.destroy()

                messagebox.showinfo(
                    "Success",
                    "Post berhasil ditambahkan"
                )

                self.load_posts()

            else:

                dialog.error_var.set(
                    str(data)
                )

        self.run_thread(process, done)

    # =================================================
    # EDIT
    # =================================================

    def open_edit(self, data):

        FormWindow(
            self,
            "Edit Post",
            self.submit_edit,
            data
        )

    def submit_edit(self, payload, dialog):

        post_id = dialog.data["id"]

        def process():
            return self.api.update_post(
                post_id,
                payload
            )

        def done(result):

            status, data = result

            if status == 200:

                dialog.destroy()

                messagebox.showinfo(
                    "Updated",
                    "Post berhasil diupdate"
                )

                self.load_posts()

            else:

                dialog.error_var.set(
                    str(data)
                )

        self.run_thread(process, done)

    # =================================================
    # DELETE
    # =================================================

    def delete_post(self, post_id):

        confirm = messagebox.askyesno(
            "Delete",
            "Yakin ingin menghapus post?"
        )

        if not confirm:
            return

        def process():
            return self.api.delete_post(post_id)

        def done(result):

            status, data = result

            if status in [200, 204]:

                messagebox.showinfo(
                    "Deleted",
                    "Post berhasil dihapus"
                )

                self.load_posts()

            else:

                messagebox.showerror(
                    "Error",
                    str(data)
                )

        self.run_thread(process, done)


# =====================================================
# RUN APP
# =====================================================

if __name__ == "__main__":

    app = Dashboard()

    app.mainloop()