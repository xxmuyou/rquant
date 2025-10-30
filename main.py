from rqalpha import run_file
from dataclasses import dataclass

@dataclass
class Config:
    start_date: str = "2016-06-01"
    end_date: str = "2016-06-02"
    strategy_file_dir: str = "src"
    strategy_file_name: str = "strategy.py"
    meta_prefix: str = "plot_"


config = {
  "base": {
    "start_date": Config.start_date,
    "end_date": Config.end_date,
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
      'plot_save_file': f"{Config.strategy_file_dir}/{Config.meta_prefix}result.png",
    },
    "sys_accounts": {
        # 是否开启股票 T+1 限制
        "stock_t1": True,
        "validate_stock_position": True,

    },
    "sys_risk": {
        # 开启对限价单价格合法性的检查
        "validate_price": True,
        # 开启对标的可交易情况对检查
        "validate_is_trading": True,
        # 开启对可用资金是否足够满足下单要求的检查
        "validate_cash": True,
        # 开启对存在自成交风险的检查
        "validate_self_trade": False,
    },
    "sys_simulation": {
        # 开启对于处于涨跌停状态的证券的撮合限制
        "price_limit": True,
        # 开启对于对手盘无流动性的证券的撮合限制（仅在 tick 回测下生效）
        "liquidity_limit": False,
        # 开启成交量限制
        #   开启该限制意味着每个 bar 的累计成交量将不会超过该时间段内市场上总成交量的一定比值（volume_percent）
        #   开启该限制意味着每个 tick 的累计成交量将不会超过当前tick与上一个tick的市场总成交量之差的一定比值
        "volume_limit": True,
        # 每个 bar/tick 可成交数量占市场总成交量的比值，在 volume_limit 开启时生效
        "volume_percent": 0.25,
        #    滑点模型类需继承自 rqalpha.mod.rqalpha_mod_sys_simulation.slippage.BaseSlippage
        "slippage_model": "PriceRatioSlippage",
        # 设置滑点值，对于 PriceRatioSlippage 表示价格的比例，对于 TickSizeSlippage 表示跳的数量
        "slippage": 0,
        # 开启对于当前 bar 无成交量的标的的撮合限制（仅在日和分钟回测下生效）
        "inactive_limit": True,
    },
  }
}

def main():
    strategy_file_path = f"{Config.strategy_file_dir}/{Config.strategy_file_name}"
    run_file(strategy_file_path, config)


if __name__ == "__main__":
    main()
