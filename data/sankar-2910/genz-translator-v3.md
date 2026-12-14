# Sankar-2910/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de lenguaje de tipo decoder-only, con arquitectura estilo Llama, desarrollado por el usuario Sankar-2910 y publicado en Hugging Face bajo licencia Apache 2.0. Con 29.653.568 parámetros (aproximadamente 29,65 millones), su propósito es muy concreto: traducir jerga y abreviaturas del inglés informal de la generación Z a un inglés estándar claro y natural, preservando el significado, la emoción y el contexto original. No es un asistente de propósito general, sino un traductor especializado de un solo turno.

El modelo emplea una arquitectura transformer decoder-only de 7 capas, con un tamaño oculto de 448, 7 cabezas de atención (con 7 cabezas KV, sin GQA), tamaño intermedio de 1.792 y una longitud de contexto de solo 384 tokens. Cuenta con un tokenizador BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens, y utiliza embeddings de entrada y pesos de la cabeza de salida separados (`tie_word_embeddings=False`). El repositorio ocupa 0,1 GB y los pesos se distribuyen en formato safetensors.

Su relevancia radica en su extrema ligereza: está pensado para inferencia local, incluso en dispositivos móviles, con latencias declaradas por el autor inferiores a 50 ms en un teléfono con 4 GB de RAM. La versión 3 se presenta como una evolución de la v2, que introdujo una etapa de fine-tuning continuado para mejorar la traducción de abreviaturas comunes y jerga contextual. El modelo acumula 615 descargas y 0 likes en el Hub, y su model card incluye benchmarks artesanales y de conjunto de validación que conviene interpretar con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parámetros totales | 29.653.568 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 7 |
| Tamaño oculto | 448 |
| Cabezas de atención | 7 |
| Cabezas KV | 7 |
| Tamaño intermedio | 1.792 |
| Vocabulario | 8.000 |
| Tokenizador | BPE a nivel de byte personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | Traducción de jerga en un solo turno |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama, deliberadamente compacto: 7 capas, dimensión oculta de 448, 7 cabezas de atención y 7 cabezas KV (atención multi-cabeza convencional, sin grouped-query attention), con una dimensión intermedia de 1.792. El vocabulario es de 8.000 tokens mediante un tokenizador BPE a nivel de byte personalizado, y los embeddings de entrada no están atados a los pesos de la cabeza de salida. La ventana de contexto es de 384 tokens, suficiente para mensajes cortos y leyendas de redes sociales, pero insuficiente para conversaciones largas o documentos.

El modelo parte de una base preentrenada (la model card referencia el paper arXiv:2302.13971, correspondiente a LLaMA) y se ha ajustado de forma supervisada sobre el dataset `Sankar-2910/genz-to-english`, propiedad del mismo autor. La versión 2 introdujo una etapa de fine-tuning continuado con un conjunto de validación curado de 82 ejemplos, orientada a mejorar abreviaturas comunes (WYD, tbh, omw, ty, np) y preguntas sobre el significado de expresiones. No se documentan detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se mencionan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Traducción de jerga y abreviaturas del inglés de la generación Z a inglés estándar, preservando significado, emoción y actitud.
- Interpretación de preguntas sobre el significado de expresiones concretas (categoría "meaning questions" del benchmark artesanal).
- Manejo de abreviaturas comunes de internet (WYD, tbh, omw, ty, np) y de abreviaturas contextuales.
- Procesamiento de mensajes cortos y leyendas de redes sociales, con salida terminada en token EOS en el 100 % de los casos evaluados.
- Capacidad limitada de "passthrough" (devolver la entrada sin cambios cuando ya es inglés estándar).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No tiene capacidades de visión, audio ni modo de razonamiento extendido (thinking).
- Multilingüe: no; solo inglés.

## Casos de uso

- Moderación y normalización de comentarios en redes sociales: el modelo puede recibir un comentario breve con jerga y devolver una versión en inglés estándar para que los sistemas de moderación o análisis de sentimiento lo procesen con mayor fiabilidad, gracias a su contexto de 384 tokens y a su baja latencia.
- Atención al cliente en canales informales: integrado como paso de preprocesado, traduce mensajes de usuarios jóvenes a inglés claro antes de que un agente o un clasificador los interprete, reduciendo errores de comprensión de abreviaturas como "omw" o "tbh".
- Enriquecimiento de datasets para investigación sociolingüística: permite normalizar corpus de mensajes informales a inglés estándar de forma masiva y local, sin depender de APIs externas, dado su tamaño de 0,1 GB y su licencia Apache 2.0.
- Aplicaciones móviles de traducción offline: con unos 30 millones de parámetros, cabe en dispositivos con 4 GB de RAM; el autor reporta latencias inferiores a 50 ms en un teléfono, lo que lo hace apto para traducción en tiempo real sin conexión.
- Preprocesado en pipelines de análisis de opinión: normalizar reseñas y tuits con jerga antes de pasarlos a un modelo de clasificación o a un sistema de extracción de entidades, mejorando la cobertura léxica.
- Educación y aprendizaje de inglés informal: el modelo puede explicar el significado de expresiones de la generación Z y ofrecer su equivalente estándar, útil en herramientas de aprendizaje de idiomas o glosarios interactivos.
- Filtrado y etiquetado de contenido generado por usuarios: detectar y reescribir mensajes con jerga ofensiva o ambigua para su revisión humana, aprovechando que el modelo elimina prácticamente toda la jerga en la salida (0,1 % de jerga residual según la evaluación del autor).

## Benchmarks y rendimiento

Benchmark artesanal (pass rate por categoría, según la model card):

| Categoría | Ejemplos | v1 | v3 (this model) |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82 % | 100 % |
| Abreviaturas contextuales | 16 | 88 % | 94 % |
| Preguntas de significado | 11 | 27 % | 100 % |
| Overflow | 1 | 100 % | 100 % |
| Párrafos | 5 | 100 % | 100 % |
| Passthrough | 8 | 75 % | 75 % |
| Polaridad | 10 | 90 % | 90 % |
| Preservación de significado | 7 | 57 % | 71 % |
| Robustez | 37 | 86 % | 92 % |
| Jerga | 34 | 91 % | 88 % |
| **Total categorías puntuadas** | — | **80,2 %** | **92,4 %** |

Benchmark sobre conjunto de validación reservado (held-out):

| Métrica | v1 | v3 (this model) |
|---|---:|---:|
| Exact match | 15,2 % | 14,5 % |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100 % | 100 % |
| Jerga residual en la salida | 0,0 % | 0,1 % |
| Salidas en estilo definición | 0,1 % | 0,0 % |
| Latencia, batch size 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Pérdida de validación durante el fine-tuning de la v2:

| Métrica de validación | Antes del fine-tuning | Checkpoint seleccionado |
|---|---:|---:|
| Pérdida de validación general | 0,5268 | 0,5241 |
| Pérdida de validación curada | 1,3334 | 0,2168 |
| Pérdida de validación combinada | 0,9301 | 0,3704 |

El autor advierte explícitamente de que el benchmark artesanal mide reglas de evaluación por categoría y no debe interpretarse como una precisión universal de traducción; además, el exact match del conjunto reservado no mejora respecto a la v1. No se han publicado resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (29,65 M de parámetros equivalen a unos 119 MB en fp32, unos 59 MB en fp16 y unos 30 MB en int8), más el overhead del runtime. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en RTX 4090, RTX 3060, GTX 1650 e incluso en GPUs integradas. También es viable en CPU.
- Cabe en GPU consumer: sí, en todas las gamas actuales e incluso en dispositivos móviles con 4 GB de RAM, según el autor.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (el repo incluye la etiqueta `text-generation-inference` y `endpoints_compatible`), y previsiblemente llama.cpp u Ollama si se generan pesos GGUF, aunque no se documenta que existan conversiones oficiales.
- Latencia y throughput: 4,7 ms por prompt con batch size 32 según la evaluación del autor; menos de 50 ms de latencia en un móvil con 4 GB de RAM ejecutando otras aplicaciones en segundo plano.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| GenZ Translator v3 (Sankar-2910) | 29,65 M | 384 | Traducción de jerga gen Z | Apache 2.0 | Hugging Face |
| Modelos de traducción especializados de tamaño similar | No disponible | No disponible | Traducción | No disponible | No disponible |
| LLaMA (referencia del paper citado) | 7 B / 13 B / 33 B / 65 B | 2.048 | Lenguaje general | Licencia LLaMA original | No disponible en el Hub para descarga directa |

No se dispone de información sobre modelos directamente comparables en la misma categoría (traducción de jerga con menos de 50 M de parámetros) en la documentación proporcionada. La comparación con LLaMA es solo arquitectónica, ya que el modelo cita el paper de LLaMA como referencia de diseño, pero no comparte escala ni propósito.

## Limitaciones y advertencias

- No es un asistente de propósito general: no está diseñado para conversación abierta, código, razonamiento matemático ni recuperación de conocimiento.
- Contexto muy limitado: 384 tokens, insuficiente para conversaciones multi-turno o documentos largos.
- Solo inglés: no soporta otros idiomas, y el texto mixto entre idiomas está entre sus limitaciones declaradas.
- Dificultades conocidas con ortografías inusuales, caracteres repetidos, URLs y preservación de todos los detalles de la entrada.
- El exact match en el conjunto reservado es bajo (14,5 %) y no mejora respecto a la v1 (15,2 %); el token F1 se mantiene prácticamente igual (0,699 frente a 0,701). Las mejoras del benchmark artesanal no se trasladan de forma uniforme.
- El conjunto de validación curado tiene solo 82 ejemplos, por lo que las cifras de pérdida deben interpretarse con cautela.
- Riesgo de alucinación en preguntas de significado o en expresiones poco frecuentes o de evolución rápida; el autor reconoce que no traduce de forma fiable toda la jerga regional.
- Licencia Apache 2.0: permite uso comercial y modificación, pero conviene verificar las obligaciones de atribución y la ausencia de garantías.
- El modelo acumula muy poca adopción en el Hub (0 likes, 615 descargas) y no hay evidencia de validación independiente de sus resultados.
- La model card mezcla referencias a v1, v2 y v3, lo que puede generar confusión sobre qué cifras corresponden exactamente a esta versión.

## Enlaces

- Hugging Face: https://huggingface.co/Sankar-2910/genz-translator-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Paper de referencia de la arquitectura (LLaMA): https://arxiv.org/abs/2302.13971
- Demo en vídeo (v2, alojada en el repo del autor): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
