# Export final, carte café, sauvegarde et reprise de partie (séance 3, sprint 2).

import copy
import io

import pytest

from capi import create_app
from capi.partie import ErreurPartie, Partie
from conftest import BACKLOG_OK, configurer, envoyer_backlog

BACKLOG = {
    "projet": "Bibliothèque en ligne",
    "fonctionnalites": [
        {"id": "F1", "titre": "Rechercher un livre", "difficulte": None},
        {"id": "F2", "titre": "Emprunter un livre", "difficulte": None},
        {"id": "F3", "titre": "Recevoir un rappel", "difficulte": None},
    ],
}


@pytest.fixture
def partie():
    """Partie à trois joueurs, règle « moyenne », backlog de trois fonctionnalités."""
    p = Partie()
    p.configurer_joueurs(3, ["Steve", "Abakar", "Lachand"])
    p.configurer_regle("moyenne")
    p.definir_backlog(copy.deepcopy(BACKLOG))  # copie : le backlog est modifié par la partie
    return p


def jouer(p, carte_steve, carte_abakar, carte_lachand):
    """Fait voter les trois joueurs puis révèle les cartes."""
    p.voter("Steve", carte_steve)
    p.voter("Abakar", carte_abakar)
    p.voter("Lachand", carte_lachand)
    p.reveler()


#  sauvegarde / reprise

def test_CA_05_1_aller_retour_sauvegarde_chargement(partie):
    # test minimal exigé, il garantit que rien ne se perd à la reprise.
    jouer(partie, 5, 5, 5)
    partie.continuer()  # F1 validée à 5, on est sur F2

    sauvegarde = partie.sauvegarder()
    neuve = Partie()
    neuve.restaurer(sauvegarde)

    assert neuve.sauvegarder() == sauvegarde
    assert neuve.joueurs == ["Steve", "Abakar", "Lachand"]
    assert neuve.regle == "moyenne"
    assert neuve.index_courant == 1
    assert neuve.fonctionnalites[0]["difficulte"] == 5


def test_CA_05_2_cafe_unanime_met_la_partie_en_pause(partie):
    jouer(partie, "cafe", "cafe", "cafe")

    assert partie.pause is True
    assert partie.etat()["resultat"] is None
    with pytest.raises(ErreurPartie) as erreur:
        partie.continuer()
    assert erreur.value.statut == 409


def test_CA_05_3_cafe_partiel_ne_met_pas_en_pause(partie):
    # un seul café ne doit pas arrêter la partie, seulement faire revoter.
    jouer(partie, "cafe", 5, 5)

    assert partie.pause is False
    assert partie.etat()["resultat"]["valide"] is False


def test_CA_05_4_reprise_apres_pause_repart_au_meme_tour(partie):
    jouer(partie, 3, 8, 13)  # pas d'unanimité au tour 1
    partie.continuer()  # tour 2 de F1
    jouer(partie, "cafe", "cafe", "cafe")
    sauvegarde = partie.sauvegarder()

    neuve = Partie()
    neuve.restaurer(sauvegarde)

    assert neuve.index_courant == 0
    assert neuve.tour == 2
    assert neuve.pause is False
    assert neuve.revele is False
    assert neuve.votes == {}


def test_CA_05_5_sauvegarde_invalide_refusee_sans_toucher_la_partie(partie):
    # un mauvais fichier ne doit jamais écraser la partie en cours.
    with pytest.raises(ErreurPartie):
        partie.restaurer({"version": 99})

    assert partie.joueurs == ["Steve", "Abakar", "Lachand"]
    assert partie.index_courant == 0


def test_CA_05_6_sauvegarde_impossible_sans_backlog():
    p = Partie()
    p.configurer_joueurs(2, ["Steve", "Abakar"])

    with pytest.raises(ErreurPartie) as erreur:
        p.sauvegarder()
    assert erreur.value.statut == 409


# sauvegarde via l'API

def test_CA_05_7_telechargement_de_la_sauvegarde(client):
    envoyer_backlog(client, BACKLOG_OK)
    configurer(client, ["Steve", "Abakar"])

    reponse = client.get("/api/sauvegarde")

    assert reponse.status_code == 200
    assert "attachment" in reponse.headers["Content-Disposition"]
    assert reponse.get_json()["joueurs"] == ["Steve", "Abakar"]
    assert reponse.get_json()["regle"] == "mediane"


def test_CA_05_8_reprise_depuis_un_fichier(client):
    envoyer_backlog(client, BACKLOG_OK)
    configurer(client, ["Steve", "Abakar"])
    fichier = client.get("/api/sauvegarde").data

    autre_application = create_app()
    autre_application.config["TESTING"] = True
    autre = autre_application.test_client()
    reponse = autre.post(
        "/api/reprise",
        data={"fichier": (io.BytesIO(fichier), "sauvegarde_partie.json")},
        content_type="multipart/form-data",
    )

    etat = autre.get("/api/etat").get_json()
    assert reponse.status_code == 201
    assert [j["nom"] for j in etat["joueurs"]] == ["Steve", "Abakar"]
    assert etat["fonctionnalite"]["titre"] == "Rechercher un livre par titre"


def test_CA_05_9_reprise_refuse_un_fichier_qui_n_est_pas_du_json(client):
    reponse = client.post(
        "/api/reprise",
        data={"fichier": (io.BytesIO(b"pas du json"), "sauvegarde_partie.json")},
        content_type="multipart/form-data",
    )

    assert reponse.status_code == 400
    assert "JSON valide" in reponse.get_json()["erreur"]


#  export final

def test_CA_06_1_export_refuse_avant_la_fin(partie):
    jouer(partie, 5, 5, 5)
    partie.continuer()  # F1 estimée, mais F2 et F3 restent à faire

    with pytest.raises(ErreurPartie) as erreur:
        partie.exporter()
    assert erreur.value.statut == 409


def test_CA_06_2_export_contient_la_regle_et_les_difficultes(partie):
    jouer(partie, 5, 5, 5)
    partie.continuer()
    jouer(partie, 8, 8, 8)
    partie.continuer()
    jouer(partie, 3, 3, 3)
    partie.continuer()  # dernière fonctionnalité validée : backlog terminé

    assert partie.exporter() == {
        "projet": "Bibliothèque en ligne",
        "regle": "moyenne",
        "fonctionnalites": [
            {"id": "F1", "titre": "Rechercher un livre", "difficulte": 5},
            {"id": "F2", "titre": "Emprunter un livre", "difficulte": 8},
            {"id": "F3", "titre": "Recevoir un rappel", "difficulte": 3},
        ],
    }
