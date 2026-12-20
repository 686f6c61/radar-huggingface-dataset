# Suvir-Misra/Vidhi-Mitra-SmolLM3-3B-Indian-Legal-RAG

## Resumen

Vidhi-Mitra SmolLM3-3B Indian Legal & GST es un adaptador LoRA en formato MLX entrenado sobre el modelo base `mlx-community/SmolLM3-3B-8bit` (3B parámetros, 36 capas) por el autor Suvir-Misra. El modelo está especializado en derecho indio (leyes estatutarias, GST, jurisprudencia y exámenes legales como CLAT-PG, CLAT-UG y DJS/DHJS) y se distribuye junto con una base de datos SQLite FTS5 con 50.151 fragmentos legales para su uso en pipelines de RAG.

El entrenamiento combina cuatro fases: preentrenamiento continuo sobre 24.117 documentos judiciales indios (55.544 pasajes), adaptación por capas en 8 bandas (L8–L35) sobre 39 dominios legales, entrenamiento en 6.068 preguntas de exámenes legales con 1.205 pares ORPO de opciones incorrectas negativas y WiSE-FT (α=0.75). El resultado es un modelo compacto orientado a consultas de derecho indio con soporte de inglés e hindi, licencia Apache 2.0 y despliegue pensado para Apple Silicon mediante MLX.

Es relevante porque demuestra que un modelo de 3B parámetros puede especializarse en un dominio legal muy concreto mediante LoRA y RAG, con resultados medibles en exámenes reales (38,3% global en 60 preguntas), y porque el paquete incluye el corpus RAG (actos CGST/IGST/Customs, 34.244 secciones estatutarias, 1.004 secciones BNS/BNSS/BSA 2023, 4.394 Q&As constitucionales y 661 bloques de jurisprudencia).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM3) con adaptador LoRA; 36 capas |
| Parámetros totales | 3B (modelo base) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base SmolLM3-3B) |
| Tipos de cuantización | 8 bits (modelo base `mlx-community/SmolLM3-3B-8bit`) |
| Idiomas soportados | en, hi |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (adaptador LoRA sobre base MLX 8-bit) |

## Arquitectura y entrenamiento

El modelo parte de `mlx-community/SmolLM3-3B-8bit`, un transformer decoder-only de 3B parámetros y 36 capas cuantizado a 8 bits para MLX. Sobre esta base se aplica un adaptador LoRA entrenado en cuatro fases secuenciales: (1) preentrenamiento continuo judicial indio sobre 24.117 documentos empaquetados (55.544 pasajes estatutarios y judiciales); (2) adaptación por capas en 8 bandas (L8–L35) con enrutamiento por dominio sobre 39 dominios legales indios (fuentes como `yugarora2`, `CelesteImperia`, `vakil`, `Sakib-Dalal`, `jizzu_v1`, `Constitution`, `mratanusarkar/indian-laws`, `logical-fallacy` y GST 4k); (3) entrenamiento de época completa en 6.068 preguntas de exámenes legales sin fuga (CLAT-PG, CLAT-UG, DJS/DHJS) con 1.205 pares ORPO de opciones incorrectas negativas; y (4) fusión mediante WiSE-FT con α=0,75 para equilibrar el modelo ajustado y el base.

La innovación técnica principal es la combinación de adaptación por bandas de capas con enrutamiento por dominio legal y la integración de un corpus RAG empaquetado (SQLite FTS5, `legal_rag_39domains.db`) con 50.151 fragmentos que cubren CGST/IGST/Customs Acts, 34.244 secciones estatutarias indias, 1.004 secciones de BNS/BNSS/BSA 2023, 4.394 Q&As constitucionales y 661 bloques de jurisprudencia ColdWeight. El entrenamiento de exámenes usa ORPO (Odds Ratio Preference Optimization) para penalizar opciones incorrectas.

## Capacidades

- Generación de texto y razonamiento jurídico en inglés e hindi sobre derecho indio.
- Consulta y razonamiento sobre leyes estatutarias indias: CGST, IGST, Customs Acts, BNS/BNSS/BSA 2023 y Constitución de la India.
- Resolución de preguntas de exámenes legales indios (CLAT-PG, CLAT-UG, DJS/DHJS) con formato de opción múltiple.
- Razonamiento con estructura IRAC (Issue, Rule, Application, Conclusion) y formato de citación legal.
- Detección de trampas y distinciones legales finas (evaluado con el conjunto GST+Traps).
- Integración con pipelines RAG mediante la base SQLite FTS5 incluida (`legal_rag_39domains.db`).
- Soporte de adaptadores LoRA sobre modelo base MLX 8-bit.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Asistencia en consultas sobre GST: el modelo responde preguntas sobre CGST/IGST/Customs Acts apoyándose en los 50.151 fragmentos del corpus RAG incluido, con formato IRAC y citación de secciones.
- Preparación de exámenes CLAT-PG y CLAT-UG: genera preguntas de opción múltiple y razona la respuesta correcta sobre derecho constitucional y estatutario indio, con un 45–50% de acierto medido en los benchmarks del autor.
- Búsqueda legal sobre BNS/BNSS/BSA 2023: recupera y explica las 1.004 secciones del nuevo código penal indio mediante la base FTS5 empaquetada.
- Análisis de jurisprudencia: consulta los 661 bloques de jurisprudencia ColdWeight del corpus para localizar precedentes relevantes en consultas legales.
- Soporte bilingüe inglés-hindi en atención jurídica: el modelo responde en ambos idiomas, adecuado para despachos y clínicas legales que atienden a población hindi-parlante.
- Prototipado de asistentes legales en Apple Silicon: al estar en formato MLX 8-bit, se puede ejecutar localmente en Mac con chip Apple para demos y pruebas de concepto sin GPU dedicada.
- Evaluación de sistemas RAG legales: el paquete incluye script de inferencia (`rag_smollm3_inference.py`) para probar consultas como "What is Section 316 of the Bharatiya Nyaya Sanhita 2023?" y medir recuperación.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (adaptador `adapters_smollm3_3b_all_exams`):

| Benchmark | Resultado |
|---|---|
| CLAT-PG (LL.M., N=20) | 9/20 (45,0%) |
| CLAT-UG (N=20) | 10/20 (50,0%) |
| DJS / DHJS (N=20) | 4/20 (20,0%) |
| Law Exams Overall (N=60) | 23/60 (38,3%) |
| GST+Traps Avg Reward (N=26) | 0,6932 (cit=0,8538, irac=0,7519, rep=0,8590, trap=0,6045) |
| Sakib-Dalal Token F1 | 0,1947 |

No se han publicado resultados comparativos frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 3B en 8 bits, aproximadamente 3–4 GB de memoria para los pesos; el adaptador LoRA añade un tamaño reducido (repo total de 0,2 GB).
- GPU recomendadas: no se especifican; el formato MLX está optimizado para Apple Silicon (chips M1/M2/M3/M4 con memoria unificada).
- Cabe en GPU de consumo: sí, en cualquier GPU con ≥4 GB de VRAM si se convierte a otro formato, y en Mac con memoria unificada de 8 GB o superior en MLX.
- Opciones de despliegue: MLX (librería nativa del repo); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos legales en la información proporcionada. Como referencia estructural, el modelo base es SmolLM3-3B (3B parámetros, licencia Apache 2.0), y alternativas de la misma categoría serían otros modelos legales especializados de 3B o inferiores, pero no hay datos de rendimiento comparables en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vidhi-Mitra SmolLM3-3B Indian Legal & GST | 3B (LoRA sobre SmolLM3-3B) | no disponible | Apache 2.0 | Hugging Face (MLX) |
| SmolLM3-3B (base) | 3B | no disponible | Apache 2.0 | Hugging Face |
| Alternativas legales de tamaño similar | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento moderado en exámenes legales: 38,3% global (23/60), con DJS/DHJS en solo 20,0%; no es apto como fuente única de asesoramiento legal.
- Token F1 de 0,1947 en Sakib-Dalal, lo que indica solapamiento léxico bajo con las respuestas de referencia.
- Riesgo de alucinación en citas legales: aunque el corpus RAG mitiga el problema, el modelo puede generar referencias a secciones o sentencias inexistentes si se usa sin recuperación.
- Idiomas limitados a inglés e hindi; no cubre otras lenguas oficiales de la India.
- Longitud de contexto no documentada en la model card; se hereda del modelo base y no se ha verificado para este adaptador.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la exactitud jurídica de las respuestas.
- Formato MLX restringe el despliegue a entornos Apple Silicon o requiere conversión para GPU NVIDIA/AMD.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria ni soporte documentado.
- El corpus RAG incluido (50.151 fragmentos) no cubre toda la legislación india; su cobertura se limita a los 39 dominios listados.

## Enlaces

- Hugging Face: https://huggingface.co/Suvir-Misra/Vidhi-Mitra-SmolLM3-3B-Indian-Legal-RAG
- Modelo base: https://huggingface.co/mlx-community/SmolLM3-3B-8bit
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
