import requests #lib to access htmls
from bs4 import beautifulsoup #lib to make scrapers
import io #lib to allow to storage data and work with stream 
import zipfile #lib to work with zip files
import pandas as pd #lib for data analises (big data)

#website that has the database for Australian Power Grid
AEMO_database = "https://www.nemweb.com.au/REPORTS/CURRENT/DispatchIS_Reports/""

#def to get the last file on the previous URL
def get_lastest_file_url():
    #asking the server for the page content
    response = requests.get(AEMO_database)

    #
