import asyncio
import os
import threading

import uvicorn

from app.server import init_queue
from config.config import config


if __name__ == "__main__":
    # Expose the environment so it can be passed in as a runtime parameter.
    os.environ["ENV"] = config.ENV
    os.environ["DEBUG"] = str(config.ENV != "production")

    # Thread 1: FastAPI HTTP server
    t1 = threading.Thread(
        target=uvicorn.run,
        args=("app.server:app",),
        kwargs={
            "host": config.APP_HOST,
            "port": config.APP_PORT,
            "timeout_keep_alive": config.MICROSERVICE_CLIENT_TIMEOUT,
        },
    )

    # Thread 2: RabbitMQ consumer
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    t2 = threading.Thread(target=loop.run_until_complete, args=(init_queue(),))

    t1.start()
    t2.start()
    t1.join()
    t2.join()
