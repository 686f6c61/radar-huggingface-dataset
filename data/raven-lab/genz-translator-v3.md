# Raven-Lab/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de lenguaje especializado en la traducción de jerga y abreviaturas propias de la generación Z (expresiones de internet, siglas como "WYD" o "tbh", etc.) a inglés estándar y natural. Lo desarrolla Raven-Lab y se distribuye bajo licencia Apache 2.0. Se trata de un modelo decoder-only de estilo Llama, muy compacto, con 29.653.568 parámetros totales, 7 capas, tamaño oculto de 448 y 7 cabezas de atención, entrenado desde cero o afinado para una única tarea: reescribir lenguaje informal preservando significado, emoción y contexto.

Su relevancia radica en su tamaño reducido (repo de 0,1 GB) y su vocabulario personalizado de 8.000 tokens mediante BPE a nivel de byte, lo que lo hace apto para inferencia local en dispositivos con recursos limitados, incluidos móviles. No es un asistente de propósito general: su ventana de contexto es de solo 384 tokens y está pensado para mensajes cortos de redes sociales.

La versión v3 se apoya en una etapa de fine-tuning continuado sobre la v2, con mejoras en abreviaturas comunes, preguntas sobre el significado de jerga y robustez general, según la benchmark artesanal del autor. No obstante, el propio autor advierte que las mejoras no se reflejan en exactitud sobre el conjunto de validación reservado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parámetros totales | 29.653.568 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos: 7 capas, hidden size 448, 7 cabezas de atención, 7 cabezas KV, intermediate size 1.792, vocabulario de 8.000 tokens con tokenizador BPE a nivel de byte personalizado, `tie_word_embeddings=False` (embeddings de entrada y cabeza de salida separados).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con una configuración muy reducida: 7 capas, dimensión oculta de 448 y 7 cabezas de atención con 7 cabezas KV (atención multi-cabeza estándar, sin GQA). Emplea embeddings de entrada y pesos de la cabeza de salida independientes, y un tokenizador BPE a nivel de byte propio con un vocabulario de 8.000 tokens, adaptado al registro informal.

El entrenamiento parte del dataset `Sankar-2910/genz-to-english` y se estructura en etapas: una base inicial (v1) y un fine-tuning continuado (v2) orientado a abreviaturas comunes y jerga contextual. La v3 representa la iteración actual sobre esa línea. El autor reporta pérdidas de validación durante el ajuste de v2: pérdida general de 0,5268 a 0,5241, pérdida curada de 1,3334 a 0,2168 y pérdida combinada de 0,9301 a 0,3704, sobre un conjunto curado de solo 82 ejemplos. No se detalla el volumen total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Traducción de abreviaturas de internet y jerga Gen Z a inglés estándar (por ejemplo, "WYD", "tbh", "omw", "ty", "np").
- Reescritura de mensajes informales preservando significado, emoción y actitud.
- Respuesta a preguntas sobre el significado de expresiones de jerga.
- Procesamiento de mensajes cortos y pies de foto de redes sociales.
- Traducción de párrafos breves dentro del límite de 384 tokens.
- Generación de texto de una sola interacción (single-turn); no está diseñado para conversación multi-turno.
- No soporta tool calling ni function calling de forma nativa.
- No soporta razonamiento multi-paso ni modo de razonamiento explícito (etiquetas think).
- Capacidad multilingüe limitada al inglés; no traduce a otros idiomas.
- No incluye visión, audio ni otras modalidades.

## Casos de uso

- Moderación y normalización de contenido en redes sociales: el modelo puede reescribir comentarios con jerga a inglés estándar para que los sistemas de moderación basados en palabras clave o clasificadores entrenados en lenguaje formal los procesen correctamente, gracias a su tokenizador adaptado al registro informal.
- Análisis de sentimiento y opinión en foros juveniles: al traducir expresiones como "no cap" o "lowkey" a su equivalente estándar, facilita que pipelines de NLP convencionales interpreten la polaridad sin reentrenamiento.
- Atención al cliente en canales informales: integrado como preprocesador, convierte mensajes de usuarios jóvenes en texto claro para agentes humanos o sistemas de ticketing, con latencia muy baja (4,7 ms por prompt en batch de 32 según el autor).
- Enriquecimiento de datasets para investigación lingüística: permite generar pares jerga-inglés estándar a gran escala para estudiar la evolución del lenguaje de internet, dado su reducido coste computacional.
- Aplicación móvil de traducción en tiempo real: su tamaño de ~30 M de parámetros y repo de 0,1 GB permiten ejecución local en dispositivos con 4 GB de RAM, como demuestra el autor en su demo, sin depender de la nube.
- Traducción asistida en herramientas de accesibilidad: ayuda a padres, educadores o lectores no nativos a comprender mensajes de adolescentes, reescribiéndolos en inglés conversacional estándar.
- Filtrado y etiquetado de contenido en plataformas comunitarias: clasificación previa de mensajes cortos antes de pasarlos a modelos mayores, reduciendo costes de inferencia en la nube.

## Benchmarks y rendimiento

Resultados reportados por el autor en la benchmark artesanal (pass rate por categoría):

| Categoría | Ejemplos | v1 | v3 (este modelo) |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82% | 100% |
| Abreviaturas contextuales | 16 | 88% | 94% |
| Preguntas de significado | 11 | 27% | 100% |
| Overflow | 1 | 100% | 100% |
| Párrafos | 5 | 100% | 100% |
| Passthrough | 8 | 75% | 75% |
| Polaridad | 10 | 90% | 90% |
| Preservación de significado | 7 | 57% | 71% |
| Robustez | 37 | 86% | 92% |
| Jerga | 34 | 91% | 88% |
| **Total categorías puntuadas** | — | **80,2%** | **92,4%** |

Resultados sobre el conjunto de validación reservado:

| Métrica | v1 | v3 |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Jerga residual en salida | 0,0% | 0,1% |
| Salidas tipo definición | 0,1% | 0,0% |
| Latencia, batch 32 | 4,1 ms/prompt | 4,7 ms/prompt |

El autor advierte que la benchmark artesanal mide el cumplimiento de reglas por categoría y no debe interpretarse como precisión universal de traducción; además, la mejora en la benchmark artesanal no se corresponde con una mejora en exact match sobre el conjunto reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (29,65 M de parámetros ≈ 120 MB de pesos), y aún menos en fp16 o cuantización de 8 bits.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060, GPUs integradas e incluso CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles con 4 GB de RAM, según la demo del autor.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`). No se confirma soporte oficial de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia: 4,7 ms por prompt con batch de 32 según el autor; en la demo móvil se reportan menos de 50 ms de latencia con otras aplicaciones en segundo plano.
- Throughput: no disponible de forma agregada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparables con otros modelos de traducción de jerga en la información proporcionada. A continuación se compara a nivel de especificaciones con alternativas genéricas de tamaño similar o tarea afín, usando solo datos conocidos:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| GenZ Translator v3 | 29,65 M | 384 | Traducción jerga→inglés | Apache 2.0 |
| Modelos decoder-only pequeños tipo GPT-2 small | ~124 M | 1.024 | Generación general | MIT (varía) |
| Modelos de traducción NMT tipo Marian | ~70-300 M | ~512 | Traducción entre idiomas | MIT/Apache (varía) |

No se han publicado comparaciones directas de rendimiento con estos modelos en la información disponible.

## Limitaciones y advertencias

- No es un asistente de propósito general: no sirve para conversación, código, matemáticas ni recuperación de conocimiento.
- Ventana de contexto muy corta (384 tokens), lo que impide conversaciones multi-turno o documentos largos.
- Solo inglés: no traduce a otros idiomas ni maneja texto mixto de forma fiable.
- Dificultades reconocidas por el autor con ortografías inusuales, caracteres repetidos, texto mezclado con otros idiomas, URLs y preservación de todos los detalles del input.
- Riesgo de alucinación y de pérdida de matices en expresiones regionales o de jerga en rápida evolución.
- La mejora reportada en la benchmark artesanal no se refleja en exact match sobre el conjunto reservado (14,5% frente a 15,2% de v1), lo que sugiere sobreajuste a las categorías evaluadas manualmente.
- El conjunto de validación curado tiene solo 82 ejemplos, por lo que las cifras de pérdida deben interpretarse con cautela.
- Sesgos: no se documentan sesgos específicos, pero al entrenarse sobre jerga de internet puede reproducir estereotipos presentes en ese registro.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre calidad en producción.
- Sin datos públicos sobre cuantizaciones soportadas ni integración con runtimes de inferencia alternativos a transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raven-Lab/genz-translator-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Repositorio del autor (v2): https://huggingface.co/Sankar-2910/genz-translator
- Demo en vídeo (v2): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia de la arquitectura Llama: https://arxiv.org/abs/2302.13971
