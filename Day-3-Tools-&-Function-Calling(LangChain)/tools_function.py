from langchain.tools import tool
import datetime

@tool
def get_server_time():
    """return current server time"""
    return str(datetime.datetime.now())
