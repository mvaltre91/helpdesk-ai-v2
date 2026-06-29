const chatBox = document.getElementById("chat-box");
const message = document.getElementById("message");
const send = document.getElementById("send");

function cacherChoix() {

    const grille = document.querySelector(".quick-grid");
    const titre = document.querySelector(".quick-title");

    if (grille) {
        grille.style.display = "none";
    }

    if (titre) {
        titre.style.display = "none";
    }

}

function ajouterMessageUtilisateur(texte){

    chatBox.innerHTML += `
        <div class="user-message">
            ${texte}
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;

}

function ajouterMessageBot(texte){

    texte = texte.replace(/\n/g,"<br>");

    chatBox.innerHTML += `
        <div class="bot-message">
            ${texte}
        </div>
    `;

    chatBox.scrollTop = chatBox.scrollHeight;

}

async function envoyer(){

    let texte = message.value.trim();

    if(texte==""){
        return;
    }

    cacherChoix();

    ajouterMessageUtilisateur(texte);

    message.value="";

    const reponse = await fetch("/chat",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({
            message:texte
        })

    });

    const data = await reponse.json();

    ajouterMessageBot(data.response);

}

send.addEventListener("click", envoyer);

message.addEventListener("keypress", function(e){

    if(e.key==="Enter"){
        envoyer();
    }

});

document.querySelectorAll(".quick-card").forEach(function(carte){

    carte.addEventListener("click", function(){

        message.value = this.dataset.message;

        envoyer();

    });

});