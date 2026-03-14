#!/usr/bin/env python
# coding: utf-8

# In[1]:


from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>

<head>
<title>Medical Chatbot</title>

<style>

body{
font-family:Arial;
background:#f2f2f2;
display:flex;
justify-content:center;
align-items:center;
height:100vh;
}

.chat-container{
width:400px;
height:600px;
background:white;
border-radius:10px;
box-shadow:0 0 10px rgba(0,0,0,0.2);
display:flex;
flex-direction:column;
}

.chat-header{
background:#4CAF50;
color:white;
padding:15px;
text-align:center;
font-size:18px;
}

.chat-box{
flex:1;
padding:10px;
overflow-y:auto;
display:flex;
flex-direction:column;
}

.message{
padding:10px;
margin:5px;
border-radius:8px;
max-width:70%;
}

.user{
background:#dcf8c6;
align-self:flex-end;
}

.bot{
background:#eeeeee;
align-self:flex-start;
}

.chat-input{
display:flex;
border-top:1px solid #ccc;
}

.chat-input input{
flex:1;
padding:10px;
border:none;
outline:none;
}

.chat-input button{
padding:10px;
background:#4CAF50;
color:white;
border:none;
cursor:pointer;
}

</style>
</head>

<body>

<div class="chat-container">

<div class="chat-header">
Medical Chatbot
</div>

<div id="chatBox" class="chat-box">
</div>

<div class="chat-input">
<input id="question" placeholder="اكتب سؤالك هنا">
<button onclick="sendMessage()">Send</button>
</div>

</div>

<script>

function sendMessage(){

let input = document.getElementById("question")
let message = input.value

if(message === "") return

let chatBox = document.getElementById("chatBox")

chatBox.innerHTML += `<div class="message user">${message}</div>`

// رد بسيط مؤقت
let reply = "This is a chatbot response"

chatBox.innerHTML += `<div class="message bot">${reply}</div>`

input.value = ""

chatBox.scrollTop = chatBox.scrollHeight

}

</script>

</body>
</html>
"""


# In[ ]:




