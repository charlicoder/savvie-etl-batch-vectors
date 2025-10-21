# How to run from local

## Step 1

* Create .env file and Update following information

```bash
ENV=dev

AWS_REGION=XXXX

SOURCE_BUCKET=XXXX
DESTINATION_BUCKET=XXXX
```

## Step 2

```bash
$ python -m venv .venv
$ source .venv/bin/activate
(.venv)$ python main.py 

pip install -r requirements.txt
```

### Run using docker

```bash
docker build -t etl-vectors-s1 .
docker run --rm --name etl-vectors-s1-container etl-vectors-s1
docker run --rm --env-file .env etl-vectors-s1
```

## Step 3

Send an event to eventbridge:

```bash
make putevent
```
