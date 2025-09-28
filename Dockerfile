FROM python:3.9-slim
WORKDIR /app
ADD . /app
RUN pip install --trusted-host pypi.python.org -r requirements.txt
EXPOSE 80
ENV Name World
CMD ["python", "app.py"]