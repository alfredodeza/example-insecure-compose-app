FROM python:3.15.2-slim@sha256:08a4c22c92b79ec821a7ad49768480039ee5b7accac3955228e75366e30abc8e

WORKDIR /app
ENV UV_PYTHON_DOWNLOADS=never UV_NO_CACHE=1

# curl, to check the API from inside its container while debugging.
RUN apt-get update && apt-get install -y curl

# uv installs the exact package versions written in uv.lock.
RUN pip install --no-cache-dir uv==0.13.12
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY app.py ./
USER 10001
ENV HOST=0.0.0.0 PORT=8000
EXPOSE 8000
CMD [".venv/bin/python", "app.py"]
