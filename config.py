import os
from environs import Env

PROJECT_DIR = os.path.dirname(os.path.abspath(__file__))

env = Env()
env.read_env(os.path.join(PROJECT_DIR, ".env"))

DB_PATH = os.path.join(PROJECT_DIR, env.str("DB_PATH"))

