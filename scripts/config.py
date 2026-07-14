import os
import yaml


def load_config():
    root_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(root_dir, "config.yaml")
    with open(path) as f:
        return yaml.safe_load(f)
