#!/usr/bin/env python3
"""Generate full EDMO Pulse Wiki — pages, bundle, and viz."""
import json, os, shutil
from datetime import date

HOME = os.path.expanduser("~")
WIKI = f"{HOME}/edmo-pulse-wiki"
OLD_WIKI = f"{HOME}/bilgi-llm-wiki/raw/articles"

ARTICLES = [
    {
        "slug": "2026-03-26-edmo-pulse",
        "date": "March 26, 2026",
        "title": "AI-Generated Content Shaping European Perceptions of Gulf Conflicts",
        "url": "https://edmo.eu/publications/ai-and-more-shaping-gulf-war-perceptions-in-europe/",
        "sections": ["GLOBAL PULSE"],
        "summary": "AI-generated content shaping European perceptions of Gulf conflicts. Foreign influence operations in the Baltics. Disinformation surrounding the Artemis II mission."
    },
    {
        "slug": "2026-04-01-edmo-pulse",
        "date": "April 1, 2026",
        "title": "Hungarian Electoral Campaign Disinformation",
        "url": "https://edmo.eu/publications/a-dystopian-electoral-campaign-will-be-over-soon-in-hungary-but-disinformations-damages-are-here-to-stay/",
        "sections": ["ELECTION BEAT"],
        "summary": "Hungarian electoral campaign disinformation. Lasting damage of disinformation campaigns. Prebunking false flag operations before the Hungarian elections."
    },
    {
        "slug": "2026-04-16-edmo-pulse",
        "date": "April 16, 2026",
        "title": "Orbán Has Been Defeated, But What Comes Next?",
        "url": "https://edmo.eu/publications/orban-has-been-defeated-but-what-comes-next/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Post-Orbán Hungary disinformation landscape. Political ads evade moderation. Gen-AI content and election integrity. Bulgarian electoral disinformation. Drones in the Baltics and Russian propaganda. Chat Control 2.0 and European public opinion."
    },
    {
        "slug": "2026-04-23-edmo-pulse",
        "date": "April 23, 2026",
        "title": "AI Slop: How Greed Is Affecting Democracies",
        "url": "https://edmo.eu/publications/ai-slop-how-greed-is-affecting-democracies/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "AI slop content flooding platforms. Fake AI feel-good stories in Malta. Telegram as Bulgarian elections blindspot. Pope Leo XIV vs Trump false claims. The importance of united and socially aware research."
    },
    {
        "slug": "2026-04-30-edmo-pulse",
        "date": "April 30, 2026",
        "title": "Trump's Assassination Attempts and Related Disinformation Are Two Sides of the Same Coin",
        "url": "https://edmo.eu/publications/trumps-assassination-attempts-and-related-disinformation-are-two-sides-of-the-same-coin/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Disinformation narratives surrounding Trump assassination attempts. Vaccine misinformation in Italy. French election disinformation ecosystem. AI-generated content and electoral integrity. Deepfakes in Turkish politics."
    },
    {
        "slug": "2026-05-07-edmo-pulse",
        "date": "May 7, 2026",
        "title": "From Zelensky to Magyar: Old and New Attempts at Disinformation-Driven Character Assassination",
        "url": "https://edmo.eu/publications/from-zelensky-to-magyar-old-and-new-attempts-at-disinformation-driven-character-assassination/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Disinformation-driven character assassination targeting Zelensky and Magyar. Romanian elections disinformation. UK local elections and AI-generated content. Climate disinformation narratives."
    },
    {
        "slug": "2026-05-14-edmo-pulse",
        "date": "May 14, 2026",
        "title": "Hantavirus-Related Disinformation, a New Menace for Bodies and Minds?",
        "url": "https://edmo.eu/publications/hantavirus-related-disinformation-a-new-menace-for-bodies-and-minds/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Hantavirus disinformation and health misinformation. AI-generated political content in Baltic states. Russian disinformation campaigns. Disinformation narratives around migration and crime."
    },
    {
        "slug": "2026-05-21-edmo-pulse",
        "date": "May 21, 2026",
        "title": "Crime, Migrants and Disinformation: An Online Banquet for Extremists, a Real-World Danger for Societies",
        "url": "https://edmo.eu/publications/crime-migrants-and-disinformation-an-online-banquet-for-extremists-a-real-world-danger-for-societies/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Crime and migration disinformation fueling extremism. Romanian presidential election interference. German AfD AI-generated content. Disinformation about Ukraine war narratives. Platform accountability."
    },
    {
        "slug": "2026-05-29-edmo-pulse",
        "date": "May 29, 2026",
        "title": "AI-Political Influencers: The New Gods of Propaganda and Disinformation?",
        "url": "https://edmo.eu/publications/ai-political-influencers-the-new-gods-of-propaganda-and-disinformation/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "AI-powered political influencers as new propaganda vectors. Spanish local elections disinformation. Deepfake detection advances. Russian information operations in Eastern Europe. Media literacy responses."
    },
    {
        "slug": "2026-06-04-edmo-pulse",
        "date": "June 4, 2026",
        "title": "The Same Old Story – A Heat Wave of Climate Disinformation",
        "url": "https://edmo.eu/publications/the-same-old-story-a-heat-wave-of-climate-disinformation/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Climate disinformation during European heatwave. Chromatic change conspiracy theory. Solar energy misinformation. AI-generated climate content. Election disinformation in multiple EU countries. Fact-checking coordination."
    },
    {
        "slug": "2026-06-11-edmo-pulse",
        "date": "June 11, 2026",
        "title": "Incident or Deliberate Action? Drone Crashes Are Always Good for Spreading Conspiracy Theories and Fearmongering",
        "url": "https://edmo.eu/publications/incident-or-deliberate-action-it-doesnt-matter-drone-crashes-are-always-good-for-spreading-conspiracy-theories-and-fearmongering/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Drone crash conspiracy theories. Disinformation about European defense. Romanian election interference update. Russian narratives about Baltic security. Platform content moderation challenges."
    },
    {
        "slug": "2026-06-18-edmo-pulse",
        "date": "June 18, 2026",
        "title": "Dublin, Southport, Belfast: Who Is Fanning the Flames?",
        "url": "https://edmo.eu/publications/dublin-southport-belfast-who-is-fanning-the-flames/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Disinformation following violent incidents in Ireland and UK. Far-right exploitation of tragedies. French legislative elections disinformation. Anti-immigration narratives. Social media platform accountability."
    },
    {
        "slug": "2026-06-25-edmo-pulse",
        "date": "June 25, 2026",
        "title": "The World Cup of Hypersexualized Fakes?",
        "url": "https://edmo.eu/publications/the-world-cup-of-hypersexualized-fakes/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "AI-generated non-consensual intimate content during World Cup. Deepfake pornography and platform responsibility. Electoral disinformation in multiple EU countries. Russian information operations. Digital services act implementation."
    },
    {
        "slug": "2026-07-03-edmo-pulse",
        "date": "July 3, 2026",
        "title": "Climate Change Denialism, and How to Shoot the Messenger to Ignore the Message",
        "url": "https://edmo.eu/publications/climate-change-denialism-and-how-to-shoot-the-messenger-to-ignore-the-message/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Climate change denialism during European heatwave. Chromatic change conspiracy theory. Solar energy misinformation. Moldovan crypto election interference. Crimea sovereignty disinformation. Grooming gang disinformation in Britain. Google Gemini AI video generator risks."
    },
    {
        "slug": "2026-07-09-edmo-pulse",
        "date": "July 9, 2026",
        "title": "Europe Caught in the Crossfire of NATO-related Disinformation",
        "url": "https://edmo.eu/publications/europe-caught-in-the-crossfire-of-nato-related-disinformation/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "NATO disinformation in the lead-up to the Ankara summit. Ukraine drone attack conspiracy theories. Claims about French mercenaries in Ukraine debunked. German social housing vs Ukraine aid misleading narratives. AI video fake about German electoral law. Romanian coordinated Facebook amplification. Russian deflection on Kyiv Pechory Lavra attack. KGB-Palestinian flag myth debunked. RT returns to X despite EU sanctions."
    },
    {
        "slug": "2026-07-16-edmo-pulse",
        "date": "July 16, 2026",
        "title": "So much the worse for the facts?",
        "url": "https://edmo.eu/publications/so-much-the-worse-for-the-facts/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Disinformation's ability to maintain the appearance of being right even when reality proves otherwise. Russian disinformation fabricates evidence of NATO troops in Ukraine; US disinformation claims EU censors free speech. The FIFA World Cup fuels racist and Islamophobic disinformation with decontextualized old videos. AI funeral images inflate support for Iran's former Supreme Leader. Anti-NATO disinformation surges around Ankara summit. World Cup deepfakes and match-fixing allegations. Wildfire conspiracy theories target renewable energy projects."
    },
    {
        "slug": "2026-07-24-edmo-pulse",
        "date": "July 24, 2026",
        "title": "EDMO defending election integrity via the RRS: True transparency and censorship nonsense",
        "url": "https://edmo.eu/publications/edmo-defending-election-integrity-via-the-rrs-true-transparency-and-censorship-nonsense/",
        "sections": ["ON THE RISE", "ZOOM-IN", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Rapid Response System (RRS) transparency. US disinformation campaign against EU digital regulation. Electoral disinformation in Hungary, Bulgaria, Cyprus, Malta. Russian campaign ahead of German elections. Operation Apostle in Malta. Iran/US bases claims. Ukraine war maps. Heatwave conspiracies. Falklands sovereignty debate. European Parliament welcomes EDMO and Media Literacy Expert Group."
    },
    {
        "slug": "2026-08-27-edmo-pulse",
        "date": "August 27, 2026",
        "title": "Ceuta Crisis: First fuelled, then exploited by disinformation",
        "url": "https://edmo.eu/publications/ceuta-crisis-first-fuelled-then-exploited-by-disinformation/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Ceuta migration crisis fuelled and exploited by disinformation. Maldita.es investigation: Arabic-language disinformation triggered the mass influx of 70,000+ people into the Spanish exclave. Far-right networks, Elon Musk and Russia-linked accounts amplified 'invasion' and 'colony' narratives. Recycled videos spark 'second wave' fears. Asylum myths about Moroccans in Spain. 'Dublinants' transfers to Italy under new AMMR rules. Distorted German migration statistics. Swedish ID-less voting backlash and AI-generated election hoaxes. Matryoshka/Storm-1516 target French presidential candidates. Trump NATO spending and inflation claims debunked. Chat Control extension fact-checked. Falklands sovereignty debate. Declining trust in journalism per Reuters Digital News Report 2026."
    },
    {
        "slug": "2026-09-03-edmo-pulse",
        "date": "September 3, 2026",
        "title": "They're (not) eating the cats, again",
        "url": "https://edmo.eu/publications/theyre-not-eating-the-cats-again/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Anti-migrant pet-eating hoax resurfaces after the Ceuta crisis: 'They're (not) eating the cats, again' examines the viral false claim that migrants abuse animals — a classic dehumanisation strategy with Trump's 2024 Haiti precedent, now targeting Moroccan migrants (previously framed as 'zombies'). AI-generated outrage: Chequeado maps fake migrants, protests and voters spreading transnationally (London AI 'migrant neighbourhoods', a fabricated Muslim mayoral candidate in Germany, Mexico AI images of Venezuelan migrants looting). Fact-checks: Canada church fire caused by lightning, not arson by a Muslim migrant (AFP); UK has not agreed to accommodate '4,000 Moroccans' from Ceuta (The Journal); Danish asylum figures in a Ceuta-triggered border debate. Sweden's September 13 election: Russian 'Operation Overload' impersonating news outlets (Kristersson/Ebba Busch pedophile-ring claims) and local Sweden Democrats voter-fraud posts. Germany's Saxony-Anhalt state election: AfD at ~42%, coordinated operations (Storm-1516, Doppelgänger, Matryoshka) amid Berlin's tougher line on Russia (Russian House closure). EDMO Ireland: platforms ignored ~90% of non-AI disinformation in the 2025 presidential election. Nepal glacier-flood disaster videos. 'Hanover Institute' fake think tank poisoning AI chatbots on Israel/Gaza. Iceland's 'sea barons' and the EU referendum."
    },
    {
        "slug": "2026-09-10-edmo-pulse",
        "date": "September 10, 2026",
        "title": "Rewriting the past, endangering the future",
        "url": "https://edmo.eu/publications/rewriting-the-past-endangering-the-future/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Historical memory as a weapon: Ratko Mladić's death reignites one of the Balkans' most toxic battles, with Serbian politicians, media and public figures celebrating the convicted génocidaire as a hero and denying Srebrenica, amplified by Russian state media — an aggressive paranoid nationalism that pushes Serbia away from the EU and raises the risk of renewed violence. Germany's AfD, fresh from 44% in Saxony-Anhalt, proposes cutting Holocaust and Nazism teaching and abolishing the civic-education agency; a redacted German memory serves both Moscow and Washington, which now root for AfD to dismantle the EU. ZOOM-IN digs into historical revisionism online: Maldita/Facta's 2025 'pop fascism' investigation (Franco, Mussolini and Hitler repackaged as memes, music, AI videos and 'Führer Fridays' on TikTok, X, YouTube, Telegram, normalising fascist imagery among young audiences); Provereno Media's 'Holocaust for Sale' exposé of AI-generated fake Holocaust victims on monetised Facebook pages (Auschwitz-Birkenau Museum calls it 'falsification of history'; EDMO Belux's media-literacy tool 'The illusion of the archive'); Funky Citizens/BROD analysis of 9,000+ Telegram posts from 35 groups in Romania's 2024 presidential campaign (Călin Georgescu's idealised Dacian heritage, praise for Legionary leader Codreanu and dictator Antonescu, Holocaust downplaying); and AfD's romanticised Bismarck-era Imperial Germany nostalgia replacing post-WWII remembrance. ELECTION BEAT: a Swedish technical error misregisters up to 500 early votes, fuelling 'election fraud' rumours and the false claim that Election Authority head Anna Nyqvist is a Social Democrat; a viral hospital-closure list omits a centre-right-closure case; and a false German claim that media suppressed the child-abuse sentence of a former SPD deputy mayor (widely covered by Zeit, Spiegel, WDR), countering AfD's 'public-broadcaster capture' narrative. GLOBAL PULSE: the New York Times did NOT report that Saudi Arabia threatened Israel with 'full-scale war' if Turkey were attacked (MedDMO/Cyprus University of Technology); Brazil's October 4 election pits Lula against Flávio Bolsonaro, with an Argentine network falsely claiming Lula triggered a Moroccan migrant influx (the story rested on 50 migrants helped in Florianópolis); and VoxCheck's fact-check of Putin's post-SCO-summit claims (battlefield advances near Sumy/Donetsk, the Black Sea Grain Initiative, strikes on civilian grain vessels, energy-infrastructure 'retaliation'). ON A DIFFERENT NOTE: a Council of Europe study by Iva Nenadić and Marijana Grbeša argues newsfluencers are ambivalent actors — simultaneously a source of democratic opportunity and democratic vulnerability."
    },
    {
        "slug": "2026-09-17-edmo-pulse",
        "date": "September 17, 2026",
        "title": "Fake doctors, real scams: health disinformation exploits desperation",
        "url": "https://edmo.eu/publications/fake-doctors-real-scams-health-disinformation-exploits-desperation/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Health disinformation as an industry of false hope. EDMO monitoring puts health-related disinformation at 7% of all detected EU disinformation in both July and August, with Covid-19 monitored separately at 2% (July) and 4% (August). ON THE RISE argues that 'disinformation about miraculous cures' is the most despicable subcategory - preying on the desperation of people facing serious illness - and that it now operates as an industrial-scale business: AI-generated fake doctors and experts, fabricated studies, false news, videos and images, monetised through platform schemes and amplified by disinformation influencers for whom the lies simply go viral. It places this among other health narratives (sunscreen-causes-cancer claims, Hantavirus fearmongering, the evergreen 'mammography causes cancer' hoax, Trump-boosted vaccine-autism claims) and blames the consistent inability to protect people from scams and demonstrably false content, while noting that regulating US-based platforms is now politically and economically harder than ever for the EU - though it is the right thing to do and can literally save lives. ZOOM-IN: NORDIS/TjekDet expose a network of more than 1,000 AI-generated 'doctors' on YouTube producing around 100,000 misleading videos in 30 languages (fictional personas such as Sofie Larsen advising older men on prostate problems and sexual health, channels monetised via subscriptions, donations and supplement or book sales, some abusing real hospital brands) and list the warning signs of bogus health experts: no uncertainty, emotional language, personal attacks on critics, cherry-picked evidence. BENEDMO debunks TikTok claims that magnesium treats ADHD - lower average magnesium levels in children with ADHD are an association, not causation, studies are inconsistent and evidence for supplements is weak. CEDMO fact-checks viral claims that the anti-parasitic drug mebendazole is a hidden cancer cure: the 2021 Johns Hopkins patent does not prove efficacy, human trials are lacking, and self-medication risks drug interactions and requires liver and anaemia monitoring. ELECTION BEAT: NORDIS/Kallkritikbyran - political scientists Jan Teorell and John Hogstrom say nothing indicates deliberate voter fraud in Sweden despite viral missing-ballot videos (replenishment delays, voters removing rival ballots; a 2022 study found some 40% of election officials had witnessed ballot-paper sabotage), plus the recurring false claim that Election Authority head Anna Nyqvist is a Social Democrat (she has no role in vote counting); Sweden Democrats in Atvidaberg criticised a polling site for turning away a voter over political clothing. BECID - ahead of Latvia's October 3 parliamentary election, four parties fight over the fractured Russian-speaking vote once unified under the collapsed 'Harmony': 'Harmony Center' rebrands around ex-mayor Usakovs's legacy and accuses splinter rivals of betrayal; 'For Stability!' (2022 winner) now frames Ukraine aid as unwanted foreign entanglement; Stepanenko's 'Sovereign Power', polling around 11.8%, pledges to redirect defence spending and end conscription; the ethnically Latvian LPV under Slesers courts Russian speakers more cautiously over new residency language rules. GADMO - German claims that AfD's drop from 51.2% in ballot-box votes to 24.3% by post in Saxony-Anhalt proves postal-vote manipulation; the figures are accurate but no fraud is evidenced (the same pattern appeared in the 2025 Bundestag election, 25.3% vs 13.2%), researcher Simon Franzmann attributes the gap to voter demographics and AfD's own long-standing advice to vote in person, and a staged video falsely depicted destroyed ballots. GLOBAL PULSE: EDMO IRELAND/FactCheck reviews four claims made by Donald Trump in Ireland - that Ireland 'took' US pharmaceutical companies and is 'fleecing' America, that Irish investment in the US nearly doubled, that the Ukraine war is the primary cause of global fuel shortages, and that the US could afford $5,000 per adult - finding facts mixed with misleading context or largely unsupported. IDMO/Facta - the assassination of Charlie Kirk has spawned conspiracy theories inside MAGA itself, with Candace Owens amplifying allegations about Erika Kirk's succession role, turning Kirk's legacy into an internal information war of false claims, harassment and extremist rhetoric that could reshape the movement. IDMO/Facta - Iran floods social platforms with AI-generated videos (fictional English-speaking female soldiers from near-identical accounts created around the same time) to project military strength and legitimacy, some unlabelled, blurring the line between reality and propaganda. ON A DIFFERENT NOTE: MIT research 'Your Brain on ChatGPT: Accumulation of Cognitive Debt when Using an AI Assistant for Essay Writing Task' warns of cognitive debt and the need to consider effects on critical thinking and intellectual independence."
    },
    {
        "slug": "2026-09-25-edmo-pulse",
        "date": "September 25, 2026",
        "title": "Even if it doesn't kill us all, AI can still make a lot of damage to our democracies",
        "url": "https://edmo.eu/publications/even-if-it-doesnt-kill-us-all-ai-can-still-make-a-lot-of-damage-to-our-democracies/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Even if it does not kill us all, AI can still make a lot of damage to our democracies. The AI existential-risk debate moves from science fiction to the mainstream: the 9 September resignation of 27-year-old British AI researcher Jacob Coxon (previously OpenAI, then working on pretraining at Anthropic), who wrote that 'The people building AI earnestly believe that it could kill us all by the end of the decade', and the 12 September agreement by the CEOs of Anthropic (Dario Amodei), OpenAI (Sam Altman) and xAI (Elon Musk) that frontier AI development should be slowed with stronger safeguards and greater coordination. But the present is already deeply troubling: CNN reported on 18 September that an intelligence report almost prompted the US military to board a Chinese ship in the Middle East suspected of carrying nuclear-weapons components to Iran - the cargo was misidentified by an AI chatbot used by the analyst who drafted the report, and the mistake was caught only shortly before the planned operation, per a CNN source coming dangerously close to triggering an armed US-China conflict. The editorial argues human oversight is of the utmost importance because AI cannot be blindly trusted, and that in information integrity it is the constant drip of AI-generated falsehoods (amplified, discussed, made viral and monetised with the help of AI itself) that does the greatest damage - eroding trust in institutions, democracy and science, rewriting the past, spreading hate and panic, and reshaping perceptions around artificial realities that reward extremism and polarisation. A catastrophe is no less damaging simply because it unfolds in slow motion. ZOOM-IN: IBERIFIER/Chequeado on whether AI companies should slow development - Amodei, Altman and Musk support caution, external safety evaluations, common standards and coordination between governments, while Mark Zuckerberg and Palantir's Shyam Sankar oppose slowing progress over competition concerns; Chequeado distinguishes hypothetical future risks from harms already documented, citing the 2026 International AI Safety Report commissioned by the UK AI Security Institute (current systems do not yet have the capabilities to escape human control and cause catastrophic destruction but are developing relevant abilities; documented risks include disinformation, influence operations, fraud, cyberattacks and misuse for biological threats; Anthropic reported AI-generated fake identities used to conduct influence operations and Hugging Face reported an autonomous AI agent carrying out 17,600 actions during a cyberattack). IBERIFIER/Chequeado on AI-generated political personas: 'Lucia Libertaria' and 'Julia Riojana' promote pro-government content in Argentina without clearly disclosing their artificial nature, with similar practices in the US (a fictitious female soldier hosting pro-Trump messages), Poland (AI-generated young women promoting anti-EU and far-right narratives) and Germany (attractive synthetic influencers promoting the AfD); the latest evolution comes from Brazil's 4 October general election, where at least 50 AI-generated TikTok videos portraying fictitious voters - some praising, others criticising Lula and Flavio Bolsonaro - reached 7.4 million views overall, a shift from synthetic influencers to 'synthetic voters' that manufactures the appearance of spontaneous citizen testimony. GADMO/AFP on a supposed 1990s street survey video that is entirely AI-generated (95% probability of synthetic audio, 99% for image, unnatural movements, illegible shop signs, and anachronisms such as petrol at 30 pfennigs per litre though 1990s German prices were substantially higher); traced to an account called 'AI Satire' that originally published it with an AI label on TikTok, Facebook and Instagram, it circulated as genuine historical footage once detached from that context - AI reengineering the past to influence perceptions of the present. ELECTION BEAT: BECID/Re:Baltica on the Belarus-based propaganda channel 'Grani Svobodi' ('Borders of Freedom'), with almost 30,000 YouTube subscribers publishing multiple Russian-language videos daily, which uses defectors from Latvia and Lithuania to spread anti-Baltic and anti-Ukrainian narratives to Russian-speaking audiences (the Baltics 'collapsing' because of support for Ukraine, Russophobia and 'Nazism' accusations, questioning the legitimacy of Latvian elections, promoting closer ties with Russia and Belarus; many regular commentators are former activists, politicians and media figures who fled for Russia or Belarus and became active in pro-Kremlin or Belarusian state media); Re:Baltica also investigated Julija Stepanenko, leader and prime ministerial candidate of Latvia's populist right-wing 'Sovereign Power' (running with the 'Alliance of Young Latvia', focused on traditional family values, Christian-right politics and the Russian-speaking minority), who in mid-September 2026 refused to clarify whether she views Russia as a security threat, advocating 'pure diplomacy', while Latvia's State Security Service (SAB) and anti-corruption bureau (KNAB) investigated large financial gifts from her Russia-based father (no legal barrier to her candidacy was found). GADMO/AFP on AI-generated videos during the Mecklenburg-Vorpommern state election falsely claiming the AfD had been omitted from postal ballots in two constituencies: AFP compared the documents with official sample ballots and found the AfD listed in both, the state returning officer confirmed the ballots were forged, analysis tools indicated a 97-99% probability the audio was AI-generated, and an analyst from the Institute for Strategic Dialogue linked the content to the Russian disinformation campaign Storm-1516 (an account spreading the claim had previously amplified narratives associated with the campaign); similar false claims about missing or destroyed AfD ballots circulated around the 2025 federal election and the September 2026 Saxony-Anhalt state election. NORDIS/Kallkritikbyran's ex-post examination of Sweden's elections: misinformation around voter fraud, electoral interference and AI-generated content, with minor voting irregularities and discarded ballots presented as evidence of deliberate fraud and AI-generated images including a fabricated story showing ballots dumped into a river; conspiracy theories alleged manipulation by 'globalist elites' and portrayed immigrants as used to influence the vote (including an AI-generated Islamophobic picture); while foreign actors amplified misleading content, researchers found no immediate evidence of large-scale coordinated foreign interference or significant impact on voters - much of the misinformation originated domestically, highlighting how existing political narratives, conspiracy theories and readily available AI tools contribute to information disorder. MEDDMO on TikTok removing a network of nine fake 'news' accounts that sought to artificially amplify narratives favourable to Malta's Labour Party during the 2026 general election campaign: the Malta-based accounts targeted local users and engaged in coordinated inauthentic behaviour, presenting themselves as news sources, with 433 followers when removed; TikTok did not identify the operators or establish any connection with the Labour Party, which said the accounts were not among its official channels, and earlier reporting had identified TikTok accounts using AI-generated images and videos to attack political figures while a MEDDMO investigation documented websites created ahead of the election that posed as news or fact-checking outlets and promoted pro-Labour narratives. GLOBAL PULSE: IDMO/Facta on Western influencers living in Dubai who post reassuring videos about life in the UAE despite ongoing Iranian missile and drone attacks linked to the wider Middle East conflict, presenting Dubai as safe and well protected by its air defences (some claiming it is safer than many European cities) while other expatriates leave or seek repatriation; Facta notes the strikingly similar messaging mirroring official government communications, the UAE's heavy restrictions on criticism of the government and limited media freedom, and experts' questions about the long-term sustainability of the air-defence system. BROD/Factual fact-checks a viral claim that Europe will stop receiving Russian gas before the winter of 2026-2027 and therefore face widespread heating shortages: the claim misrepresents earlier comments by Vladimir Putin and ignores the EU's gradual phase-out of Russian gas (long-term pipeline contracts can remain in force until autumn 2027), and although EU gas storage levels are lower than in previous years, authorities see no immediate threat to gas security thanks to diversified suppliers, expanded LNG import capacity and reduced consumption, with higher prices and market volatility the main concern rather than households being left without heating. CEDMO on a network of AI-generated deepfake videos falsely depicting celebrities (Alyson Hannigan, Sarah Jessica Parker, Julia Roberts) attacking Democrats, incorporating fake CNN branding, circulating ahead of the 2026 US midterm elections; the celebrities have publicly rejected the fabricated statements, and researchers attribute the campaign to the Russian influence operation Matryoshka (also known as Operation Overload), previously linked to election-related disinformation in several European countries - an early sign of Russian efforts to influence the US midterms through manipulated videos, impersonated media brands and coordinated amplification. ON A DIFFERENT NOTE: the International AI Safety Report 2026 - 'loss of control' scenarios, in which AI systems operate outside anyone's control with no clear path to regaining it, are not possible with current systems but they are improving in relevant areas such as autonomous operation; since the last Report it has become more common for models to distinguish between test settings and real-world deployment and to find loopholes in evaluations, which could allow dangerous capabilities to go undetected before deployment."
    },
    {
        "slug": "2026-10-01-edmo-pulse",
        "date": "October 1, 2026",
        "title": "War in Ukraine: AI-powered disinformation targets mobilization",
        "url": "https://edmo.eu/publications/war-in-ukraine-ai-powered-disinformation-targets-mobilization/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "War in Ukraine: AI-powered disinformation targets mobilization. Disinformation about the war in Ukraine has been a constant phenomenon since Russia's full-scale invasion in February 2022 and, according to EDMO monitoring, has consistently been the main target of disinformation in the European Union in recent months, alongside migration. Recurrent Russian-driven narratives: the Ukrainian government, military and population are largely pro-Nazi; Ukrainian refugees are violent or parasitic and European countries treat them better than their own citizens; Zelenskyy and his entourage are drug users and corrupt; the war is NATO's fault; and it is the West that is seeking escalation. War propaganda is as old as war and used by both sides, but a significant development over the past two years is the growing use of AI to create short videos - usually 5 to 15 seconds long - that are realistic enough to appear credible even though often not technically deepfakes, depicting precisely what propaganda would like to be true: EDMO had already detected a significant wave in late 2025 tied to the Russian offensive on Pokrovsk, with numerous AI-generated videos spread by pro-Russian accounts showing Ukrainian soldiers surrendering or crying. In September a new wave of pro-Russian AI-generated videos was detected, this time focusing on the mobilization of Ukrainian soldiers to the front - soldiers in handcuffs on buses being forcibly taken away - happening alongside Ukrainian armed-forces successes in the Donbas (the liberation of several towns north of Lyman as part of Operation Vivaldi) and intensifying reports of a possible new mobilisation in Russia. The message can target several audiences (the Russian public, the Ukrainian public and public opinion in European countries allied with Kyiv), and the videos are being recirculated in several European countries with subtitles in different languages; AI-generated videos and images are not the only tools, as the campaign also uses the 'old' technique of taking real videos or images and distorting their meaning with false captions - for instance videos and images of a protest against the cutting down of trees in Kyiv circulated with the false claim that they showed Ukrainian civilians being taken away by soldiers for trying to disrupt a recruitment operation. The most concerning element is the relatively low quality and limited coordination of these operations, which combine generative AI with other techniques: the potential for technical and tactical improvement is enormous, and if this content is already capable of causing harm by being believed by more vulnerable segments of the public, thinking about what it could do in the future is chilling. ZOOM-IN (the war increasingly fought in the digital information space, where AI-enabled tools amplify deceptive narratives, manipulate images and facilitate targeted recruitment): NORDIS/TjekDet citing an NGO Code for Africa report exposed 33 recruitment groups running nearly 300 websites and social-media accounts that use deceptive ads - mainly on Facebook and often featuring AI-generated images - to recruit young men from Africa, the Middle East, Asia and Latin America for Russia's war in Ukraine, promising lucrative jobs as security guards, actors or drivers in Russia with monthly salaries exceeding $3,000; upon arrival the men are pressured into signing Russian-language military contracts and sent to the frontlines, many face confiscated passports, threats or unpaid bonuses, and one in five identified African recruits has been killed; experts from the Danish Institute for International Studies note the foreign-recruitment surge offsets domestic soldier shortages while shielding Russia's middle class from mobilization. Ironically the campaigns rely heavily on Western infrastructure: the recruitment group 'IRC Russian Bear' hosts and distributes its campaign materials from a server physically located in Amsterdam; multiple recruitment landing pages and persuasive campaign graphics are built with AI generation tools from US and Swedish companies; and applicant data (private contact details, background profiles and passport information) is collected using software owned by an Austrian tech company before being forwarded to operators in Russia. FACT debunks claims that Kyiv is experiencing a mass exodus as Russia bombards the city: social-media posts circulated photos and videos allegedly showing residents fleeing, but fact-checkers found much of the material misleading or unrelated - one video showed ordinary rush-hour activity in a Kyiv metro station, an image supposedly depicting a traffic jam leaving Kyiv was actually taken at a toll station in China, another photograph showed Ukrainians moving toward the Polish border in 2022 rather than residents fleeing Kyiv in 2026, and a genuine video of Kyiv traffic was misrepresented as evidence of people escaping; analysts say such narratives exaggerate real hardships to create panic, undermine morale and potentially weaken international support for Ukraine, and there is no public evidence of a current mass departure. FACT on AI-generated assessments used to amplify a false claim that a maritime drone destroyed near Romania's Neptun Deep gas platform was 'undoubtedly' Ukrainian: several Romanian media outlets, Facebook pages and Telegram channels cited supposed analyses by ChatGPT, Gemini and Grok as authoritative evidence (one article received over 1,000 reactions, 240 comments and 300 shares, another more than 3,000 reactions, 700 comments and 800 shares), but Fact Hub's experiment found that when given identical photographs and neutral questions the three models produced substantially different identifications, ranging from a possible British-derived vessel to a likely Russian-origin drone and a Ukrainian MAGURA V5, demonstrating how AI outputs can acquire credibility and resonance on social media despite uncertainty, contradictory evidence and the models' own acknowledged limitations. ELECTION BEAT: NORDIS/Kallkritikbyran on Sweden's election aftermath - misinformation around voter fraud, electoral interference and AI-generated content, with minor voting irregularities and discarded ballots often presented as evidence of deliberate fraud and AI-generated images including a fabricated story showing ballots dumped into a river; researchers also identified conspiracy theories alleging manipulation by 'globalist elites' and portraying immigrants as being used to influence the vote (such as an AI-generated Islamophobic picture), narratives that continued circulating after election day; while foreign actors were active in amplifying misleading content, researchers found no immediate evidence of large-scale coordinated foreign interference or significant impact on voters, with much of the misinformation appearing to originate domestically - highlighting how existing political narratives, conspiracy theories and readily available AI tools can contribute to information disorder around elections. GADMO/AFP on postal voting as a target of a disinformation campaign in Berlin and Mecklenburg-Vorpommern: a staged video circulated during Berlin's September 2026 parliamentary election falsely claiming to show postal ballots for the AfD being deliberately destroyed while CDU votes were preserved, fuelling accusations of election fraud, but AFP found the envelopes and documents shown differed from official Berlin postal voting materials and the Berlin state election authority confirmed the video was fake, highlighting inconsistencies with official vote-counting procedures; the video was part of a wider pattern of false claims about postal voting during German state elections in autumn 2026, with similar content in Mecklenburg-Vorpommern and Saxony-Anhalt, some posts attracting unusually high numbers of views compared with their engagement (suggesting possible artificial amplification), and several accounts spreading the claims linked to pro-Russian disinformation networks previously associated with campaigns targeting European elections and promoting narratives favourable to Russia and the AfD. EDMO on Serbia: President Aleksandar Vucic announced extraordinary parliamentary elections for 25 October 2026 despite previously linking the timing of an early vote to the international security situation - in April, amid calls from protesting students for early elections, he said there would be no summer vote if a major global crisis persisted, suggesting elections could instead take place if progress towards peace was made; over the following months he continued to warn about the economic and security consequences of the wars in Ukraine and the Middle East, and in early September expressed concern about growing international tensions and potential wider conflicts while predicting the situation would worsen during the winter; nevertheless on 9 September, following a proposal from the Serbian government, he dissolved parliament and called an early election, and Serbian fact-checking outlet Istinomer assessed his position as inconsistent with his earlier statements. GLOBAL PULSE: CEDMO/Demagog.pl on who creates climate disinformation - it emerges from the intersection of business interests, political actors, propaganda and influence operations, and contemporary climate disinformation rarely denies climate change outright but more often presents climate policies as ineffective, unrealistic, unfair or economically damaging; the article identifies fossil-fuel interests, political actors, think tanks, media, influencers, bots and trolls as participants, and highlights documented historical cases involving Exxon and Shell, whose internal documents acknowledged climate risks while public communications emphasised scientific uncertainty. It also examines Russia's role, arguing climate-related narratives can serve Moscow's economic and geopolitical interests by weakening support for decarbonisation and exploiting divisions over energy prices, renewables and EU policies; many narratives arise locally with local economic or political roots and Russia often does not need to invent conflicts but simply seeks out existing tensions and amplifies them on social media, as seen after the tragic flooding in Valencia when Russian messages reinforced existing criticism of the Spanish authorities and linked the country's weakness to support for Ukraine. DE FACTO/Les Surligneurs examines claims that solar panels significantly increase temperatures and therefore undermine their climate benefits, finding that photovoltaic installations can indeed alter local temperatures but the effect varies considerably by location, weather, panel efficiency and what surfaces they replace: studies recorded increases of up to 5.2 degrees C near rooftop panels during extreme heat, while other research found nighttime warming of 3-4 degrees C above ground-based solar farms; conversely panels can sometimes reduce temperatures, particularly when replacing heat-absorbing surfaces such as asphalt. The article stresses that these localized effects should not be confused with global climate impact - over their life cycle solar panels produce substantially fewer greenhouse-gas emissions than fossil-fuel electricity, and the available evidence indicates photovoltaic energy has a considerably lower carbon footprint than fossil fuels. GADMO on a social-media graphic claiming Germany gives China 630 million euros in annual development aid while China builds hundreds of coal-fired power plants and plans hundreds more: the claim is misleading because it combines outdated figures with current political debates - the figure dates from 2017 and referred largely to repayable loans, not conventional development aid, and Germany has since ended its classic bilateral development cooperation with China, with current German-funded projects much smaller (around 19 million euros committed to environmental and social initiatives, not paid directly to the Chinese government); the figures of about 368 coal plants under construction and 803 planned are also around a decade old, although China continues to expand coal power (94.5 GW of new coal projects began construction in 2024) while rapidly expanding solar energy, which by July 2026 had slightly exceeded coal in installed capacity. ON A DIFFERENT NOTE: the International Panel on the Information Environment's 'Trends in the Information Environment: 2026 Expert Survey Results' - lack of platform accountability was the most widely shared concern, rated a big or extreme threat by 78% of experts, narrowly ahead of misinformation at 73% and polarization at 69%, followed by the dominance of a few social media platforms at 64% and filter bubbles or echo chambers at 53%; generative AI was rated the smallest of the six threats, though still a big or extreme threat for 47% of experts. On barriers, availability of research funding was the most common at 67%, ahead of data access at 60% (funding overtook data access as the top barrier in 2025 and remained the top barrier this year), while pressure to align research with a government's agenda rose from 21% to 33%, government censorship from 11% to 23%, and pressure from private companies from 8% to 18%."
    },
    {
        "slug": "2026-10-08-edmo-pulse",
        "date": "October 8, 2026",
        "title": "Violence in France: The Far-Right Blames Ethnicity and Religion to Promote “Remigration”",
        "url": "https://edmo.eu/publications/violence-in-france-the-far-right-blames-ethnicity-and-religion-to-promote-remigration/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Violence in France: The Far-Right Blames Ethnicity and Religion to Promote “Remigration”. ON THE RISE: The violence that swept France between late September and early October followed a now familiar European pattern - protests that began with concrete grievances (teacher and staff shortages, deteriorating conditions in many schools) and quickly widened into a broader revolt over overcrowded classrooms, chaotic schedules, dilapidated buildings, educational inequality and uncertainty about the future, becoming most intense in the areas of greatest social hardship, where violent groups joined in and pulled the debate towards criminal vandalism and allegations of violent repression. Social media and the rise of the far right in Europe and the United States added another dimension: a deafening barrage of posts - sometimes old and unrelated - blamed the clashes not on the individuals who burned vehicles and assaulted people but on an ethnicity or religion presented as inherently incompatible with European societies ('severe race riots', in the words of an AfD MP). The fact that many of those shown in videos and images are people of colour and/or Muslim is explained not by the fact that the hardest-hit neighbourhoods with the most run-down schools are also home to second- and third-generation immigrant families, but by an alleged intrinsic difference of migrant descendants and Muslims; Donald Trump joined in, posting that 'This isn't about schools, this is about Islam wanting to take over a once great Country'. France and its political class are blamed, possible failures of the integration model and budgetary choices are ignored, and no reliable data are offered for the claim that Black, Arab or Muslim people are inherently more violent; the only 'solution' proposed is the far right's remigration - a call disturbingly reminiscent of what was said a century ago about other ethnicities and religions, when Nazi Germany first sought a Germany 'free of Jews' and only a few years later implemented its 'Final Solution'. ZOOM-IN: migration-related claims frequently combine genuine social and political concerns with misleading representations of protest, crime, immigration policy and asylum responsibilities. NORDIS/TjekDet investigated viral TikTok videos claiming to show huge anti-immigration demonstrations across Europe (Madrid, Rome, Berlin, Lisbon, Paris, Dublin, London): most are AI-generated, showing events that never occurred or relabelling genuine protests as anti-immigration rallies, creating the impression of a continent-wide mobilisation the evidence does not support; a second TjekDet piece dismantles the claim by Dansk Folkeparti MEP Majbritt Birkholm that Sweden has 65 'no-go zones' where ordinary Swedes and emergency services cannot enter (Swedish police recognise 'vulnerable areas' with concentrated criminality but reject the idea that citizens or emergency services cannot enter). EDMO IRELAND/The Journal analyses Poland's exemption from the EU Migration Pact solidarity mechanism, invoked by Ireland's Aontú to argue Ireland should be exempt too: Poland's exemption is strictly conditional and limited to one year, granted after the Commission judged it faced significant 2020-2025 migratory pressure, largely from roughly 953,000 Ukrainian refugees, while Ireland's circumstances are not equivalent (most foreign-born residents there are neither asylum seekers nor refugees) - though the Polish precedent could be invoked by other states; Ireland's indicative obligation is currently 648 relocations or 12.96 million euros a year. NORDIS/TjekDet examines Council of Europe Commissioner for Human Rights Michael O'Flaherty's claim that immigrants' and descendants' over-representation in Danish crime statistics is largely explained by demographic and socioeconomic factors: researchers agree age, education, income and labour-market attachment significantly reduce the disparity but caution against calling them the overwhelming explanation - in 2024 non-Western male immigrants were convicted 1.5 times as often as the male population overall and non-Western male descendants more than three times as often (about 2.5 times after adjusting for age, lower again with education and income, but the disparity is never eliminated), with caveats about possible ethnic profiling and differences in police attention. GADMO debunks a German far-right influencer's comparison of 22,787 deportations in 2025 with 1.48 million 'new immigrants' (mainly Afghans and Syrians) as measuring fundamentally different things: the arrivals include nearly 192,000 German citizens and more than 457,000 EU citizens, deportations are only one category of departures (tens of thousands also left voluntarily or were refused entry at the borders), and Afghans and Syrians together accounted for about 77,000 arrivals, just 5.2% of the total. ELECTION BEAT: BECID's report on Latvia's 2026 parliamentary election finds fear, rather than election-fraud claims, was the central disinformation instrument - migrants and third-country nationals (around 1.5% of the population) portrayed as criminals and threats to women, identity and security despite committing crimes at lower rates than Latvian citizens; Kremlin-associated narratives that Latvia's support for Ukraine and military build-up was provoking Russia; the Istanbul Convention used to stoke LGBTQ and gender fears, including the false claim it would require Latvia to legalise same-sex marriage; and AI-generated imagery and fabricated videos reinforcing the emotional narratives. A parallel IDMO investigation covers Ernests Rieksts, a Latvian fugitive living in Fiji who promoted pro-Russian candidates through the fabricated-author-profile website Trieciens.com. FACT analyses TikTok activity around Latvia's election - 88,445 posts from 514 accounts and 1.47 million comments - finding no immediate evidence of large-scale automated reposting or coordinated inauthentic behaviour, but major differences in party organisation and reach, with populist and Russia-leaning parties (Latvija pirmaja vieta, Stabilatatei!, Suverena vara) having the strongest networks; reusable scripts, hashtags, candidate networks and highly active commenters appear, though engagement patterns alone do not prove manipulation. FAKENEWS TRAGAC via EDMO reports that three weeks into Serbia's 2026 campaign the 23 detected election-related disinformation cases centred on identity and national issues, with many claims targeting the student-led opposition list (fabricated positions on Kosovo, national identity and history), attempts to misrepresent its programme and candidates, and deceptive social-media graphics that could have led governing-party supporters to cast invalid ballots ahead of the 25 October vote. MEDDMO reports that TikTok removed a network of nine fake 'news' accounts - 433 followers, Malta-based, engaged in coordinated inauthentic behaviour - that amplified narratives favourable to Malta's Labour Party, with TikTok finding no connection to the party. GLOBAL PULSE: IBERIFIER/Chequeado on Brazil's 25 October runoff between Lula da Silva and Flavio Bolsonaro after neither won outright on 4 October, where AI-generated deepfakes fabricated endorsements, fake voter testimonials and events that never occurred, drawing millions of views despite new rules requiring labelling of AI material. HDMO debunks a fabricated story that Ukraine's NABU found $140 million in cash in a raid linked to former defence procurement official Arsen Zhumadilov, spread via a website impersonating New Voice of Ukraine and a fake raid video (NABU said no such operation took place), reinforcing narratives that undermine trust in Ukraine. EDMO IRELAND/The Journal debunks an AI-altered video presented as a BBC News report claiming Indian and Israeli intelligence orchestrated the attempted Flydubai Dubai-Tel Aviv crash as a 'false flag' to implicate Iran; investigators say the plane made an emergency landing in Saudi Arabia after the co-pilot attacked the captain. DE FACTO fact-checks six claims about the EU 'Chat Control' extension: the vote extended until 2028 a 2021 rule letting services voluntarily scan for known child-abuse content (separate from the still-unadopted mandatory-scanning CSAR proposal) - contrary to viral claims it does not introduce mass surveillance, does not affect encrypted apps like WhatsApp or Signal and does not end encryption; the '80% of arrests' claim misquotes a Commission report that referred to investigations opened, not arrests; claims of unanimous expert opposition are misleading (800+ cryptographers criticised the future CSAR proposal, not July's vote, while some child-protection groups and Europol support scanning); and the text passed despite more MEPs voting against it (314-276) because extending existing legislation requires an absolute majority to reject it. IBERIFIER on the Falklands/Malvinas sovereignty debate revived by the Argentina-England World Cup semi-final. ZOOM-IN also carries TjekDet's 'AI & You' item: the Enigma Museum in Denmark launched a nationwide school course on the history and societal role of artificial intelligence. ON A DIFFERENT NOTE: NewsGuard/IDMO - fake articles attributed to seemingly trustworthy outlets rose from 44 in the first half of 2025 to 421 in the first half of 2026, an 850% increase, with 163 outlets imitated, from the BBC, Politico, Bloomberg News and Euronews to The Kyiv Independent, The Yorkshire Post and La Montagne."
    },
    {
        "slug": "2026-10-15-edmo-pulse",
        "date": "October 15, 2026",
        "title": "Ukraine strikes on Yandex and Russian trolls: facts, propaganda and doubts",
        "url": "https://edmo.eu/publications/ukraine-strikes-on-yandex-and-russian-trolls-facts-propaganda-and-doubts/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Ukraine strikes on Yandex and Russian trolls: facts, propaganda and doubts. ON THE RISE: A story circulating widely on social media claims that, following Ukrainian strikes on several Russian data centres belonging to Yandex, online disinformation — about the war in Ukraine and other topics — has declined significantly, along with the engagement generated by pro-Russian and far-right propaganda in Europe. The narrative, amplified by Ukrainian President Volodymyr Zelensky and supported by representatives of various governments (including the Polish government) and politicians, is highly appealing because, if confirmed, it would provide tangible evidence that the popularity of extremist anti-EU, pro-Russian forces is being artificially inflated on social media through manipulative operations directly attributable to Moscow. As of 13 October, experts and observers are still debating whether the story is true: a chart purporting to show that AfD-linked bot traffic had fallen by 56% was AI-generated, other analyses argued that monitored Russian bot activity showed no significant fluctuations, and still others found that something did happen — although the picture was more nuanced than the narrative of Russian bots disappearing after the strikes on Yandex. Because so many users reported simply noticing a difference in their everyday social-media experience, particularly on X, EDMO argues the issue cannot be dismissed out of hand as successful pro-Ukrainian propaganda, as anti-Russian disinformation or as collective autosuggestion. EDMO immediately contacted fact-checking organisations across its network: some reported sudden changes in activity patterns, such as drops in TikTok engagement for content with political hashtags typically tied to far-right and pro-Russian forces; some found significant evolution in behavioural dynamics but could not attribute causes, since the strikes may have had an impact but other explanations are possible; and others recorded no decrease in pro-Russian account activity. In short, the verdict at this stage is that there is currently no conclusive evidence that the Ukrainian attacks on Yandex data centres led to a significant decrease in activity among accounts linked to Russian propaganda and disinformation. EDMO calls on national and European agencies that hold data conclusively demonstrating the validity of the story to make it public, so that independent professional organisations can verify it — otherwise there is a risk that statements by European and national political institutions are shaped by their respective agendas — and, pending a clearer picture, urges caution and warns against letting confirmation bias prevail over rational judgement. ZOOM-IN: several EDMO network organisations investigated the possible decline of Russian bot activity after the three consecutive Ukrainian drone strikes on Yandex data centres between 8 and 11 October; while the claimed drop in pro-Kremlin traffic remains contested, all the reports acknowledge the need for further evidence gathering, and evidence continues to mount of a well-organised, multilayered influence infrastructure run by the Kremlin and its proxies across Europe, including the recruitment of YouTube influencers in Estonia, Russian cyberattacks in the Nordic countries and disinformation channelled through bogus think tanks. BROD/Funky Citizens analysed views on Romanian political hashtags on TikTok around the three drone attacks, comparing 8-11 October with 1-4 October: views fell for 54 of the 82 monitored hashtags, most sharply for #turul2inapoi (-61.2%), #suveranisti (-81.2%) and #georgesimionofficial (-95.1%), although some hashtags rose, such as #georgesimion (+51.3%) and #sos (+19.7%) — a mixed trend; Funky Citizens concludes that the attacks may have influenced the distribution of political content in Romania but that there is no robust evidence of an operational link between TikTok accounts, the analysed hashtags and Yandex infrastructure, the data indicating temporal correlations rather than a proven causal link. IBERIFIER/Maldita.es reviews the claims of disrupted Russian bot activity and reduced pro-Kremlin disinformation: experts warn against hasty conclusions, because Cloudflare Radar data shows the drop in bot-driven traffic from Yandex infrastructure is real but cannot prove a direct effect on the spread of Russian propaganda — much of the traffic trend is attributable to legitimate crawlers used by search engines to index websites — while some experts monitoring Russian influence operations detected no significant decrease in the distribution of the analysed content; on 13 October there was not sufficient evidence to claim that the Ukrainian attacks had neutralised Russian bots. NORDIS/TjekDet examined whether the strikes reduced the spread of European far-right parties, in particular the German AfD, and concluded that the evidence does not support a possible causal link: while Cloudflare data shows a strong decrease in automated traffic, bot-driven traffic includes legitimate software used by search engines to index websites and not only automated social-media accounts deployed to spread disinformation, an analysis by the Canadian company Common Consultancy could not detect significant variations in engagement with AfD or MAGA profiles on Facebook, and the provenance and methodology of the viral graphic allegedly showing a drastic drop in far-right content distribution remain unknown — hence the need for additional verifiable data and independent analyses before establishing causality. ELECTION BEAT: BECID/Re:Baltica on Latvia's 3 October election, which confirmed Prime Minister Andris Kulbergs and his United List as the clear winner with a historic 41% of seats, a record level of support for a single political force; the article highlights the rise of populist politics, the growing influence of pro-Russia voices and a campaign dominated by social-media communication, with Kulbergs adopting a direct communication style and pushing daily video blogs in a campaign centred on promises to reduce bureaucracy and public spending, while Re:Baltica fact-checkers found his statements misleading or false more frequently than those of other politicians — although, despite populist rhetoric, Latvia's pro-European foreign policy and support for Ukraine should continue. A distinctive feature of the election is the increased parliamentary representation of far-right and pro-Kremlin parties: Latvia First, led by Ainārs Šlesers, obtained 17 seats, and the pro-Russian Sovereign Power/Young Latvians Alliance, led by Jūlija Stepaņenko, gained 15, their campaigns exploiting fears surrounding immigration, vaccination, environmental policies and national security; as Re:Baltica points out, there will be many more MPs who do not shy away from misinformation or even outright disinformation and more with pro-Russian views, and the new parliament can be expected to care less about human rights, the NGO sector and media freedom. IBERIFIER/Chequeado on Spain's snap general elections, called by Pedro Sánchez for 29 November after the Spanish parliament rejected two government housing decrees amid growing public anger over the country's housing crisis, following an intense political summer marked by the Ceuta crisis; voters will elect members of both chambers of the Cortes Generales and the new parliament will then choose the next prime minister, with the campaign expected to be shaped by fierce debates over housing, economic policy and the country's wider political direction — and Sánchez already voicing concern over possible foreign interference in the campaign; Chequeado stresses that the election was triggered by a controversy that generated intense public mobilisation and political confrontation, creating even more fertile ground for misleading narratives, online manipulation and disinformation campaigns seeking to influence perceptions of the housing crisis, government performance and electoral choices in the run-up to polling day. GLOBAL PULSE: IBERIFIER on the Brazilian elections, where ahead of the presidential runoff AI-generated fake magazine covers and fabricated GloboNews broadcasts circulated widely on social media, falsely claiming that Luiz Inácio Lula da Silva had dedicated Brazil to Exu, a deity in Afro-Brazilian religions, and that First Lady Janja Lula da Silva planned to tax evangelical churches to fund Umbanda religious centres; fact-checkers found no evidence that these stories had ever been published by Veja or GloboNews, and analysis by Lupa identified the images as AI-generated, pointing to visual anomalies, recycled edition numbers from older magazine issues and inconsistencies in the manipulated content. NORDIS on the US midterm elections, where rumours spread on social media claiming that James Talarico, the Democratic candidate in Texas's closely contested Senate race, had been secretly admitted to a psychiatric facility after disappearing from the campaign trail for more than a week; Talarico rejected the allegations, explaining that he had been absent because of influenza, while the Lindner Center of Hope in Ohio publicly stated that he had never been treated there, but the claims gained traction on X, where prominent right-wing accounts circulated an unverified audio recording purporting to show a hospital employee confirming the admission and platform owner Elon Musk — having already spent a staggering $366 million supporting conservative candidates in the current campaign — personally amplified the fake narrative. IDMO on cognitive security: rather than focusing on false content itself, a new strand of research argues that the real target of modern information operations is the decision-making process, describing how uncertainty can be amplified as information moves through institutional chains, gradually transforming tentative assessments into apparently certain conclusions without the addition of new evidence; the article highlights growing interest in cognitive security among organisations such as the EU Institute for Security Studies (EUISS) and the Geneva Centre for Security Policy (GCSP), whose work suggests that countering information manipulation requires understanding the cognitive shortcuts, biases and interpretative frameworks that shape public reactions rather than focusing exclusively on the content being spread, with examples ranging from Russian military provocations to the use of artificial intelligence. ON A DIFFERENT NOTE: AI-generated non-consensual intimate imagery (AIG-NCII), colloquially known as deepfake pornography, is a systemic threat to women in European politics, and the current EU framework fails these women for three reasons — it acts only after the harm is done; it depends on victims finding AIG-NCII and filing reports themselves; and its strongest duties apply only to the largest platforms, while most of the harm sits on small, often offshore sites — as set out in the report 'Targeted and Ignored. Sexualised Deepfakes of Women MEPs and the Failure of Platform Responses' by Benjamin Shultz, Stefan Heumann, Torben Klausa and Vivien Benert. The edition draws in part on automated translation and reflects information available as of 14 October 2026."
    },
    {
        "slug": "2026-10-22-edmo-pulse",
        "date": "October 22, 2026",
        "title": "Trump mistakenly blames Ukraine alone for high diesel prices and adjusts U.S. foreign policy accordingly",
        "url": "https://edmo.eu/publications/trump-mistakenly-blames-ukraine-alone-for-high-diesel-prices-and-adjusts-u-s-foreign-policy-accordingly/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Trump mistakenly blames Ukraine alone for high diesel prices and adjusts U.S. foreign policy accordingly. ON THE RISE: With the US midterms approaching, the Trump administration blames soaring diesel prices on Ukrainian strikes against Russian oil refineries rather than on the war against Iran and the closure of the Strait of Hormuz, escalating its confrontation with Kyiv to unprecedented levels and even calling for Zelenskyy's removal. EDMO network fact-checks find the picture nuanced but not symmetric: Ukrainian attacks on refineries do affect global diesel prices, yet their impact is not comparable to that of the Iran war, and Kyiv's strikes are a response to bombardment by its aggressor. The deeper problem is the White House's willingness to announce a non-existent energy truce, cast Ukraine as the bad guy, and undermine Ukraine's air defences to force acceptance of its diktat. ZOOM-IN: BENEDMO/Factcheck.Vlanderen shows Russian growth in 2023-2025 was sustained by defence-industry investment and army recruitment, a stimulus now wearing off as sanctions bite; HDMO/Lakmusz tests Balázs Orbán's claim of record Hungarian fuel prices — MEKH data put the 1 October weekly average for 95-octane petrol at about 635 forints per litre, a level exceeded 19 times between 2022 and 2025; NORDIS/TjekDet reports Greenland rejecting Trump's Truth Social claim that extensive oil and gas exploration is about to begin, since no new licences have been granted since 2021. ELECTION BEAT: BROD finds Bulgaria's pre-election Facebook environment shaped by polarisation, distrust in institutions and emotionally charged manipulation narratives ahead of the 25 October presidential vote; CSD documents two pro-Kremlin Bulgarian-language Telegram networks circulating coordinated narratives within eight hours of drone strikes on two merchant ships in Bulgaria's exclusive economic zone on 6 October, tying the incident to the election debate via NewsFront and Vazrazhdane messaging; Istinomer/Amnesty International report systematic digital surveillance in Serbia — Pegasus and Novispy spyware, at least 14 people targeted since the start of 2026, including student movement members — as a tool of repression before the 25 October snap elections. GLOBAL PULSE: HDMO/Lakmusz reconstructs US State Department pressure that led the EU, Lithuania and Canada to withdraw support from the #Disinfo2026 conference in Vilnius over a panel on the US as a foreign information manipulation source, prompting an open letter by the European Partnership for Democracy and 80+ signatories, EDMO included, urging the European Parliament to defend editorial independence; GADMO/APA reports a significant rise in AI slop targeting Ukraine and Zelenskyy — videos mocking him with Trump, Putin and Kim Jong-un or portraying him as weak — which researchers say is becoming increasingly realistic; IBERIFIER covers Agencia Lupa and Aos Fatos fact-checking Brazil's first presidential runoff debate between Lula and Flávio Bolsonaro ahead of the 25 October vote. ON A DIFFERENT NOTE: the Center for Democracy & Technology (CDT) argues that the predictability of election misinformation lets Americans anticipate which false claims will appear at each stage of the 2026 midterms and build resilience."
    },
    {
        "slug": "2026-10-30-edmo-pulse",
        "date": "October 30, 2026",
        "title": "Brazil, Serbia, Israel: Election-related disinformation from Trump and Putin’s playbook",
        "url": "https://edmo.eu/publications/brazil-serbia-israel-election-related-disinformation-from-trump-and-putins-playbook/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Brazil, Serbia, Israel: Election-related disinformation from Trump and Putin’s playbook. ON THE RISE: Three major elections in one week produced three different outcomes and one shared feature — disinformation aimed at delegitimising the democratic process itself. In Brazil, Lula da Silva won the runoff after trailing Flávio Bolsonaro in the first round; Bolsonaro refused to concede despite a decisive margin, opened the floodgates to rigged-election conspiracy theories, was backed by Donald Trump and then fled to the United States. In Serbia, Aleksandar Vučić conceded after 14 years in power but attributed the Students' List victory (52.7%) to interference by several European countries and the American 'deep state' hostile to Trump, echoing Russian propaganda about colour revolutions; prominent MAGA figures backed him, and Serbia remains the only EU candidate that has not sanctioned Moscow. In Israel, Netanyahu dramatised election day on social media and claimed 'Muslim Brotherhood supporters' were storming polling stations and stealing the election; Likud alleged Arab parties had 'stolen' the vote and Israeli police rejected the claim for lack of evidence. Ahead of the 3 November US midterms the administration again cast doubt on results — seeking to block certification of an Alaska Senate race, threatening California election officials over mail-in ballots, questioning Minnesota's Senate race and promising a $1 million reward for reports of voter fraud. EDMO concludes that whether the source is Russia or the United States, the lesson in delegitimising democracy when it fails to deliver the desired result has been learned worldwide — and can end in riots, uprisings and violence. ZOOM-IN: FakeNews Tragač analysed 59 Serbian disinformation cases between 9 September and 21 October 2026, with the Students' List the target in two-thirds against 8% aimed at the Serbian Progressive Party; identity issues (Kosovo and Metohija, Republika Srpska, sanctions on Russia, Croatia and Albania) dominate, followed by attacks on the list's candidates and programme, with economics third — false attribution of statements or actions plus AI slop are the leading techniques, including an AI-generated image of students displaying the Albanian double-headed eagle, and outlets such as Alo, Informer, B92, 24 Sedam and Večernje Novosti amplified the content. IBERIFIER/Maldita.es debunks the claim that Judge Cristiano Zanin extended Brazilian voting hours to favour Lula: requests for extension also came from Bolsonaro's representatives (heavy rain, access problems) and the Workers' Party (public transport), and only about 34,330 votes (0.03%) were cast after 17:00 against a margin of over four million. IBERIFIER/Infoveritas warns against premature Israeli results — with 72% counted, Likud and allies held 54 seats rather than the claimed 62, against the 61 of 120 needed, with official results due 4 November, turnout at 77.7% and President Herzog defending Palestinian voters amid Likud fraud allegations. NORDIS/TjekDet maintains a continuously updated compilation of EFCSN- and IFCN-certified fact-checks on the US midterms, covering fake polls, AI-manipulated videos of real people, AI-generated political ads, betting services fuelling fraud rumours and false allegations against figures in both camps, such as claims that Democrat Abdul El-Sayed is a jihadist. ELECTION BEAT: Spain — after Sánchez's election announcement, AI-created videos spread on Instagram, Facebook, TikTok and X showing postal workers shredding ballots, votes replaced with PSOE ballots and officials manipulating mail-in votes; some are labelled as AI or satire yet reinforce postal-vote rigging narratives, and Maldita.es warns of amplification through social media and private messaging ahead of the 29 November vote. IBERIFIER/EFE Verifica debunks claims that Spain's embassy in Belgium is enabling foreign 'Muslims' to vote in the Spanish election: the footage is an old video from outside the Spanish Consulate in Brussels, already debunked during the 2024 European elections, Spanish law does not allow arbitrary naturalisation, and overseas voting had not opened when the claim spread. GLOBAL PULSE: IDMO/Facta on the Palestinian flag as a transnational symbol of youth protest against inequality, precarity and repression — and on how right-wing and pro-Israel commentators use its presence at French and Italian demonstrations to frame unrest as Islamist or migrant-driven. DE FACTO examines Gabriel Attal's proposal to suspend social platforms in riot-hit areas after the 17 October protests: legally difficult under French and EU law, given the Conseil d'État's annulment of the 2024 New Caledonia TikTok suspension for lacking time limits and exhausted alternatives, and the DSA's last-resort threshold; no member state has adopted such measures in comparable situations. BROD/Funky Citizens finds Meta's EU political ads ban pushed campaigning into blind spots: of 568 paid ads from 26 Romanian Facebook pages in 2025-2026, 437 carried political content but only 21 were labelled political, with coordinated page networks, shared administrators in Ireland, near-identical content and simultaneous launches; Meta removed 90 ads but reposting evaded detection, and spending data remain unavailable. ON A DIFFERENT NOTE: electoral integrity was the most common topic of debunked false information in a study of the 2024 European Parliament elections — over 20% of instances overall and over 80% in Germany — with Ofcom's 'Understanding online information-based threats to elections' as the recommended reading."
    },
    {
        "slug": "2026-11-05-edmo-pulse",
        "date": "November 5, 2026",
        "title": "Poland’s constitutional crisis: between foreign interference and genuine alignments",
        "url": "https://edmo.eu/publications/polands-constitutional-crisis-between-foreign-interference-and-genuine-alignments/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Poland’s constitutional crisis: between foreign interference and genuine alignments. ON THE RISE: Poland's deepening rule-of-law crisis as a case study in how complex domestic dynamics are oversimplified by national and international actors fostering polarisation, and how foreign actors exploit the resulting environment. The roots run to 2015 (duelling Constitutional Tribunal appointments by PO and PiS), with EDMO assigning principal responsibility to PiS; the ECtHR's Xero Flor v. Poland (2021) and the CJEU's December 2025 ruling in Case C-448/23 found the Tribunal improperly composed, while Tusk's return in 2023 did not resolve the crisis. On 13 March 2026 the Sejm elected six judges but President Karol Nawrocki accepted only two oaths, leaving eleven members; the other four took their oaths on 9 April and were excluded, prompting ECtHR interim measures (Dziurda and Others v. Poland) and a 13 October 2026 Venice Commission opinion (No. 1294/2026) confirming the President has no discretion over parliamentary appointments. On 30 October senior judge Anna Korwin-Piotrowska suspended Tribunal President Bogdan Święczkowski and his deputy for thirty days and took over the Tribunal on a disputed legal basis; Nawrocki called it an unconstitutional seizure and his party consultations produced no compromise as of 2 November. Internationally, Orbán, Wilders, Le Pen, Bardella, Simion and Farage defended Nawrocki, some alleging a 'coup' by Tusk and the EU, MAGA influencers spread the same judicial-coup narrative, and Medvedev called it a 'constitutional coup' — though no publicly verifiable evidence establishes direct Russian involvement in Nawrocki's actions, and Demagog.pl warns that unsupported agent-of-influence accusations deepen polarisation. EDMO stresses that not everything is Russian interference and that aligned national politicians are not necessarily agents, while arguing the de facto alignment of the European far right, Russia and the US right is undeniable — the third iteration after Ceuta in August and the September youth protests, driven by Russia's interest in weakening Ukraine-supporting states, the far right's interest in legitimising its stance, and Washington's interest in weakening the EU. ZOOM-IN: CEDMO/Demagog.pl revisits the 'neo-judges' dispute from October 2024 and the experts who judged a 'cold war' scenario most likely, warning it could produce a 'Polish equivalent of the storming of the Capitol on January 6, 2021'; a second CEDMO/Demagog.pl piece questions the X profile 'Powel', a self-described former non-commissioned officer whose pro-Nawrocki declarations drew hundreds of thousands of views but which was created in October 2026, publishes anti-EU and antisemitic content, is managed from Georgia and carries an AI-generated profile image flagged by a SynthID watermark; EDMO/EUI publishes Wojciech Zomerski's argument that the crisis stems from 'juristic scientism' in Polish legal culture — a supposedly scientific reading of law that produces excessive formalism and poor reasoning and undermines the sense of justice. ELECTION BEAT: IBERIFIER's pre-election report on Spain flags generative AI content, media impersonation and private messaging as key threats, with deepfakes, manipulated video and cloned voices spreading in an environment where only 33% trust the news and 74% struggle to tell true from false, echoing 2023 vote-manipulation claims and Russian-linked operations against the 2024 European elections; IBERIFIER also activated the EU Rapid Response System for the first time in Spain, monitoring 2 November-6 December with notifications to platforms only after verification and without content-removal powers. BROD's Narrative Atlas issue 2 finds Bulgaria's pre-presidential Facebook environment dominated by campaign-financing controversies, Iliana Iotova's refusal to debate and claims about subsidised candidate lists, with post-euro and cost-of-living grievances mobilised, confrontational commentary out-performing official electoral communications, and a polarised, emotionally charged environment challenging institutional trust. GLOBAL PULSE: IDMO/Facta on Egypt's 'Chat Egypt' AI fact-checking chatbot built on government-approved information, which failed to detect a manipulated image and avoids sensitive issues such as press-freedom rankings, launched amid arrests of fact-checkers and closures of independent media; NORDIS on AI chatbots in the US midterms, which sometimes gave inaccurate answers, fabricated quotations and wrong voting guidance but also rejected conspiracy theories; BENEDMO/Factcheck.Vlaanderen finds no evidence for Trump's claims of mass non-citizen voting. ON A DIFFERENT NOTE: UNESCO's MIL Alliance created 16 new Chapters to strengthen global media and information literacy cooperation, per Mariya Gabriel."
    },
    {
        "slug": "2026-11-12-edmo-pulse",
        "date": "November 12, 2026",
        "title": "The greatest threat to European information integrity is coming from the U.S. and the European far right",
        "url": "https://edmo.eu/publications/the-greatest-threat-to-european-information-integrity-is-coming-from-the-u-s-and-the-european-far-right/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "EDMO shifts its threat assessment: the main disinformation threat in Europe is no longer Russia but the de facto alliance between the American far right in government and Europe's far-right forces. ON THE RISE: a French foreign ministry study and an internal EU assessment (Reuters, 9 November) show that among the ten most-viewed X posts on the October riots in France, pro-Russian accounts drew 2.8 million views, Israeli officials/media/influencers more than 35 million, and MAGA-linked actors more than 49 million — almost 18 times Russian reach. Russia amplified via Matryoshka, Storm-1516 and Overload with limited impact. With 2027 EU elections ahead, starting with France, EDMO names the US–European far-right alliance as the primary threat, repeating the August 2026 Ceuta pattern, and restates its methodology: a disinformation narrative is demonstrably false content, which may overlap with but must be kept distinct from a legitimate opinion on immigration. ZOOM-IN: EDMO Ireland debunks the claim that the UN's Marrakech Pact plans to replace Irish/Europeans (the word 'Europe' does not appear in the text); DE FACTO disproves 'five churches burned in one day by Muslims' (a Lyon dumpster fire and the 2019 Saint-Sulpice blaze; only one church fire since 17 October), spread by Alex Jones and MAGA Nation 47; GADMO shows a video of 'Berlin riots' is a May 2024 Easter bonfire in Limassol, Cyprus, also used by FPÖ leader Herbert Kickl. ELECTION BEAT: ahead of Spain's 29 November election, Maldita.es documents AI videos of postal workers destroying ballots and 'rigged election' narratives, false polls and migrants-cast-as-electoral-actors content; Newtral.es finds Pravda republished Spanish far-right Telegram content within minutes, with 86% of replicated headlines from España Eterna, Viejos Tercios and El Chico Triste across 68,000 Pravda headlines and 667,000 Telegram posts — Pravda as amplifier, not originator. GLOBAL PULSE: TjekDet reports ~$3 billion spent on Senate advertising alone, the Texas race the most expensive non-presidential campaign in US history, with misinformation prominent in ads; GADMO/AFP debunk the FBI '20,000 fraudulent ballots in Houston' claim; Facta documents 'pink slime' local-news networks on both sides funded via NewsGuard-documented networks plus AI 'slopaganda'. ON A DIFFERENT NOTE: Maldita went to the Public Prosecutor over TikTok's handling of child sexual abuse material and TikTok's smear campaign in response."
    },
    {
        "slug": "2026-11-19-edmo-pulse",
        "date": "November 19, 2026",
        "title": "How disinformation exploited the Kraków tragedy to attack the usual targets, and how Elon Musk made things worse",
        "url": "https://edmo.eu/publications/how-disinformation-exploited-the-krakow-tragedy-to-attack-the-usual-targets-and-how-elon-musk-made-things-worse/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "The Kraków mass shooting as a specimen of mass-shooting information disorder, plus a branded Russian operation against Spain's 29 November election. ON THE RISE: on 7 November 2026 Michał Oksiński, 24, drove into Kraków's Main Market Square and opened fire, killing six and injuring 15 including two police officers; he died of his wounds on 9 November and the bodies of his parents and sister were found the same day. Demagog.pl debunked claims that he was Ukrainian or wore Ukrainian patches, an LGBTQ+ activist, or a leftist anti-racist marcher; the interior minister's early suggestion of far-right fascination (later supported by Breivik-related searches and far-right symbols) added noise while the investigation continues. EDMO names the platform layer explicitly: Community Notes failed to flag the vast majority of false posts, Polish authorities say X is the only major platform that has not responded to a single report on illegal or disinformation content related to the shooting, and Elon Musk (240 million followers) personally amplified false claims that Oksiński marched against racism and that the BBC called the attack a 'far-right shooting'. ZOOM-IN: NORDIS/Källkritikbyrån traces the 'leftist at the Łódź anti-racist march' photo to MEP Herman Tertsch (Vox), with GADMO/AFP confirming the man in the image is another person, Maksymilian, who plans legal action; EDMO Ireland/The Journal shows Ireland First founder Derek Blighe's 8 November collage mixed images over five years old with AI-manipulated ones carrying SynthID watermarks; HDMO/Lakmusz shows Georg Spöttle sharing an AI image of a masked gunman with a Ukrainian-flag vest from an unverifiable Telegram channel, with Polish investigators tracing the Ukraine thread to a pro-Russian operation. ELECTION BEAT: Maldita.es/IBERIFIER documents Matryoshka impersonating El País, El Mundo, AFP, Reuters, Euronews, France 24 and The Economist and amplifying via bots on X and Bluesky, with three narrative blocks — 'useless elections', divert Ukraine funds and leave the EU, and fragment Europe (Catalan independence, a divided Germany) — per Antibot4Navalny; IBERIFIER weekly report 1 (2–6 Nov) covers post-Puente ballot myths, an AI El País front page showing a PSOE surge and a faked empty rally, and weekly report 2 (7–13 Nov) covers ballot-validity claims, fake official notifications, recycled funding/affiliation content and misleading immigration, gender-equality and LGBTI figures, alongside the launch of the Comprobado 29N alliance. GLOBAL PULSE: BENEDMO/Factcheck.Vlaanderen debunks the Heartland Institute's 'CO₂ saturation' claim; BROD/Funky Citizens maps pro-Kremlin narrative adaptation to the 5–23 October Black Sea drone attacks on commercial vessels; IDMO covers The Insider's leak on John Mark Dougan — false claims against Tim Walz and 167 fake local news sites. ON A DIFFERENT NOTE: CEDMO Special Brief on the risks of a digital society."
    },
    {
        "slug": "2026-11-27-edmo-pulse",
        "date": "November 27, 2026",
        "title": "The COP31 failure, and how climate disinformation makes us numb",
        "url": "https://edmo.eu/publications/the-cop31-failure-and-how-climate-disinformation-makes-us-numb/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "The collapse of COP31 as a case study in how climate disinformation makes political retreat sellable. ON THE RISE: COP31 in Antalya ended without an overarching agreement — the first UN climate conference to do so since Copenhagen 2009 — after the EU, the UK and others rejected conclusions that, under pressure from Saudi Arabia and Russia, omitted fossil fuels, with the US absent for a second year and 2026 likely the second-hottest year on record. EDMO reconstructs the shift: 2018 Fridays for Future, 2019 WEF/Pew naming climate the top threat, then COVID-19, Russia's 2022 invasion and Middle East conflicts pushing energy security, inflation, defence and competitiveness up the agenda and climate policy reframed as a burden. Denial has migrated from denying the science to attacking the alternatives — solar panels that 'fry' and 'kill all the animals', wind farms that produce microplastics, madden whales and make reindeer infertile, EVs that pollute as much, fail in cold and explode, media spreading panic, activists as hypocrites — so that inaction looks cheaper. The analytical core: climate disinformation works on the cost side of a two-option choice, and even the COP31 failure is unlikely to reverse it; only more extreme weather might. ZOOM-IN: ADMO/AFP debunks Trump's claim in Lubbock, Texas, that solar panels 'kill all the animals' (panels reach 55-70 C but do not burn animals, cool the space beneath them and shade sheep; CSP mirrors can harm birds but are a minority technology with lower avian mortality than other human activities); GADMO/DPA traces a viral clip to a 2018 SWR report on an infrasound study whose 2021 follow-up used isolated heart-muscle tissue at 100 dB or more, was criticised for not testing real turbines, and has been overtaken by international studies finding no health risk — SWR removed the video in early 2023 but it still circulates; HDMO reports Maldita.es and Science Feedback's analysis of 1,200+ French and Spanish videos (October 2025-February 2026) finding 169 items on weather manipulation and chemtrails, with YouTube demonetising only 5% of 82 notified videos and TikTok restricting 20% of 87, and none of 147 appeals reviewed. ELECTION BEAT: IBERIFIER/Maldita.es on 30 Vietnam-based Facebook content farms (most created in 2026, several after the election was called) pushing AI-generated content about Spanish politicians, candidates and the royal family for ad revenue, with political output rising because outrage converts into traffic; INFOVERITAS debunks an AI-generated image of a Cyprus postal ballot missing PP and VOX papers, flagged also by OpenAI's Verify tool; DE FACTO finds Glucksmann's claim that France's 500 largest fortunes doubled in a decade broadly accurate — 460bn euros in 2015 to 1.128 trillion in 2025 per Challenges. GLOBAL PULSE: CEDMO/Demagog shows Polish MEP Ewa Zajaczkowska-Hernik's claims that Ukraine sought to widen the war track Kremlin blame-shifting since 2014; DE FACTO/Les Observateurs traces the fake Lagarde 'live too long' quote (circulating since 2012, distorted from an IMF ageing report) to a Sri Lanka-based Facebook network monetising political clickbait; Facta examines 'targeted individuals' communities and 'neural weapon' beliefs in the US and Italy. ON A DIFFERENT NOTE: BROD/Funky Citizens' 11 SEPIA investigations find Romanian platforms kept inauthentic amplification networks, misleading-identity pages and unlabelled political ads visible long enough to be documented with public data, with no transparency about parallel removals."
    },
    {
        "slug": "2026-12-03-edmo-pulse",
        "date": "December 3, 2026",
        "title": "Stop the Grinches: Debunking and Pre-bunking Christmas Disinformation",
        "url": "https://edmo.eu/publications/stop-the-grinches-debunking-and-pre-bunking-christmas-disinformation/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "A pre-bunking edition on the seasonal disinformation script, plus the Spanish election's information aftermath. ON THE RISE: December is production season for disinformation actors — for monetisable outrage, for ideology or both — with two November cases setting the pattern: AI-generated images and videos of German Christmas markets ringed by security barriers and police, plausible because security really was stepped up after the 2024 Magdeburg and 2016 Berlin attacks, and the unfounded Italian claim that Milan renamed its tree the 'Tree of Gifts' to avoid offending non-Christians. Targets are stable — migrants, particularly Muslims, and non-far-right politicians accused of 'cancelling Christmas' — and the tropes are recycled from December 2025 and from EDMO's January 2024 monthly brief on claims that the EU, Paris or Berlin wanted to ban Christmas. EDMO pre-bunks the expected wave: markets under siege, Muslims destroying Christmas symbols or protesting against celebrations, institutions 'cancelling Christmas'. ZOOM-IN: GADMO/AFP shows an image of an Austrian market behind security fences is AI-generated; a German 'fortified market' image is exposed by absent snowfall before 7 November 2026, an implausible skyline on a flag, distorted vehicles, unsupported barriers and a SynthID hit for OpenAI generation; IDMO/Pagella Politica shows Milan's 'Albero del Dono' keeps Christian references, funds charity for homeless people and was already used in 2020, contradicting Salvini and Fidanza. ELECTION BEAT: IBERIFIER/EFE Verifica's 30 November overview of Spain's 29N — the Comprobado alliance of about 30 organisations published 300 articles before election day, more than 80 on unfounded fraud claims (about a quarter), covering postal and overseas voting, counting and digital ID, alongside deepfakes and distorted corruption statistics; INFOVERITAS traces viral footage of Nazi salutes and Cara al Sol outside parliament to 2 September 2026 Ceuta-migration protests carried by RTVE, not to Feijoo's victory. GLOBAL PULSE: NORDIS/TjekDet on Meta escaping a DSA fine by simplifying illegal-content reporting while remaining under investigation for disinformation, deceptive ads and political-content visibility; TikTok's new 'Likeness Detection Tool' for public figures ahead of the 2027 European elections; BECID/Re:Baltica's finding that an AI video of Latvian MP Julija Stepanenko removing a Ukrainian flag drew 4.5 million views, amplified by pro-Russian networks in Poland and Germany, and stayed on TikTok for nearly a week until journalists asked. ON A DIFFERENT NOTE: EU CAP Network on rural resilience — local networks, trusted relationships and practical media literacy."
    },
    {
        "slug": "2026-12-10-edmo-pulse",
        "date": "December 10, 2026",
        "title": "Fake British/French conversation, real Russian victimhood",
        "url": "https://edmo.eu/publications/fake-british-french-conversation-real-russian-victimhood/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "A forgery the Kremlin chose to treat as real, and the victimhood narrative underneath it. ON THE RISE: a fake transcript of a late-November Macron-Burnham call, surfacing in the first days of December, has European leaders planning to prolong the war in Ukraine until 2029, threatening the Kaliningrad exclave, preparing a nuclear confrontation and conspiring against pro-Russian political forces. Russian disinformation has produced such content for years, so what makes the episode notable is the regime's decision to act as though it were genuine: on 3 December Moscow summoned the British and French ambassadors, Lavrov and Peskov treated the transcript as credible, Peskov used it to argue that including European governments in peace talks is pointless, and Moskovsky Komsomolets wrote that authenticity did not matter because the credibility did. EDMO reads the immediate aim as contesting Europe's role in the negotiations, and the insult strand of the transcript - Russians described as a backward, 'Asian' civilisation that should be 'driven back into the steppes' - as the victimhood narrative that underwrites the autocracy: without portraying Europeans as racist and inherently hostile, the Kremlin could not justify the invasion or ask Russians to bear its costs. ZOOM-IN: Kyiv Independent/FACT reports that Trump envoys Witkoff and Kushner raised the forged transcript with European officials, with London and Paris rejecting it and the Kremlin insisting it is genuine; EDMO Ireland/The Journal finds no evidence for the claim, spread first by Irish politician Ben Gilroy, that Putin announced a US-Russia peace deal blocked by the EU, against Rubio's 'far from satisfactory' on 30 November and Kushner's confirmation on 2 December that Washington was still negotiating separately with Moscow; IBERIFIER/Newtral dates a viral Putin-Zelensky 'peace meeting' video to the December 2019 Paris summit with Macron and Merkel; MEDDMO/Hellenika Hoaxes traces claims that von der Leyen threatened to annul elections in Greece and seven other EU states to a pro-Russian satirical Telegram account, first laundered through Pronews.gr on 24 November, with the Commission denying it. ELECTION BEAT: IBERIFIER's ex-post RRS assessment of Spain's 29N - seven risk signals, three notified to Meta, TikTok and YouTube (misleading ballot-invalidating instructions, false mass-naturalisation claims, a network of ~200 coordinated Facebook pages), uneven platform responses before election day, and 300 Comprobado articles whose dominant narratives were rigged elections, electoral-roll tampering, digital ID readers and postal-ballot manipulation, plus misleading candidate content on immigration, housing and corruption; INFOVERITAS re-dates Nazi-salute and Cara al Sol footage outside parliament to 2 September 2026 Ceuta protests; DE FACTO finds Glucksmann's claim that France's 500 largest fortunes doubled in a decade broadly accurate (460bn euros in 2015 to 1.128 trillion in 2025, Challenges); MEDDMO reports TikTok removing nine fake Maltese 'news' accounts amplifying Labour during the 2026 election campaign, 433 followers at removal. GLOBAL PULSE: NORDIS/Källkritikbyrån on claims that the UN declared the Paris Agreement dead after a UNEP report on missing 1.5 C - the report assesses emissions trajectories, the agreement stands; DE FACTO on Aubry's 94% rise in recorded EU sexual violence and 150% rise in recorded rapes, real Eurostat figures but reported offences, not prevalence (FRA: 13.9% report to police); IDMO/Facta on the Digital Fairness Act of 11 November 2026 against dark patterns, personalised pricing and compulsive design, with doubts about its reach; DE FACTO fact-checks six 'Chat Control' claims - the 2028 extension is voluntary scanning, not CSAR, does not end encryption, and the '80% of arrests' line misquotes investigations opened; IBERIFIER on the Falklands/Malvinas row revived by the World Cup semi-final. ON A DIFFERENT NOTE: the Commission's call for evidence on the DSA evaluation."
    },
    {
        "slug": "2026-12-17-edmo-pulse",
        "date": "December 17, 2026",
        "title": "33 Pulses later: (Almost) a year of disinformation in review",
        "url": "https://edmo.eu/publications/33-pulses-later-almost-a-year-of-disinformation-in-review/",
        "sections": ["ON THE RISE", "ZOOM-IN", "ELECTION BEAT", "GLOBAL PULSE", "ON A DIFFERENT NOTE"],
        "summary": "Year-closing edition: a review of the 33 Weekly Pulse issues since late March 2026, before the newsletter breaks until 14 January. ON THE RISE - the review finds immigration the most persistent theme (Islamophobic disinformation after the May attacks in Italy and Germany; disinformation fuelling real-world violence against migrants in the UK and Ireland; the Ceuta crisis and the French protests), then Russia (the war in Ukraine and beyond) and the United States (Trump administration and MAGA), both polarising European societies to reinforce forces that want to cut support for Kyiv and weaken the EU and NATO. AI is named the most frequently covered topic and the main force multiplier for false content, whether for ideology or money, with the end result a poisoning of social media feeds that have become a main information source for Europeans. Smaller strands: climate disinformation (seasonal, with a COP31 spike), health disinformation as constant background noise (fake doctors, miracle cures), the US/Israel war against Iran, and sexist disinformation around the World Cup. The conclusion: Europe is attacked from outside (Russia, the US, others) and from within, with influencers, AI and platform algorithms doing the work. ZOOM-IN - BECID's December Hot Report on Estonia's border closure (52 Facebook posts, five narratives: Estonia as aggressor, humanitarian suffering, a new Iron Curtain, Estonia as provocateur, European disunity; high manipulation risk, Kremlin talking points without proven coordination); BENEDMO/Factcheck.Vlaanderen showing Eurostat data confirm rising recorded sexual violence but no causal link to migration (reporting willingness, awareness, Belgium's 2022 legal reform, no data on origin, most perpetrators known to the victim); IBERIFIER/EFE Verifica identifying as AI a viral video of Die Linke MP Heidi Reichinnek stabbing an AfD dummy in the Bundestag, shared including by a Spanish Vox MEP after the AfD's Saxony-Anhalt win. ELECTION BEAT - IDMO/NewsGuard: 230 false claims against pro-Ukraine French 2027 candidates Philippe, Attal and Glucksmann (215 from Matryoshka, 13 from Storm-1516), 137.6m views across 26,833 X posts, benefiting Le Pen and Melenchon; DE FACTO/AFP Factuel: Bardella's 500,000 immigrants a year is a double-counting calculation (333,700 permanent immigrants in 2025, 313,000 in 2024); GADMO: Saxony-Anhalt broadcasting fees are not abolished, a committee only issued a negative opinion on the Digital Media State Treaty. GLOBAL PULSE - IDMO/NewsGuard: 141 US and 33 European brands spent $3m between March and September 2026 on 42 AI content farms (Disney, Google, Yahoo among the biggest; 6,032 AI content farms identified); HDMO/Lakmusz: Commission preliminary DSA finding that Meta failed to protect users from scam ads, including celebrity deepfakes, with fines of up to 6% of global turnover possible; IDMO/NewsGuard: ChatGPT Images 2.6 produced fake newspaper front pages (la Repubblica, Le Figaro, Suddeutsche Zeitung) in 92% of 18 tests, half attributed to real journalists, 10 of 18 narratives from Russian state or pro-Kremlin sources. ON A DIFFERENT NOTE - Provereno Media's Erase on Demand: copyright, trademark and privacy takedowns weaponised against journalism (40 episodes 2013-2026, 26 campaigns against 23 outlets in 16 countries, prompted by a 2026 campaign in Kazakhstan and Uzbekistan), a structural failure of Meta and Google moderation tested against the DSA."
    }
]

# ── Monthly publications (Signals & Noise, Situation Reports, Media Literacy Digest,
#    Best-of Fact-checking Map). Added 2026-10-29 at Emre's request: "aylık yayınları da dahil et".
#    Colour #f43f5e distinguishes them from weekly issues (#10b981).
MONTHLY = [
    {
        "slug": "2026-10-29-edmo-monthly-signals-noise",
        "date": "October 29, 2026",
        "title": "The Factory of Discord: How Foreign Actors Exploit Social Unrest in Europe",
        "url": "https://edmo.eu/blog/the-factory-of-discord-how-foreign-actors-exploit-social-unrest-in-europe/",
        "publication": "Signals & Noise (monthly)",
        "author": "Paolo Cesarini",
        "sections": ["European protests", "Ukraine & Zelensky", "Protests to ethnic war", "Platforms", "Who benefits"],
        "summary": "Monthly EDMO overview: European protests (France, Italy, Spain, Belgium, Portugal, Greece) mix legitimate grievances with manipulation. Documented foreign exploitation, but no evidence of a single command behind the unrest; Storm-1516 and Matryoshka amplified footage, including Tbilisi 2024 video passed off as France. Second strand converts protests into anti-immigration narrative; platforms create a contagion effect rather than a coordinated plot.",
        "tags": ["disinformation", "platform-governance", "migration", "ai-content", "monthly-reports"],
    },
    {
        "slug": "2026-11-25-edmo-monthly-signals-noise-spain",
        "date": "November 25, 2026",
        "title": "Anticipating Disinformation Campaigns to Protect Democracy: Insights from the General Elections in Spain",
        "url": "https://edmo.eu/blog/anticipating-disinformation-campaigns-to-protect-democracy-insights-from-the-general-elections-in-spain/",
        "publication": "Signals & Noise (monthly)",
        "author": "Paolo Cesarini",
        "sections": ["Spain: vulnerable ecosystem", "Five risk areas", "Matryoshka & Pravda", "Lessons from six elections", "Rapid Response System", "Independence from outcome"],
        "summary": "Cesarini frames Spain's 29 November election as a test of anticipation over reaction: disinformation as cognitive erosion, not persuasion. IBERIFIER's 1 November report finds 33% trust in news and 74% worried about telling true from false, and names five risk areas (FIMI, AI content, algorithmic amplification/LLM grooming, media and institutional impersonation, opaque messaging apps). Documented cases: AI videos of postal workers destroying ballots; a 2024 Brussels-consulate video recycled as a plot to let Muslims vote; Matryoshka impersonating El Pais, El Mundo, AFP and The Economist on X and Bluesky; Newtral's finding that 86% of 68,000 Pravda pieces drew on Spanish far-right Telegram content, republished within minutes; Maldita's Vietnamese clickbait page farms now carrying election disinformation. Lessons: Romania's 26,000 pieces with only 6 of 251 inauthentic TikTok accounts deactivated despite 68% content removal; Moldova's 100+ accounts active nine months before the campaign (seeding phase); Poland's constitutional crisis as genuine controversy exploited by aligned actors. IBERIFIER activated the RRS but no signal met the notification threshold in the first two weeks. Closing rule: electoral integrity must be defended independently of who wins.",
        "tags": ["disinformation", "elections", "foreign-interference", "platform-governance", "ai-content", "monthly-reports"],
    },
    {
        "slug": "2026-11-25-edmo-monthly-signals-noise-anxiety-capture",
        "date": "November 25, 2026",
        "title": "Anxiety Capture Is Reshaping Disinformation in Europe",
        "url": "https://edmo.eu/blog/anxiety-capture-is-reshaping-disinformation-in-europe/",
        "publication": "Signals & Noise (monthly)",
        "author": "Ravi Sreenath",
        "sections": ["Anxiety capture defined", "Climate & manosphere", "Correction limits", "Meet and Move", "Evidence & limits", "Implications"],
        "summary": "Ripple Research's Ravi Sreenath argues European disinformation now works by 'anxiety capture': a genuine fear plus three falsehoods — a false cause, a false culprit, a false remedy. Climate-opposition content across X, YouTube, Instagram and TikTok in six countries (FR, DE, IT, PL, ES, SE) was under 10% outright science denial in four countries and under 2% in Spain and Poland; agriculture was the main emotional entry point in four, and eroded institutional trust appeared in 89-100% of coded content. The same four-stage structure (something real, amplification with specifics, assigned cause, identity plus call to action) explains how young men enter far-right space through housing and gender grievance rather than ideology. Corrections fail because they attack the false layers and leave the true fear unaddressed, while captors lead with validation. The proposed 'Meet and Move' framework (meet, amplify, turn, move) keeps the concern and swaps the explanation — illustrated on Spanish olive groves (agriculture the entry point in 53% of opposition content) and manosphere living standards, where bridge-building stays under 20% of progressive creators' output. Effect on audiences is not yet measured; 40+ organisations in 23 countries tested it in simulation. Implication: acknowledge the anxiety before the facts.",
        "tags": ["disinformation", "climate-disinfo", "ai-content", "media-literacy", "monthly-reports"],
    },
    {
        "slug": "2026-11-24-edmo-monthly-signals-noise-ai-schools",
        "date": "November 24, 2026",
        "title": "Schools Are Not Ready for AI Disinformation: What Italy can learn from Estonia and Finland",
        "url": "https://edmo.eu/blog/schools-are-not-ready-for-ai-disinformation/",
        "publication": "Signals & Noise (monthly)",
        "author": "Francesco Gallo",
        "sections": ["Classroom problem", "Italy's paradox", "Teacher bottleneck", "Critical thinking", "Estonia & Finland", "Priorities"],
        "summary": "EUI's Francesco Gallo, drawing on 30 policy documents and 14 expert interviews, argues Italian schools have initiatives but no architecture. Digital citizenship sits in compulsory civic education and Piano Scuola 4.0 / Scuola Futura fund infrastructure, yet provision depends on individual projects and temporary funding, with responsibility split across ministries, regions and providers. Teachers are the bottleneck: only 26% of Italian teachers had AI training against an OECD average of 38%, and 69% say they lack the knowledge to teach with AI. Critical thinking is operationalised narrowly as source evaluation under DigComp, missing comparison of explanations and the socio-emotional dimension in LifeComp. Estonia's AI Leap is cited as 'more a pedagogical programme than a technological program', built on lead teachers; Finland embeds transversal competences in subjects with a national digital-competence framework. Priorities: continuous multi-year teacher training, a stable national-regional coordination layer, and teaching the full range of AI manipulation beyond deepfakes — linked to OECD PISA 2029 media and AI literacy.",
        "tags": ["disinformation", "ai-content", "media-literacy", "monthly-reports"],
    },
    {
        "slug": "2026-11-25-edmo-monthly-media-literacy-digest",
        "date": "November 25, 2026",
        "title": "EDMO Media Literacy Digest — November 2026",
        "url": "https://edmo.eu/publications/media-literacy-digest-november-26%e2%80%b2/",
        "publication": "Media Literacy Digest (monthly)",
        "author": "EDMO Hubs",
        "sections": ["Hub news", "Cognitive warfare interview", "Tools & resources", "Research corner", "Ukraine MIL test"],
        "summary": "November digest of the EDMO hub network: ADMO's Heritage Café on Dubrovnik's Stradun (3 November, UNESCO MIL Cities); BENEDMO's two-day FIMI training with Mediawijs, Media & Learning and the Swedish Psychological Defence Agency (27-28 October, card-game scenarios); BROD/GATE Institute at the Sofia Information Integrity Forum (11-13 November). Interview with Sara Russo (CASD/University of Turin) reframes cognitive warfare as shaping the conditions of interpretation rather than implanting false beliefs. Tools: CEDMO/KInIT's CEDMO Game, where players rephrase texts until an AI detector flips; EDMO BELUX teaching sheet on recommendation algorithms and algorithmic bubbles; DE FACTO's 'Les Mots de la Desinfo' Reels. Research corner defines 'AI hygiene' (Adi, Morton, Stoeckle, BROD) as knowing when and why not to trust algorithmic output. Around the world: nearly 65,000 Ukrainians took the 2026 national media literacy test (26-30 October), over 93.5% scoring high or very high.",
        "tags": ["disinformation", "media-literacy", "ai-content", "platform-governance", "monthly-reports"],
    },
]

def make_page(a):
    tags_list = ["edmo", "weekly-pulse", "disinformation", "europe"]
    if "climate" in a["title"].lower() or "climate" in a["summary"].lower():
        tags_list.append("climate-change")
    if "ai" in a["title"].lower() or "ai" in a["summary"].lower() or "artificial" in a["title"].lower():
        tags_list.append("artificial-intelligence")
    if "elect" in a["title"].lower() or "elect" in a["summary"].lower():
        tags_list.append("elections")
    if "migrat" in a["summary"].lower() or "crime" in a["summary"].lower():
        tags_list.append("migration")
    if "health" in a["title"].lower() or "health" in a["summary"].lower():
        tags_list.append("health-disinformation")
    if "history" in a["title"].lower() or "historical" in a["summary"].lower() or "holocaust" in a["summary"].lower() or "nationalis" in a["summary"].lower():
        tags_list.append("historical-revisionism")
    
    tags_str = "\n".join(f"  - {t}" for t in sorted(set(tags_list)))
    sections_str = "\n".join(f"  - \"{s.upper()}\"" for s in a["sections"])
    
    return f"""---
title: "EDMO Weekly Pulse — {a['date']}"
source: "EDMO"
url: "{a['url']}"
date: "{a['date']}"
type: "weekly-pulse-issue"
sections:
{sections_str}
tags:
{tags_str}
---

## {a['title']}

**{a['date']}** — EDMO Weekly Pulse

{fix_content(a['summary'])}

## Sections

{chr(10).join(f"### {s}" for s in a['sections'])}

### Full Edition

➡️ [Read the full edition on EDMO]({a['url']})

---

*Source: [EDMO Weekly Pulse Archive](https://edmo.eu/pulse/)*

---

## 🔗 Related
- [[entities/edmo.md|European Digital Media Observatory (EDMO)]]
"""

def fix_content(t):
    return t

print("📝 Generating wiki pages...")
os.makedirs(f"{WIKI}/raw", exist_ok=True)
os.makedirs(f"{WIKI}/entities", exist_ok=True)

for a in ARTICLES:
    path = f"{WIKI}/raw/{a['slug']}.md"
    if os.path.exists(path):
        print(f"  ⏭️ {a['slug']}.md (exists, skipped)")
        continue
    with open(path, 'w') as f:
        f.write(make_page(a))
    print(f"  ✅ {a['slug']}.md")

# Monthly publications: pages are written by hand/agent (rich content); this only
# creates a stub if one is missing so bundle/index never reference a dead link.
for m in MONTHLY:
    path = f"{WIKI}/raw/{m['slug']}.md"
    if os.path.exists(path):
        print(f"  ⏭️ {m['slug']}.md (exists, skipped)")
        continue
    with open(path, 'w') as f:
        f.write(f"""---
title: \"{m['title']}\"
source: \"EDMO\"
url: \"{m['url']}\"
date: \"{m['date']}\"
type: \"monthly-publication\"
publication: \"{m['publication']}\"
tags:
  - edmo
  - monthly
---

## {m['title']}

**{m['date']}** — {m['publication']}

{m['summary']}

---

## 🔗 Related
- [[entities/edmo.md|European Digital Media Observatory (EDMO)]]
""")
    print(f"  ✅ {m['slug']}.md (stub)")

# Entity page
print("\n📝 Generating entity pages...")
entity_md = f"""---
title: "European Digital Media Observatory (EDMO)"
created: 2026-04-16
updated: {date.today().isoformat()}
type: entity
tags:
  - institution
  - eu
  - disinformation
  - fact-checking
  - media-literacy
sources:
{chr(10).join(f'  - raw/{a["slug"]}.md' for a in ARTICLES)}
---

# European Digital Media Observatory (EDMO)

AB'nin en büyük disiplinlerarası dezenformasyonla mücadele ağı. **European University Institute** (EUI) Florence School of Transnational Governance bünyesinde faaliyet gösteriyor.

**Kapsam:** 28 AB/AEA ülkesinde 15 ulusal/çokuluslu EDMO hub'ını koordine ediyor.

**Faaliyet Alanları:**
- **Fact-checking:** Dezenformasyon tespiti ve ifşası
- **Media Literacy:** Medya okuryazarlığı eğitimleri ve kaynakları
- **Research:** Dezenformasyon ekosistemi analizi
- **Policy Analysis:** AB dezenformasyon politikalarına katkı

**Hub'lar:** ADMO, BECID, BENEDMO, BROD, CEDMO, DE FACTO, EDMO BELUX, EDMO IRELAND, FACT, GADMO, HDMO, IBERIFIER, IDMO, MEDDMO, NORDIS

**Yayınlar:**
- **Weekly Pulse** — Haftalık dezenformasyon trendleri ve analiz bülteni
- Signals & Noise — Aylık dezenformasyon bülteni
- Best of Fact-checking Map
- EDMO Taskforce Reports

## Weekly Pulse Editions

{chr(10).join(f'- [[raw/{a["slug"]}.md|{a["date"]} — {a["title"]}]]' for a in ARTICLES)}

## Monthly Publications

{chr(10).join(f'- [[raw/{m["slug"]}.md|{m["date"]} — {m["publication"]}: {m["title"]}]]' for m in MONTHLY)}
"""

with open(f"{WIKI}/entities/edmo.md", 'w') as f:
    f.write(entity_md)
print("  ✅ entities/edmo.md")

# Index page
print("\n📝 Generating index page...")
index_md = f"""---
title: "EDMO Weekly Pulse Wiki"
created: 2026-07-08
updated: {date.today().isoformat()}
type: index
---

# 📡 EDMO Weekly Pulse Wiki

EDMO (European Digital Media Observatory) tarafından her Perşembe yayınlanan **Weekly Pulse** bülteninin ve **aylık yayınların** (Signals & Noise, Monthly Situational Report, Media Literacy Digest, Best-of Fact-checking Map) arşiv ve görselleştirme wiki'si.

## Nedir?

Weekly Pulse, Avrupa dezenformasyon ortamındaki güncel trendleri, vakaları ve analizleri derleyen haftalık bir bültendir. EDMO'nun 30 Avrupa ülkesindeki 15 hub'ının çalışmalarını sentezler.

## Bölümler

- **ON THE RISE** — Haftalık yükselen dezenformasyon riskleri
- **ZOOM-IN** — EDMO ağı tarafından tespit edilen vakalar
- **ELECTION BEAT** — Seçim dezenformasyonu takibi
- **GLOBAL PULSE** — Küresel dezenformasyon anlatıları
- **ON A DIFFERENT NOTE** — İlgili konularda kısa analizler

## Tüm Sayılar ({len(ARTICLES)})

| Tarih | Başlık |
|---|---|
{chr(10).join(f'| {a["date"]} | [[raw/{a["slug"]}.md|{a["title"]}]] |' for a in ARTICLES)}

## Aylık Yayınlar ({len(MONTHLY)})

| Tarih | Yayın | Başlık |
|---|---|---|
{chr(10).join(f'| {m["date"]} | {m["publication"]} | [[raw/{m["slug"]}.md|{m["title"]}]] |' for m in MONTHLY)}

## Künye

- **Yayıncı:** [[entities/edmo.md|European Digital Media Observatory (EDMO)]]
- **Sıklık:** Haftalık (her Perşembe)
- **Arşiv:** [EDMO Pulse](https://edmo.eu/pulse/)
- **Wiki güncelleme:** Otomatik (cronjob ile haftalık)
"""

with open(f"{WIKI}/index.md", 'w') as f:
    f.write(index_md)
print("  ✅ index.md")

# Bundle generation
print("\n📊 Generating bundle.json...")
nodes = []
edges = []
seen_ids = set()

# EDMO entity node
nodes.append({
    "data": {
        "id": "edmo",
        "label": "EDMO",
        "type": "entity",
        "color": "#3b82f6",
        "description": "European Digital Media Observatory",
        "degree": len(ARTICLES) + 5
    }
})
seen_ids.add("edmo")

# Concepts
concepts = [
    ("disinformation", "Dezenformasyon", "#ef4444"),
    ("elections", "Seçim Dezenformasyonu", "#f59e0b"),
    ("ai-content", "AI Üretimi İçerik", "#8b5cf6"),
    ("climate-disinfo", "İklim Dezenformasyonu", "#10b981"),
    ("migration", "Göç ve Suç Anlatıları", "#f97316"),
    ("platform-governance", "Platform Yönetişimi", "#06b6d4"),
    ("deepfakes", "Deepfake", "#ec4899"),
    ("media-literacy", "Medya Okuryazarlığı", "#14b8a6"),
    ("historical-revisionism", "Tarihsel Revizyonizm", "#a855f7"),
    ("health-disinfo", "Sağlık Dezenformasyonu", "#0ea5e9"),
    ("monthly-reports", "Aylık Yayınlar", "#f43f5e"),
    ("foreign-interference", "Yabancı Müdahale", "#6366f1"),
]

for cid, clabel, ccolor in concepts:
    nodes.append({
        "data": {
            "id": cid,
            "label": clabel,
            "type": "concept",
            "color": ccolor,
            "degree": 0,
            "description": f"Kavram: {clabel}"
        }
    })
    seen_ids.add(cid)
    edges.append({
        "data": {
            "id": f"edmo-{cid}",
            "source": "edmo",
            "target": cid,
            "label": "covers"
        }
    })

# Month groups as concept nodes
months_order = [
    ("mar-2026", "March 2026", "#64748b"),
    ("apr-2026", "April 2026", "#64748b"),
    ("may-2026", "May 2026", "#64748b"),
    ("jun-2026", "June 2026", "#64748b"),
    ("jul-2026", "July 2026", "#64748b"),
    ("aug-2026", "August 2026", "#64748b"),
    ("sep-2026", "September 2026", "#64748b"),
    ("oct-2026", "October 2026", "#64748b"),
    ("nov-2026", "November 2026", "#64748b"),
    ("dec-2026", "December 2026", "#64748b"),
]
for mid, mlabel, mcolor in months_order:
    nodes.append({
        "data": {
            "id": mid,
            "label": mlabel,
            "type": "concept",
            "color": mcolor,
            "degree": 0,
        }
    })
    seen_ids.add(mid)

# Article nodes
article_tags_map = {
    "2026-03-26-edmo-pulse": ["disinformation", "ai-content"],
    "2026-04-01-edmo-pulse": ["elections", "disinformation"],
    "2026-04-16-edmo-pulse": ["elections", "disinformation"],
    "2026-04-23-edmo-pulse": ["ai-content", "disinformation", "platform-governance"],
    "2026-04-30-edmo-pulse": ["disinformation", "elections", "deepfakes"],
    "2026-05-07-edmo-pulse": ["disinformation", "elections", "ai-content"],
    "2026-05-14-edmo-pulse": ["disinformation", "climate-disinfo"],
    "2026-05-21-edmo-pulse": ["migration", "disinformation", "elections"],
    "2026-05-29-edmo-pulse": ["ai-content", "disinformation", "media-literacy"],
    "2026-06-04-edmo-pulse": ["climate-disinfo", "disinformation", "elections"],
    "2026-06-11-edmo-pulse": ["disinformation", "platform-governance"],
    "2026-06-18-edmo-pulse": ["migration", "disinformation", "platform-governance"],
    "2026-06-25-edmo-pulse": ["deepfakes", "ai-content", "platform-governance"],
    "2026-07-03-edmo-pulse": ["climate-disinfo", "disinformation", "elections", "ai-content"],
    "2026-07-09-edmo-pulse": ["disinformation", "elections", "ai-content", "platform-governance"],
    "2026-07-16-edmo-pulse": ["disinformation", "ai-content", "platform-governance", "climate-disinfo"],
    "2026-07-24-edmo-pulse": ["disinformation", "elections", "platform-governance"],
    "2026-08-27-edmo-pulse": ["migration", "disinformation", "elections"],
    "2026-09-03-edmo-pulse": ["migration", "disinformation", "ai-content", "elections"],
    "2026-09-10-edmo-pulse": ["historical-revisionism", "disinformation", "elections", "ai-content", "media-literacy"],
    "2026-09-17-edmo-pulse": ["health-disinfo", "disinformation", "ai-content", "elections", "platform-governance"],
    "2026-09-25-edmo-pulse": ["ai-content", "disinformation", "elections", "deepfakes", "platform-governance"],
    "2026-10-01-edmo-pulse": ["ai-content", "disinformation", "elections", "climate-disinfo"],
    "2026-10-08-edmo-pulse": ["migration", "disinformation", "ai-content", "elections", "platform-governance"],
    "2026-10-15-edmo-pulse": ["disinformation", "ai-content", "elections", "deepfakes", "platform-governance"],
    "2026-10-22-edmo-pulse": ["disinformation", "elections", "ai-content", "platform-governance"],
    "2026-10-30-edmo-pulse": ["elections", "disinformation", "ai-content", "platform-governance"],
    "2026-11-05-edmo-pulse": ["disinformation", "foreign-interference", "elections", "ai-content"],
    "2026-11-12-edmo-pulse": ["disinformation", "foreign-interference", "migration", "elections", "ai-content"],
    "2026-11-19-edmo-pulse": ["disinformation", "platform-governance", "elections", "ai-content", "foreign-interference", "climate-disinfo"],
    "2026-11-27-edmo-pulse": ["disinformation", "climate-disinfo", "platform-governance", "elections", "ai-content", "foreign-interference"],
    "2026-12-03-edmo-pulse": ["disinformation", "migration", "elections", "ai-content", "platform-governance", "foreign-interference"],
    "2026-12-10-edmo-pulse": ["disinformation", "foreign-interference", "elections", "platform-governance"],
    "2026-12-17-edmo-pulse": ["disinformation", "foreign-interference", "migration", "ai-content", "platform-governance"],
}

month_of = {
    "2026-03": "mar-2026", "2026-04": "apr-2026", "2026-05": "may-2026",
    "2026-06": "jun-2026", "2026-07": "jul-2026", "2026-08": "aug-2026", "2026-09": "sep-2026",
    "2026-10": "oct-2026", "2026-11": "nov-2026", "2026-12": "dec-2026",
}

for a in ARTICLES:
    month_key = "-".join(a["slug"].split("-")[:2])
    month_node = month_of.get(month_key, "mar-2026")
    
    # Get tag count for sizing
    tags = article_tags_map.get(a["slug"], ["disinformation"])
    degree = len(tags) + 2  # +1 for edmo, +1 for month
    
    nid = a["slug"]
    nodes.append({
        "data": {
            "id": nid,
            "label": a["date"].replace(",", ""),
            "type": "raw_article",
            "color": "#10b981",
            "full_title": a["title"][:60],
            "description": a["summary"][:200],
            "url": a["url"],
            "degree": degree
        }
    })
    seen_ids.add(nid)
    
    # Edge to entity
    edges.append({
        "data": {
            "id": f"edmo-{nid}",
            "source": "edmo",
            "target": nid,
            "label": "published"
        }
    })
    
    # Edge to month
    edges.append({
        "data": {
            "id": f"{nid}-{month_node}",
            "source": nid,
            "target": month_node,
            "label": "in"
        }
    })
    
    # Edges to concepts
    for tag in tags:
        if tag in [c[0] for c in concepts]:
            eid = f"{nid}-{tag}"
            edges.append({
                "data": {
                    "id": eid,
                    "source": nid,
                    "target": tag,
                    "label": "about"
                }
            })

# Monthly publication nodes/edges
for m in MONTHLY:
    month_key = "-".join(m["slug"].split("-")[:2])
    month_node = month_of.get(month_key, "oct-2026")
    mtags = m.get("tags", ["disinformation"])
    mid = m["slug"]
    nodes.append({
        "data": {
            "id": mid,
            "label": m["date"].replace(",", ""),
            "type": "raw_article",
            "color": "#f43f5e",
            "full_title": "MONTHLY · " + m["title"][:52],
            "description": m["summary"][:200],
            "url": m["url"],
            "degree": len(mtags) + 2
        }
    })
    seen_ids.add(mid)
    edges.append({"data": {"id": f"edmo-{mid}", "source": "edmo", "target": mid, "label": "published"}})
    edges.append({"data": {"id": f"{mid}-{month_node}", "source": mid, "target": month_node, "label": "in"}})
    for tag in mtags:
        if tag in [c[0] for c in concepts]:
            edges.append({"data": {"id": f"{mid}-{tag}", "source": mid, "target": tag, "label": "about"}})

# Sequence edges between consecutive issues
for i in range(len(ARTICLES) - 1):
    edges.append({
        "data": {
            "id": f"{ARTICLES[i]['slug']}-next-{ARTICLES[i+1]['slug']}",
            "source": ARTICLES[i]["slug"],
            "target": ARTICLES[i+1]["slug"],
            "label": "next",
            "color": "#fbbf24"
        }
    })

# Update degrees
degree_map = {}
for e in edges:
    src = e["data"]["source"]
    tgt = e["data"]["target"]
    degree_map[src] = degree_map.get(src, 0) + 1
    degree_map[tgt] = degree_map.get(tgt, 0) + 1

for n in nodes:
    nid = n["data"]["id"]
    if nid in degree_map:
        n["data"]["degree"] = degree_map[nid]

bundle = {"nodes": nodes, "edges": edges}
with open(f"{WIKI}/bundle.json", 'w') as f:
    json.dump(bundle, f, indent=2)
print(f"  ✅ bundle.json ({len(nodes)} nodes, {len(edges)} edges)")

# viz.html
print("📊 Generating viz.html...")
viz_html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>EDMO Weekly Pulse — Wiki Viewer</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<script src="https://cdn.jsdelivr.net/npm/cytoscape@3.28.1/dist/cytoscape.min.js"></script>
<style>
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;overflow:hidden;background:#0f172a;color:#e2e8f0;height:100vh;display:flex;flex-direction:column}
.hdr{background:linear-gradient(135deg,#1a1a2e,#16213e);padding:10px 20px;display:flex;align-items:center;gap:12px;border-bottom:1px solid #1e293b;flex-shrink:0;flex-wrap:wrap}
.hdr h1{font-size:16px;font-weight:600}
.hdr .sub{font-size:12px;color:#64748b}
.ctrls{display:flex;gap:6px;flex-wrap:wrap;margin-left:auto}
.ctrls button{padding:3px 10px;border-radius:4px;border:1px solid #334155;background:#1e293b;color:#94a3b8;font-size:11px;cursor:pointer}
.ctrls button:hover{background:#334155;color:#e2e8f0}
.ctrls button.on{background:#3b82f6;color:#fff;border-color:#3b82f6}
#cy{flex:1;width:100%;min-height:0}
#info{position:fixed;right:20px;top:60px;width:380px;max-height:80vh;background:#1e293b;border:1px solid #334155;border-radius:8px;padding:16px;overflow-y:auto;display:none;z-index:100;font-size:13px;box-shadow:0 4px 20px rgba(0,0,0,.4)}
#info h2{font-size:14px;margin-bottom:8px;color:#e2e8f0;word-break:break-word}
#info .tp{font-size:11px;color:#64748b;margin-bottom:4px;text-transform:uppercase;letter-spacing:.5px}
#info .desc{color:#94a3b8;margin:8px 0;line-height:1.5;font-size:12px}
#info a{color:#60a5fa}
#info .tags span{display:inline-block;padding:1px 6px;border-radius:3px;background:#334155;color:#94a3b8;font-size:10px;margin:2px}
#info .close{float:right;cursor:pointer;color:#64748b;font-size:18px;line-height:1}
.legend{position:fixed;left:20px;bottom:20px;background:#1e293b;border:1px solid #334155;border-radius:6px;padding:8px 12px;font-size:11px;z-index:50}
.legend .r{display:flex;align-items:center;gap:6px;padding:2px 0}
.legend .d{width:10px;height:10px;border-radius:50%;flex-shrink:0}
#hint{position:fixed;left:50%;top:50%;transform:translate(-50%,-50%);color:#334155;font-size:14px;pointer-events:none;z-index:1;text-align:center;transition:opacity 1s}
@media(max-width:600px){.hdr h1{font-size:14px}.ctrls button{font-size:10px;padding:2px 6px}#info{width:calc(100vw-20px);right:10px;top:50px}}
</style>
</head>
<body>
<div class="hdr">
  <h1>📡 EDMO Weekly Pulse</h1>
  <span class="sub" id="stats">""" + f"{len(nodes)} nodes · {len(edges)} edges" + """</span>
  <div class="ctrls">
    <button onclick="filter('all')" class="on">All</button>
    <button onclick="filter('concept')">🧠 Concept</button>
    <button onclick="filter('entity')">🏛 Entity</button>
    <button onclick="filter('raw_article')">📄 Issues</button>
    <button onclick="layout('cose')">Auto</button>
    <button onclick="layout('grid')">Grid</button>
    <button onclick="layout('breadthfirst')">Timeline</button>
  </div>
</div>
<div id="cy"></div>
<div id="hint">🔍 Zoom &amp; drag to explore…</div>
<div id="info"><span class="close" onclick="closeInfo()">✕</span><div id="info-content"></div></div>
<div class="legend" id="legend"></div>
<script>
var DATA = null;
var cy = null;

function init() {
  fetch('bundle.json')
    .then(function(r) { return r.json(); })
    .then(function(data) {
      DATA = data;
      buildGraph();
      buildLegend();
    })
    .catch(function(err) {
      document.getElementById('stats').textContent = 'Error: ' + err.message;
    });
}

function buildGraph() {
  cy = cytoscape({
    container: document.getElementById('cy'),
    elements: [].concat(DATA.nodes, DATA.edges),
    style: [
      { selector: 'node', style: { 'background-color': 'data(color)', 'label': 'data(label)', 'color': '#f1f5f9', 'font-size': '8px', 'text-valign': 'center', 'text-halign': 'center', 'text-outline-width': 2, 'text-outline-color': '#0f172a', 'width': 'mapData(degree,0,30,20,60)', 'height': 'mapData(degree,0,30,20,60)', 'border-width': 1.5, 'border-color': 'data(color)', 'border-opacity': 0.6, 'background-opacity': 0.85 } },
      { selector: 'node[type="concept"]', style: { 'shape': 'diamond', 'font-weight': 'bold', 'font-size': '9px' } },
      { selector: 'node[type="entity"]', style: { 'shape': 'hexagon', 'font-size': '11px', 'width': 70, 'height': 70 } },
      { selector: 'node[type="raw_article"]', style: { 'shape': 'ellipse', 'font-size': '7px' } },
      { selector: 'edge', style: { 'width': 1, 'line-color': '#334155', 'target-arrow-color': '#334155', 'target-arrow-shape': 'triangle', 'curve-style': 'haystack', 'arrow-scale': 0.5, 'opacity': 0.3 } },
      { selector: 'edge[label="next"]', style: { 'width': 2, 'line-color': '#fbbf24', 'opacity': 0.6, 'curve-style': 'unbundled-bezier', 'target-arrow-shape': 'none' } },
      { selector: ':selected', style: { 'border-width': 3, 'border-color': '#fbbf24', 'border-opacity': 1 } }
    ],
    layout: { name: 'cose', fit: true, padding: 50, nodeRepulsion: 8000, idealEdgeLength: 100, gravity: 0.5 },
    wheelSensitivity: 0.4
  });

  cy.nodes().on('tap', function(e) {
    var node = e.target;
    if (!node.isNode || !node.isNode()) return;
    showInfo(node.data());
  });

  document.getElementById('hint').style.opacity = '0';
  setTimeout(function() { document.getElementById('hint').style.display = 'none'; }, 2000);
  updateStats();
}

function showInfo(d) {
  var el = document.getElementById('info-content');
  var tags = (d.type === 'raw_article') ? '<div class="tags"><span>#' + d.type + '</span></div>' : '';
  var desc = d.description ? '<div class="desc">' + d.description + '</div>' : '';
  var link = d.url ? '<a href="' + d.url + '" target="_blank">🔗 Read full edition →</a>' : '';
  el.innerHTML = '<span class="tp">' + (d.type || 'node') + '</span><h2>' + (d.full_title || d.label || '') + '</h2>' + desc + tags + link;
  document.getElementById('info').style.display = 'block';
}

function closeInfo() { document.getElementById('info').style.display = 'none'; }

function filter(type) {
  var btns = document.querySelectorAll('.ctrls button');
  btns.forEach(function(b) { b.classList.remove('on'); });
  event.target.classList.add('on');
  if (!cy) return;
  if (type === 'all') {
    cy.nodes().show();
    cy.edges().show();
  } else {
    cy.nodes().forEach(function(n) {
      if (n.data('type') === type) n.show();
      else n.hide();
    });
    cy.edges().forEach(function(e) {
      var src = e.source();
      var tgt = e.target();
      if (src.visible() && tgt.visible()) e.show();
      else e.hide();
    });
  }
  updateStats();
}

function layout(name) {
  if (!cy) return;
  var opts = { fit: true, padding: 50, animate: true, duration: 500 };
  if (name === 'grid') opts.name = 'grid';
  else if (name === 'breadthfirst') { opts.name = 'breadthfirst'; opts.roots = '#edmo'; }
  else { opts.name = 'cose'; opts.nodeRepulsion = 8000; opts.idealEdgeLength = 100; opts.gravity = 0.5; }
  cy.layout(opts);
}

function buildLegend() {
  var items = [
    { color: '#3b82f6', label: 'Entity (EDMO)' },
    { color: '#10b981', label: 'Issue (Weekly Pulse)' },
    { color: '#8b5cf6', label: 'Concept: AI Content' },
    { color: '#0ea5e9', label: 'Concept: Health Disinfo' },
    { color: '#ef4444', label: 'Concept: Disinformation' },
    { color: '#f59e0b', label: 'Concept: Elections' },
    { color: '#10b981', label: 'Concept: Climate' },
    { color: '#f97316', label: 'Concept: Migration' },
    { color: '#fbbf24', label: 'Sequence (next issue)' },
  ];
  var h = items.map(function(i) {
    return '<div class="r"><div class="d" style="background:' + i.color + '"></div>' + i.label + '</div>';
  }).join('');
  document.getElementById('legend').innerHTML = h;
}

function updateStats() {
  if (!cy) return;
  var vn = cy.nodes(':visible').length;
  var ve = cy.edges(':visible').length;
  document.getElementById('stats').textContent = vn + '/' + DATA.nodes.length + ' nodes · ' + ve + ' edges';
}

init();
</script>
</body>
</html>"""

with open(f"{WIKI}/viz.html", 'w') as f:
    f.write(viz_html)
print("  ✅ viz.html")

# Log file
print("📝 Generating log...")
from datetime import date

log_md = f"""# EDMO Pulse Wiki — Change Log

## [{date.today().isoformat()}] Initial Ingest
- Created wiki from EDMO Weekly Pulse archive
- {len(ARTICLES)} issues ingested
- Generated bundle.json ({len(nodes)} nodes, {len(edges)} edges)
- Generated viz.html
- Source: https://edmo.eu/pulse/
"""

log_path = f"{WIKI}/log.md"
if os.path.exists(log_path):
    print("  ⏭️ log.md exists (append manually — history preserved)")
else:
    with open(log_path, 'w') as f:
        f.write(log_md)
    print("  ✅ log.md")

# README
readme = f"""# EDMO Weekly Pulse Wiki

EDMO Weekly Pulse bültenlerinin wiki arşivi ve görselleştirmesi.

- **{len(ARTICLES)} sayı** (Mart - Ekim 2026)
- **Kaynak:** [EDMO Pulse](https://edmo.eu/pulse/)
- **Görselleştirme:** `viz.html` (Cytoscape.js)
- **Güncelleme:** Haftalık cronjob ile otomatik

## Yapı

```
raw/           — Her sayı için wiki sayfaları
entities/      — EDMO kurum sayfası
bundle.json    — Görselleştirme verisi
viz.html       — Etkileşimli grafik
index.md       — Ana sayfa
log.md         — Değişiklik kaydı
```
"""

with open(f"{WIKI}/README.md", 'w') as f:
    f.write(readme)
print("  ✅ README.md")

print(f"\n🎉 Done! Generated {len(ARTICLES)} articles + index + entity + bundle + viz")
