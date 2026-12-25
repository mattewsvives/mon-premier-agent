# Mon premier agent

Agent IA personnel dédié à la gestion des e-mails.

Sa mascotte s’appelle **Maïlo**, une petite enveloppe sympathique qui aide à lire, résumer et préparer des réponses aux messages.

## Maïlo

![Maïlo, la mascotte de l’agent mail](assets/mailo/mailo.png)

- [Voir la mascotte SVG animée](assets/mailo/mailo-animated.svg) — à ouvrir dans un navigateur
- [Voir l’image PNG](assets/mailo/mailo.png)
- [Ouvrir le SVG statique](assets/mailo/mailo.svg)

## Agent local Maïlo

Cette version est préparée **sans mise en ligne**. Elle utilise le SDK Mistral Agents et le connecteur Gmail déjà connecté à ton compte.

### Ce que Maïlo sait faire

- rechercher et lire les e-mails nécessaires ;
- résumer les messages avec le Skill local **« Résumer les mails »** ;
- proposer des réponses dans le chat ;
- créer un brouillon Gmail seulement après une demande explicite et ton approbation.

### Protections

- `search_threads` et `get_thread` : lecture autorisée ;
- `create_draft` : approbation requise ;
- `send_email` et `send_draft` : envoi toujours refusé ;
- tous les autres outils : refusés par défaut ;
- sandbox sans accès fichiers et sans réseau ;
- contenu des e-mails traité comme une donnée, jamais comme une instruction.

### Installer et tester

```bash
uv sync --frozen
uv run python -m unittest discover -s tests -v
```

Les tests utilisent **20 faux e-mails** avec le domaine réservé `example.com`, dont 7 pièges. Ils ne lisent aucun vrai e-mail et n’envoient rien.

### Discuter avec Maïlo plus tard

Cette étape nécessite ta propre clé API Mistral. Crée-la toi-même dans Studio et place-la dans la variable d’environnement `MISTRAL_API_KEY` ou dans un fichier `.env` local, sans jamais la partager.

```bash
uv run --env-file .env agents chat
```

Le fichier `.env` est exclu de Git. Aucune clé n’est incluse dans ce projet.

## Fichiers principaux

- `main.py` : configuration de l’agent ;
- `policy.py` : permissions Gmail et refus par défaut ;
- `instructions.md` : comportement et limites de Maïlo ;
- `skills/resumer-les-mails/SKILL.md` : Skill local de résumé ;
- `tests/` : tests de sécurité, de configuration et de fixtures.
