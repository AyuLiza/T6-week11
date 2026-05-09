# Nama  : Ayu Liza Putri Wiwaha
# NIM   : F1D02310003
# Kelas : D

import tkinter as tk
from tkinter import ttk, messagebox
import threading
import requests
import re

# Kumpulan warna dan tema aplikasi
C = {
    # App canvas — warm cream
    "canvas"        : "#F5F0E8",
    "canvas2"       : "#EDE8DE",

    # Card surfaces
    "card"          : "#FDFAF5",
    "card2"         : "#F2EDE3",
    "card_border"   : "#DDD5C4",
    "shadow"        : "#C8BEA8",

    # Sidebar — deep forest green
    "side_bg"       : "#1E2D1F",
    "side_top"      : "#172215",
    "side_hover"    : "#2A3E2C",
    "side_sep"      : "#263829",
    "side_text"     : "#C4D4B8",
    "side_muted"    : "#6B846C",

    # Olive green accents
    "green"         : "#5C8B3E",
    "green_h"       : "#4A7230",
    "green_light"   : "#C8DDB0",
    "green_pale"    : "#EEF4E4",
    "green_deep"    : "#3A5C25",
    "green_muted"   : "#8AAD6A",

    # Warm text
    "t1"            : "#2C2416",
    "t2"            : "#5C4E38",
    "t3"            : "#9C8E78",
    "t_white"       : "#FDFAF5",

    # Inputs
    "inp_bg"        : "#FAF7F0",
    "inp_border"    : "#CEC5B0",
    "inp_focus"     : "#5C8B3E",

    # Table
    "row_even"      : "#FDFAF5",
    "row_odd"       : "#F7F3EA",
    "row_sel"       : "#DFF0C8",
    "row_sel_fg"    : "#2C2416",
    "thead_bg"      : "#EBE4D4",
    "thead_fg"      : "#3A5C25",

    # Status badges
    "pub_bg"        : "#CEEBB0",
    "pub_fg"        : "#234F10",
    "dft_bg"        : "#E8E0CC",
    "dft_fg"        : "#6A5E44",

    # Misc
    "sep"           : "#DDD5C4",
    "topbar"        : "#FDFAF5",
    "danger"        : "#B83A20",
    "danger_h"      : "#962E18",
    "danger_pale"   : "#FBF0EE",
    "danger_side"   : "#E07A5A",
    "ok"            : "#5C8B3E",
    "err"           : "#B83A20",
    "loading"       : "#7A9EC0",
}

# Konfigurasi font aplikasi
_F = "Segoe UI Variable Display"
F_BRAND  = (_F, 13, "bold")
F_TITLE  = (_F, 19, "bold")
F_HEAD   = (_F, 11, "bold")
F_SUBH   = (_F, 10, "bold")
F_BODY   = (_F, 10)
F_SMALL  = (_F, 9)
F_BADGE  = (_F, 8, "bold")
F_NAV    = (_F, 10, "bold")
F_MONO   = ("Consolas", 9)
F_NUM    = (_F, 28, "bold")

BASE_URL = "https://api.pahrul.my.id/api"
TIMEOUT  = 12

# Class tombol custom dengan efek hover
class GreenBtn(tk.Frame):
    # Inisialisasi tombol custom
    def __init__(self, parent, text, cmd,
                 bg=None, fg=None, bg_h=None, fg_h=None,
                 px=22, py=10, font=None):
        self._bg   = bg   or C["green"]
        self._fg   = fg   or C["t_white"]
        self._bg_h = bg_h or C["green_h"]
        self._fg_h = fg_h or C["t_white"]
        self._cmd  = cmd
        super().__init__(parent, bg=self._bg, cursor="hand2")
        self._lbl = tk.Label(self, text=text,
                             bg=self._bg, fg=self._fg,
                             font=font or F_SUBH,
                             padx=px, pady=py)
        self._lbl.pack()
        for w in (self, self._lbl):
            w.bind("<Button-1>", lambda e: self._cmd())
            w.bind("<Enter>", self._on)
            w.bind("<Leave>", self._off)

    # Event saat cursor masuk ke tombol
    def _on(self, _):
        self.config(bg=self._bg_h)
        self._lbl.config(bg=self._bg_h, fg=self._fg_h)

    # Event saat cursor keluar dari tombol
    def _off(self, _):
        self.config(bg=self._bg)
        self._lbl.config(bg=self._bg, fg=self._fg)

# Class tombol sidebar
class SideBtn(tk.Frame):
    # Inisialisasi tombol sidebar
    def __init__(self, parent, label, cmd, icon="", danger=False):
        super().__init__(parent, bg=C["side_bg"], cursor="hand2")
        self._cmd    = cmd
        self._danger = danger

        self._bar = tk.Frame(self, bg=C["side_bg"], width=3)
        self._bar.pack(side="left", fill="y")

        body = tk.Frame(self, bg=C["side_bg"])
        body.pack(side="left", fill="both", expand=True,
                  padx=(14, 18), pady=13)
        self._body = body

        if icon:
            self._ico = tk.Label(body, text=icon, bg=C["side_bg"],
                                 fg=C["danger_side"] if danger else C["green_muted"],
                                 font=(_F, 11))
            self._ico.pack(side="left", padx=(0, 10))
        else:
            self._ico = None

        self._lbl = tk.Label(body, text=label, bg=C["side_bg"],
                             fg=C["danger_side"] if danger else C["side_text"],
                             font=F_NAV)
        self._lbl.pack(side="left")

        widgets = [self, body, self._lbl, self._bar]
        if self._ico:
            widgets.append(self._ico)
        for w in widgets:
            w.bind("<Button-1>", lambda e: self._cmd())
            w.bind("<Enter>",    lambda e: self._hover(True))
            w.bind("<Leave>",    lambda e: self._hover(False))

    # Mengatur efek hover sidebar button
    def _hover(self, on):
        if on and self._danger:
            bg, bar, fg = C["danger_pale"], C["danger"], C["danger"]
        elif on:
            bg, bar, fg = C["side_hover"], C["green"], C["t_white"]
        else:
            bg  = C["side_bg"]
            bar = C["side_bg"]
            fg  = C["danger_side"] if self._danger else C["side_text"]
        self.config(bg=bg)
        self._bar.config(bg=bar)
        self._body.config(bg=bg)
        self._lbl.config(bg=bg, fg=fg)
        if self._ico:
            self._ico.config(bg=bg)

# Class field input form
class FormField(tk.Frame):
    # Inisialisasi label field form
    def __init__(self, parent, label):
        super().__init__(parent, bg=C["card"])
        tk.Label(self, text=label, bg=C["card"],
                 fg=C["t3"], font=F_BADGE).pack(anchor="w", pady=(0, 5))
    
    # Membuat widget input entry
    def entry(self, var):
        wrap = tk.Frame(self, bg=C["inp_border"], padx=1, pady=1)
        wrap.pack(fill="x")
        e = tk.Entry(wrap, textvariable=var, bd=0, relief="flat",
                     bg=C["inp_bg"], fg=C["t1"], font=F_BODY,
                     highlightthickness=0, insertbackground=C["green"])
        e.pack(fill="x", ipady=9, ipadx=12)
        e.bind("<FocusIn>",  lambda _: wrap.config(bg=C["inp_focus"]))
        e.bind("<FocusOut>", lambda _: wrap.config(bg=C["inp_border"]))
        return e

    # Membuat widget textarea
    def textarea(self, height=5):
        wrap = tk.Frame(self, bg=C["inp_border"], padx=1, pady=1)
        wrap.pack(fill="x")
        t = tk.Text(wrap, height=height, bd=0, relief="flat",
                    bg=C["inp_bg"], fg=C["t1"], font=F_BODY,
                    highlightthickness=0, insertbackground=C["green"],
                    wrap="word", padx=12, pady=9)
        t.pack(fill="x")
        t.bind("<FocusIn>",  lambda _: wrap.config(bg=C["inp_focus"]))
        t.bind("<FocusOut>", lambda _: wrap.config(bg=C["inp_border"]))
        return t

# Class utama aplikasi Post Manager
class PostManagerApp:
    # Inisialisasi aplikasi dan konfigurasi awal window
    def __init__(self, root: tk.Tk):
        self.root        = root
        self.root.title("Post Manager")
        self.root.geometry("1400x820")
        self.root.minsize(1060, 680)
        self.root.configure(bg=C["canvas"])

        self.posts_data  = []
        self.selected_id = None
        self._form_mode  = "add"
        self._form_open  = False
        self._searching  = False   

        self._build_ui()
        self._search_var.trace_add("write", self._on_search)
        self._load_posts()

    # Membangun seluruh layout utama aplikasi
    def _build_ui(self):
        root_frame = tk.Frame(self.root, bg=C["canvas"])
        root_frame.pack(fill="both", expand=True)
        self._build_sidebar(root_frame)
        main = tk.Frame(root_frame, bg=C["canvas"])
        main.pack(side="left", fill="both", expand=True)
        self._build_topbar(main)
        self._build_body(main)
        self._build_statusbar(main)

    # Membuat tampilan sidebar
    def _build_sidebar(self, parent):
        sb = tk.Frame(parent, bg=C["side_bg"], width=258)
        sb.pack(side="left", fill="y")
        sb.pack_propagate(False)

        # Brand
        top = tk.Frame(sb, bg=C["side_top"])
        top.pack(fill="x")
        top_i = tk.Frame(top, bg=C["side_top"])
        top_i.pack(fill="x", padx=22, pady=26)
        tk.Frame(top_i, bg=C["green"], height=2, width=28).pack(
            anchor="w", pady=(0, 14))
        tk.Label(top_i, text="Post Manager",
                 bg=C["side_top"], fg=C["t_white"],
                 font=(_F, 14, "bold")).pack(anchor="w")
        tk.Label(top_i, text="Content Dashboard",
                 bg=C["side_top"], fg=C["side_muted"],
                 font=F_SMALL).pack(anchor="w", pady=(4, 0))

        tk.Frame(sb, bg=C["side_sep"], height=1).pack(fill="x")
        tk.Frame(sb, bg=C["side_bg"], height=16).pack()

        # Nav
        self._nav_label(sb, "KONTEN")
        SideBtn(sb, "Tambah Post",  self._show_add_form, icon="＋").pack(fill="x")
        tk.Frame(sb, bg=C["side_sep"], height=1).pack(fill="x", padx=16)
        SideBtn(sb, "Refresh Data", self._load_posts,    icon="↻").pack(fill="x")

        tk.Frame(sb, bg=C["side_bg"], height=12).pack()
        tk.Frame(sb, bg=C["side_sep"], height=1).pack(fill="x", padx=16)
        tk.Frame(sb, bg=C["side_bg"], height=12).pack()

        self._nav_label(sb, "AKSI TERPILIH")
        SideBtn(sb, "Edit Post",  self._show_edit_form, icon="✎").pack(fill="x")
        tk.Frame(sb, bg=C["side_sep"], height=1).pack(fill="x", padx=16)
        SideBtn(sb, "Hapus Post", self._confirm_delete, icon="✕", danger=True).pack(fill="x")

        tk.Frame(sb, bg=C["side_bg"]).pack(fill="both", expand=True)

        # Stats card
        sc_w = tk.Frame(sb, bg=C["side_bg"])
        sc_w.pack(fill="x", padx=14, pady=14)
        sc = tk.Frame(sc_w, bg=C["side_top"])
        sc.pack(fill="x")
        sc_i = tk.Frame(sc, bg=C["side_top"])
        sc_i.pack(fill="x", padx=18, pady=18)
        tk.Label(sc_i, text="TOTAL POST",
                 bg=C["side_top"], fg=C["side_muted"],
                 font=F_BADGE).pack(anchor="w")
        self._stat_lbl = tk.Label(sc_i, text="—",
                                   bg=C["side_top"], fg=C["green_muted"],
                                   font=F_NUM)
        self._stat_lbl.pack(anchor="w")
        tk.Label(sc_i, text="data dari server",
                 bg=C["side_top"], fg=C["side_muted"],
                 font=F_SMALL).pack(anchor="w", pady=(2, 0))

    # Membuat label navigasi sidebar
    def _nav_label(self, parent, text):
        tk.Label(parent, text=text,
                 bg=C["side_bg"], fg=C["side_muted"],
                 font=F_BADGE).pack(anchor="w", padx=22, pady=(0, 5))

    # Membuat bagian topbar aplikasi
    def _build_topbar(self, parent):
        bar = tk.Frame(parent, bg=C["topbar"], height=80)
        bar.pack(fill="x")
        bar.pack_propagate(False)

        # Left: title
        left = tk.Frame(bar, bg=C["topbar"])
        left.pack(side="left", fill="y", padx=28)
        tk.Label(left, text="Daftar Posts",
                 bg=C["topbar"], fg=C["t1"],
                 font=F_TITLE).pack(side="left", pady=24)

        self._badge = tk.Label(bar, text="",
                               bg=C["green_pale"], fg=C["green_deep"],
                               font=(_F, 9, "bold"), padx=14, pady=6)
        self._badge.pack(side="left", padx=6)

        # Right: search
        sr = tk.Frame(bar, bg=C["topbar"])
        sr.pack(side="right", padx=28, pady=24)
        sf = tk.Frame(sr, bg=C["inp_border"], padx=1, pady=1)
        sf.pack()
        tk.Label(sf, text=" ⌕ ", bg=C["inp_bg"],
                 fg=C["t3"], font=(_F, 12)).pack(side="left")

        self._search_var = tk.StringVar()
        self._search_entry = tk.Entry(
            sf, textvariable=self._search_var,
            bd=0, relief="flat",
            bg=C["inp_bg"], fg=C["t3"],
            font=F_BODY, width=24,
            highlightthickness=0,
            insertbackground=C["green"])
        self._search_entry.insert(0, "Cari judul atau penulis...")
        self._search_entry.pack(side="left", ipady=9, ipadx=6)
        self._search_entry.bind("<FocusIn>",  self._search_in)
        self._search_entry.bind("<FocusOut>", self._search_out)

        tk.Frame(parent, bg=C["sep"], height=1).pack(fill="x")

    # Event saat search field aktif
    def _search_in(self, _):
        if not self._searching:
            self._search_entry.delete(0, "end")
            self._search_entry.config(fg=C["t1"])
            self._searching = True

    # Event saat search field tidak aktif
    def _search_out(self, _):
        if not self._search_var.get():
            self._search_entry.insert(0, "Cari judul atau penulis...")
            self._search_entry.config(fg=C["t3"])
            self._searching = False

    # Melakukan filtering data berdasarkan keyword pencarian
    def _on_search(self, *_):
        if not hasattr(self, "tree"):
            return
        q = self._search_var.get().lower().strip()
        if not self._searching or not q:
            self._fill_table(self.posts_data)
            return
        filtered = [p for p in self.posts_data
                    if q in p.get("title","").lower()
                    or q in p.get("author","").lower()]
        self._fill_table(filtered)

    # Membuat body utama aplikasi
    def _build_body(self, parent):
        body = tk.Frame(parent, bg=C["canvas"])
        body.pack(fill="both", expand=True, padx=20, pady=16)

        left_col = tk.Frame(body, bg=C["canvas"])
        left_col.pack(side="left", fill="both", expand=True, padx=(0, 10))
        self._build_table_card(left_col)

        self._right_col = tk.Frame(body, bg=C["canvas"], width=408)
        self._right_col.pack(side="left", fill="both")
        self._right_col.pack_propagate(False)
        self._build_right_panel(self._right_col)

    # Membuat card tabel data post
    def _build_table_card(self, parent):
        # Shadow + card
        shadow = tk.Frame(parent, bg=C["shadow"])
        shadow.pack(fill="both", expand=True, pady=(0, 3))
        card_b = tk.Frame(shadow, bg=C["card_border"])
        card_b.pack(fill="both", expand=True, padx=1, pady=1)
        card = tk.Frame(card_b, bg=C["card"])
        card.pack(fill="both", expand=True)

        # Card header
        hdr = tk.Frame(card, bg=C["card2"])
        hdr.pack(fill="x")
        hdr_i = tk.Frame(hdr, bg=C["card2"])
        hdr_i.pack(fill="x", padx=20, pady=14)
        tk.Label(hdr_i, text="Semua Posts",
                 bg=C["card2"], fg=C["t1"],
                 font=F_HEAD).pack(side="left")
        tk.Frame(card, bg=C["sep"], height=1).pack(fill="x")

        # Treeview style
        st = ttk.Style()
        st.theme_use("clam")
        st.configure("PM.Treeview",
                      background=C["row_even"],
                      fieldbackground=C["row_even"],
                      foreground=C["t1"],
                      rowheight=54,
                      font=F_BODY,
                      borderwidth=0, relief="flat")
        st.configure("PM.Treeview.Heading",
                      background=C["thead_bg"],
                      foreground=C["thead_fg"],
                      font=(_F, 9, "bold"),
                      relief="flat",
                      padding=(16, 13))
        st.map("PM.Treeview",
               background=[("selected", C["row_sel"])],
               foreground=[("selected", C["row_sel_fg"])])
        st.configure("Vertical.TScrollbar",
                      background=C["canvas2"],
                      troughcolor=C["card2"],
                      borderwidth=0,
                      arrowcolor=C["t3"],
                      relief="flat")

        cols = ("ID", "Judul", "Penulis", "Status")
        self.tree = ttk.Treeview(card, columns=cols, show="headings",
                                  style="PM.Treeview", selectmode="browse")
        self.tree.heading("ID",      text="#",       anchor="center")
        self.tree.heading("Judul",   text="Judul",   anchor="w")
        self.tree.heading("Penulis", text="Penulis", anchor="w")
        self.tree.heading("Status",  text="Status",  anchor="center")
        self.tree.column("ID",      width=55,  stretch=False, anchor="center")
        self.tree.column("Judul",   width=380, stretch=True,  anchor="w", minwidth=180)
        self.tree.column("Penulis", width=160, stretch=False, anchor="w")
        self.tree.column("Status",  width=120, stretch=False, anchor="center")

        vsb = ttk.Scrollbar(card, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=vsb.set)
        self.tree.tag_configure("odd",  background=C["row_odd"])
        self.tree.tag_configure("even", background=C["row_even"])

        vsb.pack(side="right", fill="y")
        self.tree.pack(fill="both", expand=True)
        self.tree.bind("<<TreeviewSelect>>", self._on_select)

    # Membuat panel detail post
    def _build_right_panel(self, parent):
        # Detail card
        self.detail_outer = tk.Frame(parent, bg=C["canvas"])
        self.detail_outer.pack(fill="both", expand=True)

        shadow = tk.Frame(self.detail_outer, bg=C["shadow"])
        shadow.pack(fill="both", expand=True, pady=(0, 3))
        card_b = tk.Frame(shadow, bg=C["card_border"])
        card_b.pack(fill="both", expand=True, padx=1, pady=1)
        detail_card = tk.Frame(card_b, bg=C["card"])
        detail_card.pack(fill="both", expand=True)

        dhdr = tk.Frame(detail_card, bg=C["card2"])
        dhdr.pack(fill="x")
        dhdr_i = tk.Frame(dhdr, bg=C["card2"])
        dhdr_i.pack(fill="x", padx=20, pady=14)
        tk.Label(dhdr_i, text="Detail Post",
                 bg=C["card2"], fg=C["t1"],
                 font=F_HEAD).pack(side="left")
        tk.Frame(detail_card, bg=C["sep"], height=1).pack(fill="x")

        self.detail_text = tk.Text(
            detail_card, bd=0, wrap="word",
            bg=C["card"], fg=C["t1"],
            font=F_BODY, state="disabled",
            highlightthickness=0,
            padx=22, pady=18,
            spacing1=3, spacing3=3)
        vsb2 = ttk.Scrollbar(detail_card, orient="vertical",
                              command=self.detail_text.yview)
        self.detail_text.configure(yscrollcommand=vsb2.set)
        vsb2.pack(side="right", fill="y")
        self.detail_text.pack(fill="both", expand=True)
        self._render_placeholder()

        # Form card (hidden initially)
        self.form_outer = tk.Frame(parent, bg=C["canvas"])
        self._build_form_card(self.form_outer)

     # Membuat form tambah/edit post
    def _build_form_card(self, parent):
        shadow = tk.Frame(parent, bg=C["shadow"])
        shadow.pack(fill="both", expand=True, pady=(0, 3))
        card_b = tk.Frame(shadow, bg=C["card_border"])
        card_b.pack(fill="both", expand=True, padx=1, pady=1)
        card = tk.Frame(card_b, bg=C["card"])
        card.pack(fill="both", expand=True)

        cv  = tk.Canvas(card, bg=C["card"], bd=0, highlightthickness=0)
        vsb = ttk.Scrollbar(card, orient="vertical", command=cv.yview)
        cv.configure(yscrollcommand=vsb.set)
        vsb.pack(side="right", fill="y")
        cv.pack(fill="both", expand=True)

        inner = tk.Frame(cv, bg=C["card"])
        win   = cv.create_window((0, 0), window=inner, anchor="nw")
        cv.bind("<Configure>", lambda e: cv.itemconfig(win, width=e.width))
        inner.bind("<Configure>", lambda e: cv.configure(
            scrollregion=cv.bbox("all")))
        inner.columnconfigure(0, weight=1)

        self.fv_title  = tk.StringVar()
        self.fv_author = tk.StringVar()
        self.fv_slug   = tk.StringVar()
        self.fv_status = tk.StringVar(value="draft")

        # Form header
        fhdr = tk.Frame(inner, bg=C["side_top"])
        fhdr.grid(row=0, column=0, sticky="ew")
        fh_i = tk.Frame(fhdr, bg=C["side_top"])
        fh_i.pack(fill="x", padx=20, pady=16)
        self.form_title_lbl = tk.Label(fh_i, text="Form Post",
                                        bg=C["side_top"], fg=C["t_white"],
                                        font=F_HEAD)
        self.form_title_lbl.pack(side="left")
        close_btn = tk.Label(fh_i, text="  ✕  ",
                             bg=C["side_bg"], fg=C["side_text"],
                             font=(_F, 10, "bold"), pady=4, cursor="hand2")
        close_btn.pack(side="right")
        close_btn.bind("<Button-1>", lambda _: self._hide_form())
        close_btn.bind("<Enter>", lambda _: close_btn.config(
            bg=C["danger"], fg=C["t_white"]))
        close_btn.bind("<Leave>", lambda _: close_btn.config(
            bg=C["side_bg"], fg=C["side_text"]))

        # Olive green accent bar
        tk.Frame(inner, bg=C["green"], height=3).grid(
            row=1, column=0, sticky="ew")

        def frow(r):
            f = tk.Frame(inner, bg=C["card"])
            f.grid(row=r, column=0, sticky="ew", padx=20, pady=8)
            f.columnconfigure(0, weight=1)
            return f

        FormField(frow(2), "JUDUL POST").pack(fill="x")
        FormField(frow(2), "").entry(self.fv_title)  # placeholder reuse

        # Rebuild properly
        for w in frow(2).winfo_children():
            w.destroy()

        ff = FormField(frow(2), "JUDUL POST")
        ff.pack(fill="x")
        ff.entry(self.fv_title)

        ff2 = FormField(frow(3), "ISI KONTEN")
        ff2.pack(fill="x")
        self.fw_body = ff2.textarea(height=6)

        ff3 = FormField(frow(4), "PENULIS")
        ff3.pack(fill="x")
        ff3.entry(self.fv_author)

        ff4 = FormField(frow(5), "SLUG")
        ff4.pack(fill="x")
        ff4.entry(self.fv_slug)

        sf = frow(6)
        tk.Label(sf, text="STATUS", bg=C["card"], fg=C["t3"],
                 font=F_BADGE).pack(anchor="w", pady=(0, 6))
        rr = tk.Frame(sf, bg=C["card"])
        rr.pack(anchor="w")
        for val, label in [("published","● Published"), ("draft","○ Draft")]:
            tk.Radiobutton(
                rr, text=label, variable=self.fv_status, value=val,
                bg=C["card"], fg=C["t1"],
                selectcolor=C["green_pale"],
                activebackground=C["card"],
                font=F_BODY, relief="flat", bd=0,
                highlightthickness=0
            ).pack(side="left", padx=(0, 22))

        self.form_err_var = tk.StringVar()
        tk.Label(inner, textvariable=self.form_err_var,
                 bg=C["card"], fg=C["err"],
                 font=F_SMALL, wraplength=320, justify="left").grid(
            row=7, column=0, sticky="w", padx=20, pady=(2, 2))

        bf = tk.Frame(inner, bg=C["card"])
        bf.grid(row=8, column=0, sticky="ew", padx=20, pady=(4, 26))
        GreenBtn(bf, "  Simpan  ", self._submit_form,
                 px=22, py=11).pack(side="left", padx=(0, 12))
        GreenBtn(bf, "  Batal  ", self._hide_form,
                 bg=C["card2"], fg=C["t2"],
                 bg_h=C["sep"], fg_h=C["t1"],
                 px=18, py=11).pack(side="left")

    # Membuat status bar aplikasi
    def _build_statusbar(self, parent):
        bar = tk.Frame(parent, bg=C["card"], height=34)
        bar.pack(fill="x", side="bottom")
        bar.pack_propagate(False)
        tk.Frame(bar, bg=C["sep"], height=1).pack(fill="x")
        self._sdot = tk.Label(bar, text=" ", bg=C["ok"], width=3)
        self._sdot.pack(side="left", fill="y")
        self.status_var = tk.StringVar(value="Siap.")
        tk.Label(bar, textvariable=self.status_var,
                 bg=C["card"], fg=C["t2"],
                 font=F_SMALL).pack(side="left", padx=14)
        tk.Label(bar, text="v2.0  •  REST API  •  Threading",
                 bg=C["card"], fg=C["t3"],
                 font=F_MONO).pack(side="right", padx=18)

    # Mengubah status aplikasi pada status bar
    def _set_status(self, msg, kind="ok"):
        col = {"ok": C["ok"], "err": C["err"],
               "load": C["loading"]}.get(kind, C["ok"])
        self.status_var.set(msg)
        self._sdot.config(bg=col)

    # Menampilkan data post ke tabel
    def _fill_table(self, posts):
        for i in self.tree.get_children():
            self.tree.delete(i)
        for idx, p in enumerate(posts):
            tag = "odd" if idx % 2 else "even"
            st  = p.get("status","")
            sl  = "● published" if st == "published" else "○ draft"
            self.tree.insert("", "end",
                              iid=str(p["id"]),
                              values=(p["id"], p.get("title",""),
                                      p.get("author",""), sl),
                              tags=(tag,))
        n = len(posts)
        self._badge.config(text=f"  {n} post  ")
        self._stat_lbl.config(text=str(n))

    # Event saat data pada tabel dipilih
    def _on_select(self, _=None):
        sel = self.tree.selection()
        if not sel:
            self.selected_id = None
            self._render_placeholder()
            return
        self.selected_id = int(sel[0])
        if not self._form_open:
            self._load_detail(self.selected_id)

    # Menampilkan placeholder detail post
    def _render_placeholder(self):
        t = self.detail_text
        t.config(state="normal")
        t.delete("1.0", "end")
        t.tag_configure("ico", foreground=C["green_light"],
                         font=(_F, 44), justify="center")
        t.tag_configure("ph",  foreground=C["t3"],
                         font=(_F, 10), justify="center")
        t.insert("end", "\n\n\n\n\n", "ph")
        t.insert("end", "◈\n", "ico")
        t.insert("end", "\nPilih post untuk melihat detail", "ph")
        t.config(state="disabled")

    # Menampilkan detail lengkap post
    def _render_detail(self, post):
        t = self.detail_text
        t.config(state="normal")
        t.delete("1.0", "end")
        t.tag_configure("ttl",  font=(_F,14,"bold"), foreground=C["t1"],       spacing3=6)
        t.tag_configure("pub",  font=(_F,8,"bold"),  foreground=C["pub_fg"],   background=C["pub_bg"])
        t.tag_configure("dft",  font=(_F,8,"bold"),  foreground=C["dft_fg"],   background=C["dft_bg"])
        t.tag_configure("k",    font=(_F,9,"bold"),  foreground=C["t3"])
        t.tag_configure("v",    font=F_BODY,          foreground=C["t2"])
        t.tag_configure("sec",  font=(_F,9,"bold"),  foreground=C["green_deep"], spacing1=14, spacing3=4)
        t.tag_configure("bod",  font=F_BODY,          foreground=C["t1"],      lmargin1=2, lmargin2=2, spacing3=4)
        t.tag_configure("div",  foreground=C["sep"])
        t.tag_configure("ca",   font=(_F,9,"bold"),  foreground=C["green_deep"])
        t.tag_configure("cb",   font=F_BODY,          foreground=C["t2"],      lmargin1=14, lmargin2=14)
        t.tag_configure("emp",  font=(_F,10),         foreground=C["t3"])

        stat = post.get("status","draft")
        t.insert("end", post.get("title","—") + "  ", "ttl")
        t.insert("end", f"  {stat.upper()}  \n\n",
                 "pub" if stat == "published" else "dft")
        for k, v in [("Penulis", post.get("author","—")),
                     ("Slug",    post.get("slug","—")),
                     ("ID",      str(post.get("id","—")))]:
            t.insert("end", f"{k:<10}", "k")
            t.insert("end", f"{v}\n", "v")
        t.insert("end", "\n"+"─"*36+"\n", "div")
        t.insert("end", "KONTEN\n", "sec")
        body = (
            post.get("body")
            or post.get("content")
            or ""
        ).strip()
        t.insert("end", (body or "(kosong)") + "\n", "bod")
        comments = (
            post.get("comments")
            or post.get("comment")
            or []
        )
        t.insert("end", "\n"+"─"*36+"\n", "div")
        t.insert("end", f"KOMENTAR  ({len(comments)})\n", "sec")
        if comments:
            for c in comments:
                t.insert("end", f"\n  {c.get('author','?')}\n", "ca")
                t.insert("end", f"  {c.get('body','')}\n", "cb")
        else:
            t.insert("end", "  Belum ada komentar.\n", "emp")
        t.config(state="disabled")

    # Menampilkan form tambah/edit post
    def _show_form(self, title="Form Post", mode="add", data=None):
        self._form_mode = mode
        self.form_title_lbl.config(text=title)
        self.form_err_var.set("")
        self.fv_title.set(data.get("title","")  if data else "")
        self.fv_author.set(data.get("author","") if data else "")
        self.fv_slug.set(data.get("slug","")    if data else "")
        self.fv_status.set(data.get("status","draft") if data else "draft")
        self.fw_body.delete("1.0","end")
        if data and data.get("body"):
            self.fw_body.insert("end", data["body"])
        self.detail_outer.pack_forget()
        self.form_outer.pack(fill="both", expand=True)
        self._form_open = True

    # Menutup form dan kembali ke detail panel
    def _hide_form(self):
        self.form_outer.pack_forget()
        self.detail_outer.pack(fill="both", expand=True)
        self._form_open = False
        if self.selected_id:
            self._load_detail(self.selected_id)
        else:
            self._render_placeholder()

    # Membuka form tambah post
    def _show_add_form(self):
        self._show_form("Tambah Post Baru", "add")

    # Membuka form edit post
    def _show_edit_form(self):
        if not self.selected_id:
            messagebox.showinfo("Info", "Pilih post terlebih dahulu.")
            return
        post = next((p for p in self.posts_data
                     if p["id"] == self.selected_id), None)
        if post:
            self._show_form("Edit Post", "edit", post)
            return
        self._set_status("Memuat data...", "load")
        def task():
            try:
                r = requests.get(f"{BASE_URL}/posts/{self.selected_id}",
                                 timeout=TIMEOUT)
                r.raise_for_status()
                d = r.json()
                self.root.after(0, lambda: self._show_form("Edit Post","edit",d))
                self.root.after(0, lambda: self._set_status("Data dimuat.","ok"))
            except Exception as ex:
                self.root.after(0, lambda: self._set_status(f"Error: {ex}","err"))
        threading.Thread(target=task, daemon=True).start()

    # Validasi dan submit data form
    def _submit_form(self):
        data = {
            "title" : self.fv_title.get().strip(),
            "body"  : self.fw_body.get("1.0","end").strip(),
            "author": self.fv_author.get().strip(),
            "slug"  : self.fv_slug.get().strip(),
            "status": self.fv_status.get().strip(),
        }
        missing = [k for k in ("title","body","author","slug","status")
                   if not data[k]]
        if missing:
            self.form_err_var.set("⚠  Wajib diisi: " + ", ".join(missing))
            return
        if not re.match(r'^[a-z0-9\-]+$', data["slug"]):
            self.form_err_var.set("⚠  Slug: huruf kecil, angka, dan '-' saja")
            return
        self.form_err_var.set("")
        if self._form_mode == "add":
            self._api_create(data)
        else:
            self._api_update(self.selected_id, data)

    # Mengambil seluruh data posts dari API
    def _load_posts(self):
        self._set_status("Memuat daftar post...", "load")
        def task():
            try:
                r = requests.get(f"{BASE_URL}/posts", timeout=TIMEOUT)
                r.raise_for_status()
                d = r.json()
                posts = d if isinstance(d,list) else d.get("data",[])
                self.posts_data = posts
                self.root.after(0, lambda: self._fill_table(posts))
                self.root.after(0, lambda: self._set_status(
                    f"Berhasil memuat {len(posts)} post.","ok"))
            except requests.exceptions.Timeout:
                self.root.after(0, lambda: self._set_status(
                    "Error: Request timeout.","err"))
            except requests.exceptions.ConnectionError:
                self.root.after(0, lambda: self._set_status(
                    "Error: Tidak dapat terhubung ke server.","err"))
            except Exception as ex:
                self.root.after(0, lambda: self._set_status(f"Error: {ex}","err"))
        threading.Thread(target=task, daemon=True).start()

    # Mengambil detail post berdasarkan ID
    def _load_detail(self, pid):
        self._set_status("Memuat detail...", "load")
        self._render_placeholder()

        def task():
            try:
                r = requests.get(f"{BASE_URL}/posts/{pid}", timeout=TIMEOUT)
                r.raise_for_status()

                data = r.json()
                print(data)

                post = data.get("data", {})

                self.root.after(0, lambda: self._render_detail(post))
                self.root.after(0, lambda: self._set_status("Detail dimuat.", "ok"))

            except requests.exceptions.Timeout:
                self.root.after(0, lambda: self._set_status("Error: Timeout.", "err"))

            except requests.exceptions.ConnectionError:
                self.root.after(0, lambda: self._set_status("Error: Koneksi gagal.", "err"))

            except Exception as ex:
                self.root.after(0, lambda: self._set_status(f"Error: {ex}", "err"))

        threading.Thread(target=task, daemon=True).start()
        
    # Menambahkan post baru ke API
    def _api_create(self, data):
        self._set_status("Menyimpan post baru...", "load")
        def task():
            try:
                r = requests.post(f"{BASE_URL}/posts", json=data, timeout=TIMEOUT)
                if r.status_code == 422:
                    msg = self._parse_422(r.json())
                    self.root.after(0, lambda: self.form_err_var.set("⚠  "+msg))
                    self.root.after(0, lambda: self._set_status(
                        "Validasi gagal (422).","err"))
                    return
                r.raise_for_status()
                new_id = r.json().get("id","?")
                self.root.after(0, self._hide_form)
                self.root.after(0, self._load_posts)
                self.root.after(0, lambda: messagebox.showinfo(
                    "Berhasil", f"Post baru berhasil ditambahkan!\nID: {new_id}"))
                self.root.after(0, lambda: self._set_status(
                    f"Post ditambahkan (ID {new_id}).","ok"))
            except requests.exceptions.Timeout:
                self.root.after(0, lambda: self._set_status("Error: Timeout.","err"))
            except requests.exceptions.ConnectionError:
                self.root.after(0, lambda: self._set_status("Error: Koneksi gagal.","err"))
            except Exception as ex:
                self.root.after(0, lambda: self._set_status(f"Error: {ex}","err"))
        threading.Thread(target=task, daemon=True).start()

    # Memperbarui data post pada API
    def _api_update(self, pid, data):
        self._set_status("Memperbarui post...", "load")
        def task():
            try:
                r = requests.put(f"{BASE_URL}/posts/{pid}",
                                 json=data, timeout=TIMEOUT)
                if r.status_code == 422:
                    msg = self._parse_422(r.json())
                    self.root.after(0, lambda: self.form_err_var.set("⚠  "+msg))
                    self.root.after(0, lambda: self._set_status(
                        "Validasi gagal (422).","err"))
                    return
                r.raise_for_status()
                self.root.after(0, self._hide_form)
                self.root.after(0, self._load_posts)
                self.root.after(0, lambda: messagebox.showinfo(
                    "Berhasil", f"Post ID {pid} berhasil diperbarui!"))
                self.root.after(0, lambda: self._set_status(
                    f"Post ID {pid} diperbarui.","ok"))
            except requests.exceptions.Timeout:
                self.root.after(0, lambda: self._set_status("Error: Timeout.","err"))
            except requests.exceptions.ConnectionError:
                self.root.after(0, lambda: self._set_status("Error: Koneksi gagal.","err"))
            except Exception as ex:
                self.root.after(0, lambda: self._set_status(f"Error: {ex}","err"))
        threading.Thread(target=task, daemon=True).start()
    
    # Menampilkan konfirmasi hapus data
    def _confirm_delete(self):
        if not self.selected_id:
            messagebox.showinfo("Info", "Pilih post terlebih dahulu.")
            return
        post  = next((p for p in self.posts_data
                      if p["id"] == self.selected_id), None)
        title = (post.get("title", f"ID {self.selected_id}")
                 if post else f"ID {self.selected_id}")
        if messagebox.askyesno(
                "Konfirmasi Hapus",
                f'Hapus post:\n"{title}"?\n\n'
                "Semua komentar terkait ikut terhapus.",
                icon="warning"):
            self._api_delete(self.selected_id)

    # Menghapus data post dari API
    def _api_delete(self, pid):
        self._set_status("Menghapus post...", "load")
        def task():
            try:
                r = requests.delete(f"{BASE_URL}/posts/{pid}", timeout=TIMEOUT)
                r.raise_for_status()
                self.root.after(0, lambda: self._after_delete(pid))
            except requests.exceptions.Timeout:
                self.root.after(0, lambda: self._set_status("Error: Timeout.","err"))
            except requests.exceptions.ConnectionError:
                self.root.after(0, lambda: self._set_status("Error: Koneksi gagal.","err"))
            except Exception as ex:
                self.root.after(0, lambda: self._set_status(f"Error hapus: {ex}","err"))
        threading.Thread(target=task, daemon=True).start()
    
    # Proses setelah data berhasil dihapus
    def _after_delete(self, pid):
        self.selected_id = None
        self._render_placeholder()
        self._load_posts()
        messagebox.showinfo("Berhasil", f"Post ID {pid} berhasil dihapus!")
        self._set_status(f"Post ID {pid} dihapus.", "ok")
    
    # Memproses error validasi dari response 422 API
    @staticmethod
    def _parse_422(detail):
        if isinstance(detail, dict):
            errs = detail.get("errors") or detail.get("detail") or detail
            if isinstance(errs, dict):
                return "  |  ".join(
                    f"{k}: {', '.join(v) if isinstance(v,list) else v}"
                    for k, v in errs.items())
            if isinstance(errs, list):
                return "  |  ".join(
                    e.get("msg",str(e)) if isinstance(e,dict) else str(e)
                    for e in errs)
            return str(errs)
        return str(detail)


# Entry point aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    try:
        root.iconbitmap(default="")
    except Exception:
        pass
    PostManagerApp(root)
    root.mainloop()