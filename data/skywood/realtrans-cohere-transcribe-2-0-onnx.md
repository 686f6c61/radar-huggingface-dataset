# skywood/realtrans-cohere-transcribe-2.0-onnx

## Resumen

`skywood/realtrans-cohere-transcribe-2.0-onnx` es una conversion a ONNX con cuantizacion int4 del modelo de reconocimiento automatico del habla `CohereLabs/cohere-transcribe-2.0`, un modelo de 2.000 millones de parametros que soporta 14 idiomas. La conversion la firma el usuario `skywood` y esta pensada para integrarse en RealTrans, una aplicacion de traduccion de voz en tiempo real para Windows escrita en C++ sobre ONNX Runtime.

El paquete separa el modelo en un encoder (1,5 GB) y un decoder estatico (0,15 GB) con cache KV de longitud fija, lo que permite reutilizar los mismos buffers de GPU en cada token generado. La cuantizacion int4 aplica MatMulNBits a los pesos de las multiplicaciones matriciales, mientras que las convoluciones y las escalas de cuantizacion se mantienen en fp16.

Su relevancia practica es que demuestra que un modelo ASR de 2B puede ejecutarse en una GPU de consumo (RTX 3080) con unos 2,4 GB de VRAM y latencias de ~89 ms por segmento de encoder y ~1,8 ms por token de decoder. No obstante, no es un reemplazo directo del modelo original en `transformers`: esta construido para el pipeline C++ de RealTrans.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer exportado a ONNX (encoder y decoder separados) |
| Parametros totales | 2B (segun model card del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (MatMulNBits en pesos de MatMul); convoluciones y escalas en fp16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`.onnx` + `.onnx_data`); tokenizer no incluido, usar `tokenizer.json` del repo original |

## Arquitectura y entrenamiento

El modelo base es `CohereLabs/cohere-transcribe-2.0`, un sistema de reconocimiento automatico del habla de 2B parametros con arquitectura encoder-decoder. Esta version ONNX mantiene esa estructura pero separa encoder y decoder en dos grafos independientes, lo que facilita la ejecucion en runtimes C++ como ONNX Runtime. El decoder utiliza una cache KV de longitud fija (`decoder_static_*`), disenada para que el runtime reutilice los mismos buffers de GPU en cada paso de generacion, reduciendo overhead de asignacion.

La cuantizacion int4 se aplica exclusivamente a los pesos de las operaciones MatMul mediante MatMulNBits, manteniendo las convoluciones y las escalas de cuantizacion en fp16. Segun la model card, cada paso de optimizacion aplicado produjo los mismos tokens de salida que la version anterior sobre los 28 clips de prueba de RealTrans. No se proporcionan detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base uso RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion de voz en tiempo real con baja latencia (encoder ~89 ms por segmento, decoder ~1,8 ms por token en RTX 3080).
- Integracion en pipelines de traduccion de voz (RealTrans) para Windows.
- Ejecucion sobre ONNX Runtime con CUDA Execution Provider.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio de entrada adicional ni modo de razonamiento explicito.

## Casos de uso

- Traduccion de voz en tiempo real en escritorio: el modelo se integra en RealTrans como motor ASR, transcribiendo segmentos de audio capturados en directo con latencias de ~89 ms por segmento en una RTX 3080, lo que permite subtitulado o traduccion casi instantanea.
- Subtitulado de reuniones y videollamadas: al soportar 14 idiomas y mantener una cache KV fija, puede procesar flujos continuos de audio en aplicaciones de videoconferencia sin reasignar buffers en cada token.
- Transcripcion de contenido audiovisual multilingue: util para generar subtitulos en plataformas que necesitan cubrir idiomas como arabe, japones, coreano o griego con un unico modelo.
- Asistentes de voz locales en Windows: al ejecutarse en ONNX Runtime con ~2,4 GB de VRAM, es viable en equipos con GPU de consumo sin depender de la nube.
- Prototipado de pipelines ASR en C++: los grafos ONNX separados y el decoder estatico simplifican la integracion en aplicaciones nativas que no usan Python ni `transformers`.
- Evaluacion de cuantizacion int4 para ASR: sirve como referencia para medir el impacto de MatMulNBits en calidad de transcripcion frente al modelo original en fp16/bf16.

## Benchmarks y rendimiento

Datos medidos por el autor en RTX 3080 con ONNX Runtime 1.32.0 y CUDA EP:

| Precision | VRAM (solo ASR) | Encoder por segmento | Decoder por token |
|---|---|---|---|
| int4 | ~2,4 GB | ~89 ms | ~1,8 ms |

No se han publicado resultados de benchmarks estandar (WER, MMLU, etc.) en la informacion disponible. La model card solo indica que, sobre los 28 clips de prueba de RealTrans, cada optimizacion produjo los mismos tokens de salida que la version anterior.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,4 GB en int4 (solo reconocimiento de voz), medido en RTX 3080.
- GPU recomendadas: RTX 3080 o superior con CUDA; el autor no documenta pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: si, con ~2,4 GB de VRAM es compatible con GPUs consumer de gama media-alta con CUDA.
- Opciones de despliegue: ONNX Runtime con CUDA Execution Provider (probado con la version 1.32.0). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo ASR y no un LLM.
- Latencia y throughput estimados: ~89 ms por segmento de encoder y ~1,8 ms por token de decoder en RTX 3080; el throughput agregado no esta disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada frente a otros modelos ASR (Whisper, etc.). Los unicos datos objetivos son los del propio modelo base `CohereLabs/cohere-transcribe-2.0` (2B parametros, 14 idiomas, Apache-2.0) frente a esta version ONNX int4, que anade cuantizacion y separacion encoder/decoder para ejecucion en C++.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| skywood/realtrans-cohere-transcribe-2.0-onnx | 2B | no disponible | 14 | Apache-2.0 | ONNX int4 |
| CohereLabs/cohere-transcribe-2.0 | 2B | no disponible | 14 | Apache-2.0 | transformers (original) |
| Otros modelos ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un reemplazo directo del modelo en `transformers`: esta construido para el pipeline C++ de RealTrans (front end log-mel, bucle de decoder y binding de I/O en `src/asr/`).
- El tokenizer no esta incluido en el repositorio; es necesario obtener `tokenizer.json` del repositorio original `CohereLabs/cohere-transcribe-2.0`.
- Los archivos `.onnx` dependen de sus `.onnx_data` correspondientes en la misma carpeta; no se pueden distribuir por separado.
- La cuantizacion int4 puede degradar la precision en dominios o idiomas poco representados, aunque el autor reporta salidas identicas en sus 28 clips de prueba.
- No hay benchmarks publicados de WER ni evaluaciones independientes; el rendimiento solo esta medido en una RTX 3080 con una version concreta de ONNX Runtime.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una conversion de terceros no oficial, no mantenida por Cohere.
- Licencia Apache-2.0 permite uso comercial, pero el repositorio contiene pesos modificados (convertidos y cuantizados) del modelo original de Cohere; conviene conservar avisos de copyright.
- No se documentan sesgos conocidos ni limitaciones especificas de contexto o idioma mas alla de los 14 idiomas listados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/skywood/realtrans-cohere-transcribe-2.0-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Repositorio RealTrans: https://github.com/Daniel-Heo/realtrans
