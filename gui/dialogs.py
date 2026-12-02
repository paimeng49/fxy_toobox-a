# gui/dialogs.py
"""跨线程弹窗辅助。

解锁、刷机流程跑在工作线程里，而 tkinter 只能在主线程操作，
这里统一把弹窗丢回主线程执行，并阻塞等待用户的选择结果。
"""
import threading

import customtkinter as ctk
from tkinter import messagebox


def ask_on_main(widget, func, *args, **kwargs):
    """在工作线程中调用主线程的 func，并等待其返回值。"""
    if threading.current_thread() is threading.main_thread():
        return func(*args, **kwargs)

    box = {}
    done = threading.Event()

    def runner():
        try:
            box["value"] = func(*args, **kwargs)
        except Exception:
            box["value"] = None
        finally:
            done.set()

    widget.after(0, runner)
    done.wait()
    return box.get("value")


def ask_yes_no(widget, title, text):
    """线程安全的是/否询问。"""
    return bool(ask_on_main(widget, messagebox.askyesno, title, text))


def ask_identifier_token(widget):
    """线程安全地弹出输入框，让用户粘贴 identifier_token。"""
    def _ask():
        dialog = ctk.CTkInputDialog(
            title="输入 identifier_token",
            text="请粘贴设备输出的 identifier_token\n（若换行显示，请合并为一行）：",
        )
        return (dialog.get_input() or "").strip()

    return (ask_on_main(widget, _ask) or "").strip()
