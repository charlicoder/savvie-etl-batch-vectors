include .env

build:
	sam build

deployd:
	@sam build && sam deploy --config-env develop

deploys:
	@sam build && sam deploy --config-env staging

deployp:
	@sam build && sam deploy --config-env production

deleted:
	aws cloudformation delete-stack --stack-name etl-vectors-s1 --profile savviedev

puteventd:
	aws events put-events --entries file://events/event.json --profile savviedev

putevents:
	aws events put-events --entries file://events/event.json --profile savviestage

puteventp:
	aws events put-events --entries file://events/event.json --profile savvieprod

val:
	sam validate --lint

logs:
	sam logs --stack-name $(STACK_NAME) --tail --profile $savviedev

pushdockerd:
	aws ecr get-login-password --region us-east-1 --profile savviedev | docker login --username AWS --password-stdin 983546928109.dkr.ecr.us-east-1.amazonaws.com && \
  docker build -t etl-vectors-s1 . && \
  docker tag etl-vectors-s1:latest 983546928109.dkr.ecr.us-east-1.amazonaws.com/etl-vectors-s1:latest && \
  docker push 983546928109.dkr.ecr.us-east-1.amazonaws.com/etl-vectors-s1:latest

pushdockers:
	aws ecr get-login-password --region us-east-1 --profile savviestage | docker login --username AWS --password-stdin 207993557061.dkr.ecr.us-east-1.amazonaws.com && \
  docker build -t etl-vectors-s1 . && \
  docker tag etl-vectors-s1:latest 207993557061.dkr.ecr.us-east-1.amazonaws.com/etl-vectors-s1:latest && \
  docker push 207993557061.dkr.ecr.us-east-1.amazonaws.com/etl-vectors-s1:latest

pushdockerp:
	aws ecr get-login-password --region us-east-1 --profile savvieprod | docker login --username AWS --password-stdin 462644898121.dkr.ecr.us-east-1.amazonaws.com && \
  docker build -t etl-vectors-s1 . && \
  docker tag etl-vectors-s1:latest 462644898121.dkr.ecr.us-east-1.amazonaws.com/etl-vectors-s1:latest && \
  docker push 462644898121.dkr.ecr.us-east-1.amazonaws.com/etl-vectors-s1:latest