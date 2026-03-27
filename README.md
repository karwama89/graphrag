# Graph RAG con Neo4j y Ollama

Este proyecto es parte de un video del canal de YouTube **[Joaquín Ruiz (jokioki)](https://youtube.com/@jokioki)**.

Implementa un sistema de **Graph RAG** (Retrieval-Augmented Generation basado en grafos) que:

1. Carga un documento de texto y lo divide en chunks.
2. Usa un LLM local (Ollama + LLaMA 3.1) para extraer entidades y relaciones.
3. Almacena el grafo de conocimiento en **Neo4j**.
4. Responde preguntas en lenguaje natural generando consultas Cypher automáticamente.

## Requisitos

- Python 3.10+
- [Ollama](https://ollama.com) con el modelo `llama3.1:8b`
- Neo4j en `bolt://localhost:7687`

## Uso

```bash
pip install langchain langchain-community langchain-experimental langchain-ollama langchain-neo4j
python graphrag_misco.py
```

---

## 📚 Libros de Joaquín Ruiz

Si quieres aprender más sobre Inteligencia Artificial, echa un vistazo a los libros de Joaquín Ruiz:

👉 Disponibles en [jokiruiz.com/libros](https://jokiruiz.com/libros)

| | Libro | Enlace |
|---|---|---|
| 📙 | **El motor de la Inteligencia Artificial** | [Comprar en Amazon](https://amzn.eu/d/083CTN3U) |
| 📘 | **Programar con Inteligencia Artificial** | [Comprar en Amazon](https://amzn.eu/d/eK4f73N) |
| 📙 | **Explora la Inteligencia Artificial** | [Comprar en Amazon](https://amzn.eu/d/dSwYhue) |
