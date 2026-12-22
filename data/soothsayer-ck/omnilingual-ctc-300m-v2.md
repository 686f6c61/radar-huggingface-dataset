# Soothsayer-CK/omnilingual-ctc-300m-v2

## Resumen

Omnilingual ASR CTC 300M v2 es un modelo de reconocimiento automático del habla (ASR) de tipo CTC con unos 326 millones de parámetros, desarrollado originalmente por Meta (repo `facebookresearch/omnilingual-asr`) y redistribuido en este repositorio de Hugging Face por el usuario Soothsayer-CK para su uso en el proyecto Soothsayer Saga. El modelo está pensado para transcribir voz en aproximadamente 1.600 idiomas, muchos de ellos sin cobertura en otros modelos ASR comerciales, lo que lo convierte en una opción relevante para aplicaciones multilingües de nicho.

Esta copia concreta no aporta pesos nuevos: ofrece dos formatos listos para inferencia, un GGUF en float de 16 bits (0,65 GB) y un ONNX cuantizado a 7 bits por canal (0,37 GB) con el preprocesado de audio integrado para entrada a 16 kHz. La licencia es Apache-2.0, la misma que el modelo original, y el repositorio ocupa 1,0 GB en total. Su interés práctico radica en que permite ejecutar un modelo ASR multilingüe de 300M en CPU sin AVX2 mediante el ONNX int8, o en entornos con llama.cpp/Ollama mediante el GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR con cabeza CTC; detalles de la red no publicados en la informacion disponible) |
| Parametros totales | 325.982.768 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (GGUF), int8 con redondeo a 7 bits por canal en algunas capas (ONNX) |
| Idiomas soportados | aproximadamente 1.600 idiomas (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (F16, 0,65 GB), ONNX (int8, 0,37 GB) |

## Arquitectura y entrenamiento

La model card indica que el modelo es un sistema ASR con decodificacion CTC (Connectionist Temporal Classification) de 300M de parametros, original de Meta. No se detalla en la informacion disponible el tipo de encoder (transformer, conformer u otro), el numero de capas, la dimension oculta ni la composicion del dataset de entrenamiento. Tampoco se especifica el numero de tokens de audio vistos durante el entrenamiento ni si hubo etapas de ajuste fino supervisado o con tecnicas de alineacion forzada.

La innovacion destacable de esta redistribucion es el proceso de conversion: el GGUF se genero a partir de los pesos originales de Meta en float de 16 bits, y la variante ONNX se exporto desde el mismo modelo redondeando los pesos a 7 bits por canal (con algunas capas mantenidas en 16 bits) e incorporando el preprocesado de audio, de modo que acepta directamente audio a 16 kHz. Esto reduce el tamano a 0,37 GB y permite inferencia en CPU sin AVX2. El repositorio incluye un archivo `SHA256SUMS` con los checksums de cada fichero.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) mediante decodificacion CTC.
- Cobertura de aproximadamente 1.600 idiomas, incluidos idiomas de bajos recursos que otros modelos ASR no cubren.
- Entrada de audio a 16 kHz en la variante ONNX, con el preprocesado integrado.
- Ejecucion en CPU sin AVX2 mediante el modelo ONNX int8.
- Ejecucion mediante GGUF en entornos compatibles con llama.cpp/Ollama.
- No se documentan capacidades de traduccion, diarizacion, puntuacion, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Transcripcion de audio en idiomas de bajos recursos: el modelo cubre unos 1.600 idiomas, por lo que puede transcribir grabaciones en lenguas que no tienen soporte en modelos ASR comerciales, usando el ONNX int8 en CPU.
- Subtitulado offline en dispositivos sin GPU: la variante ONNX de 0,37 GB con preprocesado integrado permite generar subtitulos en equipos modestos o sin AVX2, aceptando audio a 16 kHz.
- Procesado por lotes de archivos de audio en servidores CPU: el GGUF F16 (0,65 GB) o el ONNX int8 se pueden desplegar en pipelines de transcripcion masiva sin necesidad de aceleradores.
- Integracion en aplicaciones de escritorio o moviles: el tamano reducido del ONNX (0,37 GB) y la licencia Apache-2.0 facilitan empaquetar el modelo dentro de aplicaciones locales de dictado o notas de voz.
- Archivado y busqueda de contenido audiovisual multilingue: transcribir grabaciones en varios idiomas para indexarlas y permitir busqueda por texto sobre el contenido hablado.
- Investigacion linguistica y documentacion de lenguas minoritarias: el modelo sirve como base para transcribir corpus orales en idiomas poco representados, con la ventaja de una licencia permisiva para publicar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,65 GB en F16 (GGUF) y 0,37 GB en int8 (ONNX), segun el tamano de los ficheros; el consumo real de memoria incluye buffers de activacion no documentados.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente en teoria, aunque la informacion disponible no confirma requisitos concretos.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con 1-2 GB de VRAM, dado el tamano de los pesos; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: ONNX Runtime (variante `onnx/model.int8.onnx` con `tokens.txt`), llama.cpp/Ollama u otros motores compatibles con GGUF (variante `omnilingual-ctc-300m-v2-F16.gguf`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Omnilingual ASR CTC 300M v2 (esta copia) | 325.982.768 | no disponible | ~1.600 | Apache-2.0 | GGUF F16, ONNX int8 |
| Whisper (OpenAI) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |
| MMS (Meta) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos detallados de los modelos alternativos en la informacion proporcionada; la comparativa se limita a senalar que el modelo destaca por su cobertura de aproximadamente 1.600 idiomas y por ofrecer formatos GGUF y ONNX listos para CPU.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de error por idioma ni riesgos de alucinacion en la transcripcion.
- No se especifica la longitud maxima de audio soportada ni el tratamiento de audios largos.
- La lista exacta de los 1.600 idiomas no esta disponible en la informacion proporcionada, por lo que no se puede verificar la cobertura de un idioma concreto.
- La cuantizacion ONNX a 7 bits por canal puede degradar la precision respecto a los pesos originales en F16; no hay datos de evaluacion de esa perdida.
- Esta copia es una redistribucion no oficial: Meta no respalda este repositorio y la model card lo indica explicitamente.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar el aviso de licencia y el texto `LICENSE` del repositorio.
- El repositorio tiene muy poca traccion (63 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que no hay historial de mantenimiento ni soporte comunitario.

## Enlaces

- Hugging Face: https://huggingface.co/Soothsayer-CK/omnilingual-ctc-300m-v2
- Repositorio original de Meta: https://github.com/facebookresearch/omnilingual-asr
