"""Normale waarden & grenzen — apart deck (DGH::Normale waarden).
Bron: eigen samenvattingen (De eerste minuten, Levensbedreigende aandoeningen,
De zieke patiënt, Pediatrische urgenties, Omgevingsfactoren, Spoedbevalling,
Anatomie) + O28 Ritmestoornissen. Waarden nagekeken door de gebruiker (29-11).
"""
import genanki
from dgh_common import BASIC, CLOZE, ul

def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<table class="nw"><tr>{h}</tr>{b}</table>'

C = []  # ("b", key, vraag, antwoord, extra, tags) / ("c", key, tekst, extra, tags)
def b(k, q, a, x="", t=()): C.append(("b", k, q, a, x, ["NW", *t]))
def c(k, s, x="", t=()): C.append(("c", k, s, x, ["NW", *t]))

BABY, KIND, VOLW = "Baby <i>(tot 30 dagen)</i>", "Kind <i>(vanaf 5 jaar)</i>", "Puber – volwassene <i>(14+)</i>"

# --- Ademhaling (gemiddelden, in rust) --------------------------------------
b("af_tabel", "Gemiddelde <b>ademhalingsfrequentie</b> per leeftijd?",
  table(["Leeftijd", "/min"], [(BABY, "± 30"), (KIND, "± 20"), (VOLW, "± 14")]),
  "In rust, niet na inspanning.", ["NW::ademhaling"])
c("af_baby", "AF baby <i>(tot 30 dagen)</i>: ± {{c1::30}}/min.", "", ["NW::ademhaling"])
c("af_kind", "AF kind <i>(vanaf 5 jaar)</i>: ± {{c1::20}}/min.", "", ["NW::ademhaling"])
c("af_volw", "AF puber – volwassene <i>(14+)</i>: ± {{c1::14}}/min.", "", ["NW::ademhaling"])

# --- Saturatie & zuurstof ---------------------------------------------------
b("spo2_tabel", "Hoe interpreteer je de <b>saturatie</b> (SpO₂)?",
  ul("<b>94–99 %</b>: normaal", "<b>&lt; 94 %</b>: zuurstof geven <i>(uitzondering: COPD)</i>"),
  "", ["NW::saturatie"])
c("spo2_norm", "Normale SpO₂: {{c1::94–99}} %; daaronder → {{c2::zuurstof geven}}.",
  "Uitzondering: gekende longaandoening, bv. COPD.", ["NW::saturatie"])
c("o2_titreer", "Zuurstof titreren tot een SpO₂ van {{c1::94–98}} %.", "Uitzondering: COPD.", ["NW::saturatie"])
c("o2_copd", "COPD: {{c1::1,5 à 2}} L/min O₂ tot een saturatie van {{c2::88–92}} %.",
  "Te veel O₂ → carbonarcose. Bij ernstig respiratoir falen / REA wel 15 L.", ["NW::saturatie"])
b("o2_debiet", "Welk <b>debiet</b> geef je met welk O₂-toedieningsmiddel?",
  ul("Neusbril: <b>0,5–4 L/min</b>", "Zuurstofmasker: <b>5–10 L/min</b>",
     "Non-rebreathing masker <i>(met reservoir)</i>: <b>10–15 L/min</b>"), "", ["NW::saturatie"])

# --- Hartslag & circulatie --------------------------------------------------
b("hf_tabel", "Gemiddelde <b>hartfrequentie</b> per leeftijd?",
  table(["Leeftijd", "/min"], [(BABY, "± 130"), (KIND, "± 100"), (VOLW, "± 70")]),
  "In rust.", ["NW::hartslag"])
c("hf_baby", "HF baby <i>(tot 30 dagen)</i>: ± {{c1::130}}/min.", "", ["NW::hartslag"])
c("hf_kind", "HF kind <i>(vanaf 5 jaar)</i>: ± {{c1::100}}/min.", "", ["NW::hartslag"])
c("hf_volw", "HF puber – volwassene <i>(14+)</i>: ± {{c1::70}}/min.", "", ["NW::hartslag"])
c("hf_o28", "O28 Ritmestoornissen: HF {{c1::&lt; 50}}/min of {{c2::&gt; 150}}/min, slecht verdragen <i>(ABC instabiel)</i>.",
  "", ["NW::hartslag"])
c("caprefill", "Capillaire refill {{c1::&gt; 2 sec}} = teken van shock <i>(als er geen andere reden is)</i>.",
  "Andere redenen: koude omgeving, lage bloeddruk, alcohol.", ["NW::circulatie"])

# --- Bloeddruk --------------------------------------------------------------
BD = [("Laag", "&lt; 100", "&lt; 60"), ("<b>Normaal</b>", "<b>100–135</b>", "<b>60–85</b>"),
      ("Mild verhoogd", "135–160", "85–100"), ("Hoog", "160–180", "100–110"),
      ("Ernstig hoog", "&gt; 180", "&gt; 110")]
b("bd_tabel", "Indeling van de <b>bloeddruk</b> (mmHg)?",
  table(["", "Systolisch", "Diastolisch"], BD), "", ["NW::bloeddruk"])
c("bd_norm", "Normale bloeddruk: systolisch {{c1::100–135}} mmHg, diastolisch {{c2::60–85}} mmHg.", "", ["NW::bloeddruk"])
c("bd_laag", "Lage bloeddruk: systolisch {{c1::&lt; 100}} en/of diastolisch {{c2::&lt; 60}} mmHg.", "", ["NW::bloeddruk"])
c("bd_ernstig", "Ernstig hoge bloeddruk: systolisch {{c1::&gt; 180}} en/of diastolisch {{c2::&gt; 110}} mmHg.", "", ["NW::bloeddruk"])
c("bd_manueel", "Manuele bloeddruk: manchet oppompen tot {{c1::30 mmHg boven de normale waarde}}.",
  "Bv. 12/8 → oppompen tot 150.", ["NW::bloeddruk"])

# --- Bewustzijn & glycemie --------------------------------------------------
c("gcs_range", "GCS: maximaal/normaal {{c1::15}}, minimaal {{c2::3}}.", "", ["NW::bewustzijn"])
c("gcs_delen", "GCS-maxima: ogen {{c1::4}}, verbaal {{c2::5}}, motorisch {{c3::6}}.", "", ["NW::bewustzijn"])
c("gcs_8", "GCS {{c1::≤ 8}} = inadequaat bewustzijn om de eigen luchtweg te beveiligen.", "", ["NW::bewustzijn"])
b("glyc_tabel", "Hoe interpreteer je de <b>glycemie</b>?",
  ul("<b>&lt; 60 mg/dl</b>: hypoglycemie <i>(→ O11)</i>", "<b>60–120 mg/dl</b>: normaal", "<b>&gt; 120 mg/dl</b>: te hoog"),
  "", ["NW::glycemie"])
c("glyc_hypo", "Hypoglycemie: glycemie {{c1::&lt; 60}} mg/dl.", "→ O11 Hypoglycemie", ["NW::glycemie"])
c("glyc_norm", "Normale glycemie: {{c1::60–120}} mg/dl.", "", ["NW::glycemie"])

# --- Temperatuur ------------------------------------------------------------
TEMP = [("<b>Normaal</b>", "<b>36,5–37,5 °C</b>"), ("Verhoogd", "37,5–38,0 °C"),
        ("Koorts", "38,0–39,0 °C"), ("Hoge koorts", "&gt; 39,0 °C")]
b("temp_tabel", "Indeling van de <b>lichaamstemperatuur</b>?", table(["", "Temperatuur"], TEMP),
  "Extreem: hypothermie &lt; 35 °C, hyperthermie &gt; 40 °C.", ["NW::temperatuur"])
c("temp_norm", "Normale lichaamstemperatuur: {{c1::36,5–37,5}} °C.", "", ["NW::temperatuur"])
c("temp_extreem", "Levensbedreigend: hypothermie {{c1::&lt; 35}} °C, hyperthermie {{c2::&gt; 40}} °C.", "", ["NW::temperatuur"])
c("temp_baby", "Bij baby's &lt; {{c1::3 maanden}} is {{c2::38,0}} °C al hoge koorts.", "", ["NW::temperatuur"])
c("temp_kind", "Kind met T° &gt; {{c1::38,5}} °C → uitkleden, weinig toedekken tijdens transport.", "", ["NW::temperatuur"])
b("hypotherm_stadia", "Stadia van <b>hypothermie</b>?",
  ul("<b>37–35 °C</b>: veilig <i>(beven, koud, AH &amp; hart ↑)</i>",
     "<b>34–30 °C</b>: gevaar <i>(beven ↓, trage pols, somnolent)</i>",
     "<b>30–27 °C</b>: levensgevaar <i>(bewusteloos, hartstilstand)</i>"), "", ["NW::temperatuur"])
c("hitte", "Hitteberoerte: lichaamstemperatuur {{c1::&gt; 40}} °C + {{c2::neurologische uitval}} <i>(CZS)</i>.",
  "Hitte-uitputting: 37–40 °C, zonder CZS-disfunctie.", ["NW::temperatuur"])

# --- Reanimatie -------------------------------------------------------------
b("rea_tabel", "REA-parameters volwassene – kind – baby?",
  table(["", "Volwassene", "Kind", "Baby"],
        [("Startbeademingen", "geen*", "5", "5"), ("Verhouding", "30/2", "15/2", "15/2"),
         ("Diepte", "5 cm, max. 6", "1/3 thorax (± 5 cm)", "1/3 thorax (± 4 cm)"),
         ("Frequentie", "100–120/min", "100–120/min", "100–120/min")]),
  "* tenzij hypoxie (verdrinking/verstikking) → 5", ["NW::rea"])
c("rea_volw", "REA volwassene: {{c1::30/2}}, diepte {{c2::5 cm (max. 6 cm)}}, {{c3::100–120}}/min.", "", ["NW::rea"])
c("rea_kind", "REA kind/baby: {{c1::15/2}} met {{c2::5}} startbeademingen, diepte {{c3::1/3 van de thorax}}.", "", ["NW::rea"])
c("rea_aed", "AED aanleggen binnen de {{c1::4}} minuten verhoogt de overleving.", "", ["NW::rea"])
c("rea_aed_kind", "AED met pediatrische stroomverzwakker van {{c1::0 tot 8}} jaar; daarna standaard.", "", ["NW::rea"])

# --- Bloed, neuro, brandwonden, bevalling -----------------------------------
c("bloedvolume", "Volwassene heeft {{c1::5–6 liter}} bloed <i>(± {{c2::7}} % van het lichaamsgewicht)</i>.", "", ["NW::bloed"])
c("bloedvolume_kg", "Bloedvolume per kg: baby {{c1::80}} ml/kg, volwassene {{c2::60–70}} ml/kg.",
  "Baby van 6 kg → 480 ml; 100 ml verlies ≈ 20 %.", ["NW::bloed"])
c("status_epi", "Status epilepticus: aanval &gt; {{c1::5}} minuten bij volwassenen, &gt; {{c2::3}} minuten bij kinderen.",
  "Of 2+ aanvallen zonder tussendoor bij bewustzijn te komen.", ["NW::neuro"])
c("bw_2020", "Brandwonde koelen volgens de 20/20/20-regel: {{c1::20 minuten}}, water van {{c2::20 °C}}, op {{c3::20 cm}}.",
  "O04: lauw water tot de pijn weg is (vraag bij twijfel de lesgever).", ["NW::brandwonden"])
c("bw_ernstig2", "Ernstige brandwonde (2de graad): TLO &gt; {{c1::15}} % bij volwassene, &gt; {{c2::10}} % bij kind.", "", ["NW::brandwonden"])
c("bw_ernstig3", "Ernstige brandwonde (3de graad): TLO &gt; {{c1::5}} % of op {{c2::handen, voeten of gelaat}}.", "", ["NW::brandwonden"])
c("malinas", "Malinas-score {{c1::≥ 5}} → bijstand MUG/PIT, vrouw omgekeerd op de brancard.", "", ["NW::bevalling"])
c("baby_gewicht", "Pasgeborene: gewicht ± {{c1::3,5 kg}}, lengte ± {{c2::50 cm}}.", "", ["NW::bevalling"])
c("prematuur", "Prematuur: geboren vóór {{c1::37}} weken; écht gevaarlijk onder {{c2::30}} weken.", "", ["NW::bevalling"])

deck = genanki.Deck(1739281116, "DGH::Normale waarden")
for card in C:
    g = genanki.guid_for("NW", card[1])
    if card[0] == "b":
        deck.add_note(genanki.Note(model=BASIC, fields=[card[2], card[3], card[4]], tags=card[5], guid=g))
    else:
        deck.add_note(genanki.Note(model=CLOZE, fields=[card[2], card[3]], tags=card[4], guid=g))

if __name__ == "__main__":
    genanki.Package(deck).write_to_file("../content/Source/Anki/DGH_Normale_waarden.apkg")
    print("notes", len(deck.notes))
