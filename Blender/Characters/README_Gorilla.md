# README d'intégration Unity — Gorille joueur (palier B1)

> **Dernière proposition : v008 (12/12/2026)** = v007 **sans aucun pic ni corne**, **bras remontés** (mains vers 0,25-0,47 m au lieu de 0,10-0,32 m), **tête de singe cartoon** : grand masque facial clair (yeux + museau), gros yeux violets lumineux. Griffures runiques gardées. Fichiers `SK_Gorilla_v008.blend`, `Export/SK_Gorilla_v008.fbx`, `Textures/T_Gorilla_v008_BC.png`, `_Mask.png`, `_E.png`, `Renders/SK_Gorilla_v008_*.png`, `Scripts/build_SK_Gorilla_v008.py`. 5 976 triangles, 31 os, 6 points d'attache (Back recentré sur le dos à 0,156 m, LeftWrist/RightWrist à 0,445 m, ToolGrip à 0,30 m).
>
> **Proposition précédente : v007 dark fantasy (12/12/2026)** = v006 en gorille maudit : fourrure violacée sombre, visage et torse gris cendre, **yeux violets lumineux**, **trois griffures runiques lumineuses** sur le torse (la griffe de GrimClaw), petites **cornes d'os**, **touffes de poils en pointes** sur les épaules, coudes, avant-bras et une crête sur le dos. Nouvelle texture d'émission `T_Gorilla_v007_E.png` (à brancher en Emission Map dans Unity, couleur blanche, intensité ~1,6). Fichiers `SK_Gorilla_v007.blend`, `Export/SK_Gorilla_v007.fbx`, `Textures/T_Gorilla_v007_BC.png`, `_Mask.png`, `_E.png`, `Renders/SK_Gorilla_v007_*.png` (dont une vue de dos), `Scripts/build_SK_Gorilla_v007.py`. 5 872 triangles (Body 2 720, bras 1 576 chacun), 31 os, 6 points d'attache ; `Back` à (0, 0,139, 1,015) entre les pointes du dos : les sacs (B3) devront laisser passer la crête.
>
> **Proposition précédente : v006 (12/12/2026)** = v005 plus massive et expressive : tête plus grosse (sommet à 1,384 m), grands yeux, arcade épaisse, masque du visage clair, épaules et trapèzes plus larges, torse sculpté (pectoraux + ventre clairs), fourrure plus contrastée. Fichiers `SK_Gorilla_v006.blend`, `Export/SK_Gorilla_v006.fbx`, `Textures/T_Gorilla_v006_BC.png`, `Textures/T_Gorilla_v006_Mask.png`, `Renders/SK_Gorilla_v006_*.png`, `Scripts/build_SK_Gorilla_v006.py`. 5 884 triangles (Body 2 576, bras 1 654 chacun), 31 os, 6 points d'attache (Head 1,384 m, Face (0, -0,249, 1,24)).
>
> **Proposition précédente : v005 (12/12/2026)** = v004 avec les **bras collés au torse** : épaules rentrées dans le torse (x 0,235 m au lieu de 0,29), bosses d'épaule plus grosses, bras qui pendent plus près du corps. Fichiers `SK_Gorilla_v005.blend`, `Export/SK_Gorilla_v005.fbx`, `Textures/T_Gorilla_v005_BC.png`, `Textures/T_Gorilla_v005_Mask.png`, `Renders/SK_Gorilla_v005_*.png`, `Scripts/build_SK_Gorilla_v005.py`. 5 524 triangles, 31 os, 6 points d'attache, envergure estimée 2,57 m.
>
> **Proposition précédente : v004 (12/12/2026)**, version plus soignée de la v003 : vraie texture de fourrure 1024×1024 cuite (mèches + touffes + occlusion ambiante), UV dépliées (corps à gauche de l'atlas, bras à droite), visage plus travaillé (paupières, narines, bouche), **mains à 3 doigts + pouce** articulés. Fichiers `SK_Gorilla_v004.blend`, `Export/SK_Gorilla_v004.fbx`, `Textures/T_Gorilla_v004_BC.png` (couleur, sRGB) et `Textures/T_Gorilla_v004_Mask.png` (masque couleur joueur, linéaire), `Renders/SK_Gorilla_v004_*.png`, `Scripts/build_SK_Gorilla_v004.py`. 3 meshes fermés (Body 2 216, ArmL 1 654, ArmR 1 654 = **5 524 triangles**), **31 os** : par main `B_Hand`, `B_Finger1A/1B`, `B_Finger2A/2B`, `B_Finger3A/3B`, `B_ThumbA/ThumbB` (plus de `B_Fingers`/`B_Thumb`). Mêmes 6 points d'attache. Dans Unity : filtrage **Bilinear** (pas Point) pour cette texture.
>
> **Proposition précédente : v003 (12/12/2026)**, style du genre réinterprété : facettes low-poly (ombrage plat), bras très longs qui pendent presque jusqu'au sol, dos voûté, tête en avant, visage et plastron clairs. Fichiers `SK_Gorilla_v003.blend`, `Export/SK_Gorilla_v003.fbx`, `Renders/SK_Gorilla_v003_*.png`, `Scripts/build_SK_Gorilla_v003.py`. 3 meshes fermés (Body 808, ArmL 208, ArmR 208 = **1 224 triangles**), 19 os, mêmes 6 points d'attache (Head à 1,352 m, LeftWrist/RightWrist à 0,295 m, ToolGrip à 0,15 m). Hauteur 1,355 m, envergure bras tendus estimée **2,72 m**. La palette `T_Gorilla_BC` gagne une case « clair » (case 5) utilisée seulement par la v003 : les v001/v002 ne changent pas d'aspect.
>
> **Version précédente : v002 (sans jambes)**, demandée le 12/12/2026 : le gorille n'a qu'un torse flottant, une tête et deux bras, comme dans les jeux de locomotion aux mains. La v001 (avec jambes) est conservée mais n'est plus la référence.
>
> Différences v002 : fichiers `SK_Gorilla_v002.blend`, `Export/SK_Gorilla_v002.fbx`, captures `Renders/SK_Gorilla_v002_*.png`, script `Scripts/build_SK_Gorilla_v002.py` ; **3 meshes** (`SK_Gorilla_Body` 1 660 tris, `SK_Gorilla_ArmL` / `ArmR` 912 tris chacun) = **3 484 triangles** ; **19 os** (plus de `B_Thigh`, `B_Shin`, `B_Foot`) ; bas du torse fermé et arrondi à 0,588 m du sol. Le sol virtuel reste à z = 0 et les yeux à ~1,25 m : l'origine est sous le torse, au niveau du sol du joueur. Points d'attache, matériau, textures et axes identiques à la v001. Les sections ci-dessous décrivent la v001 ; tout ce qui concerne les jambes ne s'applique plus.


## 1. Contenu du lot

| Fichier | Type | Version | Rôle |
|---|---|---|---|
| `Characters/SK_Gorilla_v001.blend` | Source Blender 5.3 | v001 | Fichier de travail |
| `Characters/Export/SK_Gorilla_v001.fbx` | FBX | v001 | À importer dans Unity |
| `Characters/Textures/T_Gorilla_BC.png` | Texture 256×256 | — | Palette de couleurs (couleur de base) |
| `Characters/Textures/T_Gorilla_Mask.png` | Texture 256×256 (linéaire) | — | Masque couleur joueur : blanc = fourrure teintable, gris 60 % = arcade, noir = peau et yeux |
| `Characters/Renders/SK_Gorilla_v001_front.png`, `_threequarter.png` | Captures | — | Vue de face et de trois-quarts |
| `Characters/Renders/SK_Gorilla_v001_threequarter_posetest.png` | Capture | — | Test de pose (bras, avant-bras, tête, cuisse) |
| `Characters/Renders/SK_Gorilla_v001_front_noArmL.png`, `_threequarter_noArmL.png` | Captures | — | Bras gauche masqué : aucun trou |
| `Characters/Scripts/build_SK_Gorilla_v001.py` | Script Python | v001 | Reconstruit le gorille de zéro (procédural) |
| `Characters/Scripts/render_views.py` | Script Python | — | Refait les captures |

## 2. Échelle et axes

- 1 unité = 1 m. Hauteur (sommet du crâne) : **1,398 m**. Largeur en pose A : 1,77 m ; envergure bras tendus estimée : **≈ 2,08 m**. Profondeur : 0,35 m.
- Export : Forward `-Z`, Up `Y`, *Apply Scalings* `FBX All`, sans *leaf bones*, axe principal des os Y.
- Dans Blender le gorille regarde vers -Y ; dans Unity il regarde vers +Z.
- Toutes les transformations d'objets sont à l'identité (position 0, rotation 0, échelle 1).

## 3. Origine (pivot)

Au sol, entre les pieds (0, 0, 0). L'os `B_Root` part de l'origine.

## 4. Points d'attache

Empties exportés comme Transforms enfants des os ; axes alignés sur le personnage (haut +Y, avant +Z dans Unity).

| Nom | Os parent | Position (Blender, m) | Rôle |
|---|---|---|---|
| `Head` | `B_Head` | (0, 0, 1,398) sommet du crâne | Chapeaux, couronnes |
| `Face` | `B_Head` | (0, -0,13, 1,25) devant les yeux | Masques, lunettes |
| `Back` | `B_Chest` | (0, 0,161, 0,975) entre les omoplates | Sacs, capes |
| `LeftWrist` | `B_Hand_L` | (0,764, 0, 0,73) | Bracelets, montres |
| `RightWrist` | `B_Hand_R` | (-0,764, 0, 0,73) | Bracelets, montres |
| `ToolGrip` | `B_Hand_R` | (-0,82, -0,01, 0,65) sous la paume droite | Pioche, outils tenus |

## 5. Rig

25 os, 4 influences max par sommet (3 en pratique) :
`B_Root` → `B_Hips` → `B_Spine01` → `B_Spine02` → `B_Chest` → `B_Neck` → `B_Head` ;
par côté (`_L` / `_R`) : `B_Shoulder` → `B_UpperArm` → `B_Forearm` → `B_Hand` → `B_Fingers` + `B_Thumb` ; `B_Thigh` → `B_Shin` → `B_Foot`.
Main en « moufle » (doigts groupés + pouce) : simple à piloter par les manettes ; `B_Hand_*` commence au poignet pour suivre directement la position de la manette.

## 6. Découpe pour le démembrement

Le gorille est en **5 meshes fermés** (0 arête ouverte vérifiée après réimport), tous skinnés sur `RIG_Gorilla` :

| Mesh | Os qui le déforment | Triangles |
|---|---|---|
| `SK_Gorilla_Body` (tronc, tête, visage) | Hips, Spine01-02, Chest, Neck, Head, Shoulder_L/R | 1 916 |
| `SK_Gorilla_ArmL` / `SK_Gorilla_ArmR` | Shoulder, UpperArm, Forearm, Hand, Fingers, Thumb | 912 chacun |
| `SK_Gorilla_LegL` / `SK_Gorilla_LegR` | Hips, Thigh, Shin, Foot | 704 chacune |

Le corps a des « bosses » d'épaule et de hanche fermées sous les membres : désactiver le `SkinnedMeshRenderer` d'un membre ne laisse aucun trou. Les moignons (3 niveaux de gore) viennent au palier B2.

## 7. Matériaux et textures

| Matériau | Textures | Taille | Shader Unity conseillé |
|---|---|---|---|
| `M_Gorilla` (unique, 1 draw call par partie) | `T_Gorilla_BC` (+ `T_Gorilla_Mask` pour la teinte joueur) | 256 | URP/Simple Lit, filtrage **Point**, sans mipmaps flous |

Les UV sont en **palette** : chaque face pointe vers une case de couleur unie. Elles se chevauchent volontairement (exception à la règle des UV, voulue pour ce style). La teinte joueur demandera au palier Unity un petit shader (ou Shader Graph) : `couleur = lerp(BC, BC × couleurJoueur, Mask)`.
Aucune transparence.

## 8. Colliders

Non inclus dans le FBX : pour un avatar joueur, les colliders se posent dans Unity sur les os (capsules sur `B_UpperArm`/`B_Forearm`, sphère sur `B_Head`, capsule sur le tronc). Les membres détachés auront leur collider simple au palier B2.

## 9. LOD

Pas de LOD en v001 (5 148 triangles au total, sous le budget de 6 000). LOD1 / LOD2 prévus à la passe d'optimisation B15 si besoin.

## 10. Budgets mesurés

| Élément | Triangles | Matériaux | Textures | Os |
|---|---|---|---|---|
| Gorille complet | **5 148** / budget 6 000 | 1 / budget 1 | 256² / budget 1024² | 25 / budget 60 |

## 11. Import dans Unity (pas à pas)

1. Copier `Export/SK_Gorilla_v001.fbx` dans `Assets/Grimclaw/Art/Characters/SK_Gorilla.fbx` et les deux PNG dans `Assets/Grimclaw/Art/Characters/Textures/`.
2. Model : *Scale Factor* 1, *Convert Units* coché, *Bake Axis Conversion* coché, *Import Cameras/Lights* décochés.
3. Rig : **Generic** pour commencer (Humanoid possible plus tard : les os principaux s'y prêtent), *Avatar* : *Create From This Model*.
4. Animation : rien à importer en v001.
5. Materials : *Extract Materials*, assigner `T_Gorilla_BC` en Base Map ; texture en filtrage Point.
6. Poser le gorille à côté d'un cube de 1 m.

## 12. À vérifier par toi (Unity / casque)

- [ ] Le style te plaît (captures de face et de trois-quarts).
- [ ] Le FBX s'importe dans Unity à la bonne taille à côté d'un cube de 1 m (environ 1,4 cube de haut).
- [ ] Désactiver `SK_Gorilla_ArmL` : aucun trou bizarre.
- [ ] Les 6 Transforms `Head`, `Face`, `Back`, `LeftWrist`, `RightWrist`, `ToolGrip` apparaissent sous les os.
- [ ] Faire tourner `B_UpperArm_L` dans l'Inspector : le bras suit proprement.
