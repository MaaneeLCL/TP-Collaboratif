import ipywidgets as widgets
from IPython.display import display

# Création du bouton de téléversement
uploader = widgets.FileUpload(
    accept='.txt',  # Filtre uniquement les fichiers texte
    multiple=False  # Un seul fichier à la fois
)

def compter_mots(change):
    # Récupérer le fichier téléversé
    fichier = list(uploader.value.values())[0] if isinstance(uploader.value, dict) else uploader.value[0]
    
    # Décoder le contenu binaire en texte (UTF-8)
    contenu = bytes(fichier['content']).decode('utf-8')
    
    # Séparer le texte par espaces/sauts de ligne et compter les mots
    mots = contenu.split()
    
    print(f"Fichier : {fichier['name']}")
    print(f"Nombre total de mots : {len(mots)}")

# Déclencher la fonction dès qu'un fichier est sélectionné
uploader.observe(compter_mots, names='value')

print("Sélectionnez votre fichier .txt :")
display(uploader)

#Modifier par Oumar Haidara