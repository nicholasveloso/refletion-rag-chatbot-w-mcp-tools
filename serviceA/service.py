import json
import logging
from nameko.events import EventDispatcher, event_handler
from nameko.rpc import rpc
from time import sleep


logger = logging.getLogger()

class Service_A:
    name = "service_A"

    logger.info('Service A online')
    @rpc
    def method(self, payload):
        logger.info('received calling')
        for i in range(10):
            sleep(1)
            logger.info(f'Calculating...{i}')
        logger.info('Calculations done!')
        logger.info(payload)
        return json.dumps({
                'code':200,
                'source':self.name,
                'data':payload['payload'],
            })
