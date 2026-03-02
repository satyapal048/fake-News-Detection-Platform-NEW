print("1")
import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), 'server'))

print("Starting to load imports...")
import flask
print("Loaded flask")
from flask_cors import CORS
print("Loaded CORS")
from newsapi import NewsApiClient
print("Loaded newsapi")
from datetime import datetime, timedelta
print("Loaded datetime")
import requests
print("Loaded requests")
import json
print("Loaded json")
import re
print("Loaded re")
import torch
print("Loaded torch")
from transformers import AutoTokenizer, AutoModelForSequenceClassification
print("Loaded transformers")
from bs4 import BeautifulSoup
print("Loaded bs4")
import numpy as np
print("Loaded numpy")
import os
print("Loaded os")
from gemini_helper import analyze_content_with_gemini
print("Loaded gemini_helper")
import concurrent.futures
print("Loaded concurrent.futures")
from functools import lru_cache
print("Loaded functools")
import threading
print("Loaded threading")
import time
print("Loaded time")

print("All imports successful!")
