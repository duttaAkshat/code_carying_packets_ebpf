FROM python:3.11-alpine
WORKDIR /opt
COPY server.py client.py /opt/
CMD ["python3","/opt/server.py"]
