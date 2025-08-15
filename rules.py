from requests import get, post
from configs import rules_url

define_rules = [
  # { 'value': 'bounding_box: [77.078676 28.619001 77.095499 28.628042]' },
  # { 'value': 'place: Ahmedabad' }
  { 'value': 'place_country: IN' }
]

def get_all_rules(auth):
  response = get(rules_url, auth=auth)
  if response.status_code != 200:
    raise Exception(f"Cannot get rules (HTTP %d): %s" % (response.status_code, response.text))
  return response.json()

def delete_all_rules(rules, auth):
  if rules is None or 'data' not in rules:
    return None
  ids = list(map(lambda rule: rule['id'], rules['data']))
  payload = {
    'delete': {
      'ids': ids
    }
  }
  response = post(rules_url, auth=auth, json=payload)
  if response.status_code != 200:
    raise Exception(f"Cannot delete rules (HTTP %d): %s" % (response.status_code, response.text))

def set_rules(rules, auth):
  if rules is None:
    return
  payload = {
    'add': rules
  }
  response = post(rules_url, auth=auth, json=payload)
  if response.status_code != 201:
    raise Exception(f"Cannot create rules (HTTP %d): %s" % (response.status_code, response.text))

def setup_rules(auth):
  set_rules(define_rules, auth)
  # current_rules = get_all_rules(auth)
  # delete_all_rules(current_rules, auth)
