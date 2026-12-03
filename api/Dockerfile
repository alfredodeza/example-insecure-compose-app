FROM python:3.12.12-slim@sha256:f3fa41d74a768c2fce8016b98c191ae8c1bacd8f1152870a3f9f87d350920b7c

WORKDIR /app
ENV UV_PYTHON_DOWNLOADS=never UV_NO_CACHE=1

# uv installs the exact package versions written in uv.lock.
RUN pip install --no-cache-dir uv==0.13.12
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY app.py ./
USER 10001
ENV HOST=0.0.0.0 PORT=8000
EXPOSE 8000
CMD [".venv/bin/python", "app.py"]
