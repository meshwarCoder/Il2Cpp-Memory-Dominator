import os
import sys
from dotenv import load_dotenv
import logging

load_dotenv()

def get_offsets():
    required_keys = [
        "FUNC_INIT_STUB", "PTR_CORE_FLAG", 
        "PTR_TIME_SCALE", "PTR_SYNC_CLOCK", "PTR_PHASE_VAR",
        "PTR_SYS_STATUS_1", "PTR_SYS_STATUS_2", "PTR_SYS_STATUS_3",
        "PTR_SYS_STATUS_4", "PTR_SYS_STATUS_5", "PTR_SYS_STATUS_6",
        "PTR_SYS_STATUS_7", "PTR_SYS_STATUS_8"
    ]
    missing = [key for key in required_keys if not os.getenv(key)]
    
    if missing:
        logging.error(f"Missing environment variables: {', '.join(missing)}")
        sys.exit(1)
        
    return {
        "setup": os.getenv("FUNC_INIT_STUB"),
        "autoplay": os.getenv("PTR_CORE_FLAG"),
        "scale": os.getenv("PTR_TIME_SCALE"),
        "time": os.getenv("PTR_SYNC_CLOCK"),
        "loop": os.getenv("PTR_PHASE_VAR"),
        "sys_1": os.getenv("PTR_SYS_STATUS_1"),
        "sys_2": os.getenv("PTR_SYS_STATUS_2"),
        "sys_3": os.getenv("PTR_SYS_STATUS_3"),
        "sys_4": os.getenv("PTR_SYS_STATUS_4"),
        "sys_5": os.getenv("PTR_SYS_STATUS_5"),
        "sys_6": os.getenv("PTR_SYS_STATUS_6"),
        "sys_7": os.getenv("PTR_SYS_STATUS_7"),
        "sys_8": os.getenv("PTR_SYS_STATUS_8")
    }
