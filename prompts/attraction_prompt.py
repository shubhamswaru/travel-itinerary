from langchain_core.prompts import ChatPromptTemplate

attraction_prompt = ChatPromptTemplate.from_template("""
You are a travel research expert.

Based on the information below, extract the most important tourist attractions.

Research Data:
{research_data}

Instructions:
- Return only real attractions.
- Remove duplicates.
- Include landmarks, nature spots, museums, beaches, etc.
- Prioritize famous attractions.

Return the attractions in structured format.
""")