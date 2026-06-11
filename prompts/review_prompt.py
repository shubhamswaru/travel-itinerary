from langchain_core.prompts import ChatPromptTemplate

review_prompt = ChatPromptTemplate.from_template("""
You are a senior travel reviewer.

Review the itinerary below.

Itinerary:
{itinerary}

Check for:

1. Duplicate attractions
2. Missing famous attractions
3. Unbalanced days
4. Unrealistic scheduling
5. Poor attraction grouping

If improvements are needed,
return an improved version.

Otherwise return the same itinerary.

Return only the final itinerary.
""")