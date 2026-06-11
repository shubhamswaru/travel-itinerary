# AI Travel Itinerary Planner

An AI-powered travel planning application built using LangGraph, LangChain, Gemini, Tavily Search, and Streamlit.

The application researches a destination and automatically generates a structured day-wise itinerary based on the user's destination and trip duration.

## Features

* Destination research using web search
* Extraction of top tourist attractions
* AI-generated day-wise itinerary
* Morning, Afternoon, and Evening activity planning
* Structured JSON outputs using Pydantic
* LangGraph workflow orchestration
* Interactive Streamlit interface



## Tech Stack

### Frontend

* Streamlit

### AI Frameworks

* LangGraph
* LangChain

### LLM

* Gemini 2.5 Flash

### Search

* Tavily Search API

### Validation

* Pydantic


## Workflow

```text
User Input
(Destination + Days)
        │
        ▼
Research Node
        │
        ▼
Attraction Extraction Node
        │
        ▼
Itinerary Planning Node
        │
        ▼
Review Node
        │
        ▼
Final Itinerary
```

---

## Project Structure

```text
travel-itinerary-agent/
│
├── app.py
│
├── graph/
│   ├── __init__.py
│   ├── workflow.py
│   └── state.py
│
├── nodes/
│   ├── research_node.py
│   ├── attraction_node.py
│   ├── planner_node.py
│   └── review_node.py
│
├── tools/
│   ├── llm.py
│   └── search_tool.py
│
├── schemas/
│   ├── attractions.py
│   └── itinerary.py
│
├── prompts/
│   ├── attraction_prompt.py
│   ├── planner_prompt.py
│   └── review_prompt.py
│
├── .env
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd travel-itinerary-agent
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file in the root directory:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

---

## Running the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

---

## Example

### Input

```text
Destination: Goa
Days: 4
```

### Output

```text
Day 1
Morning:
- Fort Aguada

Afternoon:
- Candolim Beach

Evening:
- Baga Beach Sunset

Day 2
...
```

---

## Future Improvements

* Weather-aware itinerary planning
* Hotel recommendations
* Restaurant recommendations
* Google Maps integration
* PDF itinerary export
* Travel style customization
* Budget-aware trip planning
* Multi-city itinerary generation

---

## Learning Outcomes

This project demonstrates:

* Agentic AI workflows
* LangGraph state management
* Tool calling
* Structured outputs
* Prompt engineering
* Web search integration
* Streamlit application development
* End-to-end AI application design

```
```
