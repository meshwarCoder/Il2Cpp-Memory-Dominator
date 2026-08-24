import os
import sys
from dotenv import load_dotenv
import logging

load_dotenv()

def get_offsets():
    required_keys = [
        "FUNC_INIT_STUB", "PTR_CORE_FLAG", 
        "PTR_TIME_SCALE", "PTR_SYNC_CLOCK", "PTR_PHASE_VAR"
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
        "loop": os.getenv("PTR_PHASE_VAR")
    }
