import json
from pathlib import Path
def validate_contract():
 c=json.loads((Path(__file__).resolve().parents[1]/'proof-data/field-content-contract.json').read_text())
 assert c['automatic_publication'] is False and c['publisher_status']=='PAUSED' and c['private_drafts_are_not_public_exports'] is True
 return c
