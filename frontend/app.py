import re
import json

# Input and output file paths
input_file = r"frontend\q-multi-cursor-json.txt"
output_file = "q-multi-cursor-json.json"

with open(input_file, "r", encoding="utf-8") as f:
    text = f.read()

# Replace key:value with "key": "value"
# Regex ensures we catch alphanumeric/underscore keys and values
converted = re.sub(
    r'(\w+)\s*:\s*([\w\d]+)', 
    r'"\1": "\2"', 
    text
)

# Ensure the result is valid JSON
parsed = json.loads(converted)

# Write to JSON file (pretty printed)
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(parsed, f, indent=4)

print(f"✅ Converted JSON written to {output_file}")
