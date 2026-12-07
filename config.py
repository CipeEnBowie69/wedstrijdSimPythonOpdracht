import os
from environs import Env

PROJECT_MAP = os.path.dirname(os.path.abspath(__file__))

env = Env()
env.read_env(os.path.join(PROJECT_MAP, ".env"))

DB_PATH = os.path.join(PROJECT_MAP, env.str("DB_PATH"))

