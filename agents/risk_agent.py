from config import model

def risk_agent(review):

    prompt = f"""
    Analyze deployement risk.

    Review:
    {review}
    """

    response = model.generate_content(prompt)

    return response.text