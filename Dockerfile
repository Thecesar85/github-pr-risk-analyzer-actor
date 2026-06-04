FROM apify/actor-python:3.11

WORKDIR /app

COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY src ./src
COPY tools /app/tools
COPY .toolchains /app/.toolchains

CMD ["python", "-m", "src.main"]
