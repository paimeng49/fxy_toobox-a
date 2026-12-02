# core/mtk_tools.py
import subprocess
import threading
import time
from config import settings

def _decode_output(raw: bytes) -> str:
    """bat 统一在 936 代码页下运行，优先按 GBK 解码，失败再尝试 UTF-8。"""
    for enc in ("gbk", "utf-8"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("gbk", errors="replace")


def run_bat(bat_path, cwd=None, interactive=False, output_callback=None, auto_enter=False, input_text=None):
    """
    执行BAT脚本
    :param bat_path: BAT文件路径
    :param cwd: 工作目录
    :param interactive: 是否弹新窗口（True）或实时捕获（False）
    :param output_callback: 每行输出回调
    :param auto_enter: 是否自动向stdin发送回车（用于跳过 pause）
    :param input_text: 需要预先写入 stdin 的一行文本（用于 bat 里的 set /p 输入）
    """
    if not bat_path.exists():
        return -1, "", f"错误：找不到 {bat_path}"
    try:
        if interactive:
            subprocess.Popen(f'start "" "{bat_path}"', cwd=cwd, shell=True)
            return 0, "已启动窗口", ""
        else:
            # 强制切到 936（GBK）代码页再执行 bat：
            # 系统若启用了 UTF-8 全局选项（chcp 65001），GBK 编码的 bat 会被读成乱码，
            # 中文提示和「按任意键」等关键词都会失效。
            proc = subprocess.Popen(
                f'cmd.exe /c chcp 936 >nul & call "{bat_path}"',
                cwd=cwd, shell=False,
                stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                bufsize=0
            )

            # 预先送入的输入（如 identifier_token），供 bat 中的 set /p 读取
            if input_text:
                try:
                    proc.stdin.write((input_text.rstrip("\r\n") + "\n").encode("gbk", errors="ignore"))
                    proc.stdin.flush()
                except Exception:
                    pass

            # 智能 auto_enter：检测到 pause 关键词才发回车
            pause_keywords = ["pause", "按任意键", "press any key", "请按任意键"]

            def reader():
                for raw in iter(proc.stdout.readline, b""):
                    line = _decode_output(raw)
                    if output_callback and line.strip():
                        output_callback(line.rstrip())
                    # 智能 auto_enter：检测到 pause 相关提示后才发回车
                    if auto_enter:
                        lower_line = line.lower()
                        if any(kw in lower_line for kw in pause_keywords):
                            try:
                                proc.stdin.write(b"\n")
                                proc.stdin.flush()
                            except Exception:
                                pass

            threading.Thread(target=reader, daemon=True).start()

            proc.wait()
            return proc.returncode, "", ""
    except Exception as e:
        return -1, "", str(e)

def open_mtk_gui(output_callback=None):
    bat_path = settings.MTKCLIENT_DIR / "mtk_gui.bat"
    return run_bat(bat_path, cwd=settings.MTKCLIENT_DIR, interactive=False, output_callback=output_callback)

def run_mtk_command(args, output_callback=None):
    import os
    cmd_str = " ".join(args)
    bat_content = f'@echo off\nchcp 65001 >nul\ncd /d "{settings.MTKCLIENT_DIR}"\npy mtk.py {cmd_str}\n'
    bat_path = settings.TEMP_DIR / "_mtk_cmd.bat"
    try:
        with open(bat_path, 'w', encoding='utf-8') as f:
            f.write(bat_content)
        return run_bat(bat_path, cwd=settings.MTKCLIENT_DIR, output_callback=output_callback)
    except Exception as e:
        return -1, "", str(e)
    finally:
        # 用完清理临时文件
        try:
            if bat_path.exists():
                os.remove(bat_path)
        except Exception:
            pass

def run_mtk_unlock(output_callback=None):
    bat_path = settings.MTKCLIENT_DIR / "解锁BL.bat"
    return run_bat(bat_path, cwd=settings.MTKCLIENT_DIR, interactive=False, output_callback=output_callback)


def run_g12nl_unlock(output_callback=None):
    """
    G12NL 专用解锁 —— 使用原先修改版工具（mtkclient-G12NL-UnlockTools）的解锁逻辑。
    仅执行解锁脚本，不做成功/失败判断，由用户自行确认结果。
    :return: (returncode, stdout, stderr)
    """
    bat_path = settings.UNLOCK_MTK_DIR / "解锁BL.bat"
    if not bat_path.exists():
        if output_callback:
            output_callback(f"❌ 找不到解锁脚本: {bat_path}")
            output_callback("请确认 tools/mtkclient-G12NL-UnlockTools/ 目录下有 解锁BL.bat")
        return -1, "", f"找不到 {bat_path}"
    ret, out, err = run_bat(
        bat_path,
        cwd=settings.UNLOCK_MTK_DIR,
        interactive=False,
        output_callback=output_callback
    )
    if output_callback:
        output_callback("")
        output_callback("=" * 50)
        output_callback("💡 解锁命令已执行完成")
        output_callback("💡 请检查设备状态，确认 BL 是否解锁成功")
        output_callback("=" * 50)
    return ret, out, err


def run_install_deps(output_callback=None):
    bat_path = settings.MTKCLIENT_DIR / "安装依赖.bat"
    return run_bat(bat_path, cwd=settings.MTKCLIENT_DIR, interactive=False, output_callback=output_callback)
