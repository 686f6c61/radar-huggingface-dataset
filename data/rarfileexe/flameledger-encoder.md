# rarfileexe/FlameLedger-Encoder

## Resumen

FlameLedger-Encoder es un modelo de embeddings de texto derivado de google/embeddinggemma-2, publicado por el desarrollador rarfileexe (Team Qubit) y afinado para la recuperación de pasajes en literatura de combustión en microgravedad y seguridad contra incendios en naves espaciales. El modelo conserva la arquitectura del codificador de texto de EmbeddingGemma 2 (740 millones de parámetros totales, de los cuales unos 271 millones son entrenables en la torre de texto) y produce embeddings de 768 dimensiones con truncamiento Matryoshka a 512, 256 y 128 dimensiones.

El modelo resuelve un problema muy concreto: la búsqueda semántica sobre registros del NASA Technical Reports Server (NTRS) relacionados con combustión en caída libre y seguridad de incendios en cabinas espaciales. Fue construido para el NASA Space Apps Challenge 2026 (categoría Flame in Freefall) y se usa en producción en FlameLedger, una consola de investigación de evidencias que clasifica experimentos de combustión de NASA y NIST frente a un entorno de cabina propuesto.

Es relevante ahora porque demuestra un patrón habitual en la comunidad open source: un fine-tune pequeño y muy especializado sobre un modelo base moderno, con evaluación honesta y transparente sobre sus límites. El autor advierte explícitamente de que las ganancias frente al modelo base son modestas y se miden sobre consultas sintéticas generadas por un profesor, y de que BM25 sigue siendo un baseline fuerte en este corpus, por lo que el modelo está pensado para usarse en combinación con búsqueda léxica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (EmbeddingGemma 2, torre de texto) |
| Parametros totales | 744.371.512 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens usados en entrenamiento (el modelo base soporta hasta 8K) |
| Tipos de cuantizacion | No disponible (exportación en FP32; se recomienda FP32 o BF16, el modelo base advierte contra FP16) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un export del codificador de texto de google/embeddinggemma-2, un transformer encoder de 740 millones de parámetros totales con un backbone de texto de 270 millones. Solo se afinó la torre de texto (unos 271 millones de parámetros entrenables); las torres de visión y audio del modelo base se congelaron y no se usan, por lo que este repositorio es exclusivamente de texto. La salida son embeddings de 768 dimensiones con soporte Matryoshka para truncar a 512, 256 y 128 dimensiones, con similitud coseno tras normalización L2.

El entrenamiento se realizó sobre datos sintéticos: 416 registros NTRS descargados, 399 papers relevantes tras deduplicación y filtrado temático, y 486 pasajes (399 abstracts más 87 fragmentos de cuerpo de 10 PDFs completos). Se generaron 1.412 consultas válidas de profesor tras validación basada en reglas (1.128 de entrenamiento, 134 de desarrollo, 150 de test), que dieron lugar a 1.025 tripletas de entrenamiento tras el filtro de ida y vuelta (134 en desarrollo). No se usaron preguntas de entrenamiento escritas por humanos. El modelo requiere prefijos fijos en consultas y documentos para funcionar correctamente: las consultas usan el formato "task: search result | query: " y los documentos el formato "title: {título} | text: {texto}".

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de pasajes.
- Extracción de características (feature extraction) sobre documentos técnicos.
- Búsqueda semántica y recuperación densa en dominios especializados de combustión y seguridad contra incendios.
- Soporte de truncamiento Matryoshka a 512, 256 y 128 dimensiones para reducir coste de almacenamiento y cómputo.
- Integración con recuperación híbrida (densa más BM25) mediante Reciprocal Rank Fusion.
- Compatible con la librería sentence-transformers y con endpoints de Hugging Face.
- No soporta visión ni audio: es un export solo de texto.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no generativo.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Búsqueda semántica sobre el corpus NTRS: el modelo indexa abstracts y fragmentos de informes técnicos de NASA sobre combustión en microgravedad y permite recuperar pasajes relevantes ante consultas en lenguaje natural, gracias a sus embeddings de 768 dimensiones afinados sobre ese vocabulario específico.
- Recuperación híbrida en pipelines RAG: combinado con BM25 mediante RRF (k = 60, top 100 de cada ranking), sirve como primera etapa de recuperación de candidatos en un asistente de investigación que muestra las fuentes junto a los resultados.
- Consola de evidencias FlameLedger: clasifica experimentos de combustión de NASA y NIST frente a un entorno de cabina propuesto, usando la recuperación densa para ordenar los pasajes más pertinentes.
- Indexación de bajo coste con Matryoshka: al truncar a 256 o 128 dimensiones y renormalizar, se reduce el espacio de almacenamiento del índice vectorial, adecuado para despliegues con recursos limitados donde la pérdida de calidad es aceptable.
- Búsqueda de literatura científica especializada: investigadores que necesitan localizar rápidamente estudios sobre propagación de llama en flujos de oxígeno a baja velocidad o detección de humo en la ISS pueden consultar el corpus con lenguaje natural.
- Prototipado rápido de sistemas de recuperación de documentos técnicos: al estar disponible en sentence-transformers y con licencia Apache 2.0, se puede integrar en experimentos académicos o hackathons sin coste de licencia.
- Filtrado previo en pipelines de revisión documental: como primera etapa de recuperación antes de un revisor humano o de un modelo generativo, reduce el conjunto de pasajes candidatos sobre los que aplicar análisis posteriores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las ganancias frente al modelo base se midieron sobre consultas sintéticas escritas por un profesor y son modestas, y que en un conjunto pequeño de preguntas redactadas por el profesor (n = 23, sin revisión) no se detectó mejora alguna. También señala que BM25 es un baseline fuerte en este corpus.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 744 millones de parámetros en FP32, requiere aproximadamente 3 GB de VRAM para los pesos; en BF16, unos 1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP32; tarjetas consumer como RTX 3060, RTX 4060 o superiores son suficientes. Para lotes grandes o indexación masiva, se recomiendan A100 o H100.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más de VRAM.
- Opciones de despliegue: sentence-transformers, endpoints de Hugging Face (el modelo es endpoints_compatible) y cualquier framework compatible con safetensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| FlameLedger-Encoder | 744 M | 512 tokens (entrenamiento) | Inglés | Apache 2.0 | Embeddings especializados en combustión NASA |
| google/embeddinggemma-2 | 740 M | Hasta 8K | Multilingüe | No disponible en la información | Embeddings generalistas con torres de texto, visión y audio |
| BM25 (baseline léxico) | No aplica | No aplica | Depende del corpus | No aplica | Recuperación léxica, baseline fuerte en este corpus |

El modelo base google/embeddinggemma-2 es la alternativa natural para uso general o multilingüe, mientras que FlameLedger-Encoder está especializado en un dominio concreto y debe combinarse con BM25 para obtener el mejor rendimiento según la evaluación del autor.

## Limitaciones y advertencias

- Las ganancias frente al modelo base son modestas y se midieron sobre consultas sintéticas generadas por un profesor; en un conjunto pequeño de preguntas redactadas por el profesor (n = 23, sin revisión) no se detectó mejora.
- El entrenamiento usó datos sintéticos (1.025 tripletas, 486 pasajes), lo que limita la generalización a otros dominios.
- No debe usarse para toma de decisiones de seguridad contra incendios, cualificación de materiales ni juicios críticos de seguridad: la relevancia en la recuperación no equivale a corrección científica.
- No es un modelo de embeddings generalista ni multilingüe; para esos casos debe usarse el modelo base.
- No verifica afirmaciones ni comprueba la veracidad de las respuestas; solo ordena pasajes.
- Requiere prefijos fijos en consultas y documentos; si no se usan exactamente, la calidad de recuperación se degrada silenciosamente.
- El truncamiento por debajo de 256 dimensiones puede degradar la calidad; el autor recomienda consultar los resultados por dimensión antes de bajar de ese umbral.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en dominios distintos al corpus NTRS.
- El modelo base advierte contra el uso de FP16; se recomienda FP32 o BF16.

## Enlaces

- Hugging Face: https://huggingface.co/rarfileexe/FlameLedger-Encoder
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Demo en vivo: https://flameledger.agenticerastudio.tech
- Código: https://github.com/Muhammad-Hassan12/FlameLedger
