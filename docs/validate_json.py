
import sys, json
from jsonschema import validate, Draft202012Validator

schema_path, data_path = sys.argv[1], sys.argv[2]
schema = json.load(open(schema_path))
data = json.load(open(data_path))
Draft202012Validator.check_schema(schema)
validate(instance=data, schema=schema)
print("OK:", data_path, "matches", schema_path)
