import streamlit as st
import requests
from datetime import datetime

# 1. Configuration de la page (Le titre qui s'affiche sur l'onglet)
st.set_page_config(page_title="ClassConnect Pro", page_icon="🚀")

# 2. Ton lien Firebase (Garde bien le tien !)
URL_FB = "https://classconect-f1767-default-rtdb.europe-west1.firebasedatabase.app"

st.title("📱 ClassConnect Pro")
st.subheader("Le réseau social de la classe")

# 3. Barre latérale pour le profil
with st.sidebar:
    st.header("Profil")
    pseudo = st.text_input("Ton Pseudo", value="Mehdi")
    st.write("---")
    st.write("Projet : B.C.F Connect")

# 4. Zone pour publier
with st.container():
    nouveau_msg = st.text_area("Quoi de neuf ?", placeholder="Écris ton message ici...")
    if st.button("Publier 🚀"):
        if nouveau_msg:
            data = {
                "u": pseudo,
                "m": nouveau_msg,
                "t": datetime.now().strftime("%H:%M")
            }
            requests.post(URL_FB, json=data)
            st.success("Message publié !")
            st.rerun()

st.divider()

# 5. Affichage du fil d'actualité (Le réseau social)
st.header("Fil d'actualité")
try:
    r = requests.get(URL_FB).json()
    if r:
        # On inverse pour voir les derniers messages en haut
        for i in reversed(list(r.values())):
            with st.chat_message("user"):
                st.write(f"**{i['u']}** à {i.get('t', '--:--')}")
                st.write(i['m'])
except Exception as e:
    st.info("Lance la discussion ! Personne n'a encore posté.")

 # 5. Affichage du fil d'actualité
st.header("Fil d'actualité 💬")

try:
    # On ajoute .json à la fin de l'URL pour que Firebase réponde
    r = requests.get(URL_FB).json()
    
    if r:
        # On transforme le dictionnaire en liste pour pouvoir l'inverser
        messages = []
        for key, value in r.items():
            messages.append(value)
        
        # On affiche les messages du plus récent au plus ancien
        for msg_data in reversed(messages):
            # On vérifie que le message a bien un auteur et un texte
            user = msg_data.get("u", "Utilisateur inconnu")
            texte = msg_data.get("m", "")
            heure = msg_data.get("t", "")

            with st.container():
                st.markdown(f"**{user}** _{heure}_")
                st.info(texte)
                st.write("---")
    else:
        st.write("📭 Aucun message pour le moment. Sois le premier à écrire !")

except Exception as e:
    st.error(f"Erreur de connexion : {e}")
