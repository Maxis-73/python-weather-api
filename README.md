# python-weather-api

Weather API built with FastAPI and Redis for caching, project from [Roadmap.sh](https://roadmap.sh/projects/weather-api-wrapper-service).

## Requirements

- Python 3.10+
- Redis

## Instalación

1. Clone the repository and enter the directory:

```bash
cd weather-api
```

2. Create a virtual environment:

```bash
python -m venv venv
```

3. Activate the virtual environment:

```bash
# In my case, I use this command
source venv/bin/activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuración

We create the .env file where we must write the necessary credentials: [Weather API](https://www.visualcrossing.com/weather-api/), for caching, use [Redis Cloud](https://cloud.redis.io/).

```env
WEATHER_API_KEY=your_api_key
REDIS_HOST=your_redis_host
REDIS_PORT=your_redis_port
REDIS_USERNAME=your_redis_username
REDIS_PASSWORD=your_redis_password
```

## Ejecutar el proyecto

We start the project with this command:

```bash
fastapi dev
```

The API will be available in: `http://127.0.0.1:8000`
