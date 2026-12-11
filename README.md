# Grimclaw

Jeu en réalité virtuelle pour **Meta Quest 3**, développé avec **Unity 6 LTS**.

> Ce dépôt contient pour l'instant uniquement le squelette du projet. Le genre et le gameplay restent à définir.

## Prérequis

- [Unity Hub](https://unity.com/download) avec **Unity 6.3 LTS** (`6000.3.x`) et le module **Android Build Support** (avec OpenJDK et Android SDK & NDK Tools).
- [Git LFS](https://git-lfs.com/) : lancer `git lfs install` une fois sur la machine **avant** de cloner.
- Un Meta Quest 3 en **mode développeur** (application Meta Horizon sur téléphone) et un câble USB‑C, ou Meta Quest Link.

## Première ouverture (obligatoire)

Le dépôt ne contient que des fichiers texte. Unity doit générer le reste à la première ouverture.

1. Dans Unity Hub : **Add → Add project from disk** et choisir ce dossier.
   Si la version exacte `6000.3.0f1` n'est pas installée, choisir n'importe quelle 6000.3.x.
2. Attendre l'import et la résolution des paquets (OpenXR, Meta OpenXR, XR Interaction Toolkit, URP).
3. Le script `Assets/Editor/QuestProjectSetup.cs` applique automatiquement une fois les réglages Android :
   IL2CPP, ARM64, API minimum 32, Vulkan, espace de couleur linéaire.
   Ils sont rejouables via le menu **Grimclaw → Appliquer les réglages Quest 3**.
4. **Grimclaw → Basculer la plateforme sur Android** (ou File → Build Profiles → Android → Switch Platform).
5. **Edit → Project Settings → XR Plug-in Management**, onglet Android :
   cocher **OpenXR** puis le groupe de fonctionnalités **Meta Quest**.
6. **XR Plug-in Management → OpenXR** (onglet Android) : ajouter le profil d'interaction **Oculus Touch Controller Profile**
   (et **Meta Quest Touch Plus Controller Profile** pour les manettes du Quest 3).
7. **XR Plug-in Management → Project Validation** : cliquer **Fix All** jusqu'à ce qu'il ne reste plus d'erreur.
8. **Window → Package Manager → XR Interaction Toolkit → Samples** : importer **Starter Assets**
   (fournit le rig XR Origin prêt à l'emploi).
9. Valider les fichiers générés (`*.meta`, `ProjectSettings/*`, `Packages/packages-lock.json`) dans un commit.

## Lancer sur le casque

Brancher le Quest 3, accepter le débogage USB dans le casque, puis **File → Build Profiles → Android → Build And Run**.

## Paquets

| Paquet | Version |
|---|---|
| `com.unity.xr.openxr` | 1.18.1 |
| `com.unity.xr.meta-openxr` | 2.7.0 |
| `com.unity.xr.interaction.toolkit` | 3.7.0 |
| `com.unity.xr.management` | 4.7.0 |
| `com.unity.render-pipelines.universal` | 17.3.0 (alignée automatiquement sur l'éditeur) |

## Hypothèses à confirmer

- Version d'éditeur `6000.3.0f1` (Unity 6.3 LTS) : choisie par défaut, n'importe quel patch 6000.3 convient.
- Identifiant Android `com.koliaux.grimclaw` et société `koliaux` : modifiables dans `QuestProjectSetup.cs`.
- Pile Unity OpenXR + Meta OpenXR (multi‑plateforme) plutôt que le Meta XR SDK propriétaire.
