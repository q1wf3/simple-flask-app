from flask import Flask, Response
import logging
import os
import sys
import time

app = Flask(__name__)
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Время запуска приложения
start_time = time.time()

@app.route('/metrics')
def metrics():
    """Endpoint для метрик Prometheus"""
    metrics = []
    
    # Метрика доступности приложения
    metrics.append('# HELP app_available Application availability')
    metrics.append('# TYPE app_available gauge')
    metrics.append('app_available 1')
    
    # Метрика времени работы
    metrics.append('# HELP app_uptime Application uptime in seconds')
    metrics.append('# TYPE app_uptime gauge')
    metrics.append(f'app_uptime {int(time.time() - start_time)}')
    
    # Метрика версии
    metrics.append('# HELP app_info Application information')
    metrics.append('# TYPE app_info gauge')
    metrics.append('app_info{version="1.0"} 1')
    
    return Response('\n'.join(metrics), mimetype='text/plain')

@app.route('/')
def home():
    logger.info("Главная страница запрошена")
    return "Привет от Flask-приложения!<br>Всё работает ✅</br>"

@app.route('/crash')
def crash():
    logger.error("Вызван сбой! Контейнер будет остановлен.")
    sys.exit(1)

@app.route('/health')
def health():
    return {"status": "OK"}, 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)