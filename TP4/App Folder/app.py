"""
TextAnalyzer – Analyseur de Texte Avancé
Requires: Python 3.x (tkinter is included in the standard library)
Run with:  python text_analyzer.py
"""

import tkinter as tk
from tkinter import font as tkfont
import re
from collections import Counter

# ── Stop-words (French + English + Spanish + German) ──────────────────────────
STOP_WORDS = {
    # French
    "le","la","les","un","une","des","du","de","d","l","à","au","aux",
    "et","ou","mais","donc","or","ni","car","que","qui","quoi","dont",
    "où","en","dans","sur","sous","avec","sans","par","pour","contre",
    "je","tu","il","elle","nous","vous","ils","elles","me","te","se",
    "mon","ton","son","ma","ta","sa","notre","votre","leur","leurs",
    "ce","cet","cette","ces","est","sont","être","avoir","été","a",
    "ont","y","si","ne","pas","plus","très","bien","aussi","même",
    # English
    "the","a","an","and","or","but","in","on","at","to","for","of",
    "with","is","are","was","were","be","been","it","its","i","we",
    "you","he","she","they","them","their","my","me","us","as","by",
    "from","not","so","if","than","that","this","all","do","did",
    # Spanish
    "el","la","los","las","un","una","unos","unas","y","o","pero",
    "en","de","a","por","para","con","sin","que","es","son",
    # German
    "der","die","das","und","oder","aber","in","an","auf","für",
    "mit","von","zu","ist","sind","war","es","ich","du","wir",
}

DARK_BG   = "#1a1a2e"
PANEL_BG  = "#16213e"
CARD_BG   = "#0f3460"
ACCENT    = "#e94560"
ACCENT_HOVER = "#ff5c77"
ACCENT2   = "#533483"
TEXT_PRI  = "#eaeaea"
TEXT_SEC  = "#a0a0c0"
BAR_CLR   = "#e94560"
BAR_BG    = "#0f3460"

COMPLEXITY_COLORS = {
    "Simple":   "#2ecc71",
    "Modéré":   "#f39c12",
    "Complexe": "#e74c3c",
}

PLACEHOLDER_TEXT = "Collez ou tapez votre texte ici..."


def analyse(text: str) -> dict | None:
    # Ignore if empty or just the placeholder
    if not text.strip() or text.strip() == PLACEHOLDER_TEXT:
        return None

    words_raw = re.findall(r"\b\w+\b", text, re.UNICODE)
    words     = [w.lower() for w in words_raw]
    wc        = len(words)

    if wc == 0:
        return None

    sentences = [s.strip() for s in re.split(r"[.!?]+", text) if s.strip()]
    sc        = len(sentences)
    avg_len   = round(wc / sc, 1) if sc else 0

    filtered  = [w for w in words if w not in STOP_WORDS and len(w) > 2]
    freq      = Counter(filtered)
    top5      = freq.most_common(5)

    unique_ratio = len(freq) / max(wc, 1)
    avg_wlen     = sum(len(w) for w in words) / max(wc, 1)
    score        = min(100, int(unique_ratio * 40 + avg_wlen * 8 + min(30, sc)))

    if score > 65:
        level = "Complexe"
    elif score > 35:
        level = "Modéré"
    else:
        level = "Simple"

    return {
        "word_count":     wc,
        "sentence_count": sc,
        "avg_len":        avg_len,
        "top5":           top5,
        "score":          score,
        "level":          level,
    }


class TextAnalyzerApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("TextAnalyzer – Analyseur de Texte Avancé")
        self.geometry("820x680")
        self.minsize(700, 580)
        self.configure(bg=DARK_BG)
        self.resizable(True, True)

        self._build_fonts()
        self._build_ui()
        self._setup_placeholder()
        self._update()

    # ── fonts ──────────────────────────────────────────────────────────────────
    def _build_fonts(self):
        self.f_title  = tkfont.Font(family="Georgia",      size=18, weight="bold")
        self.f_label  = tkfont.Font(family="Courier New",  size=10)
        self.f_stat   = tkfont.Font(family="Courier New",  size=26, weight="bold")
        self.f_body   = tkfont.Font(family="Courier New",  size=12)
        self.f_small  = tkfont.Font(family="Courier New",  size=9)
        self.f_badge  = tkfont.Font(family="Courier New",  size=11, weight="bold")
        self.f_word   = tkfont.Font(family="Courier New",  size=10)
        self.f_btn    = tkfont.Font(family="Courier New",  size=10, weight="bold")

    # ── main UI ────────────────────────────────────────────────────────────────
    def _build_ui(self):
        # ── Header ──────────────────────────────────────────────────────────
        hdr = tk.Frame(self, bg=DARK_BG)
        hdr.pack(fill="x", padx=24, pady=(20, 6))
        
        # Left side of header
        hdr_left = tk.Frame(hdr, bg=DARK_BG)
        hdr_left.pack(side="left")
        
        tk.Label(hdr_left, text="TextAnalyzer", font=self.f_title,
                 fg=ACCENT, bg=DARK_BG).pack(side="left")
        tk.Label(hdr_left, text="  Analyseur de Texte Avancé",
                 font=self.f_body, fg=TEXT_SEC, bg=DARK_BG).pack(side="left", pady=4)

        # Right side of header (Clear Button)
        self.btn_clear = tk.Button(hdr, text="Effacer le texte", font=self.f_btn,
                                   bg=CARD_BG, fg=TEXT_PRI, bd=0, relief="flat",
                                   activebackground=ACCENT_HOVER, activeforeground="white",
                                   padx=12, pady=4, cursor="hand2", command=self._clear_text)
        self.btn_clear.pack(side="right")

        sep = tk.Frame(self, bg=ACCENT, height=1)
        sep.pack(fill="x", padx=24, pady=(0, 12))

        # ── Textarea ────────────────────────────────────────────────────────
        ta_frame = tk.Frame(self, bg=PANEL_BG, bd=0, relief="flat")
        ta_frame.pack(fill="x", padx=24, pady=(0, 14))

        tk.Label(ta_frame, text="Zone de texte", font=self.f_label,
                 fg=TEXT_SEC, bg=PANEL_BG).pack(anchor="w", padx=12, pady=(8, 0))

        self.text_var = tk.Text(
            ta_frame, height=8, wrap="word",
            font=self.f_body, bg=CARD_BG, fg=TEXT_PRI,
            insertbackground=ACCENT, bd=0, relief="flat",
            selectbackground=ACCENT2, padx=10, pady=10,
        )
        self.text_var.pack(fill="x", padx=12, pady=(4, 10))
        self.text_var.bind("<KeyRelease>", lambda _: self._update())

        # ── Stats row ───────────────────────────────────────────────────────
        stat_row = tk.Frame(self, bg=DARK_BG)
        stat_row.pack(fill="x", padx=24, pady=(0, 12))
        stat_row.columnconfigure((0,1,2), weight=1)

        self.card_words = self._stat_card(stat_row, "Nombre de mots",     "—", 0)
        self.card_sents = self._stat_card(stat_row, "Nombre de phrases",  "—", 1)
        self.card_avg   = self._stat_card(stat_row, "Mots / phrase (moy)","—", 2)

        # ── Bottom row: top words + complexity ──────────────────────────────
        bot = tk.Frame(self, bg=DARK_BG)
        bot.pack(fill="both", expand=True, padx=24, pady=(0, 20))
        bot.columnconfigure(0, weight=3)
        bot.columnconfigure(1, weight=2)

        # Top-words panel
        self.freq_panel = tk.Frame(bot, bg=PANEL_BG)
        self.freq_panel.grid(row=0, column=0, sticky="nsew", padx=(0,10))

        tk.Label(self.freq_panel, text="Mots les plus fréquents",
                 font=self.f_label, fg=TEXT_SEC, bg=PANEL_BG).pack(
                 anchor="w", padx=12, pady=(10, 4))

        self.bars_frame = tk.Frame(self.freq_panel, bg=PANEL_BG)
        self.bars_frame.pack(fill="both", expand=True, padx=12, pady=(0, 10))

        # Complexity panel
        cx_panel = tk.Frame(bot, bg=PANEL_BG)
        cx_panel.grid(row=0, column=1, sticky="nsew")

        tk.Label(cx_panel, text="Indicateur de complexité",
                 font=self.f_label, fg=TEXT_SEC, bg=PANEL_BG).pack(
                 anchor="w", padx=12, pady=(10, 4))

        score_row = tk.Frame(cx_panel, bg=PANEL_BG)
        score_row.pack(anchor="w", padx=12)
        self.lbl_score = tk.Label(score_row, text="—", font=self.f_stat,
                                  fg=TEXT_PRI, bg=PANEL_BG)
        self.lbl_score.pack(side="left")
        tk.Label(score_row, text=" / 100", font=self.f_body,
                 fg=TEXT_SEC, bg=PANEL_BG).pack(side="left", pady=10)

        # Progress bar canvas
        self.cx_canvas = tk.Canvas(cx_panel, height=8, bg=BAR_BG,
                                   highlightthickness=0, bd=0)
        self.cx_canvas.pack(fill="x", padx=12, pady=(4, 10))
        self.cx_bar = self.cx_canvas.create_rectangle(0, 0, 0, 8, fill=ACCENT, width=0)

        self.lbl_level = tk.Label(cx_panel, text="", font=self.f_badge,
                                  bg=PANEL_BG, fg=TEXT_SEC)
        self.lbl_level.pack(anchor="w", padx=12, pady=(0, 8))

    # ── placeholder logic ──────────────────────────────────────────────────────
    def _setup_placeholder(self):
        self.text_var.insert("1.0", PLACEHOLDER_TEXT)
        self.text_var.config(fg=TEXT_SEC)
        self.text_var.bind("<FocusIn>", self._clear_placeholder)
        self.text_var.bind("<FocusOut>", self._add_placeholder)

    def _clear_placeholder(self, event=None):
        if self.text_var.get("1.0", "end-1c") == PLACEHOLDER_TEXT:
            self.text_var.delete("1.0", "end")
            self.text_var.config(fg=TEXT_PRI)

    def _add_placeholder(self, event=None):
        if not self.text_var.get("1.0", "end-1c").strip():
            self.text_var.insert("1.0", PLACEHOLDER_TEXT)
            self.text_var.config(fg=TEXT_SEC)

    def _clear_text(self):
        self.text_var.delete("1.0", "end")
        self._add_placeholder()
        self.focus() # Remove focus from textbox to show placeholder
        self._update()

    # ── helper: stat card ──────────────────────────────────────────────────────
    def _stat_card(self, parent, label, value, col):
        frame = tk.Frame(parent, bg=PANEL_BG, padx=16, pady=14)
        frame.grid(row=0, column=col, sticky="ew",
                   padx=(0 if col == 0 else 8, 0), pady=0)
        tk.Label(frame, text=label, font=self.f_label,
                 fg=TEXT_SEC, bg=PANEL_BG).pack(anchor="w")
        lbl = tk.Label(frame, text=value, font=self.f_stat,
                       fg=TEXT_PRI, bg=PANEL_BG)
        lbl.pack(anchor="w")
        return lbl

    # ── update on every keystroke ─────────────────────────────────────────────
    def _update(self):
        raw  = self.text_var.get("1.0", "end-1c")
        data = analyse(raw)

        if data is None:
            self.card_words.config(text="—")
            self.card_sents.config(text="—")
            self.card_avg.config(text="—")
            self.lbl_score.config(text="—")
            self.lbl_level.config(text="")
            self._draw_cx_bar(0)
            self._draw_freq([])
            return

        self.card_words.config(text=str(data["word_count"]))
        self.card_sents.config(text=str(data["sentence_count"]))
        self.card_avg.config(text=str(data["avg_len"]))
        self.lbl_score.config(text=str(data["score"]))

        lvl   = data["level"]
        color = COMPLEXITY_COLORS.get(lvl, TEXT_PRI)
        self.lbl_level.config(text=f"  {lvl}  ", fg=color,
                               bg=PANEL_BG, relief="flat")
        self._draw_cx_bar(data["score"])
        self._draw_freq(data["top5"])

    def _draw_cx_bar(self, score):
        self.cx_canvas.update_idletasks()
        w = self.cx_canvas.winfo_width()
        filled = int(w * score / 100)
        self.cx_canvas.coords(self.cx_bar, 0, 0, filled, 8)

    def _draw_freq(self, top5):
        for w in self.bars_frame.winfo_children():
            w.destroy()

        if not top5:
            tk.Label(self.bars_frame, text="Pas encore de données…",
                     font=self.f_small, fg=TEXT_SEC, bg=PANEL_BG).pack(anchor="w")
            return

        max_count = top5[0][1] if top5 else 1
        for word, count in top5:
            row = tk.Frame(self.bars_frame, bg=PANEL_BG)
            row.pack(fill="x", pady=3)

            # word label
            tk.Label(row, text=word, width=14, anchor="w",
                     font=self.f_word, fg=TEXT_PRI, bg=PANEL_BG).pack(side="left")

            # bar + count
            bar_outer = tk.Frame(row, bg=BAR_BG, height=8)
            bar_outer.pack(side="left", fill="x", expand=True, padx=(0, 6))
            bar_outer.pack_propagate(False)

            pct = int((count / max_count) * 100)
            bar_inner = tk.Frame(bar_outer, bg=BAR_CLR, height=8)
            bar_inner.place(relwidth=pct/100, relheight=1)

            tk.Label(row, text=str(count), width=4,
                     font=self.f_small, fg=TEXT_SEC, bg=PANEL_BG).pack(side="left")


if __name__ == "__main__":
    app = TextAnalyzerApp()
    app.mainloop()