# OpenVoiceOS-Model-Exports/wav2vec2-base-onnx

## Resumen

`OpenVoiceOS-Model-Exports/wav2vec2-base-onnx` es una exportacion a ONNX del modelo `facebook/wav2vec2-base` de Meta AI (Facebook AI), un codificador de voz auto-supervisado presentado en el articulo wav2vec 2.0 (arXiv:2006.11477). El repositorio lo publica OpenVoiceOS-Model-Exports y su funcion es suministrar las representaciones ocultas del codificador en un formato autocontenido y portable, pensado para ejecutarse en CPU con `onnxruntime` sin dependencias de PyTorch.

El grafo exportado no devuelve la salida completa del modelo, sino el estado oculto de la capa 8 del transformer (`hidden_states[8]`), con forma `[1, frames, 768]`. Es la caracteristica que utiliza TTSDS2 (un conjunto de metricas de evaluacion de sistemas de sintesis de voz) para su componente wav2vec 2.0. El archivo unico `wav2vec2_base_layer8.onnx` (264.216.504 bytes, opset 17) contiene unicamente las 8 primeras de las 12 capas del transformer, lo que reduce el coste de inferencia.

Es relevante para desarrolladores que necesitan evaluar modelos TTS de forma reproducible en entornos ligeros: la exportacion fija la revision exacta de los pesos originales (commit `0b5b8e868dd84f03fd87d01f9c4ff0f080fecfe8`), documenta la paridad numerica con la referencia en PyTorch y elimina la necesidad de instalar el stack completo de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (wav2vec 2.0 base); grafo ONNX con las primeras 8 de 12 capas |
| Parametros totales | No disponible en la informacion proporcionada (el modelo base wav2vec2-base declara su tamano en su model card original, no incluida aqui) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrada de audio a 16 kHz mono, minimo 400 muestras; por cada 20 ms de audio se genera un frame (`hidden_states_8` con forma `[1, frames, 768]`). Sin limite maximo documentado, pero sin attention mask: el padding con ceros altera el resultado y se recomienda una sola clip por llamada |
| Tipos de cuantizacion | No disponible (el export usa float32 en entrada y salida; el tag `base_model:quantized:facebook/wav2vec2-base` figura en los metadatos de origen, pero la model card no documenta un esquema de cuantizacion para el archivo ONNX) |
| Idiomas soportados | No disponibles declarados; la validacion de paridad se hizo con 23 clips de voz en ingles y portugues |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX opset 17, archivo unico `wav2vec2_base_layer8.onnx` (264.216.504 bytes) |

## Arquitectura y entrenamiento

wav2vec 2.0 es un marco de aprendizaje auto-supervisado para representaciones de voz: el codificador convolucional transforma la forma de onda en vectores latentes y un transformer contextualiza esas representaciones, entrenado con objetivos contrastivos sobre codigos cuantizados y regularizacion por enmascaramiento. El modelo base tiene 12 capas de transformer y una dimension oculta de 768, coherente con la salida exportada `[1, frames, 768]`.

Esta exportacion no reentrena ni modifica los pesos: parte de `pytorch_model.bin` de la revision `0b5b8e868dd84f03fd87d01f9c4ff0f080fecfe8` (SHA-256 `3249fe98bfc62fcbc26067f724716a6ec49d12c4728a2af1df659013905dff21`) y recorta el grafo a las 8 primeras capas. La generacion del archivo se documenta en `conversion/export_wav2vec2_family.py` del repositorio `speechonnxmetrics` de TigreGotico.

El detalle tecnico mas relevante es el ajuste numerico: la primera convolucion normaliza cada canal a lo largo del tiempo y ONNX Runtime lo hacia en float32 con un error que las capas posteriores amplifican, por lo que el grafo calcula media y varianza en float64. La paridad frente a la referencia (PyTorch + transformers, extractor de `facebook/wav2vec2-base-960h`) se verifico con ONNX Runtime 1.32.0 en CPU: diferencia maxima de 5,5e-4 en los valores del estado oculto con valores de hasta 5,6; 1,3e-4 con entradas aleatorias de varios tamanos; y una distancia Frechet entre frames de 1,3e-10.

## Capacidades

- Extraccion de características de voz: produce el estado oculto de la capa 8 (`hidden_states_8`) para audio mono a 16 kHz, con un frame por cada 20 ms.
- Inferencia en CPU con ONNX Runtime, tambien con otros execution providers compatibles con ONNX; no depende de PyTorch ni de `transformers` en tiempo de ejecucion.
- Representaciones aptas para metricas de evaluacion de TTS (uso previsto en TTSDS2: medias, covarianzas y distancia Frechet entre distribuciones de frames).
- Entrada fija de batch = 1 (`input_values` de forma `[1, samples]`, float32). El llamador debe resamplear a 16 kHz y normalizar con `(x - mean) / sqrt(var + 1e-7)`.
- No incluye cabeza de clasificacion, reconocimiento de habla ni decodificador textual: es un encoder de extraccion de características, no un ASR.
- No dispone de tool calling, modo agentes, capacidades multimodales (vision/audio de salida) ni decodificacion especulativa.

## Casos de uso

- Evaluacion de sistemas TTS en pipelines de CI: el modelo sigue exactamente la cadena de preparacion de TTSDS2 (carga a 22.050 Hz, padding con ceros a 16.000 muestras, division por el pico + 1e-6, resampleo a 16 kHz) y devuelve las caracteristicas wav2vec 2.0 necesarias para calcular la distancia Frechet frente a una voz de referencia, lo que permite comparar versiones de un sintetizador de forma automatica en cada commit.
- Investigacion en representaciones de voz en entornos sin GPU: el grafo autocontenido de 264 MB en CPU sustituye la instalacion de PyTorch + transformers + el checkpoint original, con una diferencia maxima de 5,5e-4 documentada frente a la referencia.
- Deteccion de similitud y cobertura de voz en corpus: agregando medias y covarianzas de los frames (`[1, frames, 768]`) se pueden comparar conjunto de clips para detectar duplicados, sesgos de locutor o cambios de dominio entre datos de entrenamiento y de prueba.
- Sistema de metricas de calidad en produccion de audio: un servicio que reciba clips de 1,7 s a 10,7 s por HTTP puede ejecutar una sesion ONNX en CPU y devolver el vector de frames; la paridad con PyTorch hace innecesaria la validacion cruzada de cada release de metricas.
- Analisis de datasets de audio para habla embebida: las representaciones de capa 8 se usan como entrada para clasificadores ligeros (deteccion de habla, idioma o emocion) entrenados por encima, dado que el encoder ya esta entrenado de forma auto-supervisada sobre miles de horas de voz.
- Portabilidad en dispositivos y contenedores: al ser un unico archivo ONNX con opset 17 y sin attention mask, el formato facilita despliegue en contenedores minimos o entornos restringidos donde no se puede instalar el stack de Python de aprendizaje profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye tablas de paridad numerica frente a la referencia en PyTorch:

| Comprobacion | Resultado |
|---|---|
| 23 clips de voz en ingles y portugues de 1,7 s a 10,7 s (ficheros a 10, 16 y 24 kHz); maxima diferencia en un valor del estado oculto | 5,5e-4 (valores de hasta 5,6) |
| Entrada aleatoria de 400, 719, 16.000, 51.234 y 480.000 muestras | 1,3e-4 |
| Media de 4.964 frames; maxima diferencia | 5,0e-7 |
| Covarianza de los frames; maxima diferencia | 1,1e-6 (valores de hasta 2,3) |
| Distancia Frechet entre frames de PyTorch y de ONNX | 1,3e-10 |

## Requisitos de hardware

- VRAM: no disponible de forma explicita; el export se valida en CPU, con un grafo de 264 MB en float32, por lo que el consumo de memoria de inferencia es de cientos de megabytes.
- GPU recomendadas: no se indican; el artefacto esta pensado para `CPUExecutionProvider` de ONNX Runtime. Cualquier GPU con un execution provider ONNX compatible podria usarse, pero no hay datos publicados.
- Cabe en GPU de consumo: si, en principio, al ser un grafo de ~264 MB en float32; no hay mediciones publicadas para GPUs concretas (RTX 4090, A100, H100, etc.).
- Opciones de despliegue: `onnxruntime` (validado en la version 1.32.0, CPU); tambien es un archivo ONNX estandar compatible con otros runtimes ONNX, aunque solo se documento `onnxruntime`.
- Latencia y throughput: no disponibles. La model card solo documenta el tiempo de generacion del archivo, no los tiempos de inferencia.
- Restricciones de forma: batch fijado a 1, audio mono a 16 kHz con un minimo de 400 muestras, y una clip por llamada (el grafo no tiene attention mask, asi que el padding con ceros cambia el resultado).

## Comparativa con modelos similares

| Modelo | Parametros / salida | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `OpenVoiceOS-Model-Exports/wav2vec2-base-onnx` | No disponible en la ficha; salida `[1, frames, 768]` con 8 de 12 capas | Audio 16 kHz mono, 1 frame por 20 ms, batch = 1, minimo 400 muestras | Apache-2.0 | ONNX (archivo unico, opset 17) | Export de inferencia en CPU; no incluye cabeza de clasificacion |
| `facebook/wav2vec2-base` (upstream) | Modelo base de 12 capas, dimension oculta 768 | Audio 16 kHz mono; con `attention_mask` opcional en la implementacion original | Apache-2.0 | PyTorch (`pytorch_model.bin`) + `transformers` | Referencia de la exportacion; devuelve 12 capas |
| `facebook/wav2vec2-base-960h` | Mismo encoder con cabeza de clasificacion CTC para ASR en ingles | Audio 16 kHz mono; transcripcion de habla | Apache-2.0 | PyTorch + `transformers` | Usado como referencia del feature extractor para la comparacion de paridad; tarea distinta (ASR frente a extraccion de caracteristicas) |

## Limitaciones y advertencias

- El grafo no tiene attention mask: cualquier padding con ceros modifica los estados ocultos, por lo que debe enviarse una sola clip por llamada y sin relleno adicional.
- Solo se exportan las 8 primeras capas y el grafo devuelve exclusivamente `hidden_states[8]`; no es posible obtener la salida completa de 12 capas ni logits de clasificacion o transcripcion.
- El batch esta fijado a 1 en la firma del modelo (`[1, samples]`); no soporta procesado por lotes.
- La preparacion del audio corre a cargo del llamador: hay que resamplear a 16 kHz y normalizar con `(x - mean) / sqrt(var + 1e-7)`. La model card advierte de que audio que llega ya a 16 kHz produce valores distintos a los de la cadena de TTSDS2, que carga a 22.050 Hz, hace padding a 16.000 muestras, divide por el pico + 1e-6 y luego resamplea; para reproducir TTSDS2 hay que seguir ese orden exacto.
- La validacion de paridad se realizo con 23 clips de voz en ingles y portugues; no hay datos publicados sobre el resto de idiomas ni sobre otros dominios de audio.
- No se documentan sesgos del modelo en la informacion disponible; al ser una exportacion de un encoder de voz, hereda los sesgos del modelo base y no se ha realizado ninguna evaluacion al respecto en esta ficha.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; la model card indica que la licencia de los pesos es la del modelo original.
- El repositorio registra 0 descargas y 0 likes y se creo el 24 de diciembre de 2026; no hay historial de uso en produccion ni comunidad publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/wav2vec2-base-onnx
- Modelo base original: https://huggingface.co/facebook/wav2vec2-base
- Modelo de referencia para el feature extractor usado en la paridad: https://huggingface.co/facebook/wav2vec2-base-960h
- Repositorio de exportacion (speechonnxmetrics, script `conversion/export_wav2vec2_family.py`): https://github.com/TigreGotico/speechonnxmetrics
- Articulo wav2vec 2.0 (arXiv:2006.11477): https://arxiv.org/abs/2006.11477
- Revision de pesos de origen: commit `0b5b8e868dd84f03fd87d01f9c4ff0f080fecfe8` de `facebook/wav2vec2-base`
- Comprobacion de integridad del archivo: SHA-256 `fd2fd70f109576b56993740ac9f6aa3bffa7b96ad264bbd645c07ee9cd77cb1b`
