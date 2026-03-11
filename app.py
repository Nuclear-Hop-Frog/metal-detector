import streamlit as st
import os
import random
from PIL import Image

# Configurazione pagina
st.set_page_config(page_title="Metal Detector", layout="wide")

# Funzione che cerca tutte le sottocartelle che iniziano con 'copertine_quiz'
def get_all_images():
    image_list = []
    # Cerca nella directory corrente
    for root, dirs, files in os.walk('.'):
        for folder in dirs:
            if folder.startswith("copertine_quiz"):
                folder_path = os.path.join(root, folder)
                for f in os.listdir(folder_path):
                    if f.lower().endswith(('.jpg', '.jpeg', '.png')):
                        image_list.append(os.path.join(folder_path, f))
    return image_list

# Inizializza lo stato con la lista totale di immagini
if "files" not in st.session_state:
    st.session_state.files = get_all_images()
    st.session_state.current_path = random.choice(st.session_state.files) if st.session_state.files else None
    st.session_state.show_sol = False

def get_crop(img, ratio):
    w, h = img.size
    lato = int(min(w, h) * ratio)
    x, y = random.randint(0, w - lato), random.randint(0, w - lato)
    return img.crop((x, y, x + lato, y + lato))

st.title("METAL DETECTOR - CLOUD EDITION")

if st.session_state.files:
    col1, col2 = st.columns(2)
    
    with col1:
        # Carica l'immagine dal percorso trovato
        img = Image.open(st.session_state.current_path)
        st.image(get_crop(img, 0.15).resize((500, 500)), caption="Dettaglio")
        if st.button("Svela Soluzione"):
            st.session_state.show_sol = True

    with col2:
        if st.session_state.show_sol:
            st.image(img.resize((500, 500)), caption="Soluzione")
            if st.button("Prossima Sfida"):
                st.session_state.current_path = random.choice(st.session_state.files)
                st.session_state.show_sol = False
                st.rerun()
else:
    st.error("Nessuna immagine trovata! Assicurati che le cartelle copertine_quiz_X siano nella root.")