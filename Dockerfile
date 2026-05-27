FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /code

# system deps
RUN apt-get update && apt-get install -y --no-install-recommends gcc libpq-dev && rm -rf /var/lib/apt/lists/*

# install pip requirements
COPY requirements.txt /code/requirements.txt
RUN pip install --upgrade pip && pip install --no-cache-dir -r /code/requirements.txt

# copy project
COPY . /code

EXPOSE 8000

RUN chmod +x /code/entrypoint.sh

CMD ["/code/entrypoint.sh"]