# Sankar-2910/genz-translator

## Resumen
GenZ Translator es un modelo de lenguaje compacto de 29.653.568 parámetros especializado en traducir jerga y abreviaturas de la generación Z a inglés estándar. Lo desarrolla el usuario de Hugging Face Sankar-2910 y se publica bajo licencia Apache 2.0 en el repositorio Sankar-2910/genz-translator.

El modelo resuelve un problema acotado: reescribir mensajes informales de internet (abreviaturas como WYD, tbh, omw, ty o np, y expresiones coloquiales) en inglés conversacional claro, preservando el significado, la emoción y el contexto original. Está construido como un transformer decoder-only de estilo Llama con 7 capas, tamaño oculto de 448, 7 cabezas de atención y una ventana de contexto de 384 tokens.

Su relevancia actual radica en que demuestra que una tarea de traducción especializada puede abordarse con un modelo de ~30 millones de parámetros ejecutable en local, incluso en un móvil con 4 GB de RAM (según la demo del autor), con latencias inferiores a 50 ms en ese escenario. La versión documentada en la model card corresponde a una segunda iteración (v2) con un ajuste fino adicional orientado a abreviaturas y preguntas sobre significados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura recogidos en la model card: 7 capas, hidden size de 448, 7 cabezas de atención, 7 cabezas KV, tamaño intermedio de 1.792, vocabulario de 8.000 tokens con tokenizer BPE a nivel de byte personalizado, y `tie_word_embeddings=False` (embeddings de entrada y pesos de la cabeza de salida separados). Tamaño del repositorio: 3,4 GB.

## Arquitectura y entrenamiento
El modelo es un transformer decoder-only de estilo Llama con 7 bloques, dimensión oculta de 448 y 7 cabezas de atención y KV (atención multicabezal completa, sin GQA, dado que cabezas y cabezas KV coinciden en 7). El tokenizer es un BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens. La arquitectura no comparte pesos entre los embeddings de entrada y la cabeza de salida.

El entrenamiento parte de un ajuste fino (fine-tuning) sobre el dataset Sankar-2910/genz-to-english, citado en los metadatos del Hub. La v2 del modelo añade una etapa adicional de ajuste fino continuado enfocada en abreviaturas comunes y jerga contextual. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; esos datos figuran como no disponibles. Las métricas de pérdida de validación sí se reportan para la etapa de ajuste de v2: la pérdida de validación curada pasa de 1,3334 a 0,2168 y la combinada de 0,9301 a 0,3704, aunque el conjunto de validación curado solo tenía 82 ejemplos.

## Capacidades
- Traducción de abreviaturas de internet a inglés estándar (por ejemplo, WYD, tbh, omw, ty, np).
- Reescritura de mensajes informales a inglés conversacional estándar preservando significado, emoción, actitud y contexto.
- Interpretación de expresiones comunes de la generación Z y respuesta a preguntas del tipo "¿qué significa esta jerga?".
- Procesamiento de subtítulos y mensajes cortos de redes sociales.
- Traducción de un solo turno (single-turn): no está diseñado para conversación multiturno.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponibles.
- Capacidades multilingües: limitado a inglés; no se reporta soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Moderación y normalización de contenido en plataformas sociales: el modelo puede reescribir comentarios con jerga a inglés plano para que los sistemas de moderación basados en regex o clasificadores entrenados en inglés estándar los procesen con mayor precisión; su contexto de 384 tokens es suficiente para mensajes y captions individuales.
- Atención al cliente en canales informales: permite convertir mensajes de usuarios jóvenes o con abreviaturas en consultas legibles por agentes humanos o por un clasificador de intenciones, reduciendo fricción en chats de soporte.
- Accesibilidad y comprensión para usuarios no nativos: los servicios pueden mostrar junto a un mensaje original una versión en inglés estándar, facilitando la comprensión a lectores que no dominan la jerga de internet.
- Enriquecimiento de datasets para entrenamiento: normalizar corpora de redes sociales con jerga a texto estándar para construir datasets paralelos de alta calidad destinados a entrenar modelos de traducción o clasificación.
- Traducción embebida en el dispositivo (edge): con ~30 millones de parámetros, puede integrarse en aplicaciones móviles o navegadores para traducir jerga localmente sin enviar datos a la nube; la demo del autor muestra latencias inferiores a 50 ms en un móvil con 4 GB de RAM bajo carga.
- Investigación sobre modelos compactos y tokenización: el tokenizer BPE personalizado de 8.000 tokens y la arquitectura de 7 capas lo convierten en una referencia útil para experimentos de destilación, cuantización y ajuste fino en entornos con recursos limitados.
- Análisis de sentiment y moderación de polaridad: la categoría "Polarity" del benchmark evalúa la preservación del tono; el modelo puede alimentar pipelines donde el signo emocional del mensaje original debe conservarse tras la normalización.

## Benchmarks y rendimiento

Benchmark artesanal (pass rate por categoría, v1 frente a v2/este modelo):

| Categoria | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82% | 100% |
| Abreviaturas contextuales | 16 | 88% | 94% |
| Preguntas de significado | 11 | 27% | 100% |
| Overflow | 1 | 100% | 100% |
| Parrafos | 5 | 100% | 100% |
| Passthrough | 8 | 75% | 75% |
| Polaridad | 10 | 90% | 90% |
| Preservacion de significado | 7 | 57% | 71% |
| Robustez | 37 | 86% | 92% |
| Jerga | 34 | 91% | 88% |
| **Media ponderada** | — | **80,2%** | **92,4%** |

El propio autor advierte de que estos porcentajes miden el cumplimiento de reglas específicas por categoría y no deben interpretarse como precisión universal de traducción.

Benchmark sobre dataset retenido (held-out):

| Metrica | v1 | este modelo |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Jerga residual en la salida | 0,0% | 0,1% |
| Salidas con formato de definicion | 0,1% | 0,0% |
| Latencia, batch 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Perdida de validacion durante el ajuste de v2:

| Metrica de validacion | Antes del ajuste | Checkpoint seleccionado |
|---|---:|---:|
| Perdida general | 0,5268 | 0,5241 |
| Perdida curada | 1,3334 | 0,2168 |
| Perdida combinada | 0,9301 | 0,3704 |

No se han publicado resultados en benchmarks de proposito general (MMLU, HumanEval, GSM8K, etc.). El autor señala explícitamente que la mejora en el benchmark artesanal no se corresponde con una mejora en exact-match sobre el conjunto retenido (de hecho, desciende ligeramente de 15,2% a 14,5%).

## Requisitos de hardware
- VRAM estimada para inferencia: los 29.653.568 parámetros ocupan unos 118 MB en fp16 y unos 59 MB en fp8; en fp32, unos 237 MB. No se han publicado estimaciones específicas de VRAM por configuración en la informacion disponible.
- GPU recomendadas: cualquier GPU consumer puede ejecutarlo con holgura (RTX 3060, RTX 4060, RTX 4090); también cabe en Apple Silicon y en CPUs x86 modernas por su tamano minimo. El autor demuestra ejecución en un móvil con 4 GB de RAM.
- Cabe en GPU consumer: si, en practicamente cualquier GPU de los ultimos 8-10 anos, dado su tamano de ~30M de parametros.
- Opciones de despliegue: Transformers (biblioteca declarada); los tags del repositorio incluyen text-generation-inference y endpoints_compatible, lo que indica compatibilidad con TGI y Hugging Face Inference Endpoints. Para despliegues locales más ligeros, llama.cpp, Ollama o vLLM son opciones plausibles por el formato Transformer estándar, aunque no aparecen explicitadas en la documentacion.
- Latencia y throughput estimados: 4,7 ms/prompt en batch 32 (procesamiento por lotes) según el benchmark sobre datos retenidos; en la demo móvil el autor reporta latencias inferiores a 50 ms por petición en un teléfono con 4 GB de RAM corriendo otras aplicaciones en segundo plano. No se ha publicado throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tarea principal | Disponibilidad |
|---|---|---|---|---|---|
| Sankar-2910/genz-translator | 29,7 M | 384 tokens | Apache 2.0 | Traduccion de jerga Gen-Z a ingles | Hugging Face (1.575 descargas, 5 likes) |
| Modelos de traduccion neuronal tipo Helsinki-NLP OPUS-MT | 50-300 M segun par de idiomas | 512 tokens aprox. | Apache 2.0 / CC-BY | Traduccion entre idiomas estandar | Hugging Face |
| T5-small | 60 M | 512 tokens | Apache 2.0 | Tareas multiples de texto | Hugging Face, Google |

No se han publicado resultados de benchmarks comparativos directos frente a modelos alternativos en la informacion disponible. Los datos de los modelos comparables (parametros, contexto, licencia) son referencias generales de la familia y no se han obtenido de la busqueda web de este modelo; el autor no reporta comparativas con ninguno de ellos.

## Limitaciones y advertencias
- El modelo está diseñado únicamente para traduccion de un solo turno de jerga a ingles; no es un asistente generalista y no debe usarse como tal.
- No debe emplearse para programación, razonamiento matemático, recuperación de conocimiento ni conversaciones con contexto largo.
- La ventana de contexto es de solo 384 tokens, insuficiente para documentos largos o hilos conversacionales extendidos.
- Limitaciones reconocidas por el autor: ortografia inusual, caracteres repetidos, texto mezclado con otros idiomas y URLs degradan la calidad; tampoco garantiza preservar todos los detalles del texto de entrada.
- No es fiable con jerga regional o expresiones rapidamente cambiantes; la cobertura de jerga es parcial y queda reflejada en la categoria "Slang" del benchmark (88% en v2 frente a 91% en v1).
- Riesgo de alucinacion: no se documenta en la model card ni hay evaluacion específica; dado que el modelo no está orientado a conocimiento, no conviene confiar en él para hechos.
- Exact-match bajo en el conjunto retenido (14,5%), lo que indica que las reescrituras rara vez coinciden literalmente con una referencia; el token F1 de 0,699 sugiere solapamiento lexical razonable pero no garantiza equivalencia semantica.
- La mejora de v2 en el benchmark artesanal (80,2% a 92,4%) no se traslada al conjunto retenido; conviene validar sobre datos propios antes de usarlo en produccion.
- Sesgos: no hay evaluacion de sesgos publicada.
- Licencia Apache 2.0 permite uso comercial con atribucion y avisos de cambios; no encesita permiso adicional, pero conviene revisar los terminos del dataset de origen Sankar-2910/genz-to-english.
- La validacion curada de v2 se hizo con solo 82 ejemplos, por lo que las cifras de perdida deben interpretarse con cautela.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento citado: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en video (referenciado en la model card): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper citado en los tags (LLaMA): arXiv:2302.13971 — https://arxiv.org/abs/2302.13971
