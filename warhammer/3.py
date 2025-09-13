from win32com.client import Dispatch
import time
import keyboard
import random

# 创建OP插件实例
op = Dispatch("op.opsoft")

mouse_x = 280
mouse_y = 700

# 绑定窗口到后台模式
def bind_window():
    """
    绑定游戏窗口
    """
    hwnd = op.FindWindow("main_window", "Warhammer: Vermintide 2")
    print("找到窗体", hwnd)
    op.BindWindow(hwnd, "normal", "normal", "normal", 1)
    op.SetWindowState(hwnd, 1)
    time.sleep(2)

def click_image(image_path, threshold=0.9):
    """
    在指定区域查找图片并点击
    :param image_path: 图片路径
    :param threshold: 匹配阈值，默认为0.8
    """
    result, x, y = op.FindPic(0, 0, 1920, 1080, image_path, "203040", threshold, 0)
    if result != -1:
        print(f"找到指定图片，执行点击 ({x}, {y})")
        op.MoveTo(x, y)
        op.LeftClick()
        time.sleep(1.5)
    else:
        print(f"未找到指定图片: {image_path}")
    return result != -1  # 返回是否找到图片

# 混沌荒原
def key2():
    # 后退
    op.KeyDown(83)
    op.KeyDown(68)
    print("正在后退")
    time.sleep(1.5)
    op.KeyUp(83)
    op.KeyUp(68)

    # 打开任务
    op.KeyDown(79)
    print("正在打开任务")
    time.sleep(1)
    op.KeyUp(79)
    time.sleep(1.5)

    # 点击任务
    click_image("./pic/1.bmp")
    time.sleep(0.5)
    click_image("./pic/2.bmp")
    time.sleep(0.5)
    click_image("./pic/3.bmp")
    time.sleep(1)
    op.MoveTo(814, 653)
    op.LeftClick()
    time.sleep(0.7)

    # 退出任务
    op.KeyDown(27)
    print("正在退出任务")
    time.sleep(0.5)
    op.KeyUp(27)
    time.sleep(0.5)

    # 进入塔尔之角要塞
    op.KeyDown(69)
    print("正在进入塔尔之角要塞")
    time.sleep(2)
    op.KeyUp(69)
    time.sleep(7)

# 塔尔之角要塞
def key3():
    # 后退
    op.KeyDown(83)
    op.KeyDown(65)
    print("正在后退")
    time.sleep(1.5)
    op.KeyUp(83)
    op.KeyUp(65)

    # 打开任务
    op.KeyDown(79)
    print("正在打开任务")
    time.sleep(1)
    op.KeyUp(79)
    time.sleep(1)

    # 点击任务
    click_image("./pic/1.bmp")
    time.sleep(0.5)
    click_image("./pic/2.bmp")
    time.sleep(0.5)
    click_image("./pic/3.bmp")
    time.sleep(1)
    op.MoveTo(814, 653)
    op.LeftClick()
    time.sleep(0.7)

    # 退出任务
    op.KeyDown(27)
    print("正在退出任务")
    time.sleep(0.5)
    op.KeyUp(27)
    time.sleep(0.5)

    # 进入混沌荒原
    op.KeyDown(69)
    print("正在进入混沌荒原")
    time.sleep(2)
    op.KeyUp(69)
    time.sleep(7)

def main():
    bind_window()
    while True:
        key2()
        key3()

# 调用主函数
if __name__ == "__main__":
    main()
