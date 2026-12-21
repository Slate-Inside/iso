# SlateOS 1.0

SlateOS 1.0 est notre première version, décembre 2026. C'est un bureau
complet construit sur Ubuntu, avec son propre bureau Slate, son Store, ses
Paramètres et son Explorateur de fichiers, les programmes et jeux Windows
avec Slate WinLayer et Slate Proton, et des mises à jour qui s'installent
d'elles-mêmes.

English: https://dl.slateinside.com/iso/1.0/release-notes-1.0.md

## Installer

Téléchargez l'image sur https://slateinside.com/fr/download/, vérifiez-la,
puis écrivez-la sur une clé USB de 8 Go ou plus avec Rufus (mode DD Image),
balenaEtcher ou Ventoy. Démarrez l'ordinateur sur la clé (souvent F12, F11,
F8 ou Échap à l'allumage), essayez SlateOS, puis cliquez sur Installer.

Une fois installé, Slate Update tient SlateOS à jour : aucun nouveau
téléchargement n'est nécessaire pour recevoir les corrections.

## Ce que vous obtenez

- **Trois bureaux.** Slate, Slate sur Hyprland, et KDE Plasma tel que KDE le
  fait. Changez dans Paramètres > Personnalisation > Environnement de bureau.
- **Programmes et jeux Windows.** Installez-les depuis le Store ou ouvrez un
  `.exe` : Slate WinLayer lance les programmes, Slate Proton les jeux Steam.
  Sans Vulkan (anciennes puces Intel), Direct3D est dessiné avec OpenGL.
- **Jeux.** Le mode jeu garde l'ordonnanceur en performance pendant toute la
  partie, et Slate Update attend la fin de votre partie avant de
  télécharger, installer ou redémarrer.
- **Compte Slate.** Connectez-vous pour garder vos réglages et votre profil.
- **Store.** Applications Linux, Flatpaks et programmes Windows au même
  endroit ; une suppression qui emporterait le bureau est refusée.
- **Noyau Slate 7.3.8** avec BBRv3 pour un réseau plus rapide.

## Problèmes connus

- Le menu de démarrage et l'installateur de cette image affichent « 2.0 ».
  C'est bien SlateOS 1.0 : après l'installation, la première mise à jour
  affiche 1.0 partout.
- Le russe n'est pas encore complet dans les Paramètres et le Store.
- Avec le thème clair, les petites icônes de dossier de l'Explorateur sont noires.

## Signaler un problème

Écrivez à bonjour@slateinside.com. Indiquez votre ordinateur, ce que vous
avez fait, ce que vous attendiez et ce qui s'est passé. Une photo de l'écran
aide.

SlateOS est construit à partir de Raye Linux 2.0 et basé sur Ubuntu. Il
n'est ni affilié à Canonical Ltd. ni approuvé par elle.
