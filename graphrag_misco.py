from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama
from langchain_experimental.graph_transformers import LLMGraphTransformer
from langchain_neo4j import Neo4jGraph, GraphCypherQAChain
from langchain_core.prompts import PromptTemplate

NEO4J_URL = "bolt://localhost:7687"
NEO4J_USER = "neo4j"
NEO4J_PASSWORD = "password"

print("Cargando...")
loader = TextLoader("sample_text.txt")
docs = loader.load()

text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = text_splitter.split_documents(docs)

graph = Neo4jGraph(
    url=NEO4J_URL,
    username=NEO4J_USER,
    password=NEO4J_PASSWORD,
)

graph.query("MATCH (n) DETACH DELETE n")

print("Extrayendo grafo...")
llm = ChatOllama(model="llama3.1:8b", temperature=0)

transformer = LLMGraphTransformer(
    llm=llm,
    node_properties=True,
)
graph_docs = transformer.convert_to_graph_documents(chunks)

for doc in graph_docs:
    for node in doc.nodes:
        print(f"  Nodo: {node.id} ({node.type})")
    for rel in doc.relationships:
        print(f"  Rel: {rel.source.id} -[{rel.type}]-> {rel.target.id}")

print(f"\nGuardando en Neo4j...")
graph.add_graph_documents(graph_docs, baseEntityLabel=True, include_source=True)

graph.refresh_schema()

#print("\n--- Nodos y relaciones en el grafo ---")
#resultado = graph.query("MATCH (n)-[r]->(m) RETURN n.id, type(r), m.id LIMIT 30")
#for row in resultado:
#    print(row)

nodos_db = graph.query("MATCH (n) RETURN DISTINCT n.id AS nombre")
lista_nodos = [str(n['nombre']) for n in nodos_db if n['nombre']]
nodos_str = ", ".join(lista_nodos)
print(f"Inyectando estos nodos...")

cypher_prompt = PromptTemplate(
    input_variables=["schema", "question"],
    partial_variables={"nodos_disponibles": nodos_str},
    template="""Eres un experto en Neo4j Cypher. Genera UNA sola query Cypher válida.

Reglas estrictas e inquebrantables:
1. SOLO PUEDES BUSCAR LOS NODOS QUE EXISTEN EN ESTA LISTA: {nodos_disponibles}
2. Si la pregunta implica conectar a una persona con una sustancia, usa relaciones de longitud variable.
   - Ejemplo: MATCH (p:Person {{id: 'Carlos Gómez'}})-[*1..3]-(s:`Chemical substance`)
3. EN EL RETURN: NUNCA devuelvas el ID del documento (d.id). DEBES devolver el ID o nombre del nodo objetivo que responde la pregunta.
   - BIEN: RETURN s.id AS causa
   - MAL: RETURN d.id
4. Devuelve ÚNICAMENTE la consulta en texto plano. Nada de markdown (```cypher).

Esquema del grafo:
{schema}

Pregunta: {question}

Query Cypher Pura:""",
)

qa_chain = GraphCypherQAChain.from_llm(
    llm=llm,
    graph=graph,
    verbose=True,
    validate_cypher=True,
    cypher_prompt=cypher_prompt,
    allow_dangerous_requests=True,
)

pregunta = "¿Qué causó la enfermedad de Carlos Gómez?"
respuesta = qa_chain.invoke({"query": pregunta})
