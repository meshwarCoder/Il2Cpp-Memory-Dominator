import frida
import time
import sys
import threading
import logging
from .config import get_offsets
import os

logging.basicConfig(level=logging.INFO, format='%(asctime)s [%(levelname)s] %(message)s', datefmt='%H:%M:%S')
logger = logging.getLogger("Dominator")

class Il2CppDominator:
    def __init__(self, target_app):
        self.target_app = target_app
        self.offsets = get_offsets()
        self.game_time = 0.0
        self.current_loop = 0
        self.current_scale = 1.0

    def get_script_content(self):
        script_path = os.path.join(os.path.dirname(__file__), 'payload', 'hook.js')
        with open(script_path, 'r', encoding='utf-8') as f:
            code = f.read()
        code = code.replace("'__FUNC_INIT_STUB__'", self.offsets['setup'])
        code = code.replace("'__PTR_CORE_FLAG__'", self.offsets['autoplay'])
        code = code.replace("'__PTR_TIME_SCALE__'", self.offsets['scale'])
        code = code.replace("'__PTR_SYNC_CLOCK__'", self.offsets['time'])
        code = code.replace("'__PTR_PHASE_VAR__'", self.offsets['loop'])
        
        # Obfuscated System & VIP Status Replacements
        code = code.replace("'__PTR_SYS_STATUS_1__'", self.offsets['sys_1'])
        code = code.replace("'__PTR_SYS_STATUS_2__'", self.offsets['sys_2'])
        code = code.replace("'__PTR_SYS_STATUS_3__'", self.offsets['sys_3'])
        code = code.replace("'__PTR_SYS_STATUS_4__'", self.offsets['sys_4'])
        code = code.replace("'__PTR_SYS_STATUS_5__'", self.offsets['sys_5'])
        code = code.replace("'__PTR_SYS_STATUS_6__'", self.offsets['sys_6'])
        code = code.replace("'__PTR_SYS_STATUS_7__'", self.offsets['sys_7'])
        code = code.replace("'__PTR_SYS_STATUS_8__'", self.offsets['sys_8'])
        return code

    def on_message(self, message, data):
        if message['type'] == 'send':
            payload = message['payload']
            if payload['type'] == 'beatmap':
                logger.info(f"Beatmap loaded. Notes: {len(payload['data'])}")
                logger.warning("GOD MODE ENGAGED. Memory execution overwritten.")
            elif payload['type'] == 'pulse':
                new_loop = payload['loop']
                self.current_scale = payload['scale']
                self.game_time = payload['time']
                if new_loop > self.current_loop:
                    self.current_loop = new_loop
                    logger.critical(f"PHASE SHIFT: Endless Loop {new_loop} | Speed {self.current_scale}x")

    def monitor(self):
        last_print = 0
        while True:
            if self.game_time > 0.05 and time.time() - last_print > 0.5:
                logger.info(f"Telemetry -> Time: {self.game_time:.2f}s | Speed: {self.current_scale:.2f}x | Loop: {self.current_loop}")
                last_print = time.time()
            time.sleep(0.1)

    def start(self):
        try:
            device = frida.get_usb_device()
            logger.info(f"Spawning {self.target_app}...")
            pid = device.spawn([self.target_app])
            session = device.attach(pid)
            
            script = session.create_script(self.get_script_content())
            script.on('message', self.on_message)
            script.load()
            device.resume(pid)
            
            threading.Thread(target=self.monitor, daemon=True).start()
            while True: time.sleep(1)
        except Exception as e:
            logger.error(f"Error: {e}")
            sys.exit(1)
