"""
CosyVoice 模型下载脚本
支持使用 ModelScope 或 HuggingFace 下载预训练模型
"""

import os
import sys


def download_with_modelscope():
    """
    使用 ModelScope SDK 下载模型（国内用户推荐）
    """
    try:
        from modelscope import snapshot_download

        print("=" * 60)
        print("开始使用 ModelScope 下载 CosyVoice 模型...")
        print("=" * 60)

        # 下载 Fun-CosyVoice3-0.5B（最新版本，推荐）
        print("\n[1/6] 下载 Fun-CosyVoice3-0.5B...")
        snapshot_download('FunAudioLLM/Fun-CosyVoice3-0.5B-2512',
                         local_dir='pretrained_models/Fun-CosyVoice3-0.5B')
        print("✓ Fun-CosyVoice3-0.5B 下载完成")

        # 下载 CosyVoice2-0.5B
        print("\n[2/6] 下载 CosyVoice2-0.5B...")
        snapshot_download('iic/CosyVoice2-0.5B',
                         local_dir='pretrained_models/CosyVoice2-0.5B')
        print("✓ CosyVoice2-0.5B 下载完成")

        # 下载 CosyVoice-300M
        print("\n[3/6] 下载 CosyVoice-300M...")
        snapshot_download('iic/CosyVoice-300M',
                         local_dir='pretrained_models/CosyVoice-300M')
        print("✓ CosyVoice-300M 下载完成")

        # 下载 CosyVoice-300M-SFT
        print("\n[4/6] 下载 CosyVoice-300M-SFT...")
        snapshot_download('iic/CosyVoice-300M-SFT',
                         local_dir='pretrained_models/CosyVoice-300M-SFT')
        print("✓ CosyVoice-300M-SFT 下载完成")

        # 下载 CosyVoice-300M-Instruct
        print("\n[5/6] 下载 CosyVoice-300M-Instruct...")
        snapshot_download('iic/CosyVoice-300M-Instruct',
                         local_dir='pretrained_models/CosyVoice-300M-Instruct')
        print("✓ CosyVoice-300M-Instruct 下载完成")

        # 下载 CosyVoice-ttsfrd
        print("\n[6/6] 下载 CosyVoice-ttsfrd...")
        snapshot_download('iic/CosyVoice-ttsfrd',
                         local_dir='pretrained_models/CosyVoice-ttsfrd')
        print("✓ CosyVoice-ttsfrd 下载完成")

        print("\n" + "=" * 60)
        print("所有模型下载完成！")
        print("=" * 60)

        return True

    except ImportError:
        print("错误：未安装 modelscope 库")
        print("请运行: pip install modelscope")
        return False
    except Exception as e:
        print(f"下载失败: {str(e)}")
        return False


def download_with_huggingface():
    """
    使用 HuggingFace SDK 下载模型（海外用户推荐）
    """
    try:
        from huggingface_hub import snapshot_download

        print("=" * 60)
        print("开始使用 HuggingFace 下载 CosyVoice 模型...")
        print("=" * 60)

        # 下载 Fun-CosyVoice3-0.5B
        print("\n[1/6] 下载 Fun-CosyVoice3-0.5B...")
        snapshot_download('FunAudioLLM/Fun-CosyVoice3-0.5B-2512',
                         local_dir='pretrained_models/Fun-CosyVoice3-0.5B')
        print("✓ Fun-CosyVoice3-0.5B 下载完成")

        # 下载 CosyVoice2-0.5B
        print("\n[2/6] 下载 CosyVoice2-0.5B...")
        snapshot_download('FunAudioLLM/CosyVoice2-0.5B',
                         local_dir='pretrained_models/CosyVoice2-0.5B')
        print("✓ CosyVoice2-0.5B 下载完成")

        # 下载 CosyVoice-300M
        print("\n[3/6] 下载 CosyVoice-300M...")
        snapshot_download('FunAudioLLM/CosyVoice-300M',
                         local_dir='pretrained_models/CosyVoice-300M')
        print("✓ CosyVoice-300M 下载完成")

        # 下载 CosyVoice-300M-SFT
        print("\n[4/6] 下载 CosyVoice-300M-SFT...")
        snapshot_download('FunAudioLLM/CosyVoice-300M-SFT',
                         local_dir='pretrained_models/CosyVoice-300M-SFT')
        print("✓ CosyVoice-300M-SFT 下载完成")

        # 下载 CosyVoice-300M-Instruct
        print("\n[5/6] 下载 CosyVoice-300M-Instruct...")
        snapshot_download('FunAudioLLM/CosyVoice-300M-Instruct',
                         local_dir='pretrained_models/CosyVoice-300M-Instruct')
        print("✓ CosyVoice-300M-Instruct 下载完成")

        # 下载 CosyVoice-ttsfrd
        print("\n[6/6] 下载 CosyVoice-ttsfrd...")
        snapshot_download('FunAudioLLM/CosyVoice-ttsfrd',
                         local_dir='pretrained_models/CosyVoice-ttsfrd')
        print("✓ CosyVoice-ttsfrd 下载完成")

        print("\n" + "=" * 60)
        print("所有模型下载完成！")
        print("=" * 60)

        return True

    except ImportError:
        print("错误：未安装 huggingface_hub 库")
        print("请运行: pip install huggingface_hub")
        return False
    except Exception as e:
        print(f"下载失败: {str(e)}")
        return False


def download_minimal():
    """
    仅下载推荐的最小模型集合
    """
    try:
        from modelscope import snapshot_download

        print("=" * 60)
        print("开始下载推荐的最小模型集合...")
        print("=" * 60)

        # 仅下载 Fun-CosyVoice3-0.5B（最新版本，性能最好）
        print("\n[1/1] 下载 Fun-CosyVoice3-0.5B...")
        snapshot_download('FunAudioLLM/Fun-CosyVoice3-0.5B-2512',
                         local_dir='pretrained_models/Fun-CosyVoice3-0.5B')
        print("✓ Fun-CosyVoice3-0.5B 下载完成")

        print("\n" + "=" * 60)
        print("推荐模型下载完成！")
        print("提示：如需使用其他功能，请下载完整模型集合")
        print("=" * 60)

        return True

    except Exception as e:
        print(f"下载失败: {str(e)}")
        return False


def main():
    """
    主函数：提供交互式下载选项
    """
    print("\n" + "=" * 60)
    print("CosyVoice 模型下载工具")
    print("=" * 60)

    print("\n请选择下载方式：")
    print("1. 使用 ModelScope 下载所有模型（国内推荐）")
    print("2. 使用 HuggingFace 下载所有模型（海外推荐）")
    print("3. 仅下载推荐模型（Fun-CosyVoice3-0.5B）")
    print("4. 退出")

    choice = input("\n请输入选项 (1-4): ").strip()

    if choice == '1':
        success = download_with_modelscope()
    elif choice == '2':
        success = download_with_huggingface()
    elif choice == '3':
        success = download_minimal()
    elif choice == '4':
        print("退出下载程序")
        return
    else:
        print("无效选项")
        return

    if success:
        print("\n✓ 模型下载成功！")
        print("\n下一步：")
        print("  - 运行示例: python example.py")
        print("  - 启动 Web 界面: python webui.py --port 50000 --model_dir pretrained_models/Fun-CosyVoice3-0.5B")
    else:
        print("\n✗ 模型下载失败，请检查网络连接或重试")


if __name__ == '__main__':
    main()
