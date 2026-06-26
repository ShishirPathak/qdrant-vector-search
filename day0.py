"""
day0.py

Annotated example for Day 0 (Building a simple vector search).

This file is intentionally verbose with comments to help you learn each
step: what the code does and why it matters. After you're comfortable,
you can trim comments before committing to a repository.

Flow:
1. Load credentials from `.env` (for local development).
2. Initialize Qdrant client and run a quick health check.
3. (Demo-only) Recreate a collection so the script is idempotent.
4. Insert a couple of example vectors (points).
5. Retrieve collection metadata and show the stored points count.
6. Run a similarity search using a query vector and show results.
"""

from qdrant_client import QdrantClient, models
import os
from dotenv import load_dotenv

# Load environment variables from .env into the process environment.
# This is convenient for local development; in production prefer secure
# environment injection.
load_dotenv()

# Read Qdrant Cloud connection values (set these in your .env file)
qdrant_url = os.getenv("QDRANT_URL")
qdrant_api_key = os.getenv("QDRANT_API_KEY")

if not qdrant_url or not qdrant_api_key:
    # Fail early with a helpful message so you know what to fix.
    raise RuntimeError("Missing QDRANT_URL or QDRANT_API_KEY. Check your .env file.")

# Initialize the client used to talk to Qdrant Cloud.
client = QdrantClient(url=qdrant_url, api_key=qdrant_api_key)

# Quick health check: list collections to verify connectivity.
collections = client.get_collections()
print(f"Connected to Qdrant Cloud: {len(collections.collections)} collections")

# ------------------------
# Collection setup
# ------------------------
collection_name = "my_first_collection"

# Educational note:
# For tutorials we often delete and recreate the collection so the script is
# idempotent. In production you would manage collections more carefully.
if client.collection_exists(collection_name=collection_name):
    client.delete_collection(collection_name=collection_name)

# Create a collection configured for 4-dimensional vectors using cosine
# similarity. This defines the "schema" of the vector data we'll store.
client.create_collection(
    collection_name=collection_name,
    vectors_config=models.VectorParams(
        size=4,
        distance=models.Distance.COSINE,
    ),
)

collections = client.get_collections()
print(f"Connected to Qdrant Cloud: {len(collections.collections)} collections")

# ------------------------
# Insert example points
# ------------------------
# Each PointStruct is a single vector (the `vector` field) with optional
# `payload` metadata. IDs must be unique within the collection.
points = [
    models.PointStruct(
        id=1,
        vector=[0.1, 0.2, 0.3, 0.4],
        payload={"category": "example"},
    ),
    models.PointStruct(
        id=2,
        vector=[0.2, 0.3, 0.4, 0.5],
        payload={"category": "demo"},
    ),
]

client.upsert(collection_name=collection_name, points=points)

# ------------------------
# Inspect collection metadata
# ------------------------
collection_info = client.get_collection(collection_name=collection_name)
print(f"Collection '{collection_name}' info: {collection_info}")

# Prefer Pydantic v2's `model_dump()` when available, fall back to `dict()`.
if hasattr(collection_info, "model_dump"):
    info_dict = collection_info.model_dump()
elif hasattr(collection_info, "dict"):
    info_dict = collection_info.dict()
else:
    info_dict = {}

print("Collection info dict:", info_dict)

# The `points_count` field reports how many points are stored. This is the
# value you'll typically check to confirm your upsert succeeded.
points_count = info_dict.get("points_count") if isinstance(info_dict, dict) else None
print(f"Collection '{collection_name}' points_count: {points_count}")

# ------------------------
# Run a similarity search
# ------------------------
# The query is a 4D vector (same dimensionality as the collection config).
query_vector = [0.08, 0.14, 0.33, 0.28]

# `query_points` returns scored points ordered by similarity.
search_results = client.query_points(
    collection_name=collection_name,
    query=query_vector,
    limit=1,  # Return the top 1 result for the demo
)

print("Search results:", search_results)