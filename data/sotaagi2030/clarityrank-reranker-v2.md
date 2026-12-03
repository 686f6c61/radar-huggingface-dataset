# SOTAagi2030/clarityrank-reranker-v2

## Resumen

ClarityRank Reranker v2 es un cross-encoder compacto desarrollado por el equipo de recuperación de Clarity Labs (publicado en Hugging Face bajo la cuenta SOTAagi2030). Su función es reordenar (rescore) los 50 mejores pasajes devueltos por el recuperador de primera etapa del sistema Clarity Search, sustituyendo al reranker v1 en el pipeline de documentación y base de conocimiento de soporte, donde las respuestas deben estar fundamentadas en un único pasaje citado.

El modelo parte del checkpoint base claritylabs/clarityrank-v1-base y se ha ajustado mediante destilación (sweep `run_distill`), seleccionando el checkpoint `step_2000` por cumplir todas las puertas de calidad con la menor latencia p95 (84,5 ms por consulta en una máquina de evaluación de 8 vCPU). Su media macro global es de 0,7655 sobre los conjuntos de evaluación v2 congelados.

Es relevante ahora porque ofrece una alternativa de reranking ligera y con licencia Apache 2.0 para pipelines RAG que necesitan latencias por debajo de los 100 ms en CPU, con cobertura declarada en dominios legal, médico, financiero y de código, además de robustez frente a erratas, ruido OCR y consultas largas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder (transformer) para reranking de pasajes; librería sentence-transformers |
| Parametros totales | 16 (según safetensors del repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncado por la derecha; truncar el pasaje, nunca la consulta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Entrenado en inglés (documentación y tickets de soporte); robustez cross-lingual evaluada mediante índice traducido, con rendimiento notablemente inferior al monolingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un cross-encoder: recibe pares (consulta, pasaje) y produce una puntuación de relevancia conjunta, a diferencia de los bi-encoders que generan embeddings independientes. Se integra a través de `sentence_transformers.CrossEncoder` con `max_length=512`. El modelo base es claritylabs/clarityrank-v1-base y el ajuste se realizó mediante un barrido de destilación (`run_distill`) del que se seleccionó el checkpoint `step_2000`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica que el entrenamiento se realizó sobre documentación y tickets de soporte en inglés, y que la evaluación cubre grupos de precisión de recuperación, robustez de consulta (erratas, ruido OCR, consultas largas, cross-lingual) y cobertura de dominio (legal, médico, financiero, código). El proceso de selección del checkpoint priorizó el cumplimiento de todas las puertas de calidad con la menor latencia p95.

## Capacidades

- Reranking de pasajes: reordena los 50 mejores candidatos devueltos por un recuperador de primera etapa.
- Puntuación de relevancia consulta-pasaje mediante cross-encoder.
- Robustez frente a erratas en la consulta (typo_robustness 0,773).
- Robustez frente a ruido OCR (ocr_noise_robustness 0,755).
- Manejo de consultas largas (long_query_robustness 0,777).
- Robustez cross-lingual mediante índice traducido (cross_lingual_robustness 0,771), aunque con rendimiento inferior al monolingüe.
- Cobertura de dominios especializados: legal, médico, financiero y código.
- No soporta generación de texto, tool calling, agentes ni visión: es exclusivamente un modelo de ranking.

## Casos de uso

- RAG sobre documentación técnica: reordenar los 50 pasajes recuperados por el buscador de primera etapa antes de pasarlos al LLM generador, garantizando que la respuesta se fundamente en el pasaje más relevante y citado.
- Atención al cliente basada en base de conocimiento: el modelo está entrenado específicamente sobre tickets de soporte y documentación, por lo que encaja en pipelines de respuesta automatizada con citación de fuente única.
- Búsqueda legal interna: con legal_retrieval en 0,764, es adecuado para reordenar resultados en repositorios de contratos y normativa, siempre que se respete la advertencia de no comparar logits entre dominios.
- Recuperación en dominios sanitarios: medical_retrieval 0,748 permite su uso en asistentes de consulta de literatura clínica o guías, con revisión humana.
- Búsqueda de código y documentación de API: code_retrieval 0,746 lo hace útil en asistentes de desarrollo que localizan fragmentos de código o referencias de API.
- Pipelines con restricciones de latencia en CPU: con 84,5 ms p95 en 8 vCPU, es viable en despliegues sin GPU para servir reranking en tiempo real.
- Filtrado de candidatos en motores de búsqueda empresarial: al ser un cross-encoder ligero, puede aplicarse como segunda etapa sobre índices internos con presupuesto de latencia ajustado.

## Benchmarks y rendimiento

| Grupo | Benchmark | Puntuación | Suelo de release |
|---|---|---|---|
| Retrieval Accuracy | ndcg_at_10 | 0,785 | 0,700 |
| Retrieval Accuracy | mrr_at_10 | 0,779 | 0,700 |
| Retrieval Accuracy | map_at_10 | 0,765 | 0,700 |
| Retrieval Accuracy | recall_at_50 | 0,763 | 0,700 |
| Query Robustness | typo_robustness | 0,773 | 0,700 |
| Query Robustness | ocr_noise_robustness | 0,755 | 0,700 |
| Query Robustness | long_query_robustness | 0,777 | 0,700 |
| Query Robustness | cross_lingual_robustness | 0,771 | 0,700 |
| Domain Coverage | legal_retrieval | 0,764 | 0,700 |
| Domain Coverage | medical_retrieval | 0,748 | 0,700 |
| Domain Coverage | financial_retrieval | 0,758 | 0,700 |
| Domain Coverage | code_retrieval | 0,746 | 0,700 |

Medias macro por grupo: Retrieval Accuracy 0,7730; Query Robustness 0,7692; Domain Coverage 0,7544 (suelo de release por grupo: 0,745). Media macro global: 0,7655. Latencia p95 por consulta: 84,5 ms en máquina de evaluación de 8 vCPU.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repo ocupa 0,0 GB y el recuento de parámetros en safetensors es de 16, lo que sugiere un modelo extremadamente pequeño, probablemente con pesos en formato reducido o metadatos incompletos.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer sería sobrada, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño declarado, aunque no se confirma en la model card.
- Despliegue: vía `sentence_transformers.CrossEncoder`; compatible con el ecosistema sentence-transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (estos motores están orientados a generación, no a cross-encoders de ranking).
- Latencia: p95 de 84,5 ms por consulta en 8 vCPU. Throughput no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros rerankers (por ejemplo, bge-reranker, Cohere Rerank o cross-encoders de sentence-transformers). La model card solo compara implícitamente con su predecesor clarityrank-v1-base, al que sustituye en el pipeline, sin ofrecer métricas del v1.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ClarityRank Reranker v2 | 16 (según safetensors) | 512 tokens | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado en inglés; el rendimiento cross-lingual se evalúa mediante un índice traducido y es notablemente inferior al monolingüe.
- Es un reranker, no un retriever: puntuar más de ~100 candidatos por consulta incrementa la latencia más de lo que mejora el recall.
- Las puntuaciones no están calibradas entre dominios: no comparar logits brutos entre los segmentos legal y de código.
- Truncado a 512 tokens por la derecha; debe truncarse el pasaje, nunca la consulta.
- Riesgo de alucinación no aplicable directamente (no genera texto), pero el pipeline que lo use debe seguir citando el pasaje fuente.
- Sesgos conocidos: no documentados en la model card.
- Uso comercial permitido por licencia Apache 2.0, sin restricciones adicionales declaradas.
- El recuento de parámetros (16) y el tamaño del repo (0,0 GB) resultan anómalos y sugieren que los metadatos de safetensors pueden estar incompletos; conviene verificar los pesos antes de desplegar en producción.
- El modelo se publica bajo una cuenta no verificada (SOTAagi2030) con 50 descargas y 0 likes; la madurez y el soporte del proyecto son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/SOTAagi2030/clarityrank-reranker-v2
- Modelo base: claritylabs/clarityrank-v1-base (referenciado en la model card, sin URL pública confirmada)
- Repositorio interno de issues: `clarity-search/rerankers` (referenciado en la model card, sin URL pública)
- Canal de soporte: `#clarity-retrieval` en Slack (interno, sin URL pública)
