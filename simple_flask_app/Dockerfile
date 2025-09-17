# base image
FROM python:3.9

# working directory
WORKDIR /app

# copy cmd
COPY . /app

# run cmd
RUN pip install --no-cache-dir -r requirements.txt

# port
EXPOSE 5000

# command
CMD ["python", "./app.py"]