"""
Os ficheiros JSON devem estar na mesma pasta que o script.
"""

import json
import re
from pathlib import Path
from rdflib import Graph, Namespace, RDF, RDFS, OWL, XSD, Literal, URIRef

BASE_IRI = "http://www.di.uminho.pt/rpcw2026/PG55936"
NS = Namespace(f"{BASE_IRI}#")

def to_iri(s: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_]", "_", s)

def load_json(filename: str) -> list:
    path = Path(filename)
    if not path.exists():
        print(f"Ficheiro não encontrado: {filename}")
        return []
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def build_graph() -> Graph:
    g = Graph()
    NS = Namespace(f"{BASE_IRI}#")
    g.bind("", NS)
    g.bind("owl", OWL)
    g.bind("rdf", RDF)
    g.bind("rdfs", RDFS)
    g.bind("xsd", XSD)

    # ── Ontologia ──────────────────────────────────────────────────────────
    onto = URIRef(BASE_IRI)
    g.add((onto, RDF.type, OWL.Ontology))

    # ── Classes ────────────────────────────────────────────────────────────
    for cls_name in ["Game", "Designer", "Publisher", "Mechanic", "Award"]:
        cls = NS[cls_name]
        g.add((cls, RDF.type, OWL.Class))

    # ── Data Properties ────────────────────────────────────────────────────
    str_props = [
        ("gameId",      NS.Game),
        ("name",        OWL.Thing),
        ("category",    NS.Game),
        ("descriptionEN", NS.Game),
        ("designerId",  NS.Designer),
        ("publisherId", NS.Publisher),
        ("country",     NS.Publisher),
        ("mechanicId",  NS.Mechanic),
        ("awardId",     NS.Award),
    ]
    int_props = [
        ("minPlayers",        NS.Game),
        ("maxPlayers",        NS.Game),
        ("playingTimeMinutes", NS.Game),
        ("awardYear",         NS.Award),
    ]
    for prop_name, domain in str_props:
        p = NS[prop_name]
        g.add((p, RDF.type, OWL.DatatypeProperty))
        g.add((p, RDFS.domain, domain))
        g.add((p, RDFS.range, XSD.string))

    for prop_name, domain in int_props:
        p = NS[prop_name]
        g.add((p, RDF.type, OWL.DatatypeProperty))
        g.add((p, RDFS.domain, domain))
        g.add((p, RDFS.range, XSD.integer))

    # ── Object Properties ──────────────────────────────────────────────────
    obj_props = [
        ("designedBy",  NS.Game,      NS.Designer),
        ("publishes",   NS.Publisher, NS.Game),
        ("usedInGame",  NS.Mechanic,  NS.Game),
        ("wonAward",    NS.Game,      NS.Award),
    ]
    for prop_name, domain, range_ in obj_props:
        p = NS[prop_name]
        g.add((p, RDF.type, OWL.ObjectProperty))
        g.add((p, RDFS.domain, domain))
        g.add((p, RDFS.range, range_))

    # ── Jogos ──────────────────────────────────────────────────────────────
    jogos = load_json("jogos.json")
    for j in jogos:
        iri = NS[to_iri(j["id"])]
        g.add((iri, RDF.type, OWL.NamedIndividual))
        g.add((iri, RDF.type, NS.Game))
        g.add((iri, NS.gameId,           Literal(j["id"])))
        g.add((iri, NS.name,             Literal(j["name"])))
        g.add((iri, NS.category,         Literal(j["category"])))
        g.add((iri, NS.minPlayers,       Literal(j["minPlayers"],        datatype=XSD.integer)))
        g.add((iri, NS.maxPlayers,       Literal(j["maxPlayers"],        datatype=XSD.integer)))
        g.add((iri, NS.playingTimeMinutes, Literal(j["playingTimeMinutes"], datatype=XSD.integer)))
        g.add((iri, NS.descriptionEN,    Literal(j["descriptionEN"])))

    # ── Autores ────────────────────────────────────────────────────────────
    autores = load_json("autores.json")
    for a in autores:
        iri = NS[to_iri(a["id"])]
        g.add((iri, RDF.type, OWL.NamedIndividual))
        g.add((iri, RDF.type, NS.Designer))
        g.add((iri, NS.designerId, Literal(a["id"])))
        g.add((iri, NS.name,       Literal(a["name"])))
        for gid in a.get("designedGames", []):
            g.add((NS[to_iri(gid)], NS.designedBy, iri))

    # ── Editoras ───────────────────────────────────────────────────────────
    editoras = load_json("editoras.json")
    for p in editoras:
        iri = NS[to_iri(p["id"])]
        g.add((iri, RDF.type, OWL.NamedIndividual))
        g.add((iri, RDF.type, NS.Publisher))
        g.add((iri, NS.publisherId, Literal(p["id"])))
        g.add((iri, NS.name,        Literal(p["name"])))
        g.add((iri, NS.country,     Literal(p["country"])))
        for gid in p.get("publishedGames", []):
            g.add((iri, NS.publishes, NS[to_iri(gid)]))

    # ── Mecânicas ──────────────────────────────────────────────────────────
    mecanicas = load_json("mecanicas.json")
    for m in mecanicas:
        iri = NS[to_iri(m["id"])]
        g.add((iri, RDF.type, OWL.NamedIndividual))
        g.add((iri, RDF.type, NS.Mechanic))
        g.add((iri, NS.mechanicId, Literal(m["id"])))
        g.add((iri, NS.name,       Literal(m["name"])))
        for gid in m.get("usedInGames", []):
            g.add((iri, NS.usedInGame, NS[to_iri(gid)]))

    # ── Prémios ────────────────────────────────────────────────────────────
    premios = load_json("premios.json")
    for aw in premios:
        iri = NS[to_iri(aw["id"])]
        g.add((iri, RDF.type, OWL.NamedIndividual))
        g.add((iri, RDF.type, NS.Award))
        g.add((iri, NS.awardId,   Literal(aw["id"])))
        g.add((iri, NS.name,      Literal(aw["name"])))
        g.add((iri, NS.awardYear, Literal(aw["year"], datatype=XSD.integer)))
        g.add((NS[to_iri(aw["wonByGame"])], NS.wonAward, iri))

    return g

def main():
    g = build_graph()
    out_path = Path("boardgames_ind.ttl")
    g.serialize(destination=str(out_path), format="turtle")
    print(f"Gerado: {out_path} ({len(g)} triplos)")

if __name__ == "__main__":
    main()
