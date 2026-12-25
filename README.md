# LMS Wrapper
This is an unofficial Python wrapper for the LMStudio-API to make usage of the API easier.  

Install the package with:

```bash
python -m pip install lms-api-wrapper
```

Import it in Python using its package name with underscores:

```python
from lms_api_wrapper import Chat, Client

client = Client(default_model="your-model")
chat = Chat(client)
response = chat.chat("Hello!")
print(Chat.response_to_str(response))
```

Docs are coming soon