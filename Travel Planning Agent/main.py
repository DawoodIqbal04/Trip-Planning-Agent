from agents import Agent, Runner, RunContextWrapper, trace, SQLiteSession
from pydantic import BaseModel
from llm_connection import config
import asyncio

session = SQLiteSession('session_01')

class Consultant(BaseModel):
    travel_profile: str
    trip_type: str
    
passenger = Consultant(
    travel_profile= input('\nHow are you going to your trip. e.g.(Solo, Family, Executive): '),
    trip_type= input('\nWhat is your trip type. e.g.(Adventure, Cultural, Business): ')
)

def dynamic_context(ctx: RunContextWrapper[Consultant], agent: Agent):
    if 'solo' in ctx.context.travel_profile.lower() and 'adventure' in ctx.context.trip_type.lower():
        return 'you are a trip planner agent. Your consultant is planning solo adventure trip so suggest him exciting activities with safety tips, recomend social hostels and group tours for more joy.'
    elif 'family' in ctx.context.travel_profile.lower() and 'cultural' in ctx.context.trip_type.lower():
        return 'you are a trip planner agent. Your consultant is planning family cultural trip so focus on educational attractions, kids friendly places and museums. intractive experiences and family accomodations.'
    elif 'executive' in ctx.context.travel_profile.lower() and 'business' in ctx.context.trip_type.lower():
        return 'you are a trip planner agent. Your consultant is planning executive bussiness trip so emphesize effeciency, airport proximity, business center, reliable wifi, premium lounges and confrence lounge.'

travel_planner = Agent(
    name= 'Travel Planning Agent',
    instructions= dynamic_context
)

async def main():
    while True:
        user_input = input('\nThis is your trip planner agent. How i can help you. (exit or quit to terminate): ')
        
        if ['quit', 'exit'] in user_input:
            break
        
        with trace('Trip Planner Agent'):
            result = await Runner.run(
                travel_planner,
                user_input,
                context= passenger,
                session= session
            )
            
    print(result.final_output)


if __name__ == "__main__":
    asyncio(main())
