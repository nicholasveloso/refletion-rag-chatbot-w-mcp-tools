export AMQP_URI=amqp://guest:guest@localhost:5672
echo "nameko service in debug mode. please connect to port 5678 to start service"
GEVENT_SUPPORT=True python3 -m debugpy --listen 5678 --wait-for-client run_nameko.py run --config config.yaml $@