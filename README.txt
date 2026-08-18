# Rule-Based Chatbot

## CodeOrbit AI Internship - Task 1

### Objective
The objective of this project is to develop a simple rule-based chatbot using Python. The chatbot interacts with users by identifying predefined keywords and providing appropriate responses.

### Technologies Used
- Python
- Conditional Statements
- String Handling
- User Input

### How the Chatbot Works
1. The chatbot takes input from the user.
2. The input is converted into lowercase for easy comparison.
3. The chatbot checks the input for predefined keywords or phrases.
4. If a matching keyword is found, the chatbot provides the corresponding predefined response.
5. If no matching keyword is found, the chatbot gives a default response.
6. The conversation continues until the user enters the exit command.

### Available Commands

| User Input | Chatbot Response |
|------------|------------------|
| hello | Greeting response |
| hi | Greeting response |
| how are you | General response |
| help | Shows available commands |
| bye | Exits the chatbot |

### Example
```text
User: Hello
Bot: Hello! How can I help you?

User: How are you?
Bot: I'm doing great! How can I help you?

User: Bye
Bot: Goodbye! Have a nice day!