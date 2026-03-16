FROM node:20-slim
RUN npm install -g codex
RUN apt-get update && apt-get install -y python3 python3-pip
RUN pip3 install schedule --break-system-packages

WORKDIR /app
COPY agent.py .

CMD ["python3", "agent.py"]
