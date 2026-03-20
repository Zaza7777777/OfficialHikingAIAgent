

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_coordinates",
            "description": "Look up latitude and longitude for a location by name.",
            "parameters": {
                "type": "object",
                "properties": {
                    "location_name": {
                        "type": "string",
                        "description": "The place name to geocode (e.g. 'Table Mountain, Cape Town')",
                    }
                },
                "required": ["location_name"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": (
                "Get a multi-day weather forecast for a pair of coordinates. "
                "Returns daily high/low temps, temperature range (variability), "
                "rain probability, wind speed, and a weather description."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "latitude": {"type": "number", "description": "Decimal latitude"},
                    "longitude": {"type": "number", "description": "Decimal longitude"},
                    "days": {
                        "type": "integer",
                        "description": "Number of forecast days (1–7, default 7)",
                    },
                },
                "required": ["latitude", "longitude"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "write_report",
            "description": "Save the completed hiking plan to a text file on disk.",
            "parameters": {
                "type": "object",
                "properties": {
                    "content": {
                        "type": "string",
                        "description": "Full text content of the hiking plan",
                    },
                    "filename": {
                        "type": "string",
                        "description": "Optional filename (auto-generated if omitted)",
                    },
                },
                "required": ["content"],
            },
        },
    },
]