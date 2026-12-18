# Sankar-2910/genz-translator

## Resumen

GenZ Translator es un modelo de lenguaje compacto de aproximadamente 29,6 millones de parámetros, desarrollado por el usuario Sankar-2910 y publicado en Hugging Face bajo licencia Apache 2.0. Su tarea es especializada: traducir jerga y abreviaturas propias de la generación Z (por ejemplo, `WYD`, `tbh`, `omw`, `ty`, `np`) a inglés estándar conversacional, preservando el significado, la emoción, la actitud y el contexto original. Se trata de un transformer decoder-only de estilo Llama, con 7 capas, tamaño oculto de 448 y una ventana de contexto de 384 tokens.

El modelo está pensado para inferencia local en dispositivos con recursos limitados: su tamaño reducido permite ejecutarlo en un móvil con 4 GB de RAM, y el autor reporta latencias inferiores a 50 ms en ese escenario. La versión actual (v2) incorpora una etapa de ajuste fino continuado orientada a mejorar la traducción de abreviaturas frecuentes y de preguntas sobre el significado de expresiones. Es relevante ahora porque cubre un nicho concreto —normalización de texto informal para moderación, análisis o accesibilidad— sin los costes de un modelo generalista, aunque no debe confundirse con un asistente de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 7 |
| Tamano oculto | 448 |
| Cabezas de atencion | 7 |
| Cabezas KV | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 |
| Tokenizador | Byte-Level BPE personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | Traduccion de jerga en un solo turno |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de un transformer decoder-only de estilo Llama, con 7 capas, dimensión oculta de 448, 7 cabezas de atención (también 7 cabezas KV, es decir, sin compresión GQA) y dimensión intermedia de 1.792. Usa embeddings de entrada y pesos de la cabeza de salida separados (`tie_word_embeddings=False`) y un tokenizador Byte-Level BPE propio con un vocabulario de 8.000 entradas. La ventana de contexto es muy corta, de 384 tokens, coherente con su uso previsto sobre mensajes y pies de foto breves.

El entrenamiento parte de un modelo base de estilo Llama y se ajusta sobre el dataset `Sankar-2910/genz-to-english`. La versión v2 añade una etapa de ajuste fino continuado cuyo efecto se documenta en la pérdida de validación: la pérdida general pasa de 0,5268 a 0,5241, mientras que la pérdida del conjunto curado desciende de 1,3334 a 0,2168, y la combinada (media aritmética de ambas) baja de 0,9301 a 0,3704. El autor advierte que el conjunto de validación curado solo contiene 82 ejemplos, por lo que esa mejora debe interpretarse con cautela. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Traducción de abreviaturas y jerga de internet al inglés estándar en un solo turno.
- Reescritura de mensajes informales preservando significado, polaridad y actitud.
- Respuesta a preguntas sobre el significado de expresiones concretas (por ejemplo, "¿qué significa X?").
- Procesamiento de pies de foto y mensajes breves de redes sociales.
- Generación de texto básica en inglés dentro de su dominio especializado.
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües limitadas al inglés; no se documenta soporte de otros idiomas.
- No dispone de modo de razonamiento, visión ni audio.

## Casos de uso

- Moderación de contenido en redes sociales: el modelo normaliza mensajes con jerga a inglés estándar antes de pasarlos a un clasificador de toxicidad o a un sistema de revisión, lo que reduce falsos negativos causados por abreviaturas opacas.
- Análisis de sentimiento sobre comentarios juveniles: al reescribir la jerga a texto estándar, los pipelines de análisis léxico o los modelos de sentimiento entrenados en inglés convencional obtienen entradas más limpias y comparables.
- Accesibilidad y traducción para audiencias no familiarizadas: plataformas educativas o medios pueden mostrar una versión en inglés claro de capturas y comentarios virales, aprovechando la ventana de 384 tokens suficiente para mensajes cortos.
- Soporte al cliente en canales informales: preprocesado de mensajes recibidos en chats y formularios para que un sistema posterior de atención al cliente entienda la intención sin depender de un LLM grande.
- Etiquetado y curación de datasets: generación automática de glosas en inglés estándar para corpus de jerga, acelerando la creación de conjuntos de entrenamiento para modelos mayores.
- Inferencia en el borde y aplicaciones móviles: con unos 30 millones de parámetros y latencias por debajo de 50 ms en un móvil con 4 GB de RAM, es viable integrarlo en aplicaciones nativas para traducción en tiempo real de mensajes.
- Experimentación docente con modelos compactos: sirve como ejemplo reproducible de ajuste fino de un transformer pequeño con tokenizador propio y evaluación por categorías.

## Benchmarks y rendimiento

Benchmark artesanal (tasas de aprobación por categoría, v1 frente a v2):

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
| Total categorias puntuadas | — | 80,2% | 92,4% |

Benchmark sobre dataset reservado (held-out):

| Metrica | v1 | v2 |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Jerga residual en la salida | 0,0% | 0,1% |
| Salidas en estilo definicion | 0,1% | 0,0% |
| Latencia, batch 32 | 4,1 ms/prompt | 4,7 ms/prompt |

El autor advierte que el benchmark artesanal mide reglas específicas por categoría y no debe leerse como una precisión universal de traducción; además, el exact match del conjunto reservado no mejora con la v2, por lo que la ganancia observada se concentra en el benchmark artesanal y en la pérdida del conjunto curado.

## Requisitos de hardware

- VRAM estimada: inferior a 200 MB en fp32 para los pesos (29,6 M de parámetros), y del orden de decenas de MB en fp16 o int8; el repositorio ocupa 3,4 GB por artefactos adicionales, no por los pesos del modelo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; también funciona en CPU y en móviles con 4 GB de RAM, según el autor.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con más de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub). No se documentan conversiones oficiales a GGUF ni a Ollama.
- Latencia y throughput: 4,1 ms/prompt (v1) y 4,7 ms/prompt (v2) con batch de 32; en el demo móvil el autor reporta menos de 50 ms de latencia con 4 GB de RAM y otras aplicaciones en segundo plano.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GenZ Translator (este) | 29,6 M | 384 tokens | Traduccion de jerga Gen Z a ingles | Apache 2.0 | Hugging Face |
| Modelos de traduccion NMT clasicos (p. ej. MarianMT) | 70-300 M | 512 tokens | Traduccion generica entre idiomas | MIT / Apache 2.0 | Hugging Face |
| LLMs pequenos generalistas (p. ej. Qwen2.5-0.5B, SmolLM2-135M) | 135-500 M | 2K-32K tokens | Proposito general, chat | Apache 2.0 / otras | Hugging Face |

La ventaja diferencial del modelo es su especialización en jerga y su huella mínima; frente a los NMT clásicos no cubre pares de idiomas, y frente a los LLM pequeños generalistas sacrifica contexto, razonamiento y conocimiento general a cambio de precisión en una tarea muy acotada. No se han publicado comparativas directas con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre jerga de internet puede heredar sesgos de ese corpus.
- Riesgo de alucinación: bajo para su tarea, pero el modelo puede generar traducciones plausibles que alteren matices; la preservación de significado obtuvo solo un 71% en el benchmark artesanal.
- Limitaciones de contexto: ventana de 384 tokens, insuficiente para conversaciones largas o documentos; el autor lo desaconseja explícitamente para conversación multi-turno.
- Limitaciones de idioma: solo inglés; no maneja mezcla de idiomas ni jerga regional en evolución rápida.
- Limitaciones de robustez: falla con ortografías inusuales, caracteres repetidos, URLs y textos mixtos, y no garantiza preservar todos los detalles de la entrada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no debe presentarse como asistente generalista.
- Caveat de producción: el exact match en el conjunto reservado (14,5%) es bajo, y la mejora de la v2 no se traslada a esa métrica; conviene validar sobre datos propios antes de desplegarlo.
- No está diseñado para programación, matemáticas, recuperación de conocimiento ni razonamiento complejo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en vídeo (incluido en el repositorio): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia citado en los tags (Llama): https://arxiv.org/abs/2302.13971
