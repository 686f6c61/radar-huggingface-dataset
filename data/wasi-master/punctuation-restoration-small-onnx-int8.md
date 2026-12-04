# wasi-master/punctuation-restoration-small-onnx-int8

## Resumen

`punctuation-restoration-small-onnx-int8` es una version cuantizada a int8 del modelo `punctuation-restoration-small` de Horizon Labs, publicada por el desarrollador wasi-master. Se trata de un modelo de clasificacion de tokens (token-classification) cuyo unico proposito es restaurar la puntuacion en texto que carece de ella, una tarea tipica en transcripcion automatica de voz y dictado por teclado. El modelo base fue entrenado por Horizon Labs a partir de mmBERT-small, un encoder multilingue de la familia BERT.

La relevancia de esta version concreta reside en su empaquetado para inferencia offline: los pesos MatMul se cuantizaron a 8 bits, la tabla de tokens se cuantizo a int8 y el tokenizer se reescribio como modelo SentencePiece. El resultado es un artefacto ONNX de unos 146 MB que, segun el autor, mantiene el mismo F1 que el modelo fp32 en los ocho idiomas evaluados sobre 200 parrafos de FLORES-200 por idioma. Esta pensado para integrarse en WM Keyboard, un teclado de dictado, donde el coste de memoria y el arranque en frio son criticos.

No se dispone de informacion publica sobre el numero exacto de parametros, la longitud de contexto ni los idiomas concretos soportados mas alla de la referencia a ocho idiomas evaluados. El modelo se distribuye bajo licencia Apache-2.0 y hereda la base MIT de mmBERT-small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-small), cabeza de clasificacion de tokens |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (MatMul a 8 bits, tabla de tokens int8); pesos en fp32 como referencia |
| Idiomas soportados | ocho idiomas evaluados en FLORES-200 (no se listan cuales) |
| Licencia | Apache-2.0 (base mmBERT-small bajo MIT) |
| Formato de pesos | ONNX (`.onnx` + `.onnx.data` externo) y SentencePiece (`.model`) |

## Arquitectura y entrenamiento

El modelo es un encoder tipo BERT de la familia mmBERT-small, sobre el que Horizon Labs anadio una cabeza de clasificacion de tokens con seis etiquetas: `none`, `.`, `,`, `?`, `-` y `:`. La tarea consiste en predecir, para cada token de entrada, si le corresponde un signo de puntuacion y cual. La lectura se realiza sobre el ultimo token de cada palabra, lo que implica un esquema de etiquetado a nivel de subword con agregacion por palabra.

Esta version concreta no reentrena el modelo: parte de la revision `ee31fdfc5304f876ea3b0dd72d30eda7e940b2b1` del repositorio original y aplica cuantizacion post-entrenamiento. Los pesos MatMul se reducen a 8 bits y la tabla de tokens se cuantiza a int8, mientras que el tokenizer se reescribe como modelo SentencePiece independiente. Los pesos cuantizados se separan en un fichero `.onnx.data` externo de 145,9 MB, mientras que el grafo `.onnx` ocupa solo 588 KB. No se documentan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Restauracion de puntuacion en texto sin signos: inserta puntos, comas, interrogaciones, guiones y dos puntos.
- Clasificacion de tokens a nivel de palabra: la etiqueta se lee en el ultimo token de cada palabra.
- Procesamiento multilingue: el autor reporta paridad de F1 con el modelo fp32 en ocho idiomas sobre FLORES-200.
- Inferencia offline: el artefacto ONNX esta disenado para ejecutarse sin conexion en dispositivos de usuario final.
- Integracion con teclados de dictado: pensado para el proyecto WM Keyboard.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo discriminativo de clasificacion, no generativo.
- No soporta vision, audio ni modo thinking.

## Casos de uso

- Dictado por voz en movil o escritorio: el modelo recibe la secuencia de tokens transcrita por el ASR y anade la puntuacion antes de insertar el texto en el campo de escritura, aprovechando su tamano reducido para ejecutarse en el propio dispositivo.
- Post-procesado de transcripciones de reuniones: se aplica sobre la salida cruda de un motor ASR que no emite puntuacion y se obtiene un texto legible para actas o resumenes posteriores.
- Subtitulado automatico: se insertan comas y puntos en los segmentos de subtitulo generados por ASR para mejorar la legibilidad sin alterar el contenido.
- Normalizacion de texto para TTS: antes de sintetizar voz, se restaura la puntuacion para que el motor de sintesis aplique pausas y entonacion correctas.
- Preprocesado en pipelines de NLP: textos provenientes de chats, foros o OCR sin puntuacion se normalizan antes de pasarlos a un modelo de resumen o traduccion.
- Aplicaciones de accesibilidad: teclados y sistemas de entrada asistida que transcriben habla y necesitan devolver texto puntuado en tiempo real con latencia baja y sin red.
- Procesamiento por lotes en servidor ligero: al ser un ONNX int8 de ~146 MB, puede servirse en CPU para grandes volumenes de transcripciones sin GPU.

## Benchmarks y rendimiento

El autor indica que el F1 coincide con el modelo fp32 en los ocho idiomas evaluados, con 200 parrafos de FLORES-200 por idioma. No se publican valores numericos absolutos de F1 ni comparaciones con otros modelos de restauracion de puntuacion.

| Metrica | Resultado |
|---|---|
| F1 vs. modelo fp32 | igual en los ocho idiomas evaluados (sin cifras absolutas) |
| Corpus de evaluacion | FLORES-200, 200 parrafos por idioma |
| Latencia / throughput | no disponible |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el artefacto ONNX int8 ocupa unos 146 MB en disco y puede residir en RAM o en memoria unificada.
- GPU recomendadas: ninguna en particular; cualquier GPU con soporte ONNX Runtime acelera la inferencia, pero el modelo esta pensado para CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos moviles, dado su tamano.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), integracion directa en aplicaciones mediante la API de ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| punctuation-restoration-small-onnx-int8 (este) | no disponible (repo 0,2 GB) | no disponible | Restauracion de puntuacion, 6 etiquetas | Apache-2.0 | ONNX int8 |
| Horizon-Labs/punctuation-restoration-small (base) | no disponible | no disponible | Restauracion de puntuacion, 6 etiquetas | Apache-2.0 | safetensors / fp32 |
| jhu-clsp/mmBERT-small (modelo de partida) | no disponible | no disponible | Encoder multilingue generico | MIT | safetensors |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada. La comparativa se limita a linaje, licencia y formato de distribucion.

## Limitaciones y advertencias

- Modelo puramente discriminativo: no genera texto, solo asigna una de seis etiquetas por token; no puede usarse para tareas generativas.
- Cobertura de puntuacion limitada: solo reconoce punto, coma, interrogacion, guion y dos puntos; no cubre exclamaciones, punto y coma, comillas ni parentesis.
- Idiomas: se mencionan ocho idiomas evaluados, pero no se enumeran; el rendimiento fuera de ellos no esta documentado.
- Dependencia de ficheros: el `.onnx` y el `.onnx.data` deben mantenerse juntos y con el mismo nombre, o la carga fallara.
- Protocolo de entrada estricto: requiere `input_ids` y `attention_mask` int64, empezando por `<bos>` (id 2) y terminando en `<eos>` (id 1); un preprocesado incorrecto degrada la salida.
- Riesgo de alucinacion bajo en el sentido generativo, pero puede insertar puntuacion incorrecta en texto ambiguo o con ruido de ASR.
- Sesgos: no se documentan sesgos especificos; al derivar de mmBERT-small, puede heredar los del corpus de entrenamiento original.
- Uso comercial: permitido bajo Apache-2.0, con la condicion de conservar los avisos de licencia y NOTICE del modelo base.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wasi-master/punctuation-restoration-small-onnx-int8
- Modelo base: https://huggingface.co/Horizon-Labs/punctuation-restoration-small
- Modelo de partida mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Proyecto WM Keyboard: https://github.com/wasi-master/wmkeyboard
