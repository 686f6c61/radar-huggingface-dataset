# qxy0universe/text2vec-base-chinese-lite-rt

## Resumen

`text2vec-base-chinese-lite-rt` es una conversion a formato LiteRT/TFLite del modelo de embeddings de frases `shibing624/text2vec-base-chinese`, realizada por el usuario `qxy0universe`. El modelo original es un transformer tipo BERT base entrenado para similitud semantica de frases en chino; esta version lo empaqueta como un unico fichero TFLite con pesos en float16 y activaciones en float32, pensado para inferencia en dispositivos con aceleracion LiteRT (GPU o DSP Qualcomm HTP).

El objetivo de la conversion es llevar un modelo de sentence-similarity de 768 dimensiones a entornos donde no hay acceso a PyTorch ni a ONNX Runtime, manteniendo la fidelidad numerica del original: segun la model card, la diferencia maxima de score semantico frente a ONNX Runtime es de 0.000587 y el coseno minimo entre embeddings es 0.999983. La relevancia actual es limitada pero concreta: es una pieza util para pipelines de busqueda semantica o deduplicacion de texto en chino que deban ejecutarse en movil o en hardware embebido.

El modelo tiene una longitud de secuencia fija de 512 tokens, produce un embedding mean-pooled y L2-normalizado de 768 dimensiones, y se distribuye bajo licencia Apache-2.0 con un tamano de repositorio de 0.2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), heredada de `shibing624/text2vec-base-chinese` |
| Parametros totales | no disponible (el modelo base es de tipo BERT base; el autor no publica el recuento exacto) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens, fija (no dinamica) |
| Tipos de cuantizacion | pesos float16, activaciones float32; no se publican otras variantes |
| Idiomas soportados | no disponibles en la metadata; el modelo base y el tokenizer estan orientados al chino |
| Licencia | Apache-2.0 |
| Formato de pesos | TFLite (`text2vec-base-chinese-fp16w-512.tflite`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un encoder transformer tipo BERT base, el del modelo `shibing624/text2vec-base-chinese` en la revision `8acc1289891d75f6b665ad623359798b55f86adb`. El modelo base se entrena para similitud de frases en chino y produce embeddings de 768 dimensiones. Esta version no reentrena ni modifica los pesos semanticos: solo cambia su representacion y su grafo de ejecucion.

La conversion se realizo con LiteRT Torch 0.11.1 y LiteRT Quantizer 0.12.0. Los pesos se almacenan en float16 mientras que el calculo de activaciones se mantiene en float32. Para evitar desbordamientos en backends acelerados en fp16 (LiteRT GPU, Qualcomm HTP), las entradas de LayerNorm se escalan por 1/8 con `eps=1e-6`, y la mascara aditiva de atencion usa `-10000.0` en lugar del minimo de float32. La validacion frente a ONNX Runtime sobre 8 frases y 12 frases clave reporta un coseno minimo de embedding de 0.999983, una diferencia maxima de score semantico de 0.000587 y cero cambios de umbral en 0.8.

## Capacidades

- Generacion de embeddings de frases en chino: salida float32 de forma `[1, 768]`, mean-pooled y L2-normalizada.
- Similitud semantica entre frases mediante producto escalar o coseno de los embeddings.
- Busqueda semantica y recuperacion de documentos por vecindad en espacio de embeddings.
- Entrada con secuencia fija de 512 tokens: `input_ids`, `attention_mask` y `token_type_ids` en int32 con forma `[1, 512]`.
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es un modelo exclusivamente de representacion.
- No soporta tool calling, function calling ni uso como agente.
- No tiene modo thinking, vision ni audio.
- Capacidad multilingue: no disponible; el tokenizer y el entrenamiento del modelo base estan orientados al chino.

## Casos de uso

- Busqueda semantica en aplicaciones moviles en chino: el fichero TFLite se integra en apps Android o iOS mediante LiteRT y permite indexar y consultar frases localmente sin conexion, con embeddings de 768 dimensiones y coste de inferencia bajo.
- Deduplicacion de textos en pipelines de datos: comparar embeddings de titulares, resenas o registros para detectar duplicados por similitud coseno, aprovechando la salida ya normalizada.
- Clasificacion zero-shot por prototipos: calcular el embedding de cada clase como prototipo y asignar a la frase mas cercana; util en entornos con pocas etiquetas y sin reentrenamiento.
- Filtrado de spam o contenido repetido en foros y chats en chino: el modelo permite puntuar similitud frente a patrones conocidos en el dispositivo, sin enviar texto a un servidor.
- Recomendacion de contenido relacionado: almacenar embeddings de articulos o preguntas y recuperar los mas proximos para un bloque de "contenido relacionado" en un backend o en cliente.
- Agrupacion (clustering) de feedback de usuarios: agrupar quejas o comentarios por similitud semantica antes de un analisis manual, reduciendo el volumen a revisar.
- Reranking ligero en pipelines RAG: usar el score de similitud como segunda etapa de ordenacion sobre candidatos recuperados por BM25, siempre que el texto quepa en 512 tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la fidelidad de la conversion frente a ONNX Runtime: coseno minimo de embedding 0.999983, diferencia maxima de score semantico 0.000587 y cero cambios de umbral en 0.8, evaluado sobre 8 frases y 12 frases clave.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 0.2 GB; con pesos fp16 el modelo ronda los cientos de MB en memoria, manejable en dispositivos moviles y embebidos.
- GPU recomendadas: no disponible; el formato TFLite/LiteRT esta pensado para aceleracion en GPU movil, NPU o DSP Qualcomm HTP, no para GPUs de servidor.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna, aunque el formato TFLite no es el camino habitual para ellas; en ese caso conviene usar el modelo base en PyTorch o ONNX.
- Opciones de despliegue: LiteRT (antes TFLite) en Android, iOS, Linux embebido y Qualcomm HTP; para servidor, el modelo base `shibing624/text2vec-base-chinese` en PyTorch, ONNX Runtime o sentence-transformers.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `qxy0universe/text2vec-base-chinese-lite-rt` | no disponible (base tipo BERT base) | 512 fijo | TFLite fp16 | Apache-2.0 | Conversion para LiteRT, sin reentrenamiento |
| `shibing624/text2vec-base-chinese` | no disponible en la informacion | 512 | PyTorch / ONNX | Apache-2.0 | Modelo base original, mismo comportamiento semantico |
| `BAAI/bge-base-zh-v1.5` | no disponible en la informacion | no disponible | PyTorch / ONNX | no disponible | Alternativa popular de embeddings en chino; no verificada en esta busqueda |
| `moka-ai/m3e-base` | no disponible en la informacion | no disponible | PyTorch | no disponible | Alternativa de embeddings en chino; no verificada en esta busqueda |

La comparativa con alternativas de la misma categoria (embeddings de frases en chino) no esta respaldada por datos de la informacion proporcionada; las filas de `BAAI/bge-base-zh-v1.5` y `moka-ai/m3e-base` se incluyen solo como referencia de categoria y sus cifras concretas quedan como no disponibles.

## Limitaciones y advertencias

- Secuencia fija de 512 tokens: cualquier texto mas largo debe truncarse segun la regla del autor (conservar los primeros 511 tokens y poner `[SEP]` con id 102 y mascara 1 en la ultima posicion); el truncado puede perder informacion relevante en documentos largos.
- El modelo es solo de embeddings: no genera texto ni razona; no debe usarse para tareas generativas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos en similitud semantica cuando se usan umbrales bajos; el autor solo valida cero cambios de umbral en 0.8.
- Idiomas: la metadata no declara idiomas; el modelo base y el tokenizer estan orientados al chino, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible; al heredar los pesos del modelo base, arrastra los sesgos de su dataset de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero exige atribucion al modelo base `shibing624/text2vec-base-chinese` y conservar el aviso de licencia.
- Dependencia del tokenizer: hay que usar el `onnx/tokenizer.json` del modelo base en la misma revision; una tokenizacion distinta degrada la calidad de los embeddings.
- Conversion no verificada de forma independiente: las metricas de fidelidad son del autor y se basan en una muestra pequena (8 frases y 12 frases clave).
- El repositorio tiene muy poca traccion (5 descargas, 0 likes) y no hay evidencia de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qxy0universe/text2vec-base-chinese-lite-rt
- Modelo base: https://huggingface.co/shibing624/text2vec-base-chinese
- Repositorio text2vec (proyecto del autor del modelo base): https://github.com/shibing624/text2vec
- LiteRT (documentacion de Google): https://ai.google.dev/edge/litert
- LiteRT Torch: https://github.com/google-ai-edge/litert-torch
