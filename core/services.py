import google.generativeai as genai

def analyze_bill_with_ai(image_path):
    # Initialize Gemini to read the bill photo
    model = genai.GenerativeModel('models/gemini-2.5-flash') # Matches your working Manager code
    img = genai.upload_file(path=image_path)
    
    # Prompt to extract only the number
    prompt = "Look at this utility bill. Extract the total electricity consumption in kWh or the total cost. Return only the number."
    response = model.generate_content([prompt, img])
    return float(response.text)