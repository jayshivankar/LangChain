from pinecone import Pinecone
from pinecone_plugins.assistant.models.chat import Message


pc = Pinecone(api_key = pinecone_api_key)
assistant = pc.assistant.Assistant(
    assistant_name = 'askme'
)

response = assistant.upload_file(
    file_path = 'RAG/Document_loaders/attention_is_all_you_need.pdf',
    timeout = None
)

msg = Message(role = 'user', content = 'Give me a summary of the document.')
resp = assistant.chat(messages = [msg])
print(resp['message']['content'])

chunks=  assistant.chat(messages = [msg],stream = True)
for chunk in chunks:
    print(chunk)

