const chat = document.getElementById("chat");

let messages = [];

loadChat();

function addMessage(text, sender, save=true) {

    const div = document.createElement("div");

    div.className = "message " + sender;

    div.innerHTML = marked.parse(text);

    chat.appendChild(div);

    hljs.highlightAll();

    chat.scrollTop = chat.scrollHeight;

    if(save){

        messages.push({text, sender});

        localStorage.setItem("chat", JSON.stringify(messages));

    }
}


async function sendMessage(){

    const input = document.getElementById("input");

    const text = input.value;

    if(!text) return;

    addMessage(text, "user");

    input.value="";

    const typing = document.createElement("div");

    typing.className="message bot";

    typing.innerText="Typing...";

    chat.appendChild(typing);

    const response = await fetch("http://127.0.0.1:5000/chat",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({message:text})

    });

    const data = await response.json();

    typing.remove();

    typeWriter(data.reply);

}


function typeWriter(text){

    let i=0;

    const div=document.createElement("div");

    div.className="message bot";

    chat.appendChild(div);

    const interval=setInterval(()=>{

        div.innerHTML=marked.parse(text.substring(0,i));

        hljs.highlightAll();

        i++;

        if(i>text.length){

            clearInterval(interval);

            messages.push({text, sender:"bot"});

            localStorage.setItem("chat", JSON.stringify(messages));

        }

    },10);

}


function handleKey(e){

    if(e.key==="Enter") sendMessage();

}


function newChat(){

    chat.innerHTML="";

    messages=[];

    localStorage.removeItem("chat");

}


function loadChat(){

    const saved=localStorage.getItem("chat");

    if(saved){

        messages=JSON.parse(saved);

        messages.forEach(m=>{

            addMessage(m.text, m.sender, false);

        });

    }

}