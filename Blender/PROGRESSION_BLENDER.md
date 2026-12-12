# PROGRESSION_BLENDER — GRIMCLAW VR, The Cursed Kingdom

Mémoire entre les sessions Blender. Chaque palier lit ce fichier au début et le met à jour à la fin.
Dossier d'assets (racine) : `C:\Users\leopr\GRIMCLAW\Blender\` (dans le dépôt, à côté du projet Unity, hors de `Assets/` pour que Unity n'importe pas les `.blend`).

---

## Suivi des paliers

| Palier | Contenu | Prérequis | Palier Unity | Statut | Validé le |
|---|---|---|---|---|---|
| B0 | Inventaire et conventions | Aucun | 0 | VALIDÉ | 2026-12-12 |
| B1 | Gorille et rig découpable | B0 | 1 | TERMINÉ (à valider) | |
| B2 | Membres détachés, moignons et bandage | B1 | 6 | À FAIRE | |
| B3 | Sac à minerais et minerais | B1 | 4 | À FAIRE | |
| B4 | Pioches | B1 | 4 | À FAIRE | |
| B5 | Identité visuelle des classes | B1 | 7 | À FAIRE | |
| B6 | Premier lot d'accessoires cosmétiques | B1 | 10 | À FAIRE | |
| B7 | Collection complète d'accessoires | B6 | 10 | À FAIRE | |
| B8 | Village et forêt (forge, boutique, parcours) | B0 | 3 | À FAIRE | |
| B9 | Mine | B3 | 4 | À FAIRE | |
| B10 | Kit de donjon modulaire et pièges | B8 | 9 | À FAIRE | |
| B11 | Arène PvP | B8 | 11 | À FAIRE | |
| B12 | Animations | B2, B3, B4 | 4 à 11 | À FAIRE | |
| B13 | VFX (ressources pour Unity) | B2, B10 | 4 à 12 | À FAIRE | |
| B14 | Audio (liste, sources, intégration) | B0 | 3 à 11 | À FAIRE | |
| B15 | Passe finale d'export et d'optimisation Quest | B1 à B14 | 12 | À FAIRE | |
| B16 | BONUS après la V1 — Familiers | B15 | 13 | À FAIRE | |

---

## Inventaire (fait le 2026-12-12)

Recherche des fichiers `.blend`, `.blend1`, `.fbx`, `.obj`, `.glb/.gltf`, `.png`, `.tga`, `.jpg`, `.psd`, `.exr`, `.wav`, `.ogg`, `.mp3`.

| Emplacement | Résultat |
|---|---|
| Dépôt `C:\Users\leopr\GRIMCLAW` (hors `Library/`, `Logs/`, `.git/`) | **Aucun** fichier 3D, texture ou audio. `Assets/` ne contient que les réglages XR/URP générés par Unity (`XR/`, `XRI/`, `CompositionLayers/`, `Editor/`, profils URP). |
| `C:\Users\leopr\Documents\Sans titre.blend` (97 Ko, 11/12/2026) | Scène par défaut de Blender : `Cube` (6 faces), `Camera`, `Light`, matériau `Material`. **Pas un asset GrimClaw**, ignoré. |
| `Desktop`, `Downloads`, `Pictures`, `Music`, `Videos` (5 niveaux de profondeur) | Aucun `.blend` ni `.fbx`. |

Logiciel : **Blender 5.3.0** installé dans `C:\Program Files\Blender Foundation\Blender 5.3\` (pas dans le PATH). Unités de la scène par défaut : métrique, échelle 1.0.
Connecteur Blender (MCP) : **non connecté** pendant B0 (aucun Blender ouvert avec l'add-on sur le port 9876). B0 ne modélise rien, l'inventaire a été fait avec Blender en ligne de commande. **Pour B1, ouvrir Blender et démarrer le serveur de l'add-on MCP avant la session.**

Git : `.blend`, `.fbx`, `.png`, `.tga`, `.wav`, `.ogg`… sont déjà suivis par Git LFS (`.gitattributes`). Les sauvegardes `*.blend1` sont ignorées (`.gitignore`).

Conclusion : on part de zéro, rien à reprendre.

---

## Arborescence

```
Blender/
  PROGRESSION_BLENDER.md        ← ce fichier
  README_TEMPLATE_UNITY.md      ← modèle de README par lot
  Characters/  Cosmetics/  Backpacks/  Resources/  Tools/
  Village/  Forest/  Mine/  Dungeons/
  VFX/  Animations/  Audio/  Materials/  Textures/
  Gore/  Classes/
```

Dans chaque dossier de catégorie, quand il servira :

```
<Catégorie>/
  <Nom>_v001.blend      sources versionnées
  Export/               FBX versionnés (jamais écrasés)
  Textures/             textures propres au lot (sinon Blender/Textures/ pour les partagées)
  Renders/              captures de vérification (face, 3/4, gore…)
  README_<Lot>.md       copié depuis README_TEMPLATE_UNITY.md
```

Côté Unity, un FBX **validé** est copié dans `Assets/Grimclaw/Art/<Catégorie>/` sous un nom **sans version** (`SK_Gorilla.fbx`) pour que les références des prefabs restent stables.

---

## Convention de nommage

Forme générale : `<Préfixe>_<Nom>[_<Variante>][_<Côté>][_<Gore>][_LODn]` en PascalCase, sans espace ni accent.

### Préfixes

| Préfixe | Usage | Exemple |
|---|---|---|
| `SK_` | Mesh skinné (avec rig) | `SK_Gorilla` |
| `SM_` | Mesh statique | `SM_Pickaxe_Iron`, `SM_Village_Forge` |
| `RIG_` | Armature (objet Blender) | `RIG_Gorilla` |
| `B_` | Os | `B_Spine01`, `B_Forearm_L` |
| `A_` | Clip d'animation | `A_Gorilla_Idle`, `A_Bandage_Wrap` |
| `M_` | Matériau | `M_Gorilla_Fur`, `M_Gore_Full` |
| `T_` | Texture | `T_Gorilla_BC` |
| `VFX_` | Ressource VFX (mesh, flipbook) | `VFX_Dust_Flipbook` |
| `SFX_` / `AMB_` / `MUS_` | Son ponctuel / ambiance / musique | `SFX_Limb_Tear_Full` |
| `CLS_` | Élément d'identité de classe | `SM_CLS_Miner_Emblem`, `T_CLS_Surgeon_Emblem_BC` |
| `COS_` | Accessoire cosmétique | `SM_COS_Hat_Lantern_Rare` |

### Suffixes

| Suffixe | Sens |
|---|---|
| `_v001`, `_v002`… | Version de fichier `.blend` / FBX exporté. On ne réécrit jamais une version : on crée la suivante. |
| `_L` / `_R` | Côté gauche / droit (os, membres) |
| `_LOD0`, `_LOD1`, `_LOD2` | Niveaux de détail (reconnus par l'import Unity en LOD Group) |
| `_COL_Box`, `_COL_Capsule`, `_COL_Sphere`, `_COL_Mesh` | Collider simple séparé du mesh détaillé (jamais rendu) |
| `_Full` / `_Reduced` / `_Off` | Niveau de gore : Complet / Réduit / Désactivé (sans rouge) |
| `_Common` / `_Rare` / `_Epic` / `_Legendary` | Rareté, purement visuelle |
| `_BC` `_N` `_ORM` `_E` `_Mask` | Textures : couleur de base, normale, occlusion-rugosité-métal, émission, masque de couleur joueur |

### Points d'attache du gorille

Objets *Empty* parentés à un os, nommés **exactement** : `Head`, `Face`, `Back`, `LeftWrist`, `RightWrist`, `ToolGrip`. Les os portent le préfixe `B_` pour qu'aucun os ne porte le même nom qu'un point d'attache.
Orientation : axes de chaque point alignés sur ceux du personnage dans Unity (haut = +Y, avant = +Z) après export ; vérifiée et documentée dans le README du gorille au palier B1.

### Démembrement

Membres : `ArmL`, `ArmR` (le gorille n'a pas de jambes depuis B1 v002 ; `LegL`/`LegR` ne servent plus). Exemples : `SK_Gorilla_ArmL`, `SM_Gorilla_ArmL_Detached`, `SM_Stump_Shoulder_L_Full`, `SM_Bandage_Wrapped_Shoulder`.

---

## Échelle de référence

- **1 unité Blender = 1 m = 1 unité Unity.** Système métrique, *Unit Scale* 1.0, longueur en mètres.
- **Gorille joueur (proposition, à valider)** :
  - hauteur debout en appui sur les poings, sommet du crâne : **1,40 m** ;
  - yeux / caméra VR : **≈ 1,25 m** (Unity recale la tête sur la hauteur réelle du joueur) ;
  - envergure bras tendus : **≈ 2,0 m** (bras longs, pensés pour la locomotion aux mains) ;
  - largeur d'épaules : **≈ 0,75 m**.
- Origine du gorille : au sol, entre les pieds, Y Unity vers le haut, regard vers +Z Unity.
- Repères de taille pour le décor : porte de maison ≥ 2,2 m de haut et 1,2 m de large (passage d'un gorille aux bras écartés), marche ≤ 0,3 m, galerie de mine ≥ 2,5 m de haut × 2,5 m de large.

## Paramètres d'export FBX (Blender → Unity)

- Objets sélectionnés ou collection active uniquement ; *Apply Transform* coché ; *Apply Scalings* = `FBX All`.
- Forward `-Z`, Up `Y` ; côté Unity : *Bake Axis Conversion* coché.
- Armature : *Add Leaf Bones* décoché, *Primary Bone Axis* Y, *Secondary* X.
- Animation : *Bake Animation* coché, 30 i/s, une action par clip, NLA désactivé sauf besoin.
- Avant export : rotation 0, échelle 1, normales recalculées vers l'extérieur, UV sans chevauchement (sauf miroirs voulus), pas de n-gones sur les meshes skinnés.

---

## Budgets Quest (Meta Quest 3, 72–90 Hz, multijoueur)

Cible globale : **≤ 300 000 triangles visibles**, **≤ 150 draw calls** par image avec 10 gorilles à l'écran ; lumière principale en temps réel unique, le reste en lumière précalculée.

| Type d'asset | Triangles LOD0 | LOD1 / LOD2 | Matériaux | Texture max | Remarques |
|---|---|---|---|---|---|
| Gorille joueur (corps + 4 membres) | 6 000 | 3 000 / 1 200 | 1 (+1 gore) | 1024 (atlas) | ≤ 60 os, 4 influences max par sommet, couleur joueur via `_Mask` |
| Membre détaché | 1 500 | 700 | partagé avec le gorille | — | collider capsule |
| Moignon / extrémité gore | 300 | — | 1 (`M_Gore_*`) | 256 | 3 niveaux `_Full/_Reduced/_Off` |
| Bandage (rouleau, enroulé) | 400 | — | 1 | 256 | |
| Accessoire cosmétique | 300 – 1 500 | 50 % | 1 | 512 (atlas partagé) | aucune transparence |
| Emblème de classe | 200 | — | 1 | 256 | |
| Sac à minerais | 1 500 | 700 | 1 | 512 | |
| Pioche / outil | 800 – 1 500 | 50 % | 1 | 512 | |
| Minerai / cristal ramassable | 100 – 400 | — | 1 (partagé) | 256 | émission autorisée, pas de lumière |
| Filon / bloc minable | 500 – 1 500 | 50 % | 1 | 512 | |
| Petit prop de décor | 200 – 800 | 50 % | 1 | atlas de zone | |
| Prop moyen (chariot, étal) | 800 – 2 500 | 50 % / 20 % | 1 – 2 | atlas de zone | |
| Grand prop / bâtiment | 2 500 – 12 000 | 50 % / 20 % | ≤ 3 | 2048 (atlas de zone) | intérieur séparé si visitable |
| Module de donjon / mine | 500 – 3 000 | 50 % | 1 – 2 | atlas de zone | grille de 4 m |
| Arène PvP (totale) | ≤ 60 000 | — | ≤ 8 | 2048 | |
| VFX (mesh / flipbook) | ≤ 200 par mesh | — | 1 additif | 512 flipbook | ≤ 200 particules par système |
| Animation | — | — | — | — | 30 i/s, clips courts, compression Unity *Optimal* |
| Audio | — | — | — | — | maître WAV 48 kHz 24 bits, OGG Vorbis pour la livraison ; ambiances en mono spatialisé ou stéréo non spatialisé |

Règles générales : textures en puissance de 2, compression ASTC côté Unity ; pas d'alpha-blend hors VFX, alpha-cutout limité ; un seul matériau par accessoire ; atlas par zone (village, forêt, mine, donjon).

---

## Idées hors périmètre notées

- Script d'export FBX en un clic (réglages ci-dessus figés) : utile dès B1, à faire dans B1 ou B15.
- Exemple de scène Unity « étalon » (cube de 1 m, gorille, porte) pour vérifier l'échelle : côté palier Unity 0/1.

---

## Palier B0 — Inventaire et conventions
Date : 2026-12-12
Statut : TERMINÉ
Livré (chemins réels) :
- `Blender/PROGRESSION_BLENDER.md`
- `Blender/README_TEMPLATE_UNITY.md`
- 16 dossiers avec `.gitkeep` : `Blender/Characters`, `Cosmetics`, `Backpacks`, `Resources`, `Tools`, `Village`, `Forest`, `Mine`, `Dungeons`, `VFX`, `Animations`, `Audio`, `Materials`, `Textures`, `Gore`, `Classes`
- `.gitignore` : ajout de `*.blend1`
Vérifications faites (pivot, échelle, normales, UV, export) : sans objet (rien modélisé ni exporté, conformément au palier). Unités de Blender 5.3 vérifiées : métrique, échelle 1.0. Arborescence listée sur le disque.
Budgets (triangles, matériaux, textures) : voir la section « Budgets Quest ».
Problèmes restants / hors périmètre notés : connecteur Blender non connecté pendant la session (à démarrer avant B1) ; voir « Idées hors périmètre notées ».
À vérifier par moi (dans Unity ou sur casque) :
- [ ] L'inventaire liste bien ce que tu as (il n'y a aucun asset GrimClaw existant).
- [ ] Les budgets te conviennent.
- [ ] La taille du gorille (1,40 m, envergure 2,0 m) te convient.
- [ ] Le dossier d'assets `Blender/` dans le dépôt te convient.
Validation : VALIDÉ le 2026-12-12

---

## Palier B1 — Gorille et rig découpable
Date : 2026-12-12
Statut : TERMINÉ
Livré (chemins réels) :
- `Blender/Characters/SK_Gorilla_v001.blend`
- `Blender/Characters/Export/SK_Gorilla_v001.fbx`
- `Blender/Characters/Textures/T_Gorilla_BC.png`, `Blender/Characters/Textures/T_Gorilla_Mask.png`
- `Blender/Characters/README_Gorilla.md`
- `Blender/Characters/Renders/SK_Gorilla_v001_front.png`, `_threequarter.png`, `_threequarter_posetest.png`, `_front_noArmL.png`, `_threequarter_noArmL.png`
- `Blender/Characters/Scripts/build_SK_Gorilla_v001.py` (reconstruit le gorille), `Blender/Characters/Scripts/render_views.py`
Vérifications faites (pivot, échelle, normales, UV, export) :
- Pivot au sol entre les pieds ; transformations à l'identité ; hauteur 1,398 m, envergure estimée 2,08 m.
- FBX réimporté dans un Blender vierge : 5 meshes, 25 os, 6 points d'attache avec le bon os parent, 1 matériau, mêmes dimensions, 0 arête ouverte sur chaque mesh (tous fermés).
- Normales : orientées vers l'extérieur (générées par le modificateur Skin), contrôlées sur les rendus.
- UV : palette (chevauchement voulu, voir README).
- Rig : test de pose rendu (bras, avant-bras, tête, cuisse) ; bras gauche masqué rendu sans trou.
Budgets (triangles, matériaux, textures) : 5 148 triangles (budget 6 000), 1 matériau, textures 256×256, 25 os.
Problèmes restants / hors périmètre notés :
- Pas de test d'import dans Unity fait de mon côté (à faire par toi).
- Limite peau/fourrure en escalier aux poignets et chevilles (palette par face) : acceptable en style low-poly, à lisser si tu veux.
- Main en moufle (pas de doigts séparés) : choix de simplicité pour le suivi des manettes.
- Teinte couleur joueur : nécessite un petit shader côté Unity (masque fourni).
- LOD1/LOD2 et colliders d'avatar : renvoyés à B15 / côté Unity.
À vérifier par moi (dans Unity ou sur casque) :
- [ ] Les captures de face et de trois-quarts : le style te plaît ?
- [ ] FBX importé dans Unity à côté d'un cube de 1 m : bonne taille ?
- [ ] Masquer un bras (`SK_Gorilla_ArmL`) : aucun trou bizarre.
- [ ] Les 6 points d'attache sont présents sous les os.
Validation : 

### Mise à jour B1 — v002 sans jambes (2026-12-12, à ta demande)
Le gorille n'a plus de jambes : torse flottant + tête + 2 bras. La v001 reste dans le dépôt.
Livré (chemins réels) : `Blender/Characters/SK_Gorilla_v002.blend`, `Blender/Characters/Export/SK_Gorilla_v002.fbx`, `Blender/Characters/Renders/SK_Gorilla_v002_front.png`, `_threequarter.png`, `_threequarter_posetest.png`, `_front_noArmL.png`, `Blender/Characters/Scripts/build_SK_Gorilla_v002.py`.
Vérifications : FBX v002 réimporté : 3 meshes fermés (0 arête ouverte), 19 os, 6 points d'attache sur les bons os, hauteur 1,398 m, bas du torse à 0,588 m.
Budgets : 3 484 triangles (budget 6 000), 1 matériau, textures 256².
Impact sur la suite : **B2 ne fera que les 2 bras** (moignons d'épaule, bras détachés, bandage d'épaule) ; plus de jambes ni de bandage de hanche. Le critère de B1 devient « les 2 bras sont séparables ».
À vérifier par moi : mêmes points que ci-dessus, avec `SK_Gorilla_v002.fbx`.

### Mise à jour B1 — v003, style du genre réinterprété (2026-12-12, à ta demande)
D'après ton image de référence, sans recopier le modèle d'un jeu existant : facettes low-poly, bras très longs pendants, dos voûté, tête en avant, visage et plastron clairs, couleurs GrimClaw (fourrure gris sombre teintable, yeux ambre, arcade sombre).
Livré (chemins réels) : `Blender/Characters/SK_Gorilla_v003.blend`, `Blender/Characters/Export/SK_Gorilla_v003.fbx`, `Blender/Characters/Renders/SK_Gorilla_v003_front.png`, `_threequarter.png`, `_threequarter_posetest.png`, `_front_noArmL.png`, `Blender/Characters/Scripts/build_SK_Gorilla_v003.py` ; `Blender/Characters/Textures/T_Gorilla_BC.png` complétée d'une case claire (sans effet sur v001/v002).
Vérifications : FBX v003 réimporté : 3 meshes fermés (0 arête ouverte), 19 os, 6 points d'attache sur les bons os ; hauteur 1,355 m ; test de pose et bras masqué rendus.
Budgets : 1 224 triangles (budget 6 000), 1 matériau, textures 256².
Échelle : l'envergure passe à ~2,72 m (bras longs) au lieu des 2,0 m prévus au B0 ; à confirmer.
À vérifier par moi : choisir v002 ou v003 comme référence, puis mêmes tests dans Unity avec le FBX choisi.

### Mise à jour B1 — v004, plus soignée, 3 doigts (2026-12-12, à ta demande)
Version soignée de la v003 : texture de fourrure 1024 cuite (mèches, touffes, occlusion ambiante), UV dépliées, visage plus détaillé (paupières, narines, bouche), mains à 3 doigts + pouce avec 2 os par doigt.
Livré (chemins réels) : `Blender/Characters/SK_Gorilla_v004.blend`, `Blender/Characters/Export/SK_Gorilla_v004.fbx`, `Blender/Characters/Textures/T_Gorilla_v004_BC.png`, `Blender/Characters/Textures/T_Gorilla_v004_Mask.png`, `Blender/Characters/Renders/SK_Gorilla_v004_front.png`, `_threequarter.png`, `_threequarter_posetest.png` (doigts pliés), `_front_noArmL.png`, `Blender/Characters/Scripts/build_SK_Gorilla_v004.py`.
Vérifications : FBX v004 réimporté : 3 meshes fermés (0 arête ouverte, 0 arête non-manifold vérifiées dans Blender), 31 os, 6 points d'attache sur les bons os ; hauteur 1,356 m, envergure estimée 2,72 m ; test de pose avec doigts pliés rendu.
Budgets : 5 524 triangles (budget 6 000), 1 matériau, textures 1024² (budget 1024²), 31 os (budget 60).
À vérifier par moi : choisir la version de référence (v004 conseillée), puis mêmes tests dans Unity avec son FBX.

### Mise à jour B1 — v005, bras collés au torse (2026-12-12, à ta demande)
v004 avec les épaules rentrées dans le torse et les bras plus près du corps. La ressemblance demandée avec le modèle d'un jeu existant n'a pas été faite (risque de copie) ; le style reste propre à GrimClaw.
Livré (chemins réels) : `Blender/Characters/SK_Gorilla_v005.blend`, `Blender/Characters/Export/SK_Gorilla_v005.fbx`, `Blender/Characters/Textures/T_Gorilla_v005_BC.png`, `Blender/Characters/Textures/T_Gorilla_v005_Mask.png`, `Blender/Characters/Renders/SK_Gorilla_v005_front.png`, `_threequarter.png`, `_threequarter_posetest.png`, `_front_noArmL.png`, `Blender/Characters/Scripts/build_SK_Gorilla_v005.py`.
Vérifications : FBX v005 réimporté : 3 meshes fermés (0 arête ouverte), 31 os, 6 points d'attache sur les bons os ; hauteur 1,356 m.
Budgets : 5 524 triangles, 1 matériau, textures 1024², 31 os.
À vérifier par moi : mêmes tests dans Unity avec `SK_Gorilla_v005.fbx` (référence conseillée).

### Mise à jour B1 — v006, plus massive et expressive (2026-12-12, à ta demande)
Tête plus grosse et expressive, épaules massives, torse sculpté (pectoraux + ventre), fourrure plus contrastée. Style propre à GrimClaw (aucune reprise du modèle d'un autre jeu).
Livré (chemins réels) : `Blender/Characters/SK_Gorilla_v006.blend`, `Blender/Characters/Export/SK_Gorilla_v006.fbx`, `Blender/Characters/Textures/T_Gorilla_v006_BC.png`, `Blender/Characters/Textures/T_Gorilla_v006_Mask.png`, `Blender/Characters/Renders/SK_Gorilla_v006_front.png`, `_threequarter.png`, `_threequarter_posetest.png`, `_front_noArmL.png`, `Blender/Characters/Scripts/build_SK_Gorilla_v006.py`.
Vérifications : FBX v006 réimporté : 3 meshes fermés (0 arête ouverte, 0 non-manifold), 31 os, 6 points d'attache sur les bons os ; hauteur 1,384 m.
Budgets : 5 884 triangles (budget 6 000), 1 matériau, textures 1024², 31 os.
À vérifier par moi : mêmes tests dans Unity avec `SK_Gorilla_v006.fbx` (référence conseillée).

### Mise à jour B1 — v007 dark fantasy (2026-12-12, à ta demande)
Gorille maudit dans le style du projet : fourrure violacée, yeux violets lumineux, trois griffures runiques lumineuses sur le torse, cornes d'os, touffes de poils en pointes (épaules, coudes, avant-bras, crête dorsale). Codes du genre gardés (pas de jambes, bras longs, facettes) ; pas de reprise du modèle d'un autre jeu.
Livré (chemins réels) : `Blender/Characters/SK_Gorilla_v007.blend`, `Blender/Characters/Export/SK_Gorilla_v007.fbx`, `Blender/Characters/Textures/T_Gorilla_v007_BC.png`, `T_Gorilla_v007_Mask.png`, `T_Gorilla_v007_E.png`, `Blender/Characters/Renders/SK_Gorilla_v007_front.png`, `_threequarter.png`, `_back.png`, `_threequarter_posetest.png`, `_front_noArmL.png`, `Blender/Characters/Scripts/build_SK_Gorilla_v007.py`.
Vérifications : FBX v007 réimporté : 3 meshes (chaque morceau fermé, 0 arête ouverte), 31 os, 6 points d'attache sur les bons os ; hauteur 1,413 m (cornes comprises).
Budgets : 5 872 triangles (budget 6 000), 1 matériau, 3 textures 1024² (couleur, masque, émission), 31 os.
Hors périmètre noté : la crête de poils du dos impose aux sacs (B3) une forme qui la contourne ; l'émission demande dans Unity un matériau avec Emission activée.
À vérifier par moi : mêmes tests dans Unity avec `SK_Gorilla_v007.fbx` (référence conseillée), plus l'émission des yeux et des griffures.

### Mise à jour B1 — v008, sans pics, bras remontés, tête cartoon (2026-12-12, à ta demande)
Plus de touffes en pointes, de crête ni de cornes ; bras remontés ; tête de singe cartoon (grand masque facial clair, gros yeux lumineux). Griffures runiques gardées.
Livré (chemins réels) : `Blender/Characters/SK_Gorilla_v008.blend`, `Blender/Characters/Export/SK_Gorilla_v008.fbx`, `Blender/Characters/Textures/T_Gorilla_v008_BC.png`, `T_Gorilla_v008_Mask.png`, `T_Gorilla_v008_E.png`, `Blender/Characters/Renders/SK_Gorilla_v008_front.png`, `_threequarter.png`, `_threequarter_posetest.png`, `_front_noArmL.png`, `Blender/Characters/Scripts/build_SK_Gorilla_v008.py`.
Vérifications : FBX v008 réimporté : 3 meshes fermés, 31 os, 6 points d'attache sur les bons os ; hauteur 1,384 m.
Budgets : 5 976 triangles (budget 6 000), 1 matériau, 3 textures 1024², 31 os.
À vérifier par moi : mêmes tests dans Unity avec `SK_Gorilla_v008.fbx` (référence conseillée).
