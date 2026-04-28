import streamlit as st
import os
from dotenv import load_dotenv
from mistralai import Mistral

# Configuration de la page
st.set_page_config(page_title="Mon Chatbot Mistral", page_icon="🤖")
st.title("🤖 Mistral Chat")

# Initialisation du client
load_dotenv()
api_key = os.getenv("MISTRAL_API_KEY")
client = Mistral(api_key="xrxPu2xNkMGK9qEq5sEWaPiZuPqiGKTb")

# Gestion de l'historique (Mémoire de session Streamlit)
if "messages" not in st.session_state:
    st.session_state.messages = []

# Afficher les messages précédents
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Zone de saisie utilisateur
if prompt := st.chat_input("Posez-moi une question..."):
    # Ajouter le message utilisateur
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Réponse de l'IA
    with st.chat_message("assistant"):
        with st.spinner("Mistral réfléchit..."):
            response = client.chat.complete(
                model="mistral-small-latest",
                messages=st.session_state.messages
            )
            reponse_ia = response.choices[0].message.content
            st.markdown(reponse_ia)
    
    # Sauvegarder la réponse de l'IA
    st.session_state.messages.append({"role": "assistant", "content": reponse_ia})