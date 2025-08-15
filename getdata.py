import os
import json
import time
from requests import get
from pprint import pprint
from configs import consumer_key as c_key
from configs import consumer_secret as c_secret
from configs import stream_url
from auth import BearerTokenAuth
from rules import setup_rules

def stream_connect(auth):
  response = get(stream_url, auth=auth, stream=True)
  for response_line in response.iter_lines():
    if response_line:
      pprint(json.loads(response_line))

bearer_token = BearerTokenAuth(c_key, c_secret)
setup_rules(bearer_token)

# Listen to the stream.
# This reconnection logic will attempt to reconnect when a disconnection is detected.
# To avoid rate limites, this logic implements exponential backoff, so the wait time
# will increase if the client cannot reconnect to the stream.
timeout = 0
while True:
  stream_connect(bearer_token)
  time.sleep(2 ** timeout)
  timeout += 1
