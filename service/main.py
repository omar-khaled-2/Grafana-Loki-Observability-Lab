import logging
import time
import random
import sys
import json
import threading


# Configure logging
logger = logging.getLogger("service")
logger.setLevel(logging.DEBUG)

handler = logging.StreamHandler(sys.stdout)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)


def generate_log_loop():
    while True:
        actions = ["login", "logout", "purchase", "view_item", "add_to_cart"]
        users = ["alice", "bob", "charlie", "dave"]
        
        action = random.choice(actions)
        user = random.choice(users)
        
        log_data = {
            "user": user,
            "action": action,
            "amount": random.randint(10, 1000) if action == "purchase" else 0
        }
        
        level = random.choice(["info", "warning", "error", "debug"])

        
        if level == "info":
            logger.info(f"User action: {json.dumps(log_data)}")
        elif level == "warning":
            logger.warning(f"High latency detected for {user}")
        elif level == "error":
            logger.error(f"Transaction failed for {user}: Connection timeout")
        elif level == "debug":
            logger.debug(f"Debugging {action} for {user}")
            
        time.sleep(random.uniform(0.5, 2.0))


if __name__ == "__main__":
    generate_log_loop()
