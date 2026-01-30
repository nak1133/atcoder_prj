FROM python:3.11-slim

# 基本ツール
RUN apt-get update && apt-get install -y \
    git \
    curl \
    nodejs \
    npm \
    build-essential \
    && apt-get clean  && rm -rf /var/lib/apt/lists/*

# atcoder-cli
RUN npm install -g atcoder-cli

# online-judge-tools
RUN pip install online-judge-tools ruff

# 作業ディレクトリ
WORKDIR /workspace
