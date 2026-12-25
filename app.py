from flask import Flask, request, jsonify
import lock_control  # 引入解鎖控制模組
import lcd_show
from RPLCD.i2c import CharLCD

app = Flask(__name__)
lcd = CharLCD(i2c_expander='PCF8574', address=0x27, port=1,
              cols=16, rows=2, dotsize=8)

def run_command(action, command):
    try:
        command()
    except Exception:
        app.logger.exception("Relay command failed")
        status = 500
    else:
        status = 200
    message = action + (" success" if status == 200 else " fail")
    try:
        lcd_show.show(lcd, message)
    except Exception:
        app.logger.exception("LCD update failed")
    return jsonify({"message": message}), status


@app.route('/unlock', methods=['POST'])
def unlock():
    return run_command("unlock", lock_control.unlock)


@app.route('/lock', methods=['POST'])
def lock():
    return run_command("lock", lock_control.lock)


def cleanup():
    """清理 GPIO 設置"""
    lock_control.cleanup()  # 清理 GPIO 設置

if __name__ == '__main__':
    try:
        app.run(host='0.0.0.0', port=5001)  # 讓樹梅派伺服器接受外部請求
    except KeyboardInterrupt:
        print("\n手動中止程式")
    finally:
        cleanup()
