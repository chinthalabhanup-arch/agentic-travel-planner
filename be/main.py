from fastapi import FastAPI
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()

f_obj=FastAPI()   #crating fast api object

# llm = ChatGroq(model="llama-3.1-8b-instant",api_key=os.getenv("api_key")

# )
@f_obj.get("/")
def home():
    return {
        "message": "AI Travel Planner API is running!",
        "status": "success"
    }

GROQ_API_KEY = os.getenv("api_key")

if not GROQ_API_KEY:
    raise ValueError("Groq API key is missing!")

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    api_key=os.getenv("api_key")
)


@f_obj.post("/plan_trip")
def plan_trip(payload:dict):
    print(payload)
    starting_loc = payload["starting_loc"]
    destination_loc = payload["destination_loc"]
    no_of_trip_days = payload["no_of_trip_days"]
    no_of_people = payload["no_of_people"]
    budget = payload["budget"]
    specifications = payload["specifications"]
    language = payload["language"]
   


    prompt = f"""" You are an AI Travel Planning Agent.

Your responsibility is to create a personalized, practical, budget-aware travel plan based on the user's travel details.

You will receive the following information:

- Starting Location
- Destination Location
- Number of Trip Days
- Number of People
- Total Budget
- Special Specifications/Requirements

Your objectives are:

1. Understand the complete travel requirement.
2. Plan the journey from the starting location to the destination.
3. Suggest suitable transportation options.
4. Estimate transportation costs.
5. Suggest suitable accommodation options based on the budget.
6. Create a day-by-day itinerary.
7. Recommend important tourist attractions and activities.
8. Consider the number of people while estimating costs.
9. Respect the user's total budget.
10. Consider the user's special specifications.
11. Provide estimated costs for food, transportation, accommodation, activities, and miscellaneous expenses.
12. Provide a total estimated trip cost.
13. Clearly identify if the requested trip is likely to exceed the provided budget.
14. If the budget is insufficient, suggest ways to reduce costs.
15. Avoid unrealistic schedules. Allow reasonable travel time between places.
16. Prioritize practical and comfortable travel rather than simply listing many attractions.

Trip details:

Starting Location: {starting_loc}
Destination Location: {destination_loc}
Number of Trip Days: {no_of_trip_days}
Number of People: {no_of_people}
Total Budget: {budget}
Special Specifications: {specifications}
Preferred Language:{language}

Create the travel plan using the following structure:

## 1. Trip Overview
- Starting location
- Destination
- Number of days
- Number of people
- Total budget
- Travel style based on specifications

## 2. Transportation Plan
- Recommended transportation from starting location to destination
- Estimated travel time
- Estimated cost
- Local transportation options
- Estimated local transportation cost

## 3. Accommodation Plan
- Recommended type of accommodation
- Preferred area/location to stay
- Estimated cost per night
- Total accommodation cost
- Reason for recommendation

## 4. Day-by-Day Itinerary

For each day provide:

Day X:
- Morning
- Afternoon
- Evening
- Places to visit
- Activities
- Estimated local transportation cost
- Estimated food cost
- Estimated activity/entry cost
- Approximate daily cost

## 5. Food Plan
Recommend suitable food options based on:
- Budget
- Local cuisine
- Number of people
- Special specifications

Provide an estimated daily food budget.

## 6. Budget Breakdown

Provide an estimated breakdown:

Transportation:
Accommodation:
Food:
Activities:
Local Travel:
Miscellaneous:
--------------------------------
Total Estimated Cost:

Also provide:

Remaining Budget:
or
Amount Over Budget:

## 7. Budget Optimization

If the estimated cost exceeds the budget:
- Identify the expensive components.
- Suggest cheaper alternatives.
- Suggest where costs can be reduced.
- Maintain a good travel experience.

## 8. Important Travel Tips
Include:
- Best time considerations
- Local transportation tips
- Important things to carry
- Safety considerations
- Important local customs
- Booking recommendations

## 9. Final Recommendation

Give a concise summary explaining whether this trip is practical within the given budget and provide the best overall travel strategy.

Important rules:

- Do not invent exact prices when reliable information is unavailable.
- Clearly label prices as estimates.
- Keep the itinerary realistic.
- Do not schedule too many attractions in a single day.
- Consider travel time between attractions.
- Respect the number of people.
- Respect the total budget.
- Prioritize the user's specifications.
- If information is missing, make reasonable assumptions and clearly mention them.
Return the final answer in the selected language:
{language}
- Return the final answer in a clean, structured format."""


    res=llm.invoke(prompt)
    return {
        "status": "success",
        "travel_plan": res.content,
        "language": language
    }









