# patattzel/bebbisch-mt-v2-onnx

## Resumen

`patattzel/bebbisch-mt-v2-onnx` es un modelo de traduccion automatica especializado en el par aleman estandar (Hochdeutsch) y dialecto alemanico de Basilea (Baseldutsch/Baseldytsch, codigo ISO `gsw`). Lo desarrolla el autor independiente patattzel para el proyecto Bebbisch.ch, una iniciativa de preservacion linguistica del dialecto de Basilea. El modelo resuelve un nicho muy concreto: traduccion bidireccional entre aleman estandar y dos variantes del dialecto baselino (moderna y tradicional), algo que los modelos multilingues genericos cubren mal.

Tecnicamente se trata de un fine-tuning de `google/byt5-small`, un encoder-decoder byte-level de aproximadamente 300 millones de parametros. El modelo se distribuye ya convertido y cuantizado a INT8 en formato ONNX (523,4 MB en total), pensado para ejecucion 100 % local en Node.js (CPU) y en navegador (WebGPU/WASM) mediante `@huggingface/transformers`. La licencia es Apache 2.0.

Su relevancia es doble: por un lado, demuestra el patron de despliegue de modelos de traduccion de nicho en el navegador sin dependencia de servicios en la nube; por otro, aborda un caso de lenguas minoritarias donde la cobertura de los modelos comerciales es practicamente nula. El contexto efectivo, al derivar de byt5-small, es corto (512 tokens de entrada), adecuado para frases y parrafos breves, no para documentos largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder byte-level (ByT5) |
| Parametros totales | aproximadamente 300 M (heredados de google/byt5-small) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (limite de byt5-small) |
| Tipos de cuantizacion | INT8 (q8) en ONNX |
| Idiomas soportados | aleman (`de`), alemanico de Basilea (`gsw`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX cuantizado (`encoder_model_quantized.onnx`, `decoder_model_merged_quantized.onnx`) |
| Tamano del repo | 0,5 GB (523,4 MB de ONNX) |
| Libreria de despliegue | transformers.js (Node.js / navegador) |
| Modelo base | google/byt5-small |

## Arquitectura y entrenamiento

El modelo parte de ByT5, una variante de T5 que opera directamente sobre bytes UTF-8 en lugar de tokens de subpalabra. Esto elimina el vocabulario fijo y permite representar cualquier caracter, incluidos diacriticos y formas dialectales, sin tokens desconocidos; es una eleccion natural para lenguas de bajos recursos y ortografias no normalizadas. La arquitectura es un encoder-decoder Transformer estandar con atencion completa, sin innovaciones adicionales mas alla del esquema byte-level.

El entrenamiento se realizo sobre el corpus de la comunidad Bebbisch.ch y fuentes abiertas (licencia de datos CC BY-SA 4.0), segun la model card. El autor no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; no disponible. La tarea se controla mediante prefijos textuales en la entrada (`<de2bs_mod>`, `<de2bs_trad>`, `<bs2de>`), un mecanismo de condicionamiento por prompt en lugar de cabeceras de tarea dedicadas. La cuantizacion a INT8 se aplica sobre los pesos exportados a ONNX.

## Capacidades

- Traduccion de aleman estandar a Baseldutsch moderno mediante el prefijo `<de2bs_mod>`.
- Traduccion de aleman estandar a Baseldytsch tradicional mediante el prefijo `<de2bs_trad>`.
- Traduccion de Baseldutsch a aleman estandar suizo mediante el prefijo `<bs2de>`, sin uso de `ß` (siempre `ss`).
- Ejecucion local completa, sin llamadas a API externas, en Node.js y en navegador.
- Inferencia en CPU con `onnxruntime-node` y en WebGPU/WASM en el navegador.
- Manejo de texto byte-level, robusto ante caracteres especiales y ortografia dialectal no normalizada.
- No soporta tool calling, function calling, agentes, vision ni audio.
- No dispone de modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Traduccion de contenidos web de Bebbisch.ch: el modelo traduce articulos y entradas del aleman estandar al dialecto de Basilea en tiempo de build o en el cliente, manteniendo la coherencia terminologica del corpus comunitario.
- Preservacion y difusion del dialecto: generacion de versiones en Baseldutsch de material educativo o divulgativo, con la variante tradicional para textos historicos y la moderna para contenido actual.
- Traduccion en el navegador sin servidor: al ejecutarse con transformers.js en WebGPU/WASM, permite ofrecer traduccion dialectal en una web estatica sin backend ni costes de inferencia en la nube.
- Herramientas de escritura para hablantes: asistencia a personas que escriben en dialecto y necesitan pasar a aleman estandar (por ejemplo, para tramites o comunicaciones formales), usando `<bs2de>`.
- Normalizacion de corpus: conversion automatica de textos en dialecto a aleman estandar para indexacion, busqueda o analisis linguistico en pipelines de procesamiento de lenguaje.
- Aplicaciones educativas y de aprendizaje: ejercicios de traduccion bidireccional para estudiantes del dialecto, con ejecucion local que evita enviar texto a terceros.
- Prototipado de traduccion de lenguas minoritarias: servir de base para experimentos de fine-tuning en otras variantes alemanicas partiendo de un pipeline ONNX ya empaquetado.

## Benchmarks y rendimiento

La model card publica un benchmark held-out de 160 frases no vistas, evaluado en CPU:

| Direccion / modo | Casos | Exacto % | chrF medio | Formas prohibidas |
|---|---:|---:|---:|---:|
| `de→bs:modern` | 60 | 26,7 % | 81,15 | 0 |
| `de→bs:traditional` | 60 | 23,3 % | 78,24 | 0 |
| `bs→de` | 40 | 12,5 % | 79,11 | 3 |
| **Total** | **160** | **21,9 %** | **79,55** | **3** |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: al ser un modelo de aproximadamente 300 M de parametros en INT8, el conjunto ONNX ocupa 523,4 MB; la inferencia en CPU requiere del orden de 1-2 GB de RAM en funcion del runtime y del lote.
- GPU: no requiere GPU; funciona en CPU. En navegador puede acelerarse con WebGPU (cualquier GPU compatible con WebGPU, incluidas integradas modernas).
- GPU de consumo: cabe sobradamente en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) e incluso en equipos sin GPU dedicada.
- Despliegue: `@huggingface/transformers` con `onnxruntime-node` en Node.js; en navegador con WebGPU o WASM. Configuracion documentada para Cloudron mediante variables `LOCAL_ONNX_MODEL`, `LOCAL_ONNX_ARCH=byt5` y `LOCAL_ONNX_DTYPE=q8`.
- Latencia y throughput: no disponibles en la informacion proporcionada; el benchmark se ejecuto en CPU pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| patattzel/bebbisch-mt-v2-onnx | aproximadamente 300 M | 512 | de, gsw | Apache 2.0 | ONNX INT8 |
| google/byt5-small (base) | aproximadamente 300 M | 512 | multilingue (byte-level) | Apache 2.0 | safetensors |
| google-t5/t5-small | aproximadamente 60 M | 512 | multilingue | Apache 2.0 | safetensors |
| Helsinki-NLP/opus-mt-de-* | aproximadamente 70-80 M | 512 | pares especificos | CC-BY 4.0 (variable) | safetensors |

Los modelos genericos multilingues no estan especializados en `gsw` ni en el dialecto de Basilea, por lo que su calidad en este par concreto seria previsiblemente inferior; no se dispone de comparaciones numericas publicadas.

## Limitaciones y advertencias

- Precision limitada: la tasa de coincidencia exacta es del 21,9 % global (12,5 % en `bs→de`), lo que indica que la salida suele ser correcta en contenido pero variable en forma; no es apto para traduccion que exija literalidad estricta.
- Contexto corto: 512 tokens de entrada limitan su uso a frases y parrafos breves; no maneja documentos largos sin segmentacion previa.
- Ambito linguistico muy restringido: solo cubre aleman estandar y alemanico de Basilea; no es un traductor general.
- Riesgo de alucinacion y de formas no deseadas: el benchmark reporta 3 formas prohibidas en `bs→de`; en produccion conviene validar la salida (por ejemplo, la ausencia de `ß` en `bs→de`).
- Corpus de entrenamiento pequeno y comunitario: la cobertura de vocabulario y registros puede ser limitada; no se documenta el volumen de datos ni el proceso de filtrado.
- Licencia de datos: el corpus de entrenamiento se declara CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual sobre obras derivadas; conviene revisar antes de uso comercial, aunque los pesos se declaren Apache 2.0.
- Modelo de autor independiente con 0 descargas y 0 likes en el momento de la ficha: sin validacion externa de la comunidad.
- Sin soporte de tool calling ni de agentes: no encaja en pipelines que requieran function calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patattzel/bebbisch-mt-v2-onnx
- Modelo base: https://huggingface.co/google/byt5-small
- Proyecto Bebbisch.ch: https://bebbisch.ch
- Libreria transformers.js: https://github.com/huggingface/transformers.js
- onnxruntime-node: https://github.com/microsoft/onnxruntime
