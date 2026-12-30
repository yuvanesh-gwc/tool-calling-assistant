import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

from tools import get_order_status
from schemas import OrderRequest

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

order_tool = types.Tool(
    function_declarations=[
        types.FunctionDeclaration(
            name="get_order_status",
            description="Look up the current status of an order",
            parameters_json_schema=OrderRequest.model_json_schema()
        )
    ]
)

config = types.GenerateContentConfig(
    tools=[order_tool]
)

def run_assistant(user_message: str):
    chat = client.chats.create(
        model="gemini-3.5-flash-lite",
        config=config
    )

    response = chat.send_message(user_message)

    for part in response.parts:
        if part.function_call:
            function_call = part.function_call

            print("Function called", function_call.name)

            if function_call.name == "get_order_status":
                request = OrderRequest.model_validate(
                    function_call.args
                )

                result = get_order_status( request.order_id)

                final_response = chat.send_message(
                    types.Part.from_function_response(
                        name="get_order_status",
                        response={"result": result}
                    )
                )

                return final_response.text

    return response.text

user_input = input("Enter your question: ")
print(run_assistant(user_input))

