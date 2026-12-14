FROM python:3.15.3-slim@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d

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
