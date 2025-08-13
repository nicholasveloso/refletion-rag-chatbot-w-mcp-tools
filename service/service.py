import json
import logging
from nameko.web.handlers import http
from time import sleep
from nameko.rpc import rpc, RpcProxy
from nameko.rpc import UnknownService
from nameko.events import EventDispatcher, event_handler

from serviceA.service import Service_A

logger = logging.getLogger()

class HttpService:
    name = "http_service"
    dispatcher = EventDispatcher()
    service_A:Service_A = RpcProxy('service_A')

    @http('GET', '/')
    def health_check(self, request):
        sleep(2)
        return json.dumps('Hello World!')

    @http('GET', '/get/<int:value>')
    def get_method(self, request, value):
        return json.dumps({'value': value})

    @http('POST', '/post')
    def do_post(self, request):
        return u"received: {}".format(request.get_data(as_text=True))

    @http('GET,PUT,POST,DELETE', '/serviceA')
    def get_service_A(self, request):
        logger.info('call to service_A')
        self.service_A.method({'payload':'test'})
        return 200, 'Service A called'

    @http('GET,PUT,POST,DELETE', '/serviceB')
    def get_service_B(self, request):
        logger.info('call to service_B')
        return 200, 'Service B called'
    
    @event_handler('service_A','http_service_callback')
    def handle_service_callback(self, payload):
        logger.info('results are done somewhere')
        logger.info(payload)
