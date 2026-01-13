import pyttsx3
import pyjokes


def init_voice_engine():
    """初始化语音引擎，设置基础参数"""
    # 创建语音引擎对象
    engine = pyttsx3.init()
    # 设置语速（范围：0-200，默认200）
    engine.setProperty('rate', 150)
    # 设置音量（范围：0.0-1.0）
    engine.setProperty('volume', 1.0)
    return engine


def get_random_joke():
    """获取随机英文笑话"""
    # 获取随机笑话（可选语言：en, de, es, gl, eu）
    joke = pyjokes.get_joke(language='en', category='all')
    return joke


def tell_joke_with_voice():
    """主函数：获取笑话并语音朗读"""
    try:
        # 初始化语音引擎
        engine = init_voice_engine()
        print("🎤 准备讲笑话啦...\n")

        # 获取随机笑话
        joke = get_random_joke()
        print(f"📝 笑话内容：{joke}\n")

        # 语音朗读笑话
        engine.say("Here's a funny joke for you:")
        engine.say(joke)
        engine.runAndWait()  # 等待朗读完成

        print("😂 笑话讲完啦！按回车再听一个，输入 q 退出～")
    except Exception as e:
        print(f"❌ 出错了：{e}")
        print("提示：如果是语音问题，检查是否安装了对应系统的语音驱动")


if __name__ == "__main__":
    print("===== 语音笑话机 =====")
    while True:
        tell_joke_with_voice()
        user_input = input("\n").strip()
        if user_input.lower() == 'q':
            print("👋 拜拜～")
            break