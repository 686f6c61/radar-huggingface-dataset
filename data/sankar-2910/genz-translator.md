# Sankar-2910/genz-translator

## Resumen

GenZ Translator es un modelo de lenguaje compacto de 29.653.568 parámetros desarrollado por el usuario Sankar-2910 y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito es muy específico: traducir jerga y abreviaturas de la generación Z (expresiones informales de internet) a inglés estándar, preservando el significado, la emoción y el contexto original. Se trata de un transformer decoder-only de estilo Llama con 7 capas, dimensión oculta de 448 y una ventana de contexto muy reducida de 384 tokens.

El modelo no pretende competir en capacidades generales: está diseñado para inferencia local en dispositivos con recursos limitados, incluidos móviles. Su tokenizer es un BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens, y los pesos se distribuyen en formato safetensors. La versión actual (v2) incorpora una etapa adicional de fine-tuning orientada a mejorar abreviaturas comunes y preguntas sobre el significado de expresiones.

Es relevante ahora por su enfoque en un nicho concreto (normalización de lenguaje informal) y por su huella mínima, que permite ejecutarlo en hardware consumer e incluso en teléfonos. No obstante, sus métricas de coincidencia exacta en el conjunto held-out son modestas (14,5%), lo que lo sitúa como una herramienta especializada y experimental más que como un traductor de producción generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Datos arquitectónicos adicionales: 7 capas, hidden size 448, 7 cabezas de atención, 7 KV heads, intermediate size 1.792, vocabulario de 8.000 tokens, tokenizer BPE a nivel de byte personalizado, `tie_word_embeddings=False` (embeddings de entrada y cabeza de salida separados).

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama, con 7 capas y una dimensión oculta de 448. Emplea 7 cabezas de atención y 7 KV heads (atención multi-cabeza estándar, sin GQA aparente dado que el número coincide). El tamaño intermedio es de 1.792 y el vocabulario personalizado de 8.000 tokens mediante BPE a nivel de byte. Los embeddings de entrada y los pesos de la cabeza de salida no están atados.

El entrenamiento parte de un fine-tuning sobre el dataset propio `Sankar-2910/genz-to-english`. La versión v2 introduce una etapa de fine-tuning continuado orientada a abreviaturas comunes y preguntas de significado, con una validación curada de 82 ejemplos que redujo la pérdida de validación combinada de 0,9301 a 0,3704. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. No se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Traducción de abreviaturas comunes de internet (WYD, tbh, omw, ty, np) a inglés estándar.
- Reescritura de mensajes informales a inglés conversacional natural.
- Interpretación de expresiones de la generación Z y respuestas a preguntas sobre su significado.
- Procesamiento de leyendas y mensajes cortos de redes sociales.
- Traducción de un solo turno (single-turn); no está diseñado para conversación multi-turno.
- No soporta tool calling ni function calling según la información disponible.
- No soporta razonamiento agéntico ni multi-step reasoning.
- Capacidad monolingüe: solo inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Normalización de mensajes en plataformas de moderación: el modelo puede reescribir comentarios con jerga a inglés estándar para que los sistemas de moderación y análisis de sentimiento los procesen con mayor fiabilidad, aprovechando su baja latencia (4,7 ms por prompt con batch de 32).
- Preprocesamiento para pipelines de NLP: convertir abreviaturas y slang en texto estándar antes de alimentar modelos mayores o sistemas de búsqueda, reduciendo el ruido léxico en los datos de entrada.
- Aplicaciones móviles de asistencia lingüística: su tamaño de ~30M de parámetros permite ejecución local en dispositivos con 4 GB de RAM, como demuestra el autor en su demo móvil con latencia inferior a 50 ms.
- Traducción de captions y mensajes en redes sociales: procesar textos cortos de plataformas como TikTok o Instagram y ofrecer una versión en inglés claro para audiencias no familiarizadas con la jerga.
- Herramientas educativas o de accesibilidad: ayudar a padres, profesores o hablantes no nativos a entender expresiones juveniles, incluyendo preguntas directas sobre el significado de un término.
- Experimentación con modelos compactos: servir como caso de estudio para investigadores que trabajan en fine-tuning de modelos pequeños para tareas de normalización de texto o dominio específico.
- Filtrado y enriquecimiento de datasets: normalizar corpus de redes sociales antes de usarlos en el entrenamiento de modelos mayores, aunque con la cautela de su baja coincidencia exacta.

## Benchmarks y rendimiento

Benchmark artesanal (pass rate por categoría, v1 frente a v2):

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
| Slang | 34 | 91% | 88% |
| **Total categorias puntuadas** | — | **80,2%** | **92,4%** |

Benchmark sobre dataset held-out:

| Metrica | v1 | Modelo actual |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Slang residual en salida | 0,0% | 0,1% |
| Salidas estilo definicion | 0,1% | 0,0% |
| Latencia, batch 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Perdida de validacion durante el fine-tuning v2:

| Metrica | Antes | Checkpoint seleccionado |
|---|---:|---:|
| Perdida validacion general | 0,5268 | 0,5241 |
| Perdida validacion curada | 1,3334 | 0,2168 |
| Perdida validacion combinada | 0,9301 | 0,3704 |

El propio autor advierte que el benchmark artesanal mide reglas específicas por categoría y no constituye una precisión de traducción universal. La coincidencia exacta estricta penaliza reformulaciones válidas, y el Token F1 no mide corrección semántica completa.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los ~30M de parámetros (aproximadamente 120 MB de pesos), con overhead adicional mínimo.
- GPU recomendadas: cualquier GPU moderna; funciona en CPU sin problema. El autor demuestra ejecución en un móvil con 4 GB de RAM.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) e incluso en dispositivos de gama baja.
- Opciones de despliegue: transformers (librería nativa), text-generation-inference (tag `text-generation-inference` presente), endpoints compatibles. No se confirma soporte de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: 4,7 ms por prompt con batch de 32 según el benchmark del autor; menos de 50 ms en la demo móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenZ Translator (este) | 29,65M | 384 | Traduccion slang→ingles | Apache 2.0 | Hugging Face |
| Modelos de traduccion genericos de ~30M | No disponible | No disponible | Traduccion general | Variable | No disponible |
| Modelos de normalizacion de texto especializados | No disponible | No disponible | Normalizacion | Variable | No disponible |

No se dispone en la información proporcionada de modelos comparables directos de la misma categoría (traducción especializada de jerga juvenil con tamaño similar). La comparativa con alternativas concretas queda como no disponible.

## Limitaciones y advertencias

- No es un asistente de propósito general: no sirve para conversación, código, matemáticas ni recuperación de conocimiento.
- Ventana de contexto muy limitada (384 tokens), inadecuada para conversaciones largas o documentos extensos.
- Coincidencia exacta baja en el conjunto held-out (14,5%), lo que indica que la formulación de salida varía respecto a las referencias; no debe evaluarse como traductor de alta fidelidad.
- Dificultades documentadas con ortografías inusuales, caracteres repetidos, texto mezclado de idiomas, URLs y preservación de todos los detalles de la entrada.
- Solo inglés: no traduce a otros idiomas ni maneja entradas multilingües de forma fiable.
- Riesgo de alucinación en la interpretación de expresiones poco comunes o de evolución rápida; la jerga regional o emergente puede no estar cubierta.
- La mejora de v2 es desigual: el benchmark artesanal sube de 80,2% a 92,4%, pero el held-out no muestra mejora en coincidencia exacta (incluso baja ligeramente de 15,2% a 14,5%).
- La validación curada de 82 ejemplos es pequeña; sus resultados deben interpretarse con cautela.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías de calidad para producción.
- No se documentan sesgos específicos, aunque al entrenarse con jerga de internet puede heredar sesgos presentes en ese tipo de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en vídeo (móvil): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia citado (LLaMA, arXiv:2302.13971): https://arxiv.org/abs/2302.13971
