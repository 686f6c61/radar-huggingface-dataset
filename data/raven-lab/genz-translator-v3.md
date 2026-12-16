# Raven-Lab/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de traduccion especializado, desarrollado por Raven-Lab, que convierte jerga y abreviaturas de la generacion Z en ingles estandar claro y natural. Se trata de un transformer decoder-only de estilo Llama, muy compacto, con 29.653.568 parametros, 7 capas, tamano oculto de 448 y una ventana de contexto de 384 tokens. Su tokenizer es un BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens.

El modelo resuelve un problema muy concreto: interpretar lenguaje informal de internet (abreviaturas como WYD, tbh, omw, ty o np, y expresiones coloquiales) y reescribirlo en ingles conversacional estandar, preservando el significado, la emocion y la actitud original. No es un asistente de proposito general, sino un traductor de un solo turno afinado para esta tarea.

Su relevancia radica en su huella minima: el repositorio ocupa unos 0,1 GB y el modelo esta pensado para inferencia local, incluso en dispositivos moviles. La licencia Apache 2.0 facilita su integracion en productos y pipelines sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otras especificaciones aportadas por el autor: 7 capas, tamano oculto 448, 7 cabezas de atencion, 7 cabezas KV, tamano intermedio 1.792, vocabulario de 8.000 tokens, tokenizer BPE a nivel de byte personalizado, framework PyTorch/Transformers, `tie_word_embeddings=False` (embeddings de entrada y cabeza de salida separados) y tarea prevista de traduccion de jerga en un solo turno.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo Llama con 7 capas, 7 cabezas de atencion y 7 cabezas KV (atencion multi-cabeza completa, sin GQA), dimension oculta de 448 y dimension intermedia de 1.792. Emplea un tokenizer BPE a nivel de byte personalizado con vocabulario de 8.000 tokens, y no comparte pesos entre los embeddings de entrada y la cabeza de salida. La ventana de contexto es de 384 tokens, adecuada para mensajes cortos y publicaciones de redes sociales.

El modelo se ha afinado sobre el dataset `Sankar-2910/genz-to-english`. La version 2 introdujo una etapa de fine-tuning continuado orientada a mejorar abreviaturas comunes y jerga contextual; la version 3 mantiene la misma arquitectura y sigue la misma linea de trabajo. Durante el ajuste de la v2 se registraron perdidas de validacion: la perdida general paso de 0,5268 a 0,5241, la perdida del conjunto curado paso de 1,3334 a 0,2168 y la perdida combinada (media aritmetica de ambas) paso de 0,9301 a 0,3704. El conjunto de validacion curado contenia 82 ejemplos, por lo que ese resultado debe interpretarse con cautela. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Traduccion de jerga y abreviaturas de la generacion Z a ingles estandar: maneja abreviaturas comunes como WYD, tbh, omw, ty y np, y expresiones coloquiales contextuales.
- Respuesta a preguntas sobre el significado de expresiones de jerga.
- Reescritura de mensajes informales en ingles conversacional estandar, preservando significado, emocion, actitud y contexto.
- Procesamiento de mensajes cortos y publicaciones de redes sociales dentro de la ventana de 384 tokens.
- Traduccion de un solo turno (single-turn): no esta disenado para conversaciones multi-turno.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas: solo ingles.
- No dispone de modo de razonamiento (thinking mode), vision ni audio.

## Casos de uso

- Moderacion y normalizacion de contenido en redes sociales: el modelo puede reescribir comentarios y captions con jerga a ingles estandar antes de pasarlos a un sistema de moderacion o analisis de sentimiento, gracias a su contexto de 384 tokens y su baja latencia (4,7 ms por prompt con batch de 32).
- Atencion al cliente en canales digitales: permite interpretar mensajes informales de usuarios jovenes (por ejemplo, "omw" o "tbh idk") y convertirlos en texto estandar para que un sistema posterior los procese o los registre en un ticket.
- Analitica de opinion en redes: normalizar publicaciones con abreviaturas y jerga antes de alimentar un pipeline de analisis de sentimiento o extraccion de temas, evitando que el lexico informal degrade los modelos de NLP posteriores.
- Inferencia en dispositivos moviles y edge: con unos 30 millones de parametros y un repositorio de 0,1 GB, el modelo cabe en moviles y dispositivos con RAM limitada; la demo del autor muestra latencia inferior a 50 ms en un movil con 4 GB de RAM ejecutando otras aplicaciones en segundo plano.
- Traduccion asistida en interfaces de chat o apps de mensajeria: integrado como capa de preprocesado o postprocesado para mostrar a usuarios no familiarizados con la jerga una version clara de los mensajes recibidos.
- Investigacion y experimentacion con modelos compactos: sirve como banco de pruebas para estudiar fine-tuning de transformers pequenos en tareas de traduccion especializada, con un coste computacional muy bajo.
- Normalizacion de datasets: limpiar corpus de redes sociales con jerga antes de usarlos en entrenamiento o evaluacion de otros modelos, reduciendo el ruido lexico.

## Benchmarks y rendimiento

El autor publica dos evaluaciones: un benchmark artesanal por categorias y un benchmark sobre un dataset reservado (held-out).

Benchmark artesanal (v1 frente a v2; el modelo actual es v3 y no se aportan cifras propias de v3):

| Categoria | Ejemplos | v1 pass rate | v2 pass rate |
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

El propio autor advierte de que estas cifras miden si las salidas cumplen reglas de evaluacion especificas por categoria y no deben interpretarse como una precision universal de traduccion.

Benchmark sobre dataset reservado (held-out):

| Metrica | v1 | este modelo |
|---|---:|---:|
| Exact match | 15,2% | 14,5% |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100% | 100% |
| Jerga restante en la salida | 0,0% | 0,1% |
| Salidas en estilo definicion | 0,1% | 0,0% |
| Latencia, batch size 32 | 4,1 ms/prompt | 4,7 ms/prompt |

El exact match es estricto: una traduccion valida puede marcarse como incorrecta si su redaccion difiere de la referencia. El autor senala que la mejora del benchmark artesanal no se corresponde con una mejora en exact match sobre el dataset reservado.

Perdidas de validacion durante el fine-tuning de la v2:

| Metrica de validacion | Antes del fine-tuning | Checkpoint seleccionado |
|---|---:|---:|
| Perdida general | 0,5268 | 0,5241 |
| Perdida curada | 1,3334 | 0,2168 |
| Perdida combinada | 0,9301 | 0,3704 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 29,65 millones de parametros en precision completa (fp32) los pesos ocupan aproximadamente 118 MB; en fp16/bf16 unos 59 MB. La VRAM total necesaria sera ligeramente superior por el estado de inferencia y el contexto.
- GPU recomendadas: no se especifican. Por tamano, el modelo puede ejecutarse en cualquier GPU moderna, incluidas GPU de consumo como RTX 3060, RTX 4060 o superiores, y tambien en CPU.
- Cabe en GPU de consumo: si, con amplio margen, en cualquier GPU con mas de 1 GB de VRAM; tambien en dispositivos moviles segun la demo del autor (4 GB de RAM compartida con otras apps).
- Opciones de despliegue: Transformers (libreria declarada), text-generation-inference y endpoints compatibles (segun los tags del Hub). No se mencionan GGUF, llama.cpp, Ollama ni vLLM.
- Latencia y throughput: 4,7 ms por prompt con batch size 32 segun la evaluacion del autor; en la demo movil se reporta latencia inferior a 50 ms.

## Comparativa con modelos similares

No se han publicado comparativas frente a otros modelos en la informacion disponible. Como referencia estructural, el modelo pertenece a la categoria de transformers decoder-only compactos de ~30 millones de parametros y contexto corto (384 tokens), una franja en la que no se han aportado alternativas comparables en la documentacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| GenZ Translator v3 | 29,65 M | 384 tokens | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un asistente de proposito general: no esta disenado para conversacion general, razonamiento matematico, generacion de codigo ni recuperacion de conocimiento.
- Contexto muy limitado (384 tokens): no admite conversaciones multi-turno ni documentos largos.
- Solo ingles: no traduce entre otros idiomas.
- Dificultades reconocidas por el autor con ortografias inusuales, caracteres repetidos, texto mezclado de varios idiomas, URLs y con la preservacion de todos los detalles del texto de entrada.
- La cobertura de jerga regional o de evolucion rapida no es fiable; el vocabulario de jerga cambia constantemente.
- Riesgo de alucinacion en preguntas de significado: aunque el benchmark artesanal muestra mejoras, el exact match sobre el dataset reservado es bajo (14,5%), lo que indica que la redaccion de las salidas puede diferir de las referencias.
- El benchmark artesanal es pequeno (algunas categorias tienen entre 1 y 16 ejemplos) y las cifras no equivalen a precision universal de traduccion; el conjunto curado de validacion tiene solo 82 ejemplos.
- Las mejoras de la v2 no se trasladaron a una mejora en exact match sobre el dataset reservado (15,2% en v1 frente a 14,5% en este modelo).
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion con atribucion y sin garantias.
- Para produccion: validar el comportamiento con la jerga concreta del dominio objetivo, ya que la evaluacion disponible es limitada y mayoritariamente artesanal.

## Enlaces

- Hugging Face: https://huggingface.co/Raven-Lab/genz-translator-v3
- Repositorio citado en la model card: https://huggingface.co/Sankar-2910/genz-translator
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en video (v2): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia (Llama, arXiv:2302.13971): https://arxiv.org/abs/2302.13971
