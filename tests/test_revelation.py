"""Révélation des votes (CU-02 étape 2)."""
import pytest

from conftest import BACKLOG_OK, configurer, envoyer_backlog


@pytest.fixture
def salle(client):
    envoyer_backlog(client, BACKLOG_OK)
    configurer(client, ["Steve", "Abakar"])
    return client


def voter(client, joueur, carte):
    return client.post("/api/vote", json={"joueur": joueur, "carte": carte})


def test_revelation_refusee_tant_que_tous_n_ont_pas_vote(salle):
    voter(salle, "Steve", 5)
    rep = salle.post("/api/revelation")
    assert rep.status_code == 409
    assert "Abakar" in rep.get_json()["erreur"]
    assert salle.get("/api/etat").get_json()["votes"] is None


def test_revelation_affiche_tous_les_votes(salle):
    voter(salle, "Abakar", 8)
    voter(salle, "Steve", 5)
    assert salle.post("/api/revelation").status_code == 200
    etat = salle.get("/api/etat").get_json()
    assert etat["revele"] is True
    assert etat["votes"] == {"Steve": 5, "Abakar": 8}


def test_revelation_est_repetable_sans_changer_les_votes(salle):
    voter(salle, "Steve", 5)
    voter(salle, "Abakar", 5)
    salle.post("/api/revelation")
    assert salle.post("/api/revelation").status_code == 200
    assert salle.get("/api/etat").get_json()["votes"] == {"Steve": 5, "Abakar": 5}


def test_revelation_plus_de_vote_possible_apres(salle):
    voter(salle, "Steve", 5)
    voter(salle, "Abakar", 5)
    salle.post("/api/revelation")
    assert voter(salle, "Steve", 8).status_code == 409
    assert salle.get("/api/etat").get_json()["votes"]["Steve"] == 5


def test_revelation_sans_backlog(client):
    configurer(client, ["Steve", "Abakar"])
    assert client.post("/api/revelation").status_code == 409


def test_revelation_sans_joueurs(client):
    envoyer_backlog(client, BACKLOG_OK)
    assert client.post("/api/revelation").status_code == 409
