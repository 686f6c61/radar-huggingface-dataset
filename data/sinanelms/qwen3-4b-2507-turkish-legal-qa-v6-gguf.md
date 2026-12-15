# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF es un ajuste fino en turco del modelo Qwen/Qwen3-4B-Instruct-2507, publicado por el usuario sinanelms y empaquetado en formato GGUF para su uso con llama.cpp y Ollama. Está especializado en preguntas y respuestas sobre derecho turco (hukuk), con un enfoque claro en el dominio legal y en la terminología jurídica en lengua turca.

El modelo parte de la arquitectura Qwen3 de 4B parámetros (4.022.468.096 parámetros totales según los metadatos del Hub) y ha sido entrenado con datasets legales turcos propios y de terceros, incluyendo un proceso de DPO (Direct Preference Optimization) que se refleja en el tag "dpo". Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en aplicaciones de asesoramiento legal automatizado.

Su relevancia actual radica en que ofrece una alternativa ligera y desplegable localmente para tareas de QA legal en turco, un idioma con relativamente pocos modelos especializados disponibles. El repositorio incluye tres cuantizaciones (Q8_0, Q5_K_M y Q4_K_M) con hashes SHA-256 verificables, lo que facilita la reproducibilidad y el despliegue en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | tr (turco) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer de Qwen3-4B-Instruct-2507, un modelo denso de 4.022 millones de parámetros. El ajuste fino se ha realizado sobre datasets legales turcos: sinanelms/hukukisorularV2, Turkish-NLI/legal_nli_TR_V1 y enes1863/turkish-foreigners-labor-law-benchmark. Según la model card, la versión v6 corresponde a un "Stage 3 (29K+DPO)", lo que indica un entrenamiento en tres etapas con aproximadamente 29.000 ejemplos y una fase posterior de DPO para alinear las respuestas con preferencias humanas.

La model card documenta evaluaciones comparativas con versiones anteriores (v4, v5) y con modelos alternativos como Domyn-Edge-4B y Gemma4-E2B, tanto en modo No-RAG como en modo Hybrid RAG v2 (que combina BM25 sobre 15 leyes, BGE-M3 y un reranker BAAI/bge-reranker-v2-m3). No se especifican detalles adicionales sobre la composición exacta del dataset de entrenamiento ni sobre innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en turco con especialización en terminología legal.
- Respuesta a preguntas abiertas sobre derecho turco (QA legal).
- Capacidad de razonamiento multi-paso en el dominio jurídico, evidenciada por el uso de DPO.
- Integración con pipelines RAG (Retrieval-Augmented Generation) híbridos, como se documenta en los benchmarks con Hybrid RAG v2.
- Soporte de conversación multi-turno (tag "conversational").
- Compatibilidad con endpoints y despliegue mediante llama.cpp y Ollama.
- Capacidad de funcionar sin RAG (modo No-RAG) con resultados evaluados en la model card.
- No se documentan capacidades de visión, audio ni tool calling en la información disponible.

## Casos de uso

- **Asesoramiento legal automatizado en turco**: el modelo puede responder consultas sobre legislación turca en modo conversacional, aprovechando su ajuste fino en datasets legales y su capacidad de mantener contexto multi-turno. Es adecuado para prototipos de chatbots legales orientados a usuarios turcos.
- **Sistemas RAG legales**: integrado con un pipeline híbrido (BM25 + BGE-M3 + reranker), el modelo puede generar respuestas fundamentadas en artículos de ley recuperados, como demuestran los benchmarks de Hybrid RAG v2 con mejoras notables frente a No-RAG.
- **Clasificación y análisis de casos legales**: el modelo puede procesar descripciones de casos y generar análisis estructurados, útil en herramientas de apoyo a abogados o estudiantes de derecho.
- **Generación de borradores de respuestas jurídicas**: en entornos de atención al cliente legal, el modelo puede redactar respuestas preliminares que un profesional revisa después, reduciendo el tiempo de primera respuesta.
- **Evaluación de cumplimiento normativo**: para empresas que operan en Turquía, el modelo puede ayudar a identificar requisitos legales en consultas sobre derecho laboral de extranjeros (dataset enes1863/turkish-foreigners-labor-law-benchmark) y otras áreas.
- **Herramientas educativas de derecho turco**: el modelo puede actuar como tutor interactivo para estudiantes, respondiendo preguntas sobre conceptos jurídicos y explicando artículos legales.
- **Despliegue en entornos con recursos limitados**: gracias a las cuantizaciones Q4_K_M y Q5_K_M, puede ejecutarse en portátiles o CPUs, lo que permite aplicaciones legales offline o en entornos con poca VRAM.

## Benchmarks y rendimiento

La model card incluye resultados de benchmarks propios y comparativos. Los datos más relevantes se resumen a continuación.

### Benchmark abierto de QA legal turco (200 preguntas held-out, sin RAG)

| Modelo y modo | Score % | BGE-M3 coseno | Recall de artículo % | Hal % | Cobertura de elementos % | Higiene % |
|---|---:|---:|---:|---:|---:|---:|
| qwen3-4b-2507-v4-q5_k_m (Hybrid RAG v2) | 81.89 | 0.8308 | 71.92 | 27.17 | 73.09 | 99.65 |
| domyn-edge-4b-v1-q5_k_m (Hybrid RAG v2) | 81.26 | 0.8293 | 73.75 | 25.42 | 68.05 | 99.40 |
| **qwen3-4b-2507-v6-q5_k_m (Hybrid RAG v2) — este modelo** | **80.18** | 0.8206 | 71.83 | 29.50 | 68.89 | 99.85 |
| gemma4-e2b-v4-q8_0-think (Hybrid RAG v2) | 79.11 | 0.8202 | 70.29 | 33.65 | 67.40 | 99.70 |
| qwen3-4b-2507-v5-q5_k_m (Hybrid RAG v2) | 78.33 | 0.8131 | 68.00 | 25.75 | 64.66 | 99.25 |
| gemma4-e2b-v4-q8_0-think (No-RAG) | 70.62 | 0.7945 | 50.08 | 45.25 | 54.80 | 98.65 |
| domyn-edge-4b-v1-q5_k_m (No-RAG) | 70.54 | 0.7994 | 49.29 | 45.50 | 53.85 | 98.45 |
| qwen3-4b-2507-v4-q5_k_m (No-RAG) | 69.39 | 0.7906 | 48.29 | 44.33 | 52.69 | 97.65 |
| **qwen3-4b-2507-v6-q5_k_m (No-RAG) — este modelo** | **68.77** | 0.7908 | 47.92 | 43.50 | 50.85 | 96.25 |
| qwen3-4b-2507-v5-q5_k_m (No-RAG) | 65.94 | 0.7790 | 43.58 | 41.00 | 47.24 | 94.60 |

### Benchmark Master-1000 (1.000 preguntas)

| Rango | Modelo y modo | Score general | BGE-M3 coseno | Recall artículo | Captura adversarial (39) | Velocidad (tok/s) |
|---:|---|---:|---:|---:|---:|---:|
| 1 | qwen3-4b-2507-v4-q5_k_m (hybrid-rag) | 77.76 | 0.8319 | 51.89 | 35.90 (14/39) | 70.6 |
| 2 | **qwen3-4b-2507-v6-q5_k_m (hybrid-rag) — este modelo** | **74.79** | 0.8185 | 50.28 | 20.51 (8/39) | 67.7 |
| 3 | domyn-edge-4b-v1-q5_k_m (no-rag) | 71.04 | 0.8142 | 45.10 | 30.77 (12/39) | 74.0 |
| 4 | qwen3-4b-2507-v4-q5_k_m (no-rag) | 70.99 | 0.8109 | 44.95 | 30.77 (12/39) | 79.1 |
| 5 | **qwen3-4b-2507-v6-q5_k_m (no-rag) — este modelo** | **68.53** | 0.7996 | 43.06 | 25.64 (10/39) | 76.0 |
| 6 | qwen3-4b-2507-v5-q5_k_m (no-rag) | 65.52 | 0.7872 | 40.05 | 15.38 (6/39) | 79.9 |

### Benchmark no-OSYM 649 (No-RAG)

| Modelo | Tipo | LawChatAI (72) | Enes Bilgi (100) | Enes Vaka (100) | Legal-NLI (150) | MMLU (227) | 649 General |
|---|---|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-2507 v4 (Q5_K_M) | Stage 2 (24K) | 6.48 | 80.00 | 92.00 | 58.67 | 66.96 | 60.82 |
| Qwen3-4B-2507 v5 (Q5_K_M) | Stage 3 (10K+DPO) | 3.89 | 76.00 | 94.00 | 56.67 | 63.00 | 58.71 |
| **Qwen3-4B-2507 v6 (Q5_K_M) — este modelo** | Stage 3 (29K+DPO) | 3.94 | 61.00 | 88.00 | 74.00 | 59.47 | 57.28 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | Base | 4.05 | 79.00 | 87.00 | 35.33 | 65.64 | 54.20 |
| Domyn-Edge-4B v1 (Q5_K_M) | Stage 2 (24K) | 7.48 | 82.00 | 88.00 | 33.33 | 59.47 | 54.06 |
| Qwen2.5-7B-DoRA | Eski 7B FT | 4.75 | 77.00 | 74.00 | 36.67 | 56.83 | 49.85 |
| Gemma4-E2B v4 (Think) (Q8_0) | Stage 2 (24K) | 13.75 | 74.00 | 70.00 | 29.33 | 59.47 | 49.31 |
| domyn/Domyn-Edge-Teacher-IF-delooped (base) | Base | 0.00 | 39.00 | 45.00 | 12.00 | 33.04 | 25.81 |

### RAG híbrido de leyes v2 (LawChatAI 72)

| Modelo | LawChatAI No-RAG | LawChatAI Hybrid RAG v2 | Recall de artículo obligatorio | Cero alucinación % |
|---|---:|---:|---:|---:|
| qwen3-4b-2507-v4-q5_k_m | 6.48 | 22.46 | 19.77 | 8.33 |
| qwen3-4b-2507-v5-q5_k_m | 3.89 | 22.80 | 19.37 | 15.28 |
| qwen3-4b-2507-v6-q5_k_m | 3.94 | 20.13 | 19.31 | 1.39 |
| domyn-edge-4b-v1-q5_k_m | 7.48 | 21.14 | 18.45 | 6.94 |
| gemma4-e2b-v4-q8_0-think | 13.75 | 29.15 | 22.43 | 19.44 |

## Requisitos de hardware

- **VRAM estimada para inferencia**: según la model card, Q8_0 requiere 6 GB o más de VRAM/RAM; Q5_K_M y Q4_K_M requieren menos, aunque no se especifican cifras exactas. Para un modelo de 4B en GGUF, Q4_K_M suele ocupar alrededor de 2,5-3 GB y Q5_K_M alrededor de 3-3,5 GB.
- **GPU recomendadas**: no se especifican GPU concretas en la información disponible. Por tamaño, el modelo puede ejecutarse en GPUs consumer como RTX 3060, RTX 4060, RTX 4070 o superiores con las cuantizaciones Q4_K_M o Q5_K_M; Q8_0 requiere al menos 6 GB de VRAM.
- **Cabe en GPU consumer**: sí, en GPUs con 6 GB o más de VRAM para Q8_0, y en GPUs con 4 GB o más para Q4_K_M.
- **Opciones de despliegue**: llama.cpp, Ollama (el repositorio incluye un Modelfile), y cualquier runtime compatible con GGUF. Los tags indican compatibilidad con endpoints.
- **Latencia y throughput estimados**: la model card reporta velocidades de 67,7 tok/s (hybrid-rag) y 76,0 tok/s (no-rag) para la versión Q5_K_M en el benchmark Master-1000, aunque no se especifica el hardware utilizado para esas mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento (649 general) |
|---|---|---|---|---|---|
| **Qwen3-4B-2507-Turkish-Legal-QA-v6 (este modelo)** | 4.022 M | no disponible | Apache 2.0 | GGUF en HF | 57.28% |
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | 4.022 M | no disponible | Apache 2.0 | GGUF en HF | 60.82% |
| Qwen3-4B-2507-Turkish-Legal-QA-v5 | 4.022 M | no disponible | Apache 2.0 | GGUF en HF | 58.71% |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | Apache 2.0 | HF | 54.20% |
| Domyn-Edge-4B-Turkish-Legal-QA-v1 | no disponible | no disponible | no disponible | GGUF en HF | 54.06% |
| Gemma4-E2B-Turkish-Legal-QA-v4 | no disponible | no disponible | no disponible | GGUF en HF | 49.31% |

La comparativa muestra que la versión v6 obtiene un rendimiento general inferior a v4 y v5 en el benchmark 649, pero destaca en el subconjunto Legal-NLI (74,00% frente a 58,67% de v4 y 56,67% de v5) y en el benchmark abierto de 200 preguntas con Hybrid RAG v2 (80,18%, solo por detrás de v4 y Domyn-Edge). En el benchmark Master-1000, v6 ocupa el segundo puesto en modo hybrid-rag y el quinto en no-rag.

## Limitaciones y advertencias

- **Sesgos conocidos**: no se documentan sesgos específicos en la información disponible, pero al ser un modelo entrenado exclusivamente con datos legales turcos, puede presentar sesgos hacia interpretaciones jurídicas concretas o hacia el vocabulario de los datasets utilizados.
- **Riesgo de alucinación**: la model card reporta tasas de "cero alucinación" muy bajas en el benchmark LawChatAI Hybrid RAG v2 (1,39% para v6), lo que indica un riesgo considerable de generar contenido inventado en contextos legales. En modo No-RAG, el riesgo es mayor.
- **Limitaciones de contexto o idioma**: el modelo está especializado únicamente en turco (tag "tr"); no se documenta soporte multilingüe. La longitud de contexto no está disponible en la información proporcionada.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de licencia y se indique si se han realizado cambios. No obstante, el uso en asesoramiento legal real debe ir acompañado de supervisión humana.
- **Caveats para producción**: el rendimiento en el benchmark 649 es inferior al de versiones anteriores (v4 y v5) y al del modelo base en algunos subconjuntos (Enes Bilgi, Enes Vaka, MMLU). En el benchmark Master-1000, la captura adversarial de v6 (20,51%) es inferior a la de v4 (35,90%) y a la de Domyn-Edge (30,77%). Además, la tasa de "cero alucinación" en LawChatAI Hybrid RAG v2 es notablemente baja (1,39%), lo que supone un riesgo importante en aplicaciones legales donde la precisión es crítica.
- **Dependencia de RAG**: los mejores resultados se obtienen con Hybrid RAG v2; en modo No-RAG el rendimiento cae significativamente (68,77% frente a 80,18% en el benchmark de 200 preguntas).

## Enlaces

- [Hugging Face: sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF](https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6-GGUF)
- [Modelo base: Qwen/Qwen3-4B-Instruct-2507](https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507)
- [Versión sin cuantizar: sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6](https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v6)
- [Versión v4: sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF](https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF)
- [Versión v5: sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF](https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF)
- [Domyn-Edge-4B v1: sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF](https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF)
- [Gemma4-E2B v4: sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF](https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF)
- [Qwen2.5-7B-DoRA: sinanelms/Qwen2.5-7B-Instruct-Turkish-Legal-DoRA-GGUF](https://huggingface.co/sinanelms/Qwen2.5-7B-Instruct-Turkish-Legal-DoRA-GGUF)
- [Dataset: sinanelms/hukukisorularV2](https://huggingface.co/datasets/sinanelms/hukukisorularV2)
- [Dataset: Turkish-NLI/legal_nli_TR_V1](https://huggingface.co/datasets/Turkish-NLI/legal_nli_TR_V1)
- [Dataset: enes1863/turkish-foreigners-labor-law-benchmark](https://huggingface.co/datasets/enes1863/turkish-foreigners-labor-law-benchmark)
- [Benchmark: sinanelms/turkish-legal-tum-hukuk-bench](https://huggingface.co/datasets/sinanelms/turkish-legal-tum-hukuk-bench)
- [Benchmark: sinanelms/turkish-legal-eval-master-1000](https://huggingface.co/datasets/sinanelms/turkish-legal-eval-master-1000)
- [Benchmark: sinanelms/turkish-legal-non-osym-bench-649](https://huggingface.co/datasets/sinanelms/turkish-legal-non-osym-bench-649)
- [Modelo base de Domyn: domyn/Domyn-Edge-Teacher-IF-delooped](https://huggingface.co/domyn/Domyn-Edge-Teacher-IF-delooped)
