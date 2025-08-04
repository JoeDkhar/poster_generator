import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
import google.generativeai as genai # Official Gemini SDK
import re

load_dotenv()

app = Flask(__name__)
CORS(app)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set in the environment.")
genai.configure(api_key=GEMINI_API_KEY)

@app.route('/api/generate-poster', methods=['POST'])
def generate_poster():
    data = request.get_json()
    # Input validation for the new single-speaker form structure
    required_fields = ['theme', 'title', 'departmentName', 'campusName', 'venue', 'eventTime', 'eventDate', 'schoolName', 'speakerName', 'speakerRole']
    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"Missing required field: {field}"}), 400

    # Build comprehensive Gemini prompt for print-ready A4 poster
    prompt = (
        f'Generate a JSON object for a print-ready A4 vertical poster design based on the theme: "{data["theme"]}". '
        f'Event: "{data["title"]}" by Department of {data["departmentName"]}, {data["campusName"]} Campus. '
        f'Speaker: {data["speakerName"]} ({data["speakerRole"]}). '
        f'Venue: {data["venue"]}, Time: {data["eventTime"]}, Date: {data["eventDate"]}. '
        'Create a unique, visually distinct design with the following JSON structure: '
        '{'
        '"designElements": {'
        '"layout": {"type": "variant1|variant2|variant3", "description": "layout arrangement details"}, '
        '"colorPalette": {"primary": "#hex", "secondary": "#hex", "accent": "#hex", "background": "#hex", "text": "#hex"}, '
        '"typography": {"titleFont": {"name": "font-name", "size": "large", "weight": "bold", "color": "#hex"}, "bodyFont": {"name": "font-name", "size": "medium", "weight": "normal", "color": "#hex"}}, '
        '"background": {"type": "gradient|illustration|texture", "description": "theme-specific background", "elements": ["element1", "element2"]}, '
        '"themeElements": {"style": "modern|academic|creative", "mood": "professional|energetic|calm", "visualMotifs": ["motif1", "motif2"]} '
        '} '
        '} '
        f'Make the design reflect the "{data["theme"]}" theme with unique visual elements. '
        'Ensure colors are print-ready with high contrast, fonts are professional and readable. '
        'Background should be theme-appropriate (tech: circuits/digital, academic: scholarly elements, etc.). '
        'Layout should be one of three variants to ensure visual uniqueness. '
        'All colors must be suitable for A4 printing at 300dpi.'
    )

    try:
        gemini_response = call_gemini_api(prompt)
        design = sanitize_and_parse(gemini_response)
        result = {**data, **design}
        return jsonify(result)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

def call_gemini_api(prompt):
    # Use the official google-generativeai SDK to call Gemini 2.0
    model = genai.GenerativeModel('models/gemini-2.0-flash')
    response = model.generate_content(prompt)
    return response


import re

def sanitize_and_parse(gemini_response):
    """
    Extract, clean, and validate the JSON design object from Gemini's response.
    Provides fallbacks for missing or malformed fields (fonts/colors).
    """
    try:
        text = gemini_response.text
        # Remove Markdown code block if present
        if text.strip().startswith("```"):
            lines = text.strip().splitlines()
            cleaned = "\n".join(lines[1:-1])
        else:
            cleaned = text.strip()
        # Remove JavaScript-style comments (// ...)
        cleaned = re.sub(r'//.*', '', cleaned)
        import json
        design = json.loads(cleaned)

        # --- Fallbacks and sanitization ---
        # Default fonts and colors for modern academic poster
        DEFAULT_FONTS = {
            "title": {"name": "Inter", "weight": "800", "style": "normal", "color": "#1e3a8a"},
            "body": {"name": "Inter", "weight": "500", "style": "normal", "color": "#334155"}
        }
        DEFAULT_COLORS = {
            "primary": "#1e3a8a",
            "secondary": "#6b7280", 
            "accent": "#3b82f6",
            "highlight": "#ffffff",
            "background": "#f8fafc",
            "text": "#1e293b"
        }
        # Fallback for color palette
        color_palette = design.get("designElements", {}).get("colorPalette")
        if not color_palette or not isinstance(color_palette, dict):
            if "designElements" not in design:
                design["designElements"] = {}
            design["designElements"]["colorPalette"] = DEFAULT_COLORS
        else:
            # Fill missing color keys
            for k, v in DEFAULT_COLORS.items():
                if k not in color_palette:
                    color_palette[k] = v
        # Fallback for fonts
        typography = design.get("designElements", {}).get("typography")
        if not typography or not isinstance(typography, dict):
            if "designElements" not in design:
                design["designElements"] = {}
            design["designElements"]["typography"] = {
                "titleFont": DEFAULT_FONTS["title"],
                "bodyFont": DEFAULT_FONTS["body"]
            }
        else:
            if "titleFont" not in typography:
                typography["titleFont"] = DEFAULT_FONTS["title"]
            if "bodyFont" not in typography:
                typography["bodyFont"] = DEFAULT_FONTS["body"]
        # Fallback for background
        background = design.get("designElements", {}).get("background")
        if not background or not isinstance(background, dict):
            design["designElements"]["background"] = {
                "type": "Abstract Geometric",
                "description": "A clean, modern geometric background with high contrast."
            }
        # Fallback for layout
        layout = design.get("designElements", {}).get("layout")
        if not layout or not isinstance(layout, dict):
            design["designElements"]["layout"] = {
                "structure": "Clean and minimalist, utilizing negative space effectively.",
                "grid": "Column-based grid for easy readability and visual organization."
            }
        return design
    except Exception as e:
        raise Exception("Failed to parse Gemini response: " + str(e))

if __name__ == "__main__":
    app.run(debug=True)