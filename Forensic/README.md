# PyForensic Scanner

## Description

PyForensic Scanner est un outil d'analyse forensique développé en Python permettant de collecter des informations et des artefacts numériques sur un système Windows dans le cadre d'une investigation numérique.

L'application dispose d'une interface graphique permettant de sélectionner différents éléments à analyser, de générer un rapport d'analyse et de l'exporter au format PDF.

---

## Objectifs

* Automatiser la collecte d'informations sur un système Windows.
* Faciliter une première analyse forensique d'une machine.
* Centraliser les résultats d'analyse dans un rapport exploitable.
* Mettre en pratique les techniques de collecte d'artefacts utilisées en cybersécurité.

---

## Fonctionnalités

### Analyse système

**Processus actifs**

* Liste des processus en cours d'exécution.
* Affichage du PID et du nom des processus.

**Utilisateurs Windows**

* Collecte des profils utilisateurs présents sur la machine.

**Registre Windows**

* Analyse des clés de démarrage :

  * Run
  * RunOnce

---

### Analyse des artefacts Windows

**Prefetch**

* Collecte des fichiers présents dans le dossier Windows Prefetch.

**Journaux Windows**

* Analyse des fichiers de logs système Windows (`.evtx`).

**Shellbags**

* Collecte des traces liées à l'exploration des dossiers Windows.

**JumpLists**

* Analyse des raccourcis et traces d'utilisation récentes.

**Fichiers récents**

* Collecte des fichiers récemment ouverts.

---

### Analyse navigateur

Analyse de l'historique de navigation :

* Google Chrome
* Microsoft Edge

Informations collectées :

* URL visitées
* Titres des pages consultées

---

### Analyse réseau

* Identification des connexions réseau actives.
* Association des connexions aux processus correspondants.

---

## Génération de rapports

L'application permet :

* La génération automatique d'un rapport d'analyse.
* Le calcul d'une empreinte SHA-256 du rapport.
* L'exportation du rapport au format PDF.

---

## Technologies utilisées

* Python 3
* Tkinter (interface graphique)
* psutil (informations système et réseau)
* WinReg (analyse du registre Windows)
* SQLite (lecture des historiques navigateur)
* ReportLab (génération de fichiers PDF)

---

## Installation

### Prérequis

* Python 3.x
* Système Windows

Installer les dépendances :

```bash
pip install -r requirements.txt
```

---

## Exécution

L'application nécessite des privilèges administrateur.

Lancer l'application :

```bash
python main.py
```

---

## Structure du projet

```
PyForensic-Scanner/
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Limites actuelles

* L'outil est conçu principalement pour les systèmes Windows.
* Certaines analyses nécessitent des privilèges administrateur.
* L'application réalise une collecte d'informations et ne remplace pas une suite forensic professionnelle.

---

## Auteurs

Développé par :


* OUEDRAOGO Dorcas

Version : 1.1
Date : Juin 2025

---

## Licence

Projet développé dans un cadre d'apprentissage et d'expérimentation en cybersécurité.
