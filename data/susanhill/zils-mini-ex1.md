# SusanHill/zils-mini-ex1

## Resumen

zils-mini-ex1 es un ajuste fino mediante LoRA sobre el modelo Qwen/Qwen3.5-4B, publicado por el usuario SusanHill bajo licencia Apache-2.0. El modelo se presenta como una variante del denominado "d3-mini soup body" y está especializado en tareas de decisión: clasificación, razonamiento de sentido común, análisis de sentimiento y emoción, inferencia de lenguaje natural y enrutamiento de consultas. Con 4.539.265.536 parámetros totales y un repositorio de 9,1 GB, se posiciona en la franja de modelos compactos de 4B, adecuados para despliegue en hardware de gama media.

La relevancia de este modelo reside en su enfoque acotado: en lugar de competir en capacidades generales, se entrena sobre conjuntos de datos de decisión y clasificación (Glaive para tool calling, SIQA, PIQA, CSQA, GSM8K y BIG-bench para razonamiento, MNLI, ANLI, RTE y STS-B para lenguaje, y 20 Newsgroups, Banking77, QNLI y CLINC para recuperación y enrutamiento). Esto lo hace interesante para pipelines de agentes y sistemas de enrutamiento que necesitan un modelo pequeño y especializado en lugar de un LLM generalista de mayor tamaño.

La información pública disponible es escasa: la model card es muy breve, no se detallan idiomas soportados ni resultados de benchmarks, y el repositorio cuenta con 24 descargas y ningún "like" en el momento de la consulta. Además, el tag `custom_code` y la arquitectura declarada `qwen3_5` indican que la carga del modelo puede requerir código personalizado y una versión específica de la librería de transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (transformer decoder-only, según el tag del repositorio; detalles no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican versiones GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,5 mil millones de parámetros. Sobre esa base se aplica un ajuste fino con LoRA, según declara el autor, sobre el "d3-mini soup body" actual. La model card no especifica la configuración del LoRA (rango, alpha, módulos objetivo), el número de tokens de entrenamiento ni la composición exacta del dataset más allá de la lista de tareas.

Los datos de entrenamiento declarados cubren seis familias: tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), artes y análisis afectivo (emotion, irony, sarcasm, sentiment), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación/enrutamiento (20 Newsgroups, Banking77, QNLI, CLINC). No se menciona el uso de RLHF, DPO ni ninguna innovación arquitectónica adicional; el tag `custom_code` sugiere que la implementación requiere código propio para cargar el modelo, probablemente por la arquitectura Qwen3.5.

## Capacidades

- Generación de texto y razonamiento de sentido común sobre tareas tipo SIQA, PIQA, CSQA y BIG-bench.
- Razonamiento matemático básico, entrenado con GSM8K.
- Tool calling y function calling, con datos de Glaive.
- Clasificación y enrutamiento de consultas: 20 Newsgroups, Banking77, CLINC y QNLI.
- Análisis de sentimiento, emoción, ironía y sarcasmo.
- Inferencia de lenguaje natural: MNLI, ANLI, RTE y similitud semántica con STS-B.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar tickets entrantes en categorías (Banking77, CLINC) y derivarlos al equipo adecuado, aprovechando su entrenamiento específico en enrutamiento de intenciones.
- Detección de sentimiento y emoción en reseñas: útil para priorizar quejas o moderar comentarios, dado el ajuste sobre datasets de emotion, irony, sarcasm y sentiment.
- Clasificación de documentos y noticias: con entrenamiento en 20 Newsgroups, puede etiquetar artículos por temática en pipelines de ingestión de contenido.
- Inferencia de lenguaje natural en sistemas de QA: para determinar si una premisa implica, contradice o es neutral respecto a una hipótesis (MNLI, ANLI, RTE) en motores de búsqueda o verificación.
- Tool calling en agentes ligeros: al estar entrenado con Glaive, puede emitir llamadas a funciones en asistentes que necesiten un modelo pequeño con latencia baja.
- Filtrado y puntuación de pares de frases: con STS-B puede puntuar similitud semántica para deduplicación o búsqueda semántica ligera.
- Razonamiento de sentido común en asistentes educativos: SIQA y PIQA permiten responder preguntas cotidianas de forma acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 12-16 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB; en 4 bits, en torno a 3-4 GB (estimaciones teóricas, no verificadas por el autor).
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 para FP16; RTX 3090/4080 para cuantización.
- Cabe en GPU de consumo: sí, en RTX 3090, 4080, 4090 y potencialmente en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: al requerir `custom_code` y arquitectura qwen3_5, es probable que necesite transformers reciente; vLLM y TGI dependerán del soporte de dicha arquitectura. llama.cpp/Ollama no están confirmados al no publicarse GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-ex1 | 4,54B | no disponible | Apache-2.0 | Hugging Face, 24 descargas |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | no disponible | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache-2.0 | Amplia, ecosistema maduro |
| Llama-3.2-3B-Instruct | 3,21B | 131.072 tokens | Llama 3.2 Community | Amplia |

La comparación con alternativas consolidadas es difícil porque no se publican benchmarks ni longitud de contexto del modelo. Frente a Qwen2.5-3B-Instruct o Llama-3.2-3B-Instruct, zils-mini-ex1 ofrece un ajuste específico en tareas de decisión y clasificación, pero carece de la documentación, el soporte de cuantizaciones y el ecosistema de despliegue de aquellos.

## Limitaciones y advertencias

- No se publican resultados de benchmarks, por lo que el rendimiento real en cada tarea es desconocido.
- No se declaran los idiomas soportados; el ajuste se hizo sobre datasets mayoritariamente en inglés, por lo que el rendimiento en castellano es incierto.
- El modelo es un ajuste fino sobre Qwen3.5-4B y hereda los sesgos de su base y de los datasets de entrenamiento (Glaive, SIQA, Banking77, etc.).
- Riesgo de alucinación inherente a los modelos de 4B, especialmente en tareas generativas abiertas.
- El tag `custom_code` implica que la carga requiere `trust_remote_code=True` y revisar el código del repositorio antes de ejecutarlo en producción.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias de los datasets de entrenamiento (algunos como BIG-bench o Glaive tienen condiciones propias).
- El repositorio tiene muy poca tracción (24 descargas, 0 likes) y fue creado y actualizado el mismo día, lo que sugiere falta de validación comunitaria.
- No se ofrecen cuantizaciones GGUF, AWQ ni GPTQ, lo que limita el despliegue en entornos con llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-ex1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
