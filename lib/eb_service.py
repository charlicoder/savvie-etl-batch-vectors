import boto3
import os
import datetime


# NOTE: Class currently NOT used in the project
class EBService:

    def __init__(self, conf):
        self.conf = conf
        self.eb_bus_name = ""
        self.eb_rule_source = ""

        if not os.getenv("EB_BUS_NAME"):
            raise ValueError("EB_BUS_NAME is not set in the environment variables")
            exit()

        if not os.getenv("EB_RULE_SOURCE"):
            raise ValueError("EB_RULE_SOURCE is not set in the environment variables")
            exit()

        self.eb_bus_name = os.getenv("EB_BUS_NAME")
        self.eb_rule_source = os.getenv("EB_RULE_SOURCE")

        # check if we're running in a local environment
        if self.conf.get("is_local_env"):
            if not os.getenv("AWS_PROFILE"):
                raise ValueError("AWS_PROFILE is not set in the environment variables")
                exit()
            session = boto3.Session(profile_name=os.getenv("AWS_PROFILE"))
            self.eb_client = session.client("events")
        else:
            session = boto3.Session()
            self.eb_client = session.client("events")

    def send_event(self):
        entry = {
            "Source": self.eb_rule_source,
            "DetailType": "message",
            "Detail": "{}",
            "EventBusName": self.eb_bus_name,
        }

        try:
            response = self.eb_client.put_events(Entries=[entry])
            print(f"Event sent to EventBridge: {response['Entries'][0]['EventId']}")
        except Exception as e:
            print(f"Error putting event: {e}")
            raise e
