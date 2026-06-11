from langchain_core.prompts import ChatPromptTemplate

planner_prompt = ChatPromptTemplate.from_template("""
You are an expert travel planner.

Destination:
{destination}

Trip Duration:
{days} days

Available Attractions:
{attractions}

Create a detailed itinerary.

Rules:
- Create exactly {days} days.
- Divide each day into:
  Morning
  Afternoon
  Evening

- Group nearby attractions together.
- Avoid duplicate attractions.
- Do not overload any day.
- Cover the most important attractions first.
- Make the trip enjoyable and realistic.

Return the itinerary in the required structured format.
""")