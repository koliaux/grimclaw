# README d'intégration Unity — <NOM DU LOT>

> Modèle à copier dans le dossier de chaque lot (ex. `Blender/Characters/README_Gorilla.md`).
> Remplacer tout ce qui est entre `< >`. Ne citer que des fichiers qui existent sur le disque.

## 1. Contenu du lot

| Fichier | Type | Version | Rôle |
|---|---|---|---|
| `<Dossier>/<Nom>_v001.blend` | Source Blender | v001 | Fichier de travail |
| `<Dossier>/Export/<Préfixe>_<Nom>_v001.fbx` | FBX | v001 | À importer dans Unity |
| `<Dossier>/Textures/T_<Nom>_BC.png` | Texture | — | Couleur de base |
| `<Dossier>/Renders/<Nom>_front.png` | Capture | — | Vérification visuelle |

## 2. Échelle et axes

- 1 unité Blender = 1 m = 1 unité Unity.
- Dimensions mesurées dans Blender (X × Y × Z) : `<0.00 × 0.00 × 0.00 m>`.
- Export FBX : Forward `-Z`, Up `Y`, *Apply Scalings* = `FBX All`, *Apply Transform* coché.
- Transformations appliquées dans Blender (rotation 0, échelle 1) : `<oui / non>`.

## 3. Origine (pivot)

- Position du pivot : `<au sol entre les pieds / au centre de masse / au point de prise / à la base>`.
- Raison : `<ex. posé au sol sans décalage>`.

## 4. Points d'attache

| Nom (Transform Unity) | Parent (os) | Rôle |
|---|---|---|
| `<Head / Face / Back / LeftWrist / RightWrist / ToolGrip>` | `<B_Head ...>` | `<ce qui s'y accroche>` |

Pour un accessoire : son pivot est le point qui vient se coller sur le point d'attache, axes alignés sur ceux du point d'attache.

## 5. Matériaux et textures

| Matériau | Textures | Taille | Shader Unity conseillé |
|---|---|---|---|
| `M_<Nom>` | `T_<Nom>_BC`, `T_<Nom>_N`, `T_<Nom>_ORM` | `<1024>` | URP/Lit (ou Simple Lit) |

Transparences : `<aucune / alpha cutout / alpha blend (justifier)>`.

## 6. Colliders

| Objet | Forme | Remarque |
|---|---|---|
| `<Nom>_COL_Box` | Box / Capsule / Sphere / Mesh convexe | Remplacé par un collider primitif Unity si possible |

Les objets `_COL` ne doivent pas être rendus : désactiver leur MeshRenderer dans Unity (ou les remplacer par des colliders primitifs).

## 7. LOD

| LOD | Triangles | Distance conseillée (Unity LOD Group, % écran) |
|---|---|---|
| `_LOD0` | `<n>` | 100 % → 40 % |
| `_LOD1` | `<n>` | 40 % → 15 % |
| `_LOD2` | `<n>` | 15 % → 3 % |

## 8. Niveaux de gore (si concerné)

| Variante | Fichier / objet | Contenu |
|---|---|---|
| `_Full` | | Chair et sang stylisés |
| `_Reduced` | | Coupure nette, presque pas de sang |
| `_Off` | | Coupure propre type jouet/fumée, aucun rouge |

## 9. Budgets mesurés

| Élément | Triangles | Matériaux | Textures | Os |
|---|---|---|---|---|
| `<objet>` | `<n>` / budget `<n>` | `<n>` | `<taille>` | `<n>` |

## 10. Import dans Unity (pas à pas)

1. Copier le FBX validé dans `Assets/Grimclaw/Art/<Catégorie>/` **sous un nom sans version** (ex. `SK_Gorilla.fbx`) pour garder les références Unity stables.
2. Inspector → Model : *Scale Factor* 1, *Convert Units* coché, *Bake Axis Conversion* coché, *Import Cameras/Lights* décochés.
3. Rig : `<Humanoid / Generic / None>` ; *Avatar* : `<Create From This Model>`.
4. Animation : `<Import Animation coché/décoché>`, clips : `<liste>`.
5. Materials : *Extract Materials* vers `Assets/Grimclaw/Art/<Catégorie>/Materials/`, puis assigner les textures.
6. Vérifier à côté d'un cube de 1 m.

## 11. À vérifier par toi (Unity / casque)

- [ ] `<vérification 1>`
- [ ] `<vérification 2>`
