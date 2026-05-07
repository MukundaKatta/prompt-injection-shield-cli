FROM python:3.12-slim
LABEL org.opencontainers.image.source="https://github.com/MukundaKatta/prompt-injection-shield-cli"
LABEL org.opencontainers.image.description="CLI for scanning text for prompt-injection patterns"
LABEL org.opencontainers.image.licenses="MIT"
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir .
ENTRYPOINT ["pis-scan"]
