import os
from dotenv import load_dotenv


class Config:

    is_local_env = False
    delete_source_file = False
    max_workers = 5
    tmp_dir = './tmp'


    # the envronment variables and the default configuration values will be merged and compose the final configuration
    # with the exception of the override_conf; a dictionary of key-value pairs that will override the default configuration
    def __init__(self, override_conf=None):
        self.conf = {}
        self.conf['tmp_dir'] = Config.tmp_dir
        self.conf["is_local_env"] = Config.is_local_env
        self.conf["delete_source_file"] = Config.delete_source_file
        self.conf["max_workers"] = Config.max_workers
        self._load_env_vars()

    # test and set required environment variables
    def _load_env_vars(self):

        # We're using the .env file to test locally expecting that the ENV_STAGE environment
        # variable is then not set.
        if not "ENV_STAGE" in os.environ:
            self.conf["is_local_env"] = True

            # Load the .env file if we're running local script, else the environment variables are
            # loaded when running docker locally with `--env-file .env`. Therefore, we don't need to
            # call load_dotenv() when running docker locally, but haven't sorted out how to test for
            # that condition yet.
            print("Running in local environment")
            load_dotenv()
            self.conf["aws_access_key_id"] = os.getenv("AWS_PUBLIC_KEY")
            self.conf["aws_secret_access_key"] = os.getenv("AWS_SECRET_KEY")
            self.conf["aws_profile"] = os.getenv("AWS_PROFILE")

        else:
            self.conf["delete_source_file"] = True

        if not os.getenv("AWS_REGION"):
            raise ValueError("AWS_REGION variable is not set")
        if not os.getenv("SOURCE_BUCKET"):
            raise ValueError("SOURCE_BUCKET variable is not set")
        if not os.getenv("DESTINATION_BUCKET"):
            raise ValueError("DESTINATION_BUCKET variable is not set")

        self.conf.update(
            dict(
                aws_region=os.getenv("AWS_REGION"),
                source_bucket=os.getenv("SOURCE_BUCKET"),
                dest_bucket=os.getenv("DESTINATION_BUCKET"),
            )
        )

    def get(self, key):
        return self.conf[key] if key in self.conf else None

    def get_conf(self):
        ret = {}
        sorted_keys = sorted(self.conf.keys())
        for key in sorted_keys:
            ret[key] = self.conf[key]
        return ret
