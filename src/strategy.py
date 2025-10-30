from rqalpha.apis import *

def init(context):
    logger.info("Stategy starting...")

def before_trading(context):
    logger.info("Before_trading")

def handle_bar(context, bar_dict):
    logger.info("Handle_bar")
    print(bar_dict)


