"""The master deck itself: every layout with its words, in English and in French.

    python3 master.py en      writes project/, the files of a Claude Slides deck
    python3 master.py fr

To make a deck, copy the pages you need into a file of your own (see README.md) and replace the words in brackets.
L(english, french) picks the language of the deck.
"""
import sys

import guide
from kit import Deck
from layouts import *

LANG = 'fr' if 'fr' in sys.argv[1:] else 'en'
L = (lambda en, fr: fr) if LANG == 'fr' else (lambda en, fr: en)

deck = Deck(L('Aha master deck', 'Deck maître Aha'), LANG)
guide.add(deck, L)

CLIENT, LOGO = L('[Client name]', '[Nom du client]'), L('[Client logo]', '[Logo du client]')

# ---- To introduce ourselves ---------------------------------------------------------------------------------

deck.part(L('To introduce ourselves.', 'Pour se présenter.'))

deck.page('cover', L('Introduction', 'Présentation'), *cover(
    L('Blockchain engineering<br>for regulated finance.', 'L’ingénierie blockchain<br>pour la finance régulée.'),
    L('For [Client name]: who we are, what we have delivered,<br>and [the opening we see].',
      'Pour [Nom du client] : qui nous sommes, ce que nous avons livré,<br>et [l’opportunité que nous voyons].'),
    L('[Month Year]', '[Mois Année]')), night=True,
    notes=L('Keep the title for a company deck. For a project, the title names the project. No picture on this page.',
            'Gardez ce titre pour un deck de présentation. Pour un projet, le titre nomme le projet. Pas d’image sur cette page.'))

deck.page('who-we-are', L('Who we are', 'Qui nous sommes'), *who_we_are(
    L('The engineering team financial institutions<br>bring in to deliver regulated products on chain',
      'L’équipe d’ingénierie que les institutions financières<br>appellent pour livrer des produits régulés on-chain'),
    L('We design the architecture, we write the code, and we stay until you can run it.',
      'Nous concevons l’architecture, nous écrivons le code, et nous restons jusqu’à votre autonomie.'),
    [LOGO] * 3, L('Working<br>with', 'Nous<br>travaillons<br>avec'), ['[Logo]'] * 4),
    notes=L('First row: the institutions we build for. Second row: the firms, protocols and networks we work with. Official logos, official colors, and only names the client allows for this reader.',
            'Première ligne : les institutions pour qui nous construisons. Seconde ligne : les cabinets, protocoles et réseaux avec qui nous travaillons. Logos officiels, couleurs officielles, et seulement les noms que le client autorise pour ce lecteur.'))

deck.page('what-we-build', L('What we build', 'Notre offre'), *what_we_build(
    L('What we build', 'Ce que nous construisons'), L('Who it is for', 'Pour qui'),
    [(L('Stablecoins and tokenized cash', 'Stablecoins et monnaie tokenisée'),
      L('Issuance, compliance controls, integration<br>with your treasury and custody systems.', 'Émission, contrôles de conformité, intégration<br>à vos systèmes de trésorerie et de conservation.'),
      L('Banks and<br>stablecoin issuers', 'Banques et émetteurs<br>de stablecoins')),
     (L('Tokenized securities and funds', 'Titres et fonds tokenisés'),
      L('On-chain register, subscription and redemption,<br>NAV and lifecycle events.', 'Registre on-chain, souscription et rachat,<br>valeur liquidative et événements de vie.'),
      L('Asset managers<br>and depositaries', 'Sociétés de gestion<br>et dépositaires')),
     (L('Protocol integrations and developer tooling', 'Intégrations de protocoles et outils'),
      L('The smart contracts that bring a protocol onto<br>a network, and the tools its developers use.', 'Les smart contracts qui amènent un protocole sur<br>un réseau, et les outils de ses développeurs.'),
      L('Protocols<br>and networks', 'Protocoles<br>et réseaux'))]),
    notes=L('Put the reader’s own case first.', 'Commencez par le cas du lecteur.'))

deck.page('four-cases', L('Track record', 'Références'), *four_cases(
    L('What we have delivered', 'Ce que nous avons livré'), L('[X] projects, [X] of them live', '[X] projets, dont [X] en production'),
    [(LOGO, L('A bank’s euro stablecoin', 'Le stablecoin euro d’une banque'),
      L('Its deployment on [network], with the controls defined<br>with the issuer’s compliance team.', 'Son déploiement sur [réseau], avec des contrôles définis<br>avec l’équipe conformité de l’émetteur.'),
      ('live', L('Live since Q[X] [Year]', 'En production depuis le T[X] [Année]'))),
     (LOGO, L('A bank’s dollar stablecoin', 'Le stablecoin dollar d’une banque'),
      L('Architecture and design of the token, its integration<br>and the bank’s custody setup.', 'L’architecture et le design du jeton, son intégration<br>et la conservation côté banque.'),
      ('live', L('Live since Q[X] [Year]', 'En production depuis le T[X] [Année]'))),
     (LOGO, L('Tokenized money market fund', 'Un fonds monétaire tokenisé'),
      L('A share class of a fund of [X] million euros,<br>with [Depositary] as depositary.', 'Une classe de parts d’un fonds de [X] millions d’euros,<br>avec [Dépositaire] comme dépositaire.'),
      ('progress', L('In progress, launch targeted for H[X] [Year]', 'En cours, lancement visé au S[X] [Année]'))),
     (LOGO, L('Cross-chain routing protocol', 'Un protocole de routage entre réseaux'),
      L('The entire smart-contract layer of the integration.<br>Security audit by [Auditor].', 'Toute la couche de smart contracts de l’intégration.<br>Audit de sécurité par [Auditeur].'),
      ('live', L('Live since Q[X] [Year]', 'En production depuis le T[X] [Année]')))]),
    notes=L('Green only for what is live. In progress stays in progress, with its target.', 'Le vert seulement pour ce qui est en production. Ce qui est en cours le reste, avec son échéance.'))

deck.page('one-case', L('Track record', 'Références'), *one_case(
    L('A euro stablecoin,<br>live on [network]', 'Un stablecoin euro,<br>déployé sur [réseau]'), LOGO,
    L('[Client name] brought us in to deploy<br>its stablecoin on [network]. We carried<br>the architecture and the engineering<br>to handover, in [X] months.',
      '[Nom du client] nous a confié le<br>déploiement de son stablecoin sur<br>[réseau]. Nous avons porté l’architecture<br>et l’ingénierie jusqu’à la passation,<br>en [X] mois.'),
    [(L('Q[X] [Year]', 'T[X] [Année]'), L('Kickoff and architecture note', 'Lancement et note d’architecture')),
     (L('Q[X] [Year]', 'T[X] [Année]'), L('Controls defined with compliance,<br>then build and integration', 'Contrôles définis avec la conformité,<br>puis développement et intégration')),
     (L('Q[X] [Year]', 'T[X] [Année]'), L('Security audit by [Auditor],<br>then launch', 'Audit de sécurité par [Auditeur],<br>puis mise en production'))],
    L('What it changed for the client', 'Ce que cela a changé pour le client'),
    L(['[First result, with its figure.]', '[Second result.]', '[Third result.]'], ['[Premier résultat, avec son chiffre.]', '[Deuxième résultat.]', '[Troisième résultat.]'])),
    notes=L('Choose the case that looks most like the reader’s.', 'Choisissez le cas qui ressemble le plus à celui du lecteur.'))

deck.page('three-points', L('Track record', 'Références'), *three_points(
    L('We work with the networks, not only on them', 'Avec les réseaux, pas seulement dessus'),
    L('We have built on [network] since [Year], so your team does not start from zero.', 'Nous construisons sur [réseau] depuis [Année] : votre équipe ne part pas de zéro.'),
    [(L('The tools we build', 'Les outils que nous créons'), L('[Tool], [tool] and [tool],<br>used every day by the<br>network’s developers.', '[Outil], [outil] et [outil],<br>utilisés chaque jour par les<br>développeurs du réseau.')),
     (L('The integrations we deliver', 'Les intégrations livrées'), L('For banks and protocols:<br>[project], [project]<br>and [project].', 'Pour des banques et des<br>protocoles : [projet],<br>[projet] et [projet].')),
     (L('The foundation we work with', 'La fondation, à nos côtés'), L('[What we do with the<br>foundation, in one<br>sentence.]', '[Ce que nous faisons<br>avec la fondation,<br>en une phrase.]'))],
    [('[XXX]', L('projects using our tools,<br>[Month Year]', 'projets utilisent nos outils,<br>[Mois Année]')),
     ('[XX]+', L('smart-contract deployments<br>on mainnet', 'déploiements de smart<br>contracts sur le mainnet')),
     ('[X]', L('third-party<br>security audits', 'audits de sécurité<br>par des tiers'))]),
    notes=L('Date every figure. Without figures, pass an empty list: the navy field goes away.', 'Datez chaque chiffre. Sans chiffres, passez une liste vide : le champ bleu disparaît.'))

deck.page('how-we-work', L('How we work', 'Notre méthode'), *how_we_work(
    L('Alongside your teams,<br>not instead of them', 'Aux côtés de vos équipes,<br>pas à leur place'),
    'team', L('Three members of The Aha Company team at work around a table', 'Trois membres de l’équipe The Aha Company au travail autour d’une table'),
    [('key', L('You keep control', 'Vous gardez le contrôle'), L('Admin authority, keys and repositories stay yours.<br>We never hold production keys.', 'Droits d’administration, clés et dépôts restent à vous.<br>Nous ne détenons jamais les clés de production.')),
     ('calendar-check', L('We deliver against milestones', 'Nous livrons par jalons'), L('Fixed scope, dated milestones, acceptance<br>by your teams, payment on acceptance.', 'Périmètre fixé, jalons datés, recette par<br>vos équipes, paiement à la recette.')),
     ('package', L('We hand over', 'Nous transmettons'), L('Documentation, runbooks and training<br>are deliverables, not extras.', 'Documentation, procédures et formation<br>sont des livrables, pas des options.')),
     ('users-three', L('We build with compliance in the room', 'La conformité est à la table'), L('We design every control with your compliance<br>team, before the first line of code.', 'Nous concevons chaque contrôle avec votre équipe<br>conformité, avant la première ligne de code.'))],
    L('How an<br>engagement runs', 'Le déroulé<br>d’une mission'), L(['Kickoff', 'Milestone<br>builds', 'Third-party<br>audit', 'Go-live', 'Production<br>support'], ['Lancement', 'Livraisons<br>par jalon', 'Audit par<br>un tiers', 'Mise en<br>production', 'Support'])),
    notes=L('The picture is used once in a deck, in black and white.', 'Cette photo sert une seule fois par deck, en noir et blanc.'))

NAME = L('[Full name]', '[Prénom Nom]')
deck.page('people', L('The team', 'L’équipe'), *people(
    L('The people<br>you would<br>work with', 'Les personnes<br>avec qui vous<br>travaillerez'),
    L('In the USA, France<br>and Brazil, building on<br>blockchain since 2021.', 'Aux États-Unis, en France<br>et au Brésil, sur la<br>blockchain depuis 2021.'),
    [('', 'Enzo Soyer', L('Chief Executive Officer', 'CEO'), L('[Two projects]', '[Deux projets]')), ('', 'Chad Ostrowski', L('Chief Technology Officer', 'CTO'), L('[Two projects]', '[Deux projets]')),
     ('', 'Willem Wyndham', L('Chief Science Officer', 'CSO'), L('[Two projects]', '[Deux projets]'))]
    + [('', NAME, 'Principal engineer', L('[Two projects]', '[Deux projets]'))] * 4 + [('', NAME, 'Senior engineer', L('[Two projects]', '[Deux projets]'))] * 3),
    notes=L('Square portraits in black and white, all the same size (portrait.py prepares them). Under each name, the two projects that speak to this reader. Fewer people is fine: keep those who will work on the project.',
            'Portraits carrés en noir et blanc, tous de la même taille (portrait.py les prépare). Sous chaque nom, les deux projets qui parlent à ce lecteur. Moins de monde, c’est très bien : gardez ceux qui travailleront sur le projet.'))

deck.page('networks', L('Networks', 'Réseaux'), *networks(
    L('Networks we can build on', 'Les réseaux sur lesquels nous construisons'), L('The same team and the same standards. The use case decides.', 'La même équipe, les mêmes standards. C’est le cas d’usage qui décide.'),
    [(L('[Network logo]', '[Logo du réseau]'), L('When you need issuer controls at the asset level', 'Quand l’émetteur doit contrôler l’actif lui-même'), L('Authorization, freeze and clawback are built into the network.', 'Autorisation, gel et reprise font partie du réseau.')),
     (L('[Network logo]', '[Logo du réseau]'), L('When confidentiality is a requirement', 'Quand la confidentialité est une exigence'), L('Privacy at transaction level, for securities and collateral.', 'Des transactions confidentielles, pour les titres et le collatéral.')),
     (L('[Network logo]', '[Logo du réseau]'), L('When you need predictable execution', 'Quand l’exécution doit être prévisible'), L('A UTxO ledger, with programmable tokens for issuer controls.', 'Un registre UTxO, avec des jetons programmables pour l’émetteur.')),
     (L('[Network logo]', '[Logo du réseau]'), L('When a product needs on-chain liquidity', 'Quand le produit a besoin de liquidité'), L('Most of it sits on Ethereum and EVM chains.', 'L’essentiel se trouve sur Ethereum et les réseaux EVM.'))]),
    notes=L('Never rank networks against each other: each one answers a need. Also works for partners, depositaries or custodians.', 'Ne classez jamais les réseaux entre eux : chacun répond à un besoin. La page sert aussi pour des partenaires, des dépositaires ou des conservateurs.'))

deck.page('quote', L('What clients say', 'Ce qu’ils en disent'), *quote(
    L('“[What the client says about the project, in two or three sentences. Word for word, with a written agreement.]”', '« [Ce que le client dit du projet, en deux ou trois phrases. Mot pour mot, avec son accord écrit.] »'),
    LOGO, L('[Full name]', '[Prénom Nom]'), L('[Role], [Company]', '[Fonction], [Société]')),
    notes=L('Get the agreement in writing, for the words, the name and the logo.', 'Obtenez l’accord par écrit, pour les mots, le nom et le logo.'))

# ---- To make the case ---------------------------------------------------------------------------------------

deck.part(L('To make the case.', 'Pour convaincre.'))

deck.page('problem', L('The problem', 'Le problème'), *problem(
    L('Positions, orders<br>and commissions<br>live in four back<br>offices.', 'Positions, ordres<br>et commissions<br>vivent dans quatre<br>back-offices.'),
    L('A shared register replaces the copies<br>with one record everyone works from.', 'Un registre partagé remplace les copies<br>par une seule version, commune à tous.'),
    [(L('Orders', 'Les ordres'), L('Sent by file, then keyed in again<br>at every step.', 'Envoyés par fichier, puis ressaisis<br>à chaque étape.')),
     (L('Positions', 'Les positions'), L('Each party keeps its own copy. Month-end<br>starts with gaps to explain.', 'Chacun tient sa copie. La clôture<br>commence par des écarts à expliquer.')),
     (L('Commissions', 'Les commissions'), L('Computed on both sides,<br>then disputed by email.', 'Calculées des deux côtés,<br>puis contestées par e-mail.'))]),
    notes=L('Use the client’s own words for the problem. If they would not say it like this, change it.', 'Dites le problème avec les mots du client. S’il ne le dirait pas comme cela, changez la phrase.'))

deck.page('figure', L('Why it matters', 'Pourquoi c’est important'), *figure(
    L('€[X]M', '[X] M€'), L('under management in [fund name],<br>now open to a new distribution channel', 'd’encours dans [nom du fonds],<br>désormais ouvert à un nouveau canal de distribution'), L('Source: [Source], [Date]', 'Source : [Source], [Date]')),
    notes=L('One figure the reader will repeat to a colleague. Always with its source and its date.', 'Un chiffre que le lecteur répétera à un collègue. Toujours avec sa source et sa date.'))

deck.page('four-reasons', L('Why it matters', 'Pourquoi c’est important'), *four_reasons(
    L('What [network] gives a [product]', 'Ce que [réseau] apporte à un [produit]'), L('Four reasons, and none of them needs a new system on your side.', 'Quatre raisons, et aucune n’impose un nouveau système de votre côté.'),
    [(L('Already<br>there', 'C’est<br>déjà là'), L('The settlement asset is live on the network today.', 'L’actif de règlement est déjà sur le réseau.')), (L('Native<br>controls', 'Contrôles<br>natifs'), L('Authorization, freeze and clawback, at the asset level.', 'Autorisation, gel et reprise, au niveau de l’actif.')),
     (L('Low<br>cost', 'Coût<br>faible'), L('Under [X] cent per operation, final in [X] seconds.', 'Moins de [X] centime par opération, finale en [X] secondes.')), (L('In good<br>company', 'En bonne<br>compagnie'), L('[Institutions] already issue and settle on it.', '[Institutions] y émettent déjà.'))]),
    notes=L('Four at most. If one is weaker, leave it out.', 'Quatre au plus. Si l’une est plus faible, retirez-la.'))

deck.page('two-audiences', L('What it changes', 'Ce que cela change'), *two_audiences(
    L('What it changes', 'Ce que cela change'), L('For you, and for the insurer you bring to the table.', 'Pour vous, et pour l’assureur que vous amenez autour de la table.'),
    [(L('For [Client name]', 'Pour [Nom du client]'), [(L('Faster month-end', 'Une clôture plus rapide'), L('You read a report you already agree with.', 'Vous lisez un état déjà partagé.')), (L('Fewer disputes', 'Moins de litiges'), L('They are settled on the record, not by email.', 'Ils se règlent sur le registre, pas par e-mail.')),
                                                     (L('Room to grow', 'De la place pour grandir'), L('A new insurer joins without a new project.', 'Un nouvel assureur arrive sans nouveau projet.'))]),
     (L('For [Insurer]', 'Pour [Assureur]'), [(L('One feed', 'Un seul flux'), L('Orders arrive once, already checked.', 'Les ordres arrivent une fois, déjà contrôlés.')), (L('Clear commissions', 'Des commissions claires'), L('Bases and amounts agreed before the invoice.', 'Assiettes et montants convenus avant la facture.')),
                                                 (L('No new back office', 'Pas de nouveau back-office'), L('Its books stay the source of truth.', 'Ses livres restent la référence.'))])],
    [(L('[X] days', '[X] jours'), L('for the month-end close', 'pour la clôture mensuelle')), ('[X] %', L('fewer reconciliation gaps', 'd’écarts en moins')), ('[X]', L('files removed per month', 'fichiers en moins par mois')), ('[X] h', L('to settle a dispute', 'pour régler un litige'))]),
    notes=L('Same number of lines on both sides: neither one is the afterthought.', 'Autant de lignes de chaque côté : aucun des deux n’est un oubli.'))

deck.page('before-after', L('Results', 'Résultats'), *before_after(
    L('Before and after the shared register', 'Avant et après le registre partagé'), L('Measured on [scope], [Date] to [Date]', 'Mesuré sur [périmètre], du [Date] au [Date]'), (L('Before', 'Avant'), L('After', 'Après')),
    [(L('Month-end close', 'Clôture mensuelle'), L('[X] days', '[X] jours'), L('[X] days', '[X] jours'), L('[X] % faster', '[X] % plus vite')), (L('Reconciliation gaps,<br>per month', 'Écarts de rapprochement,<br>par mois'), '[X]', '[X]', L('[X] % fewer', '[X] % en moins')),
     (L('Settlement time', 'Délai de règlement'), L('T+[X]', 'J+[X]'), '[X] min', L('Same day', 'Le jour même')), (L('Cost per order', 'Coût par ordre'), '[X] €', '[X] €', L('[X] % lower', '[X] % de moins'))]),
    notes=L('Measured figures only, with the scope and the dates. A target is a target: say so.', 'Uniquement des chiffres mesurés, avec le périmètre et les dates. Un objectif reste un objectif : dites-le.'))

deck.page('chart', L('Traction', 'Traction'), *chart(
    L('Subscriptions per month', 'Souscriptions par mois'),
    [(L('M', 'M') + str(i + 1), value, '[X]') for i, value in enumerate((18, 27, 31, 42, 48, 60, 69, 84))],
    L('[The takeaway:<br>what the chart shows]', '[La conclusion :<br>ce que montre<br>le graphique]'), L('[What explains it, if it helps the reader.]', '[Ce qui l’explique, si cela aide le lecteur.]'), L('Source: [Source], [Date]. Unit: [unit].', 'Source : [Source], [Date]. Unité : [unité].')),
    notes=L('One chart, one conclusion. The bar that matters is navy, the others are not.', 'Un graphique, une conclusion. La barre qui compte est en bleu, les autres non.'))

STRONG, PART, WEAK = L('Strong', 'Fort'), L('Partial', 'Partiel'), L('Weak', 'Faible')
deck.page('comparison', L('How we compare', 'Comparaison'), *comparison(
    L('How we compare', 'Comment choisir'), L('[Criteria agreed with the client], rated on what each option has delivered', '[Critères choisis avec le client], notés sur ce que chaque option a livré'),
    L(['Criterion', 'The Aha Company', 'Generalist IT firm', 'In-house team'], ['Critère', 'The Aha Company', 'ESN généraliste', 'Équipe interne']),
    [(L('Depth on [network]', 'Maîtrise de [réseau]'), STRONG, WEAK, PART), (L('Audits and compliance', 'Audits et conformité'), STRONG, PART, PART), (L('Time to first release', 'Délai de première livraison'), STRONG, PART, WEAK),
     (L('Work with the foundations', 'Travail avec les fondations'), STRONG, WEAK, WEAK), (L('Knowledge stays with you', 'Le savoir reste chez vous'), PART, WEAK, STRONG), (L('Cost', 'Coût'), PART, PART, STRONG)],
    L('Our own assessment, based on [sources].', 'Notre propre évaluation, à partir de [sources].')),
    notes=L('Give the others their strong points: a page where we win everywhere is not believed. Never name a competitor.', 'Laissez aux autres leurs points forts : personne ne croit une page où nous gagnons partout. Ne nommez jamais un concurrent.'))

GET, TEAM, TIME = L('What you get', 'Ce que vous obtenez'), L('Team', 'L’équipe'), L('Duration', 'La durée')
deck.page('three-offers', L('Working together', 'Travailler ensemble'), *three_offers(
    L('Three ways to work with us', 'Trois façons de travailler avec nous'), L('Each one is something we already do with another institution.', 'Chacune est une formule que nous pratiquons déjà avec une autre institution.'),
    [(L('Scoping study', 'Étude de cadrage'), L('To take a first decision<br>on a use case', 'Pour prendre une première<br>décision sur un cas d’usage'), [(GET, L('Architecture note,<br>cost and timeline', 'Note d’architecture,<br>coût et calendrier')), (TEAM, L('[X] engineers', '[X] ingénieurs')), (TIME, L('[X] weeks', '[X] semaines'))]),
     (L('Pilot build', 'Projet pilote'), L('To run a product in production<br>on one scope', 'Pour un produit en production<br>sur un premier périmètre'), [(GET, L('Contracts, platform,<br>integration and audit', 'Contrats, plateforme,<br>intégration et audit')), (TEAM, L('[X] engineers', '[X] ingénieurs')), (TIME, L('[X] months', '[X] mois'))]),
     (L('Staff augmentation', 'Staff augmentation'), L('To strengthen a team<br>that already builds', 'Pour renforcer une équipe<br>qui construit déjà'), [(GET, L('Senior engineers inside<br>your team, and reviews', 'Des ingénieurs seniors<br>dans votre équipe')), (TEAM, L('[X] engineers', '[X] ingénieurs')), (TIME, L('From [X] months', 'À partir de [X] mois'))])],
    recommended=L('What we recommend', 'Notre recommandation')),
    notes=L('No price on this page unless the client asked for one: it then becomes a last line on each tile.', 'Pas de prix sur cette page, sauf si le client l’a demandé : il devient alors la dernière ligne de chaque tuile.'))

# ---- To explain ---------------------------------------------------------------------------------------------

deck.part(L('To explain.', 'Pour expliquer.'))

deck.page('flow', L('How it works', 'Comment ça marche'), *flow(
    L('A fund, subscribed and redeemed on chain', 'Un fonds souscrit et racheté on-chain'), L('Four steps, and one register everyone works from.', 'Quatre étapes, et un seul registre, le même pour tous.'),
    [(L('Investor subscribes', 'L’investisseur souscrit'), L('Euro stablecoin in', 'Un stablecoin euro entre')), (L('Units issued', 'Parts émises'), L('On chain', 'On-chain')), (L('NAV updates', 'La VL est publiée'), L('And the day’s net order', 'Avec l’ordre net du jour')), (L('Investor redeems', 'L’investisseur sort'), L('Euro stablecoin out', 'Un stablecoin euro sort'))],
    L('Who is<br>involved', 'Qui<br>intervient'), [(CLIENT, L('Fund manager', 'Société de gestion')), (L('[Depositary]', '[Dépositaire]'), L('Depositary', 'Dépositaire')), (L('[Issuer]', '[Émetteur]'), L('Euro stablecoin', 'Stablecoin euro')), ('The Aha Company', L('Platform and integrations', 'Plateforme, intégration'))],
    L('What it<br>changes', 'Ce que<br>cela change'), L(['Order and settlement<br>in the same transaction', 'One register instead<br>of three to reconcile', 'Cash and units move<br>on the same rail'], ['Ordre et règlement dans<br>la même transaction', 'Un registre au lieu de<br>trois à rapprocher', 'Espèces et parts<br>sur le même rail'])),
    notes=L('Four steps at most: a longer process goes on the next page.', 'Quatre étapes au plus : un processus plus long va sur la page suivante.'))

deck.page('six-steps', L('How it works', 'Comment ça marche'), *six_steps(
    L('A [product], step by step', 'Un [produit], pas à pas'), L('The product does not change. The register and the settlement do.', 'Le produit ne change pas. Le registre et le règlement, si.'),
    [(L('Issue decided', 'Émission décidée'), L('The issuer sets the terms, under its existing programme.', 'L’émetteur fixe les termes, dans son programme existant.')), (L('Token created', 'Jeton créé'), L('An asset mirrors the security, with its controls.', 'Un actif reflète le titre, avec ses contrôles.')),
     (L('Investors subscribe', 'Souscription'), L('Paid in euro stablecoin, delivery against payment.', 'Payée en stablecoin euro, livraison contre paiement.')), (L('Life of the product', 'Vie du produit'), L('Coupons and events are applied by the contract.', 'Coupons et événements sont appliqués par le contrat.')),
     (L('Redemption', 'Remboursement'), L('Tokens burned, stablecoin paid back.', 'Jetons détruits, stablecoin rendu.')), (L('Reporting', 'Reporting'), L('Register and venue reconciled every day.', 'Registre et plateforme rapprochés chaque jour.'))],
    (L('Stays with the issuer', 'Reste chez l’émetteur'), L(['Legal form and prospectus', 'Pricing and hedging', 'Listing on the regulated venue'], ['Forme juridique et prospectus', 'Prix et couverture', 'Cotation sur la plateforme régulée'])),
    (L('Goes on chain', 'Passe on-chain'), L(['The register of holders', 'Settlement in euro stablecoin', 'Life-cycle events'], ['Le registre des porteurs', 'Le règlement en stablecoin euro', 'Les événements de vie']))),
    notes=L('The navy field answers the first question of a compliance team: what really moves?', 'Le champ bleu répond à la première question d’une équipe conformité : qu’est-ce qui bouge vraiment ?'))

deck.page('today-target', L('How it works', 'Comment ça marche'), *today_target(
    L('Today, and with a shared register', 'Aujourd’hui, et avec un registre partagé'), L('The insurer stays the source of truth. What changes is where the truth is written.', 'L’assureur reste la référence. Ce qui change, c’est l’endroit où tout s’écrit.'),
    (L('Today', 'Aujourd’hui'), L('Four copies', 'Quatre copies')), (L('Target', 'Demain'), L('One record', 'Une seule version')),
    [('end', L('Investor', 'Client final')), ('you', CLIENT), ('third', L('[Insurer]', '[Assureur]')), ('third', L('[Asset manager]', '[Gérant]'))], L('file', 'fichier'), L('Own copy', 'Sa copie'),
    L('Shared register: positions, orders and commissions', 'Registre partagé : positions, ordres et commissions'),
    [(L('What stays', 'Ce qui reste'), L('Contracts, KYC and<br>the insurer’s books of record.', 'Les contrats, le KYC<br>et les livres de l’assureur.')), (L('What changes', 'Ce qui change'), L('Orders and positions are<br>written once, in one place.', 'Ordres et positions s’écrivent<br>une fois, au même endroit.')), (L('What goes away', 'Ce qui disparaît'), L('Files, re-keying and<br>month-end reconciliation.', 'Fichiers, ressaisies et<br>rapprochement de fin de mois.'))]),
    notes=L('Boxes: full navy for the client, dashed for third parties, a thin line for investors.', 'Les cadres : bleu plein pour le client, pointillés pour les tiers, trait fin pour les investisseurs.'))

deck.page('scope', L('Scope', 'Périmètre'), *scope(
    L('What goes on the register, and what stays off it', 'Ce qui va dans le registre, et ce qui reste dehors'), L('Enough to agree on positions and commissions. Nothing that identifies a client.', 'De quoi s’accorder sur les positions et les commissions. Rien qui identifie un client.'),
    (L('On the register', 'Dans le registre'), L(['Pseudonymized contract and fund identifiers', 'Positions per contract and per fund', 'Orders and their status', 'Commission bases and amounts'], ['Identifiants pseudonymisés', 'Positions par contrat et par fonds', 'Ordres et statut des ordres', 'Assiettes et montants de commissions'])),
    (L('Stays off it', 'Reste en dehors'), L(['Client names and personal data', 'KYC files', 'Bank details and payments', 'Contract documents'], ['Noms des clients et données personnelles', 'Dossiers KYC', 'Coordonnées bancaires et paiements', 'Documents contractuels'])),
    L('Still<br>to decide', 'Encore<br>à décider'), [(L('Who runs the<br>register nodes?', 'Qui opère les<br>nœuds du registre ?'), L('[Name], by [Date]', '[Nom], d’ici le [Date]')), (L('Which insurer<br>joins the pilot?', 'Quel assureur<br>rejoint le pilote ?'), L('[Name], by [Date]', '[Nom], d’ici le [Date]')), (L('Which data needs<br>the DPO’s sign-off?', 'Quelles données le<br>DPO doit-il valider ?'), L('[Name], by [Date]', '[Nom], d’ici le [Date]'))]),
    notes=L('What stays out matters as much as what is in: it is what a risk team reads first.', 'Ce qui reste dehors compte autant que le reste : c’est ce qu’une équipe risques lit en premier.'))

deck.page('architecture', L('Architecture', 'Architecture'), *architecture(
    L('How the platform fits into your systems', 'La place de la plateforme dans vos systèmes'), L('Your systems keep the last word. We add two layers, and nothing replaces what you run.', 'Vos systèmes gardent le dernier mot. Nous ajoutons deux couches, sans rien remplacer.'),
    [(L('Your systems', 'Vos systèmes'), [('you', 'Core banking', L('Accounts and cash', 'Comptes et espèces')), ('you', L('Order management', 'Gestion des ordres'), L('Subscriptions, redemptions', 'Souscriptions, rachats')), ('you', L('KYC and compliance', 'KYC et conformité'), L('Who may hold the units', 'Qui peut détenir les parts'))]),
     (L('Our platform', 'La plateforme'), [('aha', L('Investor app', 'Application investisseur'), L('In your brand', 'À vos couleurs')), ('aha', L('Netting', 'Compensation'), L('One net order a day', 'Un ordre net par jour')), ('aha', L('Monitoring', 'Supervision'), L('Alerts and reports', 'Alertes et rapports'))]),
     (L('On chain', 'On-chain'), [('chain', L('Fund share contract', 'Contrat de parts'), L('Issue, transfer, freeze', 'Émission, transfert, gel')), ('chain', L('Euro stablecoin', 'Stablecoin euro'), L('Settlement', 'Règlement'))]),
     (L('Third parties', 'Les tiers'), [('third', L('[Custodian]', '[Conservateur]'), L('Signing keys', 'Clés de signature')), ('third', L('[Transfer agent]', '[Teneur de registre]'), L('Official register', 'Registre officiel')), ('third', L('[Depositary]', '[Dépositaire]'), L('Control of the assets', 'Contrôle des actifs'))])]),
    notes=L('Never draw us as the operator of the client’s production. Four layers at most: a detailed diagram goes in the appendix, on its own page.', 'Ne nous dessinez jamais comme l’exploitant de la production du client. Quatre couches au plus : un schéma détaillé va en annexe, sur sa propre page.'))

deck.page('sequence', L('How it works', 'Comment ça marche'), *sequence(
    L('One subscription, message by message', 'Une souscription, message par message'),
    [('end', L('Investor', 'Investisseur')), ('aha', L('Platform', 'Plateforme')), ('you', CLIENT), ('chain', L('Fund contract', 'Contrat de parts')), ('third', L('[Transfer agent]', '[Teneur de registre]'))],
    [(0, 1, L('1. Order', '1. Ordre')), (1, 2, L('2. KYC check', '2. Contrôle KYC')), (2, 1, L('3. Approved', '3. Validé'), 'dashed'), (1, 3, L('4. Euro stablecoin and order', '4. Stablecoin euro et ordre')), (3, 4, L('5. Net order', '5. Ordre net')), (4, 3, L('6. Confirmed', '6. Confirmé'), 'dashed'), (3, 0, L('7. Fund units', '7. Parts du fonds'))]),
    notes=L('Full line: an instruction or an asset. Dashed line: an answer. Eight messages at most.', 'Trait plein : une instruction ou un actif. Pointillés : une réponse. Huit messages au plus.'))

deck.page('day', L('How it works', 'Comment ça marche'), *day(
    L('One day of the fund, hour by hour', 'Une journée du fonds, heure par heure'), L('Orders come in at any time. Everything else follows the fund’s daily cycle.', 'Les ordres arrivent à toute heure. Le reste suit le cycle quotidien du fonds.'),
    [(L('Any time', '24 h/24'), L('Orders come in', 'Les ordres arrivent'), L('Subscriptions and redemptions, with their stablecoin', 'Souscriptions et rachats, avec leur stablecoin'), L('Investors', 'Investisseurs')), ('[12:00]', L('Cut-off', 'Heure limite'), L('Orders received later go to the next day', 'Les ordres suivants passent au lendemain'), L('Fund contract', 'Contrat de parts')),
     ('[12:05]', L('Net order sent', 'Ordre net envoyé'), L('Subscriptions less redemptions, one amount', 'Souscriptions moins rachats, un seul montant'), L('Platform', 'Plateforme')), ('[16:00]', L('NAV published', 'VL publiée'), L('Computed by the fund administrator, as today', 'Calculée par le valorisateur, comme aujourd’hui'), L('[Administrator]', '[Valorisateur]')),
     ('[17:00]', L('Units and cash delivered', 'Parts et espèces livrées'), L('In the same transaction', 'Dans la même transaction'), L('Fund contract', 'Contrat de parts')), ('[18:00]', L('Registers compared', 'Registres comparés'), L('The chain against the transfer agent’s books', 'La blockchain face aux livres du teneur de registre'), L('[Transfer agent]', '[Teneur de registre]'))], 1),
    notes=L('The navy row is the hour everybody must know.', 'La ligne bleue est l’heure que tout le monde doit connaître.'))

deck.page('fact-sheet', L('Appendix', 'Annexe'), *fact_sheet(
    L('[Token] on [network],<br>the design', '[Jeton] sur [réseau],<br>le design'), L('What we designed, built and<br>integrated, with the controls the<br>issuer’s compliance team defined.', 'Ce que nous avons conçu, construit<br>et intégré, avec les contrôles définis<br>par la conformité de l’émetteur.'),
    [(L('Network', 'Réseau'), L('[Network]', '[Réseau]')), (L('Built', 'Réalisation'), L('Q[X] to Q[X] [Year]', 'T[X] à T[X] [Année]')), (L('Audit', 'Audit'), L('[Auditor], [Month Year]', '[Auditeur], [Mois Année]')), (L('Status', 'Statut'), L('Live since [Month Year]', 'En production'))],
    [(L('The asset', 'L’actif'), L('A native asset of the network, so wallets and exchanges<br>support it without custom code.', 'Un actif natif du réseau : wallets et plateformes<br>l’acceptent sans développement.')), (L('The admin contract', 'Le contrat d’administration'), L('Issuance, allow list, freeze and clawback, each with its<br>own role and signatures.', 'Émission, liste blanche, gel et reprise, chacun avec<br>son rôle et ses signatures.')),
     (L('The limits', 'Les limites'), L('Pause and caps, set with the issuer’s compliance team.', 'Pause et plafonds, fixés avec la conformité de l’émetteur.')), (L('The integration', 'L’intégration'), L('Connected to the issuer’s custody and treasury systems,<br>with monitoring.', 'Reliée à la conservation et à la trésorerie<br>de l’émetteur, avec supervision.'))]),
    notes=L('An appendix page looks like the others: the band says Appendix, that is all.', 'Une page d’annexe ressemble aux autres : le bandeau dit Annexe, et c’est tout.'))

deck.page('glossary', L('Glossary', 'Glossaire'), *glossary(
    L('Twelve words to follow the rest', 'Douze mots pour suivre la suite'),
    [(L('Tokenize', 'Tokeniser'), L('To represent an asset as a token on a blockchain.', 'Représenter un actif par un jeton sur une blockchain.')), ('Stablecoin', L('A token backed one for one by a currency, here the euro.', 'Un jeton adossé à une monnaie, un pour un, ici l’euro.')), ('Smart contract', L('Code on the blockchain that applies the asset’s rules.', 'Du code sur la blockchain qui applique les règles de l’actif.')),
     ('Wallet', L('An address that holds tokens, controlled by a private key.', 'Une adresse qui détient des jetons, contrôlée par une clé privée.')), (L('Custodian', 'Conservateur'), L('The regulated firm that keeps the issuer’s keys.', 'L’acteur régulé qui garde les clés de l’émetteur.')), (L('Allow list', 'Liste blanche'), L('The investors who may hold the token, after KYC.', 'Les investisseurs qui peuvent détenir le jeton, après KYC.')),
     ('Clawback', L('The issuer’s power to take a token back, on a court order for example.', 'Le pouvoir de reprendre un jeton, sur décision de justice par exemple.')), (L('Netting', 'Compensation'), L('Setting subscriptions against redemptions, to settle one amount.', 'Souscriptions moins rachats, pour ne régler qu’un seul montant.')), (L('NAV', 'VL'), L('The value of one unit of the fund, published once a day.', 'La valeur d’une part du fonds, publiée une fois par jour.')),
     (L('Transfer agent', 'Teneur de registre'), L('Keeps the official register of the fund’s holders.', 'Tient le registre officiel des porteurs du fonds.')), ('Mainnet', L('The live network, as opposed to the testnet used for trials.', 'Le réseau de production, par opposition au testnet des essais.')), (L('[Term]', '[Terme]'), L('[One sentence, without another term that needs explaining.]', '[Une phrase, sans autre mot à expliquer.]'))]),
    notes=L('For readers who are not specialists. Only the words this deck really uses.', 'Pour des lecteurs qui ne sont pas du métier. Uniquement les mots que ce deck emploie.'))

# ---- To run a project ---------------------------------------------------------------------------------------

deck.part(L('To run a project.', 'Pour piloter un projet.'))

MIN = '[XX] min'
deck.page('agenda', L('Agenda', 'Ordre du jour'), *agenda(
    L('What we<br>will cover', 'Ce que nous<br>allons voir'), L('[Client name] workshop,<br>[Date], [place]', 'Atelier [Nom du client],<br>[Date], [lieu]'), L('[X] hours', '[X] heures'),
    [(L('Where the project stands', 'Où en est le projet'), L('What is delivered, what is left', 'Ce qui est livré, ce qui reste'), MIN), (L('How it works', 'Comment ça marche'), L('Architecture and daily cycle', 'Architecture et cycle quotidien'), MIN), (L('Live demo', 'Démonstration'), L('A subscription on testnet', 'Une souscription sur testnet'), MIN),
     (L('Scenarios', 'Scénarios'), L('Three options with [Third party]', 'Trois options avec [Tiers]'), MIN), (L('Decisions', 'Décisions'), L('What we need to settle today', 'Ce qu’il faut trancher aujourd’hui'), MIN), (L('Next steps', 'Prochaines étapes'), L('The next 30 days', 'Les 30 prochains jours'), MIN)]),
    notes=L('Six parts at most, each with its time. Decisions come before next steps.', 'Six parties au plus, chacune avec sa durée. Les décisions viennent avant les prochaines étapes.'))

deck.page('objectives', L('Objectives', 'Objectifs'), *objectives(
    L('[Two hours], three results', '[Deux heures], trois résultats'),
    [(L('Align', 'S’aligner'), L('The same picture for everyone: what is delivered,<br>what is missing, who does what.', 'La même vision pour tous : ce qui est livré,<br>ce qui manque, qui fait quoi.')), (L('Decide', 'Décider'), L('The [X] decisions that set the path to launch.', 'Les [X] décisions qui fixent le chemin jusqu’au lancement.')), (L('Commit', 'S’engager'), L('An owner and a date for each action of the next 30 days.', 'Un responsable et une date pour chaque action<br>des 30 prochains jours.'))]), night=True,
    notes=L('Read it out at the start, come back to it at the end.', 'Lisez-la au début, revenez-y à la fin.'))

deck.page('roadmap', L('Roadmap', 'Feuille de route'), *roadmap(
    L('A pilot in three steps', 'Un pilote en trois étapes'), L('Small, dated, and useful whatever comes next.', 'Modeste, daté, et utile quelle que soit la suite.'),
    [(L('Now', 'Maintenant'), L('Scope and measures', 'Périmètre et mesures'), L('One product line, one insurer, and what we will judge the pilot on.', 'Une ligne de produits, un assureur, et ce qui jugera le pilote.')), (L('Q[X] [Year]', 'T[X] [Année]'), L('Side by side', 'En parallèle'), L('The register runs next to today’s files, compared line by line.', 'Le registre tourne à côté des fichiers, comparés ligne à ligne.')), (L('Q[X] [Year]', 'T[X] [Année]'), L('In production', 'En production'), L('Files are switched off on the pilot scope. Other insurers can join.', 'Les fichiers s’arrêtent sur le pilote. D’autres assureurs arrivent.'))],
    (L('What you get', 'Ce que vous obtenez'), L(['A scoping note and agreed measures', 'A line-by-line comparison report', 'A register in production on the pilot scope'], ['Une note de cadrage et des mesures validées', 'Un rapport de comparaison ligne à ligne', 'Un registre en production sur le pilote'])),
    (L('What we need from you', 'Ce qu’il nous faut'), L(['An operations lead, [X] days a month', 'One insurer willing to take part', 'Access to test files by [Date]'], ['Un responsable opérations, [X] jours par mois', 'Un assureur prêt à participer', 'L’accès à des fichiers de test d’ici le [Date]']))),
    notes=L('Three steps, whatever the length of the project. What we need from the client is on the same page as what it gets.', 'Trois étapes, quelle que soit la durée du projet. Ce qu’il nous faut est sur la même page que ce que le client obtient.'))

deck.page('gantt', L('Plan', 'Planning'), *gantt(
    L('The plan to launch', 'Le planning jusqu’au lancement'), L('The date depends on two third parties, more than on the code.', 'La date dépend de deux tiers, plus que du code.'),
    [L('Month ', 'Mois ') + str(i) for i in range(1, 8)],
    [(L('Architecture and controls', 'Architecture et contrôles'), 'ours', 0, 1.5), (L('Contracts and platform', 'Contrats et plateforme'), 'ours', 1, 4), (L('Link with core banking', 'Lien avec le core banking'), 'client', 2, 4.5), (L('Signing keys, [Custodian]', 'Clés, [Conservateur]'), 'third', 2.5, 4),
     (L('Security audit, [Auditor]', 'Audit de sécurité, [Auditeur]'), 'third', 4, 5.2), (L('Acceptance by your teams', 'Recette par vos équipes'), 'client', 4.6, 6), (L('Launch', 'Lancement'), 'date', 6.3)],
    1.7, L('Today', 'Aujourd’hui'), L(['The Aha Company', '[Client name]', 'Third parties', 'Launch date'], ['The Aha Company', '[Nom du client]', 'Tiers', 'Lancement'])),
    notes=L('Eight tasks at most. The detailed plan stays in the project tool.', 'Huit tâches au plus. Le planning détaillé reste dans l’outil de suivi.'))

deck.page('status', L('Status', 'Avancement'), *status_table(
    L('Who does what, and where it stands', 'Qui fait quoi, et où nous en sommes'), L('[X] bricks out of [X] are delivered.', '[X] briques sur [X] sont livrées.'), L(['Brick', 'What it does', 'Owner', 'Status'], ['Brique', 'Ce qu’elle fait', 'Responsable', 'Statut']),
    [(L('Fund share contract', 'Contrat de parts'), L('Issues and burns units, applies the allow list', 'Émet et détruit les parts, applique la liste blanche'), 'The Aha Company', ('live', L('Live', 'En production'))), (L('Netting contract', 'Contrat de compensation'), L('Turns the day’s orders into one net amount', 'Ramène les ordres du jour à un montant net'), 'The Aha Company', ('progress', L('In progress', 'En cours'))),
     (L('Investor app', 'Application investisseur'), L('Subscriptions and redemptions, in your brand', 'Souscriptions et rachats, à vos couleurs'), 'The Aha Company', ('progress', L('In progress', 'En cours'))), (L('Key custody', 'Conservation des clés'), L('Holds the issuer’s signing keys', 'Garde les clés de signature de l’émetteur'), L('[Custodian]', '[Conservateur]'), ('progress', L('In progress', 'En cours'))),
     (L('Register link', 'Lien avec le registre'), L('Sends the net order to the transfer agent', 'Envoie l’ordre net au teneur de registre'), L('[Transfer agent]', '[Teneur]'), ('todo', L('To do', 'À faire'))), (L('Investor onboarding', 'Entrée en relation'), L('Checks investors before the allow list', 'Vérifie les investisseurs avant la liste blanche'), '[Client]', ('decide', L('To decide', 'À décider'))),
     (L('Core banking link', 'Lien core banking'), L('Books the cash movements', 'Comptabilise les mouvements d’espèces'), '[Client]', ('todo', L('To do', 'À faire')))]),
    notes=L('Four statuses, each with its mark: live, in progress, to do, to decide. Green only for what is live.', 'Quatre statuts, chacun avec sa marque : en production, en cours, à faire, à décider. Le vert seulement pour ce qui est en production.'))

deck.page('decisions', L('Decisions', 'Décisions'), *decisions(
    L('Decisions we need today', 'Les décisions à prendre aujourd’hui'), L('Five answers, and the path to launch is set.', 'Cinq réponses, et le chemin du lancement est tracé.'), L(['Decision', 'Options', 'Who decides', 'What we propose'], ['Décision', 'Options', 'Qui tranche', 'Ce que nous proposons']),
    [(L('Settlement asset', 'Actif de règlement'), L('[Stablecoin A], [stablecoin B] or cash', '[Stablecoin A], [stablecoin B] ou espèces'), L('[Client] treasury', 'Trésorerie [Client]'), L('[Stablecoin A] at launch', '[Stablecoin A] au lancement')), (L('Custodian', 'Conservateur'), L('[Custodian A] or [Custodian B]', '[Conservateur A] ou [Conservateur B]'), L('[Client] operations', 'Opérations [Client]'), L('Keep [Custodian A], the platform can switch later', 'Garder [Conservateur A], la plateforme peut en changer')),
     (L('Share class', 'Classe de parts'), L('New class or existing class', 'Nouvelle classe ou classe existante'), L('[Client] asset management', 'Gestion [Client]'), L('New class, same fees', 'Nouvelle classe, mêmes frais')), (L('Distribution', 'Distribution'), L('App only, or app and partners', 'App seule, ou app et partenaires'), L('[Client] retail', 'Banque de détail [Client]'), L('App only until Q[X] [Year]', 'App seule jusqu’au T[X] [Année]')),
     (L('Launch date', 'Date de lancement'), L('Q[X] or Q[X] [Year]', 'T[X] ou T[X] [Année]'), L('Steering committee', 'Comité de pilotage'), L('Q[X] [Year], if [Third party] confirms', 'T[X] [Année], si [Tiers] confirme'))]),
    notes=L('Always give our recommendation: a list of options alone does not help anyone decide.', 'Donnez toujours notre recommandation : une liste d’options seule n’aide personne à trancher.'))

FACTS = L(['On chain', 'Earliest launch'], ['On-chain', 'Lancement au plus tôt'])
QUARTER = L('Q[X] [Year]', 'T[X] [Année]')
deck.page('scenarios', L('Scenarios', 'Scénarios'), *scenarios(
    L('Three scenarios with [Third party]', 'Trois scénarios avec [Tiers]'), L('Everything is the same for your clients. Only the settlement changes.', 'Tout est identique pour vos clients. Seul le règlement change.'),
    [('A', L('All on chain', 'Tout on-chain'), L('[Third party] settles the units<br>on chain, in its own token.', '[Tiers] règle les parts on-chain,<br>dans son propre jeton.'), [(FACTS[0], L('Everything, end to end', 'Tout, de bout en bout')), (FACTS[1], QUARTER)]),
     ('B', L('Stablecoin settlement', 'Règlement en stablecoin'), L('[Third party] accepts a euro<br>stablecoin for the net amount.', '[Tiers] accepte un stablecoin<br>euro pour le montant net.'), [(FACTS[0], L('Units and the net amount', 'Les parts et le montant net')), (FACTS[1], QUARTER)]),
     ('C', L('[Client] in between', '[Client] fait le lien'), L('The chain stops at [Client].<br>For [Third party], nothing changes.', 'La blockchain s’arrête à [Client].<br>Pour [Tiers], rien ne change.'), [(FACTS[0], L('The units only', 'Les parts seulement')), (FACTS[1], QUARTER)])], 1, L('What we<br>recommend', 'Notre<br>recommandation')),
    notes=L('This page first, then one page per scenario, all on the same pattern.', 'Cette page d’abord, puis une page par scénario, toutes sur le même modèle.'))

HAPPENS = L(['Clients subscribe and redeem at any hour.', 'Orders are netted once a day.', '[How the net amount is settled.]'], ['Les clients souscrivent et sortent à toute heure.', 'Les ordres sont compensés une fois par jour.', '[Comment le montant net est réglé.]'])
DOES = L(['[First action.]', '[Second action.]', '[What it must confirm, and by when.]'], ['[Première action.]', '[Deuxième action.]', '[Ce qu’il doit confirmer, et quand.]'])
BUILDS = L(['[Contract or integration.]', '[Contract or integration.]', '[Tests and audit.]'], ['[Contrat ou intégration.]', '[Contrat ou intégration.]', '[Tests et audit.]'])
BLOCKS = [(L('What<br>happens', 'Ce qui<br>se passe'), HAPPENS), (L('What [Third<br>party] does', 'Ce que<br>fait [Tiers]'), DOES), (L('What we<br>build', 'Ce que nous<br>construisons'), BUILDS)]
COMPARE = [(L('Effort for [Client]', 'Effort pour [Client]'), L('[Low]', '[Faible]')), (L('Depends on', 'Dépend de'), L('[Third party]', '[Tiers]')), (L('Earliest launch', 'Au plus tôt'), QUARTER)]
SAME = L('Same page for each scenario: the reader compares line by line.', 'La même page pour chaque scénario : le lecteur compare ligne à ligne.')
deck.page('scenario-a', L('Scenarios', 'Scénarios'), *scenario('A', L('All<br>on chain', 'Tout<br>on-chain'), L('[Third party] settles the units<br>on chain, in its own token.', '[Tiers] règle les parts on-chain,<br>dans son propre jeton.'), BLOCKS, COMPARE), notes=SAME)
deck.page('scenario-b', L('Scenarios', 'Scénarios'), *scenario('B', L('Stablecoin<br>settlement', 'Règlement<br>en stablecoin'), L('[Third party] accepts a euro<br>stablecoin for the net amount.', '[Tiers] accepte un stablecoin<br>euro pour le montant net.'), BLOCKS, COMPARE), notes=SAME)
deck.page('scenario-c', L('Scenarios', 'Scénarios'), *scenario('C', L('[Client]<br>in between', '[Client]<br>fait le lien'), L('The chain stops at [Client].<br>For [Third party], nothing<br>changes.', 'La blockchain s’arrête à<br>[Client]. Pour [Tiers],<br>rien ne change.'), BLOCKS, COMPARE), notes=SAME)

deck.page('risks', L('Risks', 'Risques'), *risks(
    L('What could go wrong, and what we do about it', 'Ce qui peut coincer, et ce que nous faisons'), L('Two of the six risks sit with third parties.', 'Deux des six risques viennent de tiers.'),
    [(L('[Custodian] delivers late', '[Conservateur] en retard'), L('Signing keys arrive after<br>the audit window.', 'Les clés arrivent après<br>la fenêtre d’audit.'), L('We test with test keys from [Date], and switch in one day.', 'Tests avec des clés de test dès le [Date], bascule en un jour.')), (L('[Third party] answers late', '[Tiers] répond tard'), L('No decision on settlement<br>by [Date].', 'Pas de décision sur le<br>règlement au [Date].'), L('Scenario C keeps the launch on track without them.', 'Le scénario C tient la date sans attendre leur réponse.')),
     (L('The regulator asks for more', 'Le régulateur veut plus'), L('New questions on the share<br>class or on custody.', 'Des questions sur la classe<br>de parts ou les clés.'), L('Legal note shared ahead, and we attend the meeting.', 'Note juridique envoyée avant, et nous venons à la réunion.')), (L('Audit findings', 'Constats d’audit'), L('Fixes take longer than<br>planned.', 'Les corrections prennent<br>plus de temps que prévu.'), L('Audit booked for [Month], with [X] weeks of margin.', 'Audit réservé pour [mois], avec [X] semaines de marge.')),
     (L('Slow first subscriptions', 'Démarrage lent'), L('Few investors in the first<br>month.', 'Peu d’investisseurs le<br>premier mois.'), L('[Client] treasury comes in first, then a campaign in the app.', 'La trésorerie [Client] entre d’abord, puis une campagne.')), (L('One key person', 'Une personne clé'), L('One engineer holds what<br>the others do not know.', 'Un seul ingénieur sait ce<br>que les autres ignorent.'), L('Two engineers on each brick, and runbooks in your repository.', 'Deux ingénieurs par brique, et des procédures chez vous.'))]),
    notes=L('Name the real risks, ours included. Six is enough.', 'Nommez les vrais risques, les nôtres compris. Six suffisent.'))

deck.page('next-30-days', L('Next steps', 'Prochaines étapes'), *next_days(
    L('The next 30 days', 'Les 30 prochains jours'), L('What happens between today and [Third party]’s answer', 'Ce qui se passe entre aujourd’hui et la réponse de [Tiers]'),
    [(L('[Day Month]', '[Jour mois]'), L('Minutes and list of decisions sent', 'Compte rendu et liste des décisions envoyés'), 'The Aha Company'), (L('[Day Month]', '[Jour mois]'), L('First meeting with [Third party] operations', 'Première réunion avec les opérations de [Tiers]'), CLIENT), (L('[Day Month]', '[Jour mois]'), L('Test keys delivered', 'Clés de test livrées'), L('[Custodian]', '[Conservateur]')),
     (L('[Day Month]', '[Jour mois]'), L('Share class documents filed', 'Documentation de la classe de parts déposée'), CLIENT), (L('[Day Month]', '[Jour mois]'), L('Demo to the retail team', 'Démonstration à l’équipe commerciale'), 'The Aha Company'), (L('[Day Month]', '[Jour mois]'), L('Go or no-go on the scenario', 'Choix du scénario'), L('Steering committee', 'Comité de pilotage'))],
    (L('We meet again', 'Prochain point'), L('[Date], [place or call]', '[Date], [lieu ou visio]'))),
    notes=L('Every action has one owner, not two.', 'Une action, un seul responsable.'))

deck.page('takeaways', L('Takeaways', 'À retenir'), *takeaways(
    L('What to remember', 'Ce qu’il faut retenir'),
    [L('The on-chain part exists, and it runs.', 'La partie on-chain existe, et elle tourne.'), L('The launch depends on three decisions<br>and two third parties, not on the code.', 'Le lancement dépend de trois décisions<br>et de deux tiers, pas du code.'), L('We finish in [Month]. Q[X] [Year] is reachable<br>if [Third party] answers by [Date].', 'Nous terminons en [mois]. Le T[X] [Année]<br>est possible si [Tiers] répond d’ici le [Date].')]),
    notes=L('Three sentences the reader could repeat without the deck.', 'Trois phrases que le lecteur pourrait répéter sans le deck.'))

# ---- To open and to close -----------------------------------------------------------------------------------

deck.part(L('To open and to close.', 'Pour ouvrir et pour conclure.'))

deck.page('section', L('Part 2', 'Partie 2'), *section(
    '2', L('How it works', 'Comment ça marche'), L('The architecture, the daily cycle, and one subscription<br>from start to finish', 'L’architecture, le cycle quotidien, et une souscription<br>du début à la fin')), night=True,
    notes=L('For decks of more than fifteen pages.', 'Pour les decks de plus de quinze pages.'))

deck.page('contact', 'Contact', *contact(
    L('Ready to bridge<br>enterprise to blockchain?', 'Prêts à relier votre<br>entreprise à la blockchain ?'), L('Next step: a first call with one of our engineers.', 'Prochaine étape : un premier appel avec l’un de nos ingénieurs.'),
    '[Portrait]', L('[Full name]', '[Prénom Nom]'), L('[Role], The Aha Company', '[Rôle], The Aha Company'), [L('[name]@theaha.co', '[nom]@theaha.co'), L('[Phone]', '[Téléphone]'), 'theaha.co']), night=True,
    notes=L('One next step, one person. The page of every deck that is sent.', 'Une prochaine étape, une personne. C’est la page de fin de tout deck envoyé.'))

deck.page('thank-you', L('Thank you', 'Merci'), *thank_you(
    L('Thank you', 'Merci'), [L('[Full name]', '[Prénom Nom]'), L('Telegram: @[handle]', 'Telegram : @[identifiant]')], 'theaha.co'),
    notes=L('For a talk. Leave it on screen during the questions. No phone number in public.', 'Pour une intervention. Laissez-la à l’écran pendant les questions. Pas de téléphone en public.'))

deck.page('full-picture', L('[Section]', '[Partie]'), *full_picture(
    L('[One picture, 1920 x 1004: a photo in black and white, or a screen in color]', '[Une image, 1920 x 1004 : une photo en noir et blanc, ou un écran en couleur]'), '',
    L('[What the picture shows]', '[Ce que montre l’image]'), L('[Where, when, and why it matters.]', '[Où, quand, et pourquoi c’est important.]')),
    notes=L('Only a picture that proves something: a screen in production, the team on site.', 'Seulement une image qui prouve quelque chose : un écran en production, l’équipe sur place.'))

deck.page('blank', L('[Section]', '[Partie]'), *blank(
    L('[The title says what the reader must remember]', '[Le titre dit ce qu’il faut retenir]'), L('[One sentence that adds something to the title]', '[Une phrase qui ajoute quelque chose au titre]')),
    notes=L('Before drawing a new page, look for its neighbor in the index. Twelve columns of 114.67 px, 32 px apart.', 'Avant de dessiner une nouvelle page, cherchez sa voisine dans l’index. Douze colonnes de 114,67 px, espacées de 32 px.'))

if __name__ == '__main__':
    print(deck.save())
