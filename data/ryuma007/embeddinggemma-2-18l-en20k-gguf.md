# ryuma007/embeddinggemma-2-18L-en20k-GGUF

## Resumen

EmbeddingGemma 2 — 18-Layer Distilled + English 20k (GGUF) es una versión compacta y destilada del modelo de embeddings EmbeddingGemma 2, publicada por el usuario ryuma007. El modelo original se ha reducido mediante tres técnicas combinadas: poda de capas guiada por sensibilidad (de 24 a 18 capas), recorte del vocabulario multilingüe de 262.144 tokens a 20.000 tokens ingleses, y destilación profesor-alumno contra el modelo de 24 capas congelado. El resultado son ficheros GGUF de entre 62,67 MB y 72,20 MB, orientados a embeddings en dispositivo y a clasificación de decisiones en la herramienta kiln.

La relevancia de este modelo radica en su eficiencia: frente al baseline original de 167,54 MB, la variante Q4_0 es un 62,6% más pequeña, un 27% más rápida en CPU y un 24% más rápida en GPU, manteniendo una precisión media del 73,78% en un conjunto de 3.300 preguntas de decisión. Está pensado explícitamente para entornos con recursos limitados (ARM/x86, Apple M4 Pro) y para pipelines de clasificación basados en similitud de embeddings.

El modelo tiene 113.976.338 parámetros totales (según los pesos reales en safetensors del repositorio base), soporta únicamente inglés y se distribuye bajo licencia Apache 2.0. No es un modelo generativo: su función es producir representaciones vectoriales (feature-extraction) para búsqueda semántica y clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de ventana deslizante (SWA) y capas de atención global; poda selectiva de capas SWA |
| Parametros totales | 113.976.338 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 con imatrix inglesa; Q4_K_XL (Q4_K_M con gates y proyección PLE en Q8_0) |
| Idiomas soportados | en (inglés); otros idiomas caen a tokens de byte UTF-8 |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (ggml) |

## Arquitectura y entrenamiento

El modelo parte de un backbone de 24 capas con atención de ventana deslizante (SWA) y 4 capas de atención global (índices 5, 11, 17 y 23). Mediante un análisis de sensibilidad leave-one-out sobre las 20 capas SWA, se eliminaron las 6 menos influyentes (índices 8, 12, 18, 19, 20 y 21), conservando íntegras las 4 capas de atención global. El vocabulario multilingüe original de 262.144 tokens se recortó a 20.000 tokens ingleses/ASCII más tokens especiales y de fallback de byte (41.854 merges BPE), remapeando los identificadores de metadatos GGUF.

Sobre esa estructura podada se aplicó destilación profesor-alumno durante 10 épocas contra el profesor de 24 capas en F16 congelado, usando 20.000 textos ingleses no pertenecientes a los conjuntos de evaluación. La función de pérdida combinó alineación coseno, MSE sobre la matriz de similitud por pares y pérdida coseno a nivel de token, manteniendo congelado el peso `token_embd.weight` para anclar los 20.000 vectores de token. La similitud coseno de validación frente al profesor pasó de 0,857 (poda zero-shot) a 0,977 tras la destilación. Finalmente se calculó una importance matrix (imatrix) inglesa con 120 fragmentos de 512 tokens sin solapamiento con las particiones de evaluación, y se cuantizó a Q4_0 y Q4_K_XL.

## Capacidades

- Generación de embeddings de texto en inglés para búsqueda semántica y similitud coseno.
- Clasificación de decisiones basada en embeddings (`kiln_decide`), evaluada sobre AG News, SST-2, Banking77 y Yelp.
- Extracción de características (feature-extraction) compatible con endpoints.
- Integración con la herramienta kiln mediante CLI (`kiln-cli --embed`) y una interfaz web de Decision Playground.
- Ejecución en dispositivo (on-device) en CPU ARM/x86 y GPU Metal.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada: solo inglés; otros scripts se degradan a tokens de byte.

## Casos de uso

- Búsqueda semántica local en inglés: el modelo genera vectores de 20.000 tokens de vocabulario para indexar y recuperar documentos en aplicaciones de escritorio o móviles, con un coste de 62,67 MB de almacenamiento y 11,1 ms de embedding por consulta en CPU M4 Pro.
- Clasificación de tickets de soporte: usando `kiln_decide` sobre categorías tipo Banking77, el modelo asigna etiquetas a consultas de clientes mediante similitud de embeddings, con una precisión del 79,6% en Q4_0.
- Moderación o triaje de contenido en inglés: clasificación binaria de sentimiento (SST-2) con 80,6% de precisión en Q4_0, adecuada para filtros previos en pipelines de bajo coste.
- Enrutamiento de consultas en asistentes: decidir a qué cola o departamento pertenece una pregunta (AG News, 75,9% en Q4_0) sin necesidad de un LLM generativo.
- Deduplicación y agrupación de textos: calcular similitudes por pares con la matriz de embeddings para agrupar documentos casi idénticos en corpus ingleses.
- Despliegue en dispositivos con recursos limitados: al caber en 62,67 MB y ejecutarse en CPU ARM/x86, es apto para aplicaciones de escritorio, navegador o edge computing donde no hay GPU.
- Prototipado rápido de sistemas RAG: servir como encoder de recuperación en inglés en entornos de desarrollo con llama.cpp o kiln antes de escalar a un modelo mayor.

## Benchmarks y rendimiento

Evaluación sobre el conjunto completo de 3.300 preguntas de `kiln_decide` (AG News 1.000, SST-2 800, Banking77 1.000, Yelp 500), en Apple M4 Pro:

| Modelo | Capas / Vocab | Tamano (MB) | Ahorro | AG News | SST-2 | Banking77 | Yelp | Precision media | Embed CPU (ms) | Decide Metal b77 / yelp (ms) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline (UD-Q4_K_XL) | 24L / 262k | 167,54 | — | 73,3% | 83,0% | 84,8% | 60,0% | 75,28% | 15,2 | 12,6 / 20,8 |
| Vocab Trim 36k (en36k) | 24L / 36k | 92,47 | -44,8% | 73,4% | 78,9% | 82,6% | 58,6% | 73,37% | 18,2 | 12,9 / 21,0 |
| 18L Distilled Q4_K_XL | 18L / 20k | 72,20 | -56,9% | 76,6% | 80,4% | 80,2% | 58,6% | 73,95% | 15,2 | 9,7 / 16,2 |
| 18L Distilled Q4_0 | 18L / 20k | 62,67 | -62,6% | 75,9% | 80,6% | 79,6% | 59,0% | 73,78% | 11,1 | 9,9 / 15,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; los datos anteriores son específicos de la suite de clasificación de kiln.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todas las cuantizaciones (62,67 MB y 72,20 MB de pesos, más overhead de contexto).
- GPU recomendadas: no requiere GPU; funciona en CPU ARM/x86. En GPU se ha validado con Apple M4 Pro (Metal).
- Cabe en cualquier GPU de consumo; también en entornos sin GPU dedicada.
- Opciones de despliegue: llama.cpp/ggml (formato nativo), kiln-cli y la librería kiln; compatible con endpoints de feature-extraction.
- Latencia y throughput: 11,1 ms de embedding en CPU (M4 Pro) para Q4_0; 9,9 ms y 15,9 ms en decisión Metal para Banking77 y Yelp respectivamente. Q4_0 es un 27% más rápido en CPU y un 24% más rápido en GPU que el baseline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision media (kiln_decide) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ryuma007/embeddinggemma-2-18L-en20k-GGUF (Q4_0) | 113.976.338 | no disponible | 73,78% | Apache 2.0 | Hugging Face, GGUF |
| ryuma007/embeddinggemma-2-en36k-GGUF | no disponible | no disponible | no disponible (24L, vocabulario 36k) | Apache 2.0 | Hugging Face, GGUF |
| EmbeddingGemma 2 baseline (UD-Q4_K_XL) | no disponible | no disponible | 75,28% | Apache 2.0 | Hugging Face, GGUF |
| EmbeddingGemma 2 original (24L, 262k) | no disponible | no disponible | referencia | Apache 2.0 | Hugging Face |

El modelo sacrifica aproximadamente 1,5 puntos de precisión media frente al baseline a cambio de un 62,6% menos de tamaño y ganancias de velocidad del 27% en CPU y 24% en GPU. La variante en36k de 24 capas conserva la capacidad multimodal de localización de imágenes que esta versión de 18 capas no ofrece.

## Limitaciones y advertencias

- Solo soporta inglés; textos en otros idiomas se degradan a tokens de byte UTF-8, con pérdida de calidad en embeddings.
- No es un modelo generativo: no produce texto, código ni razonamiento; solo representaciones vectoriales y clasificación por similitud.
- La poda de 24 a 18 capas elimina la capacidad de localización multimodal de imágenes del backbone original; para ello debe usarse la variante de 24 capas.
- La precisión media cae del 75,28% (baseline) al 73,78% (Q4_0), una pérdida de aproximadamente 1,5 puntos que puede ser relevante en tareas sensibles.
- El rendimiento en Yelp es bajo (59,0% en Q4_0), lo que sugiere limitaciones en clasificación de reseñas largas o ambiguas.
- Riesgo de alucinación no aplica en sentido generativo, pero la similitud de embeddings puede producir falsos positivos en recuperación semántica.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base EmbeddingGemma 2 del que deriva.
- El repositorio tiene pocas descargas (209) y ningún like, por lo que la validación comunitaria es escasa; conviene evaluar en el dominio propio antes de producción.
- La fecha de creación del repositorio (2026-12-02) y la información limitada sobre el contexto máximo exigen precaución en despliegues con secuencias largas.

## Enlaces

- Hugging Face: https://huggingface.co/ryuma007/embeddinggemma-2-18L-en20k-GGUF
- Variante de 24 capas con vocabulario 36k: https://huggingface.co/ryuma007/embeddinggemma-2-en36k-GGUF
- Repositorio kiln: https://github.com/RaihanulHaque/kiln
