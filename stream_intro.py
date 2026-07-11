#!/usr/bin/env python3
"""Pantalla de espera creativa por terminal para streams/videos/meetups."""

import argparse
import itertools
import time
from pathlib import Path

from rich.align import Align
from rich.console import Console
from rich.layout import Layout
from rich.panel import Panel
from rich.text import Text
from rich.live import Live

import pyfiglet

HTB_GREEN = "#9FEF00"
HTB_DARK = "#141d2b"

DEFAULT_TIPS = [
    "🎧 Dale al play a tu playlist favorita mientras esperamos",
    "💬 Cuéntame en el chat qué te gustaría ver hoy",
    "☕ Sírvete algo rico, ya casi empezamos",
    "🔔 Sígueme para enterarte del próximo directo o meetup",
    "📌 Gracias por estar aquí, ya arrancamos",
]


def figlet(text, font="ansi_shadow"):
    try:
        return pyfiglet.figlet_format(text, font=font)
    except Exception:
        return text


def fmt_time(seconds):
    seconds = max(0, int(seconds))
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    if h:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def countdown_color(remaining, total):
    frac = remaining / total if total else 0
    if frac > 0.5:
        return HTB_GREEN
    if frac > 0.15:
        return "yellow"
    return "bold red"


def build_layout(args, remaining, total, tip, pulse):
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=7),
        Layout(name="body"),
        Layout(name="footer", size=3),
    )

    header_text = Text(figlet(args.title, font="ansi_shadow"), style=f"bold {HTB_GREEN}")
    layout["header"].update(Align.center(header_text, vertical="middle"))

    content = Text()
    if args.machine:
        content.append(f"{args.machine}\n\n", style=f"bold {HTB_GREEN}")

    if remaining > 0:
        color = countdown_color(remaining, total)
        content.append(figlet(fmt_time(remaining), font="big"), style=f"bold {color}")
        content.append("\n")
        msg_style = f"bold white on {HTB_DARK}" if pulse else f"bold {HTB_GREEN}"
        content.append(f"\n  {args.message}  \n", style=msg_style)
        title = "cuenta regresiva"
        border = color
    else:
        content.append(figlet("EN VIVO", font="big"), style="bold white on red" if pulse else "bold red")
        title = "🔴 LIVE"
        border = "red"

    body_panel = Panel(Align.center(content, vertical="middle"), border_style=border, title=title)
    layout["body"].update(body_panel)

    layout["footer"].update(Align.center(Text(f" {tip} ", style=f"italic {HTB_GREEN}")))

    return layout


def parse_args():
    parser = argparse.ArgumentParser(description="Pantalla de espera creativa por terminal para streams")
    parser.add_argument("--minutes", type=float, default=15, help="Minutos de espera (default: 15)")
    parser.add_argument("--seconds", type=float, default=0, help="Segundos adicionales a los minutos")
    parser.add_argument("--title", type=str, default="BIENVENIDOS!", help="Título grande de cabecera")
    parser.add_argument("--machine", type=str, default=None, help="Nombre de la máquina/reto de hoy (opcional)")
    parser.add_argument("--message", type=str, default="EN BREVE COMENZAMOS", help="Mensaje bajo el contador")
    parser.add_argument("--tips", type=str, default=None, help="Tips separados por ';' que rotan en el pie")
    parser.add_argument("--no-sound", action="store_true", help="Desactiva el beep en los últimos segundos")
    return parser.parse_args()


def main():
    args = parse_args()

    total = max(1.0, args.minutes * 60 + args.seconds)
    tips = [t.strip() for t in args.tips.split(";") if t.strip()] if args.tips else DEFAULT_TIPS

    console = Console()
    end_time = time.time() + total
    tip_cycle = itertools.cycle(tips)
    current_tip = next(tip_cycle)
    last_tip_switch = time.time()
    pulse = True
    last_pulse = time.time()
    beeped = set()

    try:
        with Live(console=console, screen=True, refresh_per_second=4) as live:
            while True:
                remaining = end_time - time.time()
                now = time.time()

                if now - last_tip_switch > 6:
                    current_tip = next(tip_cycle)
                    last_tip_switch = now
                if now - last_pulse > 0.6:
                    pulse = not pulse
                    last_pulse = now

                if not args.no_sound and remaining > 0:
                    secs_left = int(remaining)
                    if secs_left in (60, 30, 10, 5, 4, 3, 2, 1) and secs_left not in beeped:
                        beeped.add(secs_left)
                        console.bell()

                layout = build_layout(args, max(0, remaining), total, current_tip, pulse)
                live.update(layout)
                time.sleep(0.25)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
