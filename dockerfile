FROM python:3.9-slim

RUN pip install uv

WORKDIR /app

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev

EXPOSE 8080

COPY . .

CMD [ "uv", "run", "main.py" ]
