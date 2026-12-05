echo "=========================================="
echo "🚀 Testing Galgotias University GraphRAG API"
echo "=========================================="

echo -e "\n1. Testing Health Check Endpoint (/api/v1/health):"
curl -s http://127.0.0.1:8000/api/v1/health | json_pp 2>/dev/null || curl -s http://127.0.0.1:8000/api/v1/health

echo -e "\n\n2. Testing Course Graph Lookup (/api/v1/course/CSAI501):"
curl -s http://127.0.0.1:8000/api/v1/course/CSAI501 | head -n 30

echo -e "\n\n3. Testing Faculty Directory Search (/api/v1/faculty?q=AI):"
curl -s "http://127.0.0.1:8000/api/v1/faculty?q=AI" | head -n 30

echo -e "\n\n4. Testing Hybrid GraphRAG Query (/api/v1/query):"
curl -s -X 'POST' \
  'http://127.0.0.1:8000/api/v1/query' \
  -H 'accept: application/json' \
  -H 'Content-Type: application/json' \
  -d '{"query": "What are the prerequisites for CSAI501 and attendance rules?"}' | head -n 35

echo -e "\n\n=========================================="
echo "✅ All API Endpoint Tests Completed!"
echo "=========================================="
