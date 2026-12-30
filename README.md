# Tool Calling Assistant

A Python-based AI assistant that uses Gemini Function Calling to look up customer order statuses.

## Project Description

This project demonstrates how Gemini AI can call a Python function, validate arguments using Pydantic, retrieve order status, and return a natural-language response.

## Technologies Used

- Python 3.11
- Google Gemini API
- Google GenAI SDK
- Pydantic
- python-dotenv
- Pytest

## Project Structure

```text
tool-calling-assistant/
├── main.py
├── tools.py
├── schemas.py
├── test_tools.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Installation

### 1. Create virtual environment

```powershell
python -m venv venv
```

### 2. Activate virtual environment

```powershell
.\venv\Scripts\activate
```

### 3. Install dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Configure API key

Create a `.env` file and add:

```env
GEMINI_API_KEY=your_api_key_here
```

## How to Run

```powershell
python main.py
```

Example input:

```text
What is the status of ORD101?
```

Example output:

```text
Function called: get_order_status
The status of order ORD101 is Shipped.
```

## How Function Calling Works

1. The user enters an order-related question.
2. Gemini identifies the required function.
3. Gemini generates the order ID argument.
4. Pydantic validates the argument.
5. Python executes the order status function.
6. The function result is sent back to Gemini.
7. Gemini returns a natural-language response.

## Sample Order Data

| Order ID | Status     |
| -------- | ---------- |
| ORD101   | Shipped    |
| ORD102   | Processing |
| ORD103   | Delivered  |
| ORD104   | Cancelled  |

Unknown order IDs return `Order not found`.

## Running Tests

```powershell
python -m pytest -v test_tools.py
```

Test result:

```text
5 passed in 0.02s
```

## Key Learning Outcomes

- Gemini Function Calling
- Function declarations and schemas
- Argument validation using Pydantic
- Tool execution and response handling
- Unit testing using Pytest
- Environment variable management
