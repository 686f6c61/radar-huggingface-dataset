# spuntly/whisper-small-onnx-int8

## Resumen

`spuntly/whisper-small-onnx-int8` es una réplica sin modificaciones de los ficheros ONNX cuantizados que utiliza el programa de dictado Spuntly para transcripción de voz en local. El modelo subyacente es Whisper Small de OpenAI, convertido a ONNX por la comunidad `onnx-community` y cuantizado a int8/uint8 para reducir el peso y acelerar la inferencia en CPU. El repositorio lo publica el usuario `spuntly` como segunda fuente de verificación: su aplicación comprueba cada fichero con la huella SHA-256 incluida en el código.

Se trata, por tanto, de un paquete de distribución de artefactos (encoder `uint8` y decoder `int8` en formato ONNX, más `vocab.json` y `added_tokens.json`) y no de un modelo entrenado desde cero. Su relevancia es práctica: permite ejecutar Whisper Small en equipos sin GPU con un consumo de disco de unos 0,2 GB, algo útil para aplicaciones de dictado, subtitulado o transcripción offline.

La licencia declarada es Apache-2.0, heredada de la ficha de `openai/whisper-small`, mientras que el código original de OpenAI se distribuye bajo MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small de OpenAI), exportado a ONNX |
| Parametros totales | No disponible en la informacion proporcionada (Whisper Small tiene aproximadamente 244 M parametros en su version original, dato no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (Whisper procesa ventanas de audio de 30 segundos) |
| Tipos de cuantizacion | int8 / uint8 (encoder en uint8, decoder merged en int8) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 (pesos y ficha); codigo original de OpenAI bajo MIT |
| Formato de pesos | ONNX (`encoder_model_uint8.onnx`, `decoder_model_merged_int8.onnx`), mas `vocab.json` y `added_tokens.json` |

## Arquitectura y entrenamiento

El modelo es Whisper Small en su arquitectura original: un transformer encoder-decoder entrenado por OpenAI para reconocimiento automatico del habla (ASR) multitarea, que toma espectrogramas mel de audio como entrada y genera tokens de texto. En este repositorio no hay reentrenamiento ni ajuste fino: los ficheros son una copia exacta de la conversion ONNX publicada por `onnx-community/whisper-small` en la revision `36050c46d777d46dc4b5f43f6d90574fc38f8732`, segun indica la propia model card.

La unica transformacion respecto al modelo original es la cuantizacion a enteros de 8 bits (uint8 en el encoder, int8 en el decoder merged) realizada por `onnx-community`, que reduce el tamano del repositorio a unos 0,2 GB. La model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO; toda esa informacion corresponderia al modelo original de OpenAI y no se detalla aqui.

## Capacidades

- Reconocimiento automatico del habla (ASR) en local mediante inferencia ONNX.
- Transcripcion de audio en ventanas de hasta 30 segundos, con la posibilidad de encadenar ventanas para audio mas largo (comportamiento estandar de Whisper).
- Ejecucion en CPU sin necesidad de GPU, gracias a la cuantizacion int8/uint8.
- Integracion en aplicaciones de escritorio de dictado, como el propio programa Spuntly.
- Verificacion de integridad mediante huellas SHA-256 documentadas en la model card.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo transcribe en local el audio capturado por el microfono, sin enviar datos a la nube, lo que encaja con el proposito declarado del repositorio (segunda fuente de ficheros para Spuntly).
- Subtitulado offline de videos: se puede procesar la pista de audio en fragmentos de 30 segundos y generar subtitulos sin depender de servicios externos.
- Transcripcion de reuniones y notas de voz: al ejecutarse en CPU con un peso de 0,2 GB, es viable en portatiles para transcribir grabaciones de forma privada.
- Aplicaciones de accesibilidad: conversion de voz a texto para usuarios con dificultades motoras o auditivas en entornos sin conexion.
- Procesamiento por lotes en servidores sin GPU: la cuantizacion int8 reduce el coste de memoria y permite desplegar transcripcion masiva en infraestructura CPU.
- Verificacion de cadena de suministro de modelos: el repositorio sirve como ejemplo de distribucion reproducible con hashes SHA-256, util para auditorias de artefactos en pipelines internos.
- Prototipado rapido con ONNX Runtime: al estar en formato ONNX, se integra directamente en aplicaciones Python, C#, JavaScript o C++ mediante las APIs de ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER ni comparaciones con otros modelos, y al tratarse de una copia de artefactos cuantizados, los resultados dependerian de la evaluacion del modelo original Whisper Small y de la perdida de precision introducida por la cuantizacion, datos no aportados en esta ficha.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa aproximadamente 0,2 GB en disco; en inferencia con ONNX Runtime el consumo de memoria es del orden de unos cientos de MB, aunque no se proporciona una cifra exacta en la informacion disponible.
- GPU recomendadas: no se especifican; al ser una exportacion ONNX cuantizada, esta pensada para ejecucion en CPU.
- Cabe en GPU de consumo: si, en principio cualquier GPU con soporte ONNX Runtime (por ejemplo, series RTX 30/40) podria ejecutarlo, aunque no hay datos de rendimiento que lo confirmen.
- Opciones de despliegue: ONNX Runtime (Python, C#, C++, JavaScript), integracion directa en aplicaciones de escritorio; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que no estan orientados a Whisper en ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spuntly/whisper-small-onnx-int8 | No disponible (Whisper Small, ~244 M en original) | Ventanas de 30 s (estandar Whisper) | ONNX int8/uint8 | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| openai/whisper-small | ~244 M (dato no confirmado en la ficha) | Ventanas de 30 s (estandar Whisper) | PyTorch/safetensors | Apache-2.0 (ficha), MIT (codigo) | Hugging Face, modelo oficial |
| onnx-community/whisper-small | No disponible | Ventanas de 30 s (estandar Whisper) | ONNX (varias precisiones) | Apache-2.0 | Hugging Face, origen de esta copia |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion disponible no incluye datos de rendimiento que permitan contrastarlo con alternativas de otros autores (por ejemplo, otros modelos ASR). No se dispone de cifras de WER, latencia ni throughput para ninguno de los tres en la informacion proporcionada.

## Limitaciones y advertencias

- Es una copia sin modificaciones de artefactos de terceros; cualquier problema de precision o sesgo proviene de Whisper Small original y de la cuantizacion int8/uint8.
- La cuantizacion a 8 bits puede degradar la precision de transcripcion respecto al modelo en punto flotante; no se documenta el impacto medido.
- La model card no detalla los idiomas soportados ni el rendimiento por idioma, por lo que no se puede garantizar la calidad en castellano u otros idiomas sin evaluacion propia.
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios prolongados o musica de fondo; conviene aplicar mecanismos de deteccion de voz y filtros de salida en produccion.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no hay historial de uso ni validacion comunitaria.
- Aunque la licencia declarada es Apache-2.0, el codigo original de OpenAI es MIT; conviene revisar ambas condiciones si se redistribuye.
- El modelo esta orientado a transcripcion de audio; no debe usarse como modelo de lenguaje general ni para tareas de generacion de texto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/spuntly/whisper-small-onnx-int8
- Modelo original de OpenAI: https://huggingface.co/openai/whisper-small
- Conversion ONNX de referencia: https://huggingface.co/onnx-community/whisper-small
- Codigo original de Whisper: https://github.com/openai/whisper
