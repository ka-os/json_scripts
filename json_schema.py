#!/usr/bin/env python3
import json
import sys

def infer_schema(value, indent=0):
    spaces = "  " * indent
    
    if value is None:
        return "null"
    elif isinstance(value, bool):
        return "boolean"
    elif isinstance(value, int):
        return "number (integer)"
    elif isinstance(value, float):
        return "number (float)"
    elif isinstance(value, str):
        return "string"
    elif isinstance(value, list):
        if not value:
            return "array []"
        elem_type = infer_schema(value[0], 0)
        return f"array [{elem_type}]"
    elif isinstance(value, dict):
        if not value:
            return "object {}"
        fields = []
        for key, val in value.items():
            val_type = infer_schema(val, 0)
            fields.append(f"  {key}: {val_type}")
        return "object {\n" + ",\n".join(fields) + "\n}"
    else:
        return "unknown"

def main():
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <json_file>", file=sys.stderr)
        sys.exit(1)
    
    try:
        with open(sys.argv[1], 'r') as f:
            data = json.load(f)
        
        print("JSON Schema:\n")
        print(infer_schema(data))
    
    except FileNotFoundError:
        print(f"Error: File '{sys.argv[1]}' not found", file=sys.stderr)
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"JSON parse error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
