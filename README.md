# Qdrant Learning

This repository follows the [Qdrant Essentials course](https://qdrant.tech/course/essentials/) and captures my hands-on notes and code while learning vector databases with Qdrant.

## Course Reference

- Main course: [Qdrant Essentials](https://qdrant.tech/course/essentials/)
- Day 0 lesson: [Setup and First Steps](https://qdrant.tech/course/essentials/day-0/)
- Day 0 topic: [Implementing a Basic Vector Search](https://qdrant.tech/course/essentials/day-0/building-simple-vector-search/)

## What this repo contains

- `day0.py` - an annotated Day 0 script that connects to Qdrant Cloud, creates a collection, inserts example vectors, and runs a similarity search.
- `qdrant_day0_vector_search.py` - a second tutorial script for the same learning path.

## Learning goals from the course

Qdrant Essentials is a beginner-friendly course that covers:

- Qdrant data modeling with points, payloads, and schemas
- Embeddings, chunking, and similarity metrics
- Indexing and retrieval tuning
- Hybrid search and re-ranking
- Performance optimization, compression, and quantization
- Scaling, sharding, replication, and security

## Notes

- Store `QDRANT_URL` and `QDRANT_API_KEY` in a local `.env` file.
- The `.env` file and virtual environment are ignored by git.