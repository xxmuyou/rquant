from rqalpha import run_file
import os
from pathlib import Path

current_dir = Path(__file__).parent

config = {
  "base": {
    "start_date": "2016-06-01",
    "end_date": "2016-12-01",
    "benchmark": "000300.XSHG",
    "frequency": "1d",
    "accounts": {
      "stock": 100000
    }
  },
  "extra": {
    "log_level": "verbose",
  },
  "mod": {
    "sys_analyser": {
      "enabled": True,
      "plot": True,
      'plot_save_file': f"{current_dir}/example_plot.png",
    }
  }
}

strategy_file_path = f"{current_dir}/hold_and_run.py"

run_file(strategy_file_path, config)