# 🎧 Studio de Spatialisation Audio 3D & Binaural (Audio3d)

> **Laboratoire visuel et acoustique de spatialisation sonore tridimensionnelle**, associant un environnement 3D interactif (Three.js) et le moteur audio natif du navigateur (Web Audio API avec spatialisation binaurale HRTF).

---

## 🎯 Concept & Modèle Acoustique

L'application permet d'expérimenter la spatialisation sonore temps réel pour une écoute immersive au casque :
1. **Scène 3D Interactive (Three.js)** :
   - L'auditeur (*listener*) est placé au centre de l'espace virtuel $(0, 0, 0)$.
   - Les sources sonores sont matérialisées par des sphères 3D déplaçables sur les axes $X, Y, Z$.
2. **Moteur Acoustique (Web Audio API)** :
   - `PannerNode` configuré en modèle de distance exponentiel et algorithme de convolution **HRTF** (*Head-Related Transfer Function*) pour reconstituer le filtrage spectral des oreilles et de la boîte crânienne.
   - Atténuation naturelle en fonction de la distance (loi en carré inverse).
   - Filtre passe-bas dynamique (`BiquadFilterNode`) simulant l'absorption des hautes fréquences par l'air lorsque la source s'éloigne.
3. **Trajectoires Automatisées** :
   - Mouvements orbitaux programmés (cercles, spirales, courbes en 8 / Lissajous).
   - Mode manuel avec glisser-déposer de la source sonore en temps réel.

---

## 🏗️ Structure du Dossier

```
Audio3d/
├── Audio3d.html               # Application autonome complète (Three.js CDN + Web Audio)
├── Audio3d.txt                # Spécifications architecturales (IHM, ambisonie HOA, export ADM-OSC)
└── README.md                  # Documentation technique
```

---

## 🛠️ Stack Technique

- **Moteur Graphique** : Three.js (WebGL)
- **Moteur Audio** : Web Audio API (`AudioContext`, `AudioListener`, `PannerNode`, `BiquadFilterNode`)
- **Format Audio Supporté** : MP3, WAV, OGG, FLAC (via l'explorateur de fichiers local)

---

## 🚀 Utilisation

1. Ouvrir directement `Audio3d.html` dans Google Chrome, Mozilla Firefox ou Microsoft Edge.
2. Cliquer sur **Démarrer l'AudioContext** (l'interaction utilisateur est obligatoire pour débloquer l'audio navigateur).
3. Sélectionner un fichier audio local ou activer l'oscillateur de test.
4. Déplacer la sphère sonore avec la souris ou activer une trajectoire prédéfinie.
5. **Brancher un casque audio stéréo** pour percevoir distinctement la rotation 360°, la hauteur et l'éloignement de la source.

---

## 🔍 Validation & Tests Effectués

| Test | Résultat | Notes |
|---|---|---|
| Rendu WebGL | ✅ Validé | Initialisation Three.js propre avec repère 3D |
| Graphe Web Audio | ✅ Validé | Chaînage Source -> BiquadFilter -> PannerNode -> Destination conforme |
| Import Fichier Local | ✅ Validé | Lecture via `FileReader` et `decodeAudioData` |

---

## 🤖 Guide de Reprise pour une IA

Si vous devez faire évoluer ce prototype :
1. **Intégration de Google Resonance Audio** :
   - Remplacer le `PannerNode` natif par la bibliothèque open source `Resonance Audio` pour simuler les réflexions acoustiques précoces (*early reflections*) et la réverbération de pièce selon les matériaux des murs (béton, bois, rideaux).
2. **Export Stéréo Binaural (.wav)** :
   - Ajouter un nœud `MediaStreamDestination` et utiliser `MediaRecorder` pour enregistrer en direct la session spatialisée et la télécharger en fichier WAV ou MP3.
3. **Timeline et Keyframes (voir `Audio3d.txt`)** :
   - Implémenter une barre de temps avec des points clés de coordonnées $(X,Y,Z,t)$ interpolés par courbes de Bézier cubiques.
