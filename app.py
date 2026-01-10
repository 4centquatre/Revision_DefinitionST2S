import streamlit as st
from random import randint

dico = {
    0: ["Santé", "Selon l'OMS, la santé est un état de complet bien-être physique, mental et social qui ne consiste pas seulement en l'absence de maladies ou d'infirmité."],
    1: ["Santé globale", "Santé appréhendée à travers une approche pluridimensionnelle (physique, mentale, sociale, environnementale, territoriale)."],
    2: ["Santé publique", "Science et art de prévenir les maladies, de prolonger la vie et d'améliorer la santé physique et mentale au niveau individuel et collectif."],
    3: ["Besoins fondamentaux", "Ensemble des besoins physiologiques, psychologiques et sociaux d'un individu dont le bien-être dépend de leur satisfaction."],
    4: ["Normes", "Règles explicites ou implicites adoptées par une société, variables dans le temps, l'espace et les cultures."],
    5: ["Valeurs", "Idéal qui pousse l'individu à adopter un comportement, conviction morale valorisée par la société."],
    6: ["Intégration sociale", "Processus qui lie l'individu à un groupe social par l'adoption des valeurs et normes du système social."],
    7: ["Lien social", "Ensemble de relations, valeurs et normes communes qui unissent les individus d'un même groupe social."],
    8: ["Identité sociale", "Appartenance d'un individu à un groupe social et reconnaissance par ce groupe."],
    9: ["Cohésion sociale", "Possibilité donnée dans un territoire de se rencontrer et d'échanger, soutenue par des structures et politiques."],
    10: ["Groupe social", "Ensemble d'individus se reconnaissant entre eux et reconnus par l'extérieur, unis par des interactions et un sentiment d'appartenance."],
    11: ["Stratification sociale", "Organisation des sociétés en groupes sociaux différenciés et hiérarchisés."],
    12: ["Indicateur", "Valeur de mesure statistique permettant d'évaluer une situation ou une population."],
    13: ["Indicateur démographique", "Étude des populations : effectifs, âge, sexe, statut matrimonial, évolution future."],
    14: ["Indicateur sanitaire", "Données sur l'état de santé de la population et les systèmes de soins."],
    15: ["Espérance de vie sans incapacité", "Durée de vie moyenne en bonne santé sans limitations fonctionnelles."],
    16: ["Mortalité prématurée", "Décès survenant avant un âge considéré comme prématuré."],
    17: ["Morbidité", "Ensemble des troubles pathologiques touchant une population à un moment donné."],
    18: ["Indicateur socioéconomique", "Mesure la qualité de vie de la population à travers divers aspects sociaux."],
    19: ["Indicateur de développement humain (IDH)", "Indicateur composite basé sur le PIB, le taux d'instruction et l'espérance de vie."],
    20: ["Indicateurs environnementaux", "Mesurent l'état du milieu et orientent les politiques environnementales."],
    21: ["Indicateurs sociaux", "Mesurent la qualité de vie de la population (mariages, natalité, alphabétisation...)."],
    22: ["Incidence", "Nombre de nouveaux cas d'une maladie dans une population donnée sur une période déterminée."],
    23: ["Prévalence", "Nombre total de cas d'une maladie dans une population à un moment donné."],
    24: ["Épidémiologie", "Étude de la fréquence et de la répartition des problèmes de santé et de leurs facteurs."],
    25: ["Épidémiologie descriptive", "Décrit un phénomène sanitaire selon les caractéristiques de la population, le temps et l'espace."],
    26: ["Épidémiologie analytique", "Recherche les causes et facteurs de risque des maladies."],
    27: ["Épidémiologie évaluative", "Étudie l'efficacité des actions de prévention ou de traitement."],
    28: ["Inégalités sociales", "Différences de ressources, revenus, patrimoine et conditions de vie entre individus."],
    29: ["Inégalités de santé", "Différences d'état de santé entre individus ou groupes sociaux."],
    30: ["Gradient social de santé", "Plus la position sociale est élevée, meilleure est la santé."],
    31: ["Déterminants de santé", "Facteurs influençant positivement ou négativement la santé et le bien-être."],
    32: ["Déterminants biologiques", "Âge, sexe, génétique, caractéristiques physiologiques."],
    33: ["Déterminants comportementaux", "Modes de vie et comportements pouvant entraîner des risques."],
    34: ["Déterminants sociaux", "Conditions sociales dans lesquelles les individus vivent et travaillent."],
    35: ["Déterminants environnementaux", "Facteurs externes : environnement physique et sociétal."],
    36: ["Déterminants liés au système de santé", "Accès aux soins et qualité des services sociaux et médicaux."],
    37: ["Facteur de risque", "Caractéristique augmentant la probabilité de développer une maladie."],
    38: ["Crise sanitaire", "Menace soudaine pour la santé caractérisée par des victimes, une inquiétude et des dysfonctionnements."],
    39: ["Risque sanitaire", "Danger susceptible d'affecter la santé de la population."],
    40: ["Problème de santé publique", "Problème de santé remettant en cause le fonctionnement de la société."],
    41: ["Sécurité sanitaire", "Actions visant à protéger la population contre les risques liés à l'activité humaine."],
    42: ["Veille sanitaire", "Détection et surveillance des risques sanitaires."],
    43: ["Alerte sanitaire", "Détection d'événements anormaux nécessitant une réponse rapide."],
    44: ["Prévention primaire", "Réduit l'incidence d'une maladie en agissant sur les facteurs de risque."],
    45: ["Prévention secondaire", "Réduit la gravité d'une maladie par le dépistage précoce."],
    46: ["Prévention tertiaire", "Réduit les incapacités et empêche les rechutes."],
    47: ["Restauration de la santé", "Soins curatifs visant la guérison."],
    48: ["Éducation à la santé", "Mesures permettant d'adopter des comportements favorables à la santé."],
    49: ["Promotion de la santé", "Mesures permettant de maintenir ou améliorer la santé."],
    50: ["Démocratie sanitaire", "Participation de tous les acteurs à la politique de santé."],
    51: ["Problème social", "Situation menaçant la cohésion sociale et accentuant les inégalités."],
    52: ["Précarité", "État d'instabilité et d'insécurité dans plusieurs domaines essentiels."],
    53: ["Pauvreté", "Manque de ressources empêchant de vivre comme la moyenne de la société."],
    54: ["Droits sociaux", "Droits permettant d'obtenir une protection sociale."],
    55: ["Exclusion sociale", "Mise à l'écart progressive d'un individu ou groupe."],
    56: ["Diagnostic social", "Analyse d'une situation pour définir des actions adaptées."],
    57: ["Priorité sociale", "Problème social touchant beaucoup de personnes et nécessitant une intervention rapide."],
    58: ["Assistance", "Prestations destinées aux personnes dans un état de besoin."],
    59: ["Accompagnement social", "Aide contractuelle visant l'autonomie des individus."],
    60: ["Développement social local", "Intervention mobilisant les acteurs d'un territoire."],
    61: ["Protection sociale", "Systèmes protégeant contre les conséquences financières des risques sociaux."],
    62: ["Risques sociaux", "Événements augmentant les dépenses ou diminuant les revenus."],
    63: ["Principe de solidarité", "Chacun contribue selon ses moyens et reçoit selon ses besoins."],
    64: ["Principe de responsabilité", "Responsabilisation des acteurs de la protection sociale."],
    65: ["Assurance", "Prise en charge des risques sociaux en échange de cotisations."],
    66: ["Assistance (protection sociale)", "Prise en charge financée par l'impôt, prestations non contributives."],
    67: ["Politique de santé", "Mesures mises en œuvre pour lutter contre les maladies et protéger la population."],
    68: ["Priorité de santé publique", "Problème nécessitant une réponse urgente selon sa gravité et ses enjeux."],
    69: ["Système de santé", "Ensemble d'organisations et ressources visant à améliorer la santé."],
    70: ["Besoin de santé", "Écart entre l'état de santé existant et l'état de santé désiré."],
    71: ["Demande de santé", "Expression du besoin adressée aux professionnels via la consommation de soins."],
    72: ["Économie de la santé", "Étude de la production, des dépenses et du financement des biens et services de santé."],
    73: ["Système de soins", "Ensemble coordonné visant la prise en charge de la maladie."],
    74: ["Accès aux soins", "Facilité d'obtenir les bons soins au bon moment."],
    75: ["Renoncement aux soins", "Besoin exprimé mais non satisfait faute d'offre adaptée."],
    76: ["Analyse des besoins sociaux", "Outil d'aide à la décision permettant d'établir un diagnostic social."],
    77: ["Non-recours aux droits", "Personnes éligibles n'accédant pas aux prestations pour diverses raisons."],
    78: ["Insertion sociale", "Activités visant la socialisation et l'intégration d'un individu."],
    79: ["Dépense courante de santé", "Dépenses annuelles pour financer les soins et biens médicaux."],
    80: ["Consommation de soins et de biens médicaux (CSBM)", "Part des dépenses de santé liée aux soins de la population."],
}


if "score" not in st.session_state:
    st.session_state.score = 0
if "questions" not in st.session_state:
    st.session_state.questions = {}
if "dico_reponses" not in st.session_state:
    st.session_state.dico_reponses = {}
if "current" not in st.session_state:
    st.session_state.current = None
if "step" not in st.session_state:
    st.session_state.step = "question"
if "end" not in st.session_state:
    st.session_state.end = {}
if "dico" not in st.session_state:
    st.session_state.dico = dico.copy()
if "indice" not in st.session_state:
    st.session_state.current = None
if "indice2" not in st.session_state:
    st.session_state.current = None

st.title("Quiz Définitions")

if st.session_state.step == "question":
    st.session_state.reponse = ""
    if len(st.session_state.questions.keys()) >= len(st.session_state.dico.keys()):
        st.session_state.step = "fin"
        st.rerun()
    tab_indices = []
    for cle in st.session_state.dico.keys():
        tab_indices.append(cle)
    i = randint(0, len(tab_indices) - 1)
    while tab_indices[i] in st.session_state.questions.keys():
        i = randint(0, len(tab_indices) - 1)
    indice = tab_indices[i]
    st.session_state.indice = indice
    st.session_state.step = "reponse"
    st.rerun()

if st.session_state.step == "reponse":
    indice2 = randint(0,len(st.session_state.dico[st.session_state.indice])-1)
    st.session_state.indice2 = indice2
    question = st.session_state.dico[st.session_state.indice][st.session_state.indice2]
    st.session_state.questions[st.session_state.indice] = question
    st.write("Question : "+question)
    with st.form("form_reponse"):
        reponse = st.text_input("Écris ta réponse", key="reponse_input")
        validee = st.form_submit_button("Valider")

    if st.button("Stop"):
        st.session_state.step = "fin"
        st.rerun()

    elif validee:
        st.session_state.step = "feedback"
        st.session_state.reponse = reponse
        st.session_state.dico_reponses[st.session_state.indice] = reponse   
        st.rerun()

if st.session_state.step == "feedback":
    chaine = ""
    for car in st.session_state.dico[st.session_state.indice]:
        chaine += car + " "
    st.write("La réponse était : "+chaine)
    st.write("Ta réponse était : "+st.session_state.reponse)
    vrai_faux = st.radio("Tu as eu :", ["Vrai", "Faux"], horizontal=True)

    if st.button("Continuer"):
        if vrai_faux == "Vrai":
            st.session_state.score += 1
        elif vrai_faux == "Faux":
            st.session_state.end[st.session_state.indice] = st.session_state.dico[st.session_state.indice]
        st.session_state.step = "question"
        st.rerun()

if st.session_state.step == "fin":
    st.write("C'est fini ! Ton score est de : "+str(st.session_state.score)+"/"+str(len(st.session_state.dico_reponses.keys()))+ " Bravo mon coeur t'es trop forte !")
    if len(st.session_state.end.keys())>1:
        st.write("Tes reponses fausses etaient : ")
    elif len(st.session_state.end.keys()) == 1:
        st.write("Ta reponse fausse etait : ")
    else:
        st.write("Tu n'as eu aucune reponse fausse bravo !")
    for tab in st.session_state.end.values():
        chaine = ""
        for item in tab:
            chaine = chaine + str(item) + " "
        st.write(chaine)
    if st.button("Refaire"):
        st.session_state.score = 0
        st.session_state.questions = {}
        st.session_state.end = {}
        st.session_state.current = None
        st.session_state.step = "question"
        st.session_state.dico = dico.copy()
        st.session_state.indice = None
        st.session_state.indice2 = None
        st.session_state.reponse = ""
        st.session_state.dico_reponses = {}
        st.rerun()
    elif st.button("Refaire avec tes erreurs"):
        if len(st.session_state.end) > 0:
            st.session_state.questions = {}
            st.session_state.score = 0
            st.session_state.current = None
            st.session_state.step = "question"
            st.session_state.dico = st.session_state.end.copy()
            st.session_state.end = {}
            st.session_state.indice = None
            st.session_state.indice2 = None
            st.session_state.reponse = ""
            st.session_state.dico_reponses = {}
            st.rerun()
        else:
            st.warning("Tu n'as aucune erreur à refaire.")