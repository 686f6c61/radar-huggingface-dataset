# Sankar-2910/genz-translator

## Resumen

GenZ Translator es un modelo de lenguaje compacto de 29.653.568 parámetros, desarrollado por el usuario Sankar-2910 y publicado en Hugging Face, especializado en una tarea muy concreta: traducir jerga y abreviaturas de la generación Z (slang de internet en inglés) a inglés estándar natural, preservando el significado, la emoción y el contexto original. Emplea una arquitectura Transformer decoder-only de estilo Llama con 7 capas, tamaño oculto de 448, 7 cabezas de atención y un vocabulario personalizado de 8.000 tokens mediante un tokenizador BPE a nivel de byte.

Su relevancia radica en su tamaño reducido (aproximadamente 30 millones de parámetros, con un repositorio de 3,4 GB) y su enfoque en inferencia local: la model card incluye una demostración en un dispositivo móvil con 4 GB de RAM y latencia inferior a 50 ms. La versión actual (v2) incorpora una etapa de ajuste fino continuado orientada a mejorar la traducción de abreviaturas comunes (`WYD`, `tbh`, `omw`, `ty`, `np`) y a responder preguntas sobre el significado de expresiones de jerga. Está publicado bajo licencia Apache 2.0 y solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Especificaciones adicionales declaradas en la model card: 7 capas, tamaño oculto de 448, 7 cabezas de atención, 7 cabezas KV, tamaño intermedio de 1.792, vocabulario de 8.000 tokens, tokenizador BPE a nivel de byte personalizado, framework PyTorch/Transformers y pesos de embeddings de entrada y de la cabeza de salida no compartidos (`tie_word_embeddings=False`). Tarea prevista: traducción de jerga en un solo turno.

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only de estilo Llama, con 7 capas, dimensión oculta de 448, 7 cabezas de atención (sin atención agrupada por consultas, ya que las cabezas KV son también 7) y dimensión intermedia de 1.792. Utiliza un tokenizador BPE a nivel de byte propio con un vocabulario de 8.000 tokens, adaptado al registro informal del slang. La ventana de contexto es de 384 tokens, coherente con su uso previsto para mensajes y subtítulos cortos de redes sociales.

El ajuste se realizó sobre el conjunto de datos `Sankar-2910/genz-to-english`. La versión v2 añade una etapa de ajuste fino continuado que redujo la pérdida de validación combinada de 0,9301 a 0,3704 (pérdida de validación general de 0,5268 a 0,5241 y pérdida en el conjunto curado de 1,3334 a 0,2168, con 82 ejemplos en ese conjunto curado). No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Traducción de abreviaturas comunes de internet al inglés estándar (`WYD`, `tbh`, `omw`, `ty`, `np`, entre otras).
- Reescritura de mensajes informales a inglés conversacional estándar conservando significado, emoción y actitud.
- Interpretación de expresiones de jerga de la generación Z, incluyendo respuestas a preguntas sobre qué significa una expresión.
- Procesamiento de subtítulos y mensajes cortos de redes sociales dentro de la ventana de 384 tokens.
- Traducción de párrafos cortos y manejo de entradas que no requieren traducción (passthrough).
- Generación de salidas terminadas en token EOS (100 % en la evaluación con conjunto retenido).
- No soporta tool calling ni function calling (no disponible en la información).
- No está diseñado para conversación general, razonamiento matemático, generación de código, recuperación de conocimiento ni conversaciones de contexto largo.

## Casos de uso

- Moderación y etiquetado de contenido en redes sociales: el modelo traduce comentarios y subtítulos escritos en jerga a inglés estándar para que los sistemas de moderación y clasificación posteriores puedan analizarlos con modelos de NLP convencionales, aprovechando su contexto de 384 tokens suficiente para mensajes individuales.
- Análisis de sentimiento y escucha social: al normalizar expresiones informales a inglés estándar, se facilita alimentar pipelines de análisis de opinión con texto limpio, manteniendo la polaridad (categoría "Polarity" evaluada al 90 % en el benchmark artesanal).
- Atención al cliente en canales de mensajería: permite interpretar mensajes de usuarios jóvenes escritos con abreviaturas y reformularlos para agentes humanos o sistemas de tickets, con latencia declarada inferior a 50 ms en un móvil con 4 GB de RAM.
- Preprocesado en pipelines de traducción multilingüe: como paso previo a un traductor automático, convierte jerga inglesa en inglés estándar para reducir errores de traducción a otros idiomas.
- Herramientas educativas y de comprensión lingüística: responde preguntas del tipo "¿qué significa X?" sobre expresiones de jerga, con una tasa de acierto del 100 % en la categoría "Meaning questions" del benchmark artesanal de v2.
- Inferencia local en dispositivos con recursos limitados: su tamaño de ~30 millones de parámetros y formato safetensors permiten ejecutarlo en móviles o equipos sin GPU dedicada, como demuestra la demo incluida en la model card.
- Normalización de datasets para entrenamiento: limpiar corpus de redes sociales convirtiendo jerga a inglés estándar antes de usarlos en el entrenamiento de otros modelos.

## Benchmarks y rendimiento

La model card publica dos evaluaciones: un benchmark artesanal por categorías y un benchmark sobre conjunto de datos retenido.

Benchmark artesanal (tasa de aprobación por categoría, v1 frente a v2):

| Categoria | Ejemplos | v1 | v2 |
|---|---:|---:|---:|
| Abbreviations | 39 | 82 % | 100 % |
| Contextual abbreviations | 16 | 88 % | 94 % |
| Meaning questions | 11 | 27 % | 100 % |
| Overflow | 1 | 100 % | 100 % |
| Paragraphs | 5 | 100 % | 100 % |
| Passthrough | 8 | 75 % | 75 % |
| Polarity | 10 | 90 % | 90 % |
| Meaning preservation | 7 | 57 % | 71 % |
| Robustness | 37 | 86 % | 92 % |
| Slang | 34 | 91 % | 88 % |
| **Total categorías puntuadas** | — | **80,2 %** | **92,4 %** |

Benchmark sobre conjunto retenido:

| Metrica | v1 | Este modelo (v2) |
|---|---:|---:|
| Exact match | 15,2 % | 14,5 % |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100 % | 100 % |
| Jerga residual en la salida | 0,0 % | 0,1 % |
| Salidas en estilo definición | 0,1 % | 0,0 % |
| Latencia, batch size 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Pérdida de validación durante el ajuste fino de v2:

| Metrica de validacion | Antes del ajuste | Checkpoint seleccionado |
|---|---:|---:|
| Pérdida de validación general | 0,5268 | 0,5241 |
| Pérdida de validación curada | 1,3334 | 0,2168 |
| Pérdida de validación combinada | 0,9301 | 0,3704 |

El autor advierte que el benchmark artesanal mide el cumplimiento de reglas específicas por categoría y no debe interpretarse como una precisión universal de traducción. Asimismo, señala que la mejora de v2 en el benchmark artesanal no se corresponde con una mejora en exact-match sobre el conjunto retenido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~30 millones de parámetros en fp32 (unos 118 MB de pesos) el modelo cabe holgadamente en cualquier GPU consumer, e incluso en CPU o móvil.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es sobrada; el modelo está pensado para ejecutarse en dispositivos de gama baja.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales y también en dispositivos móviles con 4 GB de RAM, según la demostración de la model card.
- Opciones de despliegue: Transformers (librería declarada), text-generation-inference y endpoints compatibles (según los tags del Hub). No se mencionan GGUF, llama.cpp ni Ollama en la información disponible.
- Latencia y throughput: 4,7 ms/prompt con batch size 32 en el benchmark del autor; menos de 50 ms de latencia en la demo móvil con 4 GB de RAM ejecutando otras aplicaciones en segundo plano.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con modelos alternativos de la misma categoría (traducción de jerga o modelos de ~30 millones de parámetros). Los únicos datos comparativos disponibles son internos: la comparación entre la versión v1 y v2 del propio modelo, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- No está diseñado para conversación general, razonamiento matemático, generación de código, recuperación de conocimiento ni conversaciones de contexto largo.
- Ventana de contexto muy corta (384 tokens): no admite entradas largas ni diálogos multi-turno.
- Limitaciones declaradas por el autor: ortografías inusuales, caracteres repetidos, texto mezclado de varios idiomas, URL y preservación de todos los detalles de la entrada.
- No cubre de forma fiable jerga regional ni expresiones que evolucionan rápidamente.
- Riesgo de alucinación: no se documenta explícitamente, pero el modelo no está orientado a recuperación de conocimiento y la categoría "Meaning preservation" obtuvo un 71 % en el benchmark artesanal, lo que indica pérdida de matices en algunos casos.
- La evaluación sobre conjunto retenido muestra un exact-match bajo (14,5 %) y un token F1 de 0,699; la mejora de v2 respecto a v1 no se traslada a esa métrica.
- La evaluación curada se basa en solo 82 ejemplos, por lo que sus cifras deben interpretarse con cautela.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Solo soporta inglés; no hay capacidades multilingües declaradas.

## Enlaces

- Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Paper de referencia de la arquitectura Llama (arxiv:2302.13971): https://arxiv.org/abs/2302.13971
- Demo en vídeo incluida en el repositorio: https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
