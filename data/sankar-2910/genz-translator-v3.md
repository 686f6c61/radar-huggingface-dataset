# Sankar-2910/genz-translator-v3

## Resumen

GenZ Translator v3 es un modelo de lenguaje de tipo decoder-only con arquitectura estilo Llama, desarrollado por Sankar-2910 y especializado en una tarea concreta: traducir jerga y abreviaturas de la generacion Z a ingles estandar. Con 29.653.568 parametros, 7 capas, tamano oculto de 448 y una ventana de contexto de 384 tokens, es un modelo compacto pensado para inferencia local en dispositivos con recursos limitados.

El modelo parte de una base tipo Llama y ha sido ajustado sobre el dataset propio `Sankar-2910/genz-to-english`. Incluye un tokenizador BPE a nivel de byte personalizado con un vocabulario de 8.000 tokens, y utiliza pesos separados para embeddings de entrada y cabeza de salida (`tie_word_embeddings=False`). Su proposito no es ser un asistente generalista, sino un traductor especializado de mensajes informales de redes sociales.

Su relevancia radica en el nicho: demuestra que un modelo de menos de 30 millones de parametros puede resolver una tarea de normalizacion linguistica con latencias muy bajas (del orden de milisegundos por prompt en lotes de 32), lo que lo hace adecuado para integrarse en aplicaciones moviles o pipelines de preprocesado de texto informal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama |
| Parametros totales | 29.653.568 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Capas | 7 |
| Tamano oculto | 448 |
| Cabezas de atencion | 7 |
| Cabezas KV | 7 |
| Tamano intermedio | 1.792 |
| Vocabulario | 8.000 tokens |
| Tokenizador | BPE a nivel de byte personalizado |
| Framework | PyTorch / Transformers |
| Tarea prevista | Traduccion de un solo turno de jerga Gen Z a ingles estandar |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Transformer decoder-only de inspiracion Llama, con 7 capas, dimension oculta de 448, 7 cabezas de atencion y 7 cabezas KV (atencion multi-cabeza completa, sin GQA), y una dimension intermedia de 1.792. Emplea embeddings de entrada y pesos de cabeza de salida separados (`tie_word_embeddings=False`). El tokenizador es un BPE a nivel de byte personalizado con 8.000 entradas de vocabulario.

El ajuste se realizo sobre el dataset propio `Sankar-2910/genz-to-english`. La version v2 introdujo una etapa de fine-tuning continuado orientada a mejorar abreviaturas comunes (`WYD`, `tbh`, `omw`, `ty`, `np`) y preguntas sobre el significado de expresiones. Los datos disponibles muestran una reduccion de la perdida de validacion combinada de 0,9301 a 0,3704, y de la perdida de validacion curada de 1,3334 a 0,2168 (sobre 82 ejemplos, por lo que debe interpretarse con cautela). No se documenta el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO. El autor etiqueta el modelo con el paper `arxiv:2302.13971` (LLaMA), lo que sugiere que la arquitectura se inspira en dicho trabajo.

## Capacidades

- Traduccion de abreviaturas de internet al ingles estandar (`WYD`, `tbh`, `omw`, `ty`, `np`, entre otras).
- Reescribir mensajes informales en ingles conversacional estandar preservando significado, emocion y actitud.
- Interpretacion de expresiones de la generacion Z y respuesta a preguntas sobre su significado.
- Procesamiento de subtitulos y mensajes cortos de redes sociales.
- Traduccion de un solo turno (single-turn); no esta disenado para conversaciones multi-turno.
- No soporta tool calling, function calling ni razonamiento multi-paso.
- No dispone de modo de razonamiento explicito ni capacidades de vision o audio.
- Capacidad multilingue limitada al ingles; el autor advierte de que el texto con varios idiomas mezclados es una limitacion conocida.

## Casos de uso

- Moderacion y normalizacion de comentarios en redes sociales: el modelo puede reescribir mensajes con jerga a ingles estandar antes de pasarlos a un clasificador de toxicidad o a un sistema de analisis de sentimiento, gracias a su contexto de 384 tokens y su baja latencia.
- Accesibilidad y traduccion para usuarios no nativos: integrado en una app movil, convierte mensajes informales en ingles claro para personas que no dominan la jerga, con latencias del orden de milisegundos segun el autor.
- Preprocesado en pipelines de analitica de texto: normalizar captions y comentarios de redes sociales antes de alimentar modelos de embeddings o sistemas de busqueda, reduciendo el ruido lexico.
- Atencion al cliente en canales informales: reinterpretar mensajes de usuarios jovenes para que un agente o un sistema de tickets los entienda en lenguaje estandar.
- Filtrado de contenido en foros y chats: detectar y reescribir abreviaturas antes de aplicar reglas de moderacion basadas en palabras clave.
- Educacion y aprendizaje de ingles informal: explicar el significado de expresiones Gen Z a traves de la funcion de preguntas sobre significado, que paso del 27 % al 100 % de acierto en el benchmark artesanal del autor.
- Prototipado e investigacion en modelos compactos: servir como caso de estudio de fine-tuning de un modelo de ~30 M de parametros para una tarea linguistica acotada.

## Benchmarks y rendimiento

Benchmark artesanal del autor (tasa de aprobacion por categoria, v1 frente a la version actual):

| Categoria | Ejemplos | v1 | Version actual |
|---|---:|---:|---:|
| Abreviaturas | 39 | 82 % | 100 % |
| Abreviaturas contextuales | 16 | 88 % | 94 % |
| Preguntas de significado | 11 | 27 % | 100 % |
| Overflow | 1 | 100 % | 100 % |
| Parrafos | 5 | 100 % | 100 % |
| Passthrough | 8 | 75 % | 75 % |
| Polaridad | 10 | 90 % | 90 % |
| Preservacion de significado | 7 | 57 % | 71 % |
| Robustez | 37 | 86 % | 92 % |
| Jerga | 34 | 91 % | 88 % |
| **Total categorias puntuadas** | — | **80,2 %** | **92,4 %** |

Benchmark sobre dataset held-out:

| Metrica | v1 | Version actual |
|---|---:|---:|
| Exact match | 15,2 % | 14,5 % |
| Token F1 | 0,701 | 0,699 |
| Salidas terminadas en EOS | 100 % | 100 % |
| Jerga restante en la salida | 0,0 % | 0,1 % |
| Salidas en estilo definicion | 0,1 % | 0,0 % |
| Latencia, batch size 32 | 4,1 ms/prompt | 4,7 ms/prompt |

Perdida de validacion durante el fine-tuning de v2:

| Metrica de validacion | Antes del fine-tuning | Checkpoint seleccionado |
|---|---:|---:|
| Perdida de validacion general | 0,5268 | 0,5241 |
| Perdida de validacion curada | 1,3334 | 0,2168 |
| Perdida de validacion combinada | 0,9301 | 0,3704 |

El propio autor advierte de que el benchmark artesanal mide reglas de evaluacion especificas por categoria y no debe interpretarse como una precision universal de traduccion. El exact match es estricto y penaliza reformulaciones validas; el token F1 mide solapamiento lexico, no correccion semantica.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (los pesos ocupan aproximadamente 0,1 GB en el repositorio); en cuantizacion de 4 bits el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobradamente suficiente; tambien funciona en CPU y en dispositivos moviles, segun la demo del autor con 4 GB de RAM.
- Cabe en GPU consumer: si, en practicamente todas las GPU actuales, e incluso en hardware integrado.
- Opciones de despliegue: Transformers (libreria nativa), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el Hub), y en general cualquier runtime compatible con safetensors y arquitectura Llama. No se documenta soporte explicito de llama.cpp, Ollama o vLLM.
- Latencia y throughput: 4,7 ms por prompt con batch size 32 segun el autor; en la demo movil el autor reporta menos de 50 ms de latencia en un telefono con 4 GB de RAM ejecutando otras apps en segundo plano.

## Comparativa con modelos similares

No se dispone de comparativas publicadas frente a otros modelos especializados en traduccion de jerga Gen Z. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| GenZ Translator v3 | 29,65 M | 384 tokens | Traduccion de jerga Gen Z a ingles | Apache 2.0 |
| Modelos Llama base (referencia arquitectonica) | 7 B a 70 B | 2.048 a 4.096 tokens | Proposito general | Licencia Llama |
| Traductores NMT clasicos (p. ej. Marian) | 60 M a 300 M | 512 tokens | Traduccion general entre idiomas | MIT / Apache 2.0 |

La comparativa con modelos de proposito general no es directa porque GenZ Translator esta acotado a una unica tarea y a un unico idioma, mientras que los modelos Llama o los NMT genericos cubren un espectro mucho mas amplio con ordenes de magnitud mas de parametros.

## Limitaciones y advertencias

- El modelo no es un asistente general: no esta disenado para conversacion abierta, programacion, razonamiento matematico ni recuperacion de conocimiento.
- Contexto muy limitado (384 tokens): no admite conversaciones largas ni documentos extensos.
- El autor reconoce limitaciones en ortografias inusuales, caracteres repetidos, texto con varios idiomas mezclados, URLs y preservacion de todos los detalles del texto original.
- Riesgo de alucinacion en la interpretacion de jerga regional o en evolucion rapida, segun el propio autor.
- El exact match sobre held-out es bajo (14,5 %), aunque el token F1 es 0,699; el rendimiento real depende mucho de la formulacion esperada.
- El benchmark artesanal (92,4 %) no equivale a precision universal de traduccion; el autor lo advierte explicitamente.
- La perdida de validacion curada se calculo sobre solo 82 ejemplos, por lo que su fiabilidad estadistica es limitada.
- Licencia Apache 2.0: permite uso comercial con atribucion, sin restricciones adicionales conocidas.
- El modelo se entrena solo en ingles; no hay soporte documentado para otros idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/Sankar-2910/genz-translator-v3
- Dataset de entrenamiento: https://huggingface.co/datasets/Sankar-2910/genz-to-english
- Demo en video (v2): https://huggingface.co/Sankar-2910/genz-translator/resolve/main/vid.mp4
- Paper de referencia arquitectonica (LLaMA): https://arxiv.org/abs/2302.13971
