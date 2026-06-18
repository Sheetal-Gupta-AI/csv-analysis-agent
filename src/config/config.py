from pathlib import Path
import yaml

_CONFIG = None


def load_config():

    global _CONFIG

    if _CONFIG is None:

        config_file = (
                Path(__file__)
                .parent.parent.parent
                / "configs"
                / "config.yaml"
        )

        with open(config_file, "r") as f:
            _CONFIG = yaml.safe_load(f)

    return _CONFIG