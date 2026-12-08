# pupa-880/cohere-transcribe-2.0-nano-ascend310b1

## Resumen

Cohere Transcribe 2.0 Nano para Ascend 310B1 es una adaptación precompilada del modelo de reconocimiento automático de voz `CohereLabs/cohere-transcribe-2.0-nano` (aproximadamente 456 millones de parámetros) para ejecutarse en el acelerador NPU Ascend 310B1 mediante el stack CANN 8.5.0. El autor, pupa-880, publica los grafos estáticos `.om` ya convertidos junto con un runtime autónomo basado en `pyacl`, de modo que no se necesita PyTorch, Transformers ni torchaudio en el dispositivo de destino. La validación se realizó sobre una OrangePi AIpro 20T.

El modelo resuelve el problema de desplegar ASR de calidad en hardware de borde con NPU Ascend, un escenario donde las pilas habituales de inferencia (vLLM, llama.cpp, TGI) no están disponibles. Frente al checkpoint original en formato Transformers, esta versión ofrece un artefacto listo para ejecutar en placa, con preprocesado de audio en NumPy, alineamiento nativo de marcas de tiempo a nivel de palabra y detección automática de idioma.

Arquitectura de tipo encoder-decoder: un encoder FastConformer de 24 capas y 768 dimensiones dividido en seis grafos estáticos de 4 capas, y un decoder autorregresivo de 4 capas y 1024 dimensiones con 8 cabezas de consulta y 4 de clave-valor. Soporta 14 idiomas y ventanas de audio de hasta 35 segundos (3504 tramas Mel que se reducen a 438 tramas codificadas). Es relevante para quien necesite inferencia ASR local, de baja latencia y sin dependencias de frameworks de deep learning en placas Ascend.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder ASR: FastConformer (encoder) + decoder autorregresivo con KV cache estatico |
| Parametros totales | ~456 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 35 s (3504 tramas Mel, 438 tramas codificadas); chunk maximo configurable de 20 s por defecto |
| Tipos de cuantizacion | FP16 (grafos compilados con `force_fp16`); pesos originales convertidos de BF16 a FP16 |
| Idiomas soportados | 14: zh, ja, en, ko, vi, ar, de, el, es, fr, it, nl, pl, pt; deteccion automatica de idioma |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos `.om` precompilados para Ascend (7 ficheros: `enc_p0.om` a `enc_p5.om` y `dec_step.om`), mas `embed_tokens_fp16.npy` y `alignment_head.npz` |
| Tamano del repo | 1.0 GB |
| Hardware validado | Ascend 310B1 (OrangePi AIpro 20T), CANN 8.5.0, HDK 25.2.0 |
| Memoria en dispositivo | ~1.55 GiB (849.91 MiB de pesos + 736.40 MiB de workspace compartido) |
| Marcas de tiempo | Nativas a nivel de palabra, granularidad de 10 ms / 80 ms |

## Arquitectura y entrenamiento

El modelo sigue un esquema encoder-decoder clasico de ASR. El encoder es un FastConformer de 24 capas con dimension 768, compilado en seis subgrafos estaticos de cuatro capas cada uno para ajustarse a las restricciones del compilador ATC de Ascend. El decoder consta de 4 capas de 1024 dimensiones con atencion de 8 cabezas de consulta y 4 de clave-valor, y mantiene una KV cache estatica de forma `[512, 4, 4, 128]` que se actualiza token a token en la NPU mediante copias dispositivo-a-dispositivo.

La adaptacion tecnica incluye normalizacion Scaled-RMSNorm, plegado de BatchNorm, un workspace compartido entre subgrafos y compilacion con `force_fp16` y `--disable_reuse_memory=1`. El alineamiento de marcas de tiempo se ejecuta en CPU con NumPy a partir de una cabeza de alineamiento separada (`alignment_head.npz`). No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; esos datos corresponden a la model card de CohereLabs, no incluida aqui.

## Capacidades

- Reconocimiento automatico de voz en 14 idiomas con deteccion automatica de idioma.
- Marcas de tiempo nativas a nivel de palabra (10 ms / 80 ms) validadas como no vacias, monotonicas y dentro del rango del audio.
- Dos modos de transcripcion: `verbatim` y `clean` (este ultimo elimina disfluencias y normaliza el texto).
- Procesamiento por fragmentos con `--max-chunk-s` (hasta 35 s) para audios largos.
- Modo `--ctc-only` para decodificacion sin el paso autorregresivo.
- Salida estructurada en JSON (`--json-out`) apta para pipelines de subtitulado.
- Ejecucion sin PyTorch, Transformers ni torchaudio: solo `acl`, NumPy, SoundFile y tokenizers.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo exclusivamente ASR.

## Casos de uso

- Subtitulado automatico en dispositivos de borde: con 3.94x de velocidad en tiempo real sobre un audio de 300 s (76.2 s de proceso), el modelo puede generar subtitulos con marcas de tiempo de palabra en una OrangePi AIpro sin conexion a la nube.
- Transcripcion de reuniones multilingues: la deteccion automatica de idioma y el soporte de 14 lenguas permiten procesar actas donde intervienen hablantes de espanol, ingles, frances o aleman sin configurar el idioma manualmente.
- Asistentes de voz embebidos: la latencia de 2.17-2.19 s para 10 s de audio (4.6x de velocidad) hace viable la transcripcion casi en tiempo real en un dispositivo de bajo consumo.
- Generacion de subtitulos para archivos multimedia en lote: el modo `clean` y la salida JSON facilitan la integracion en pipelines de postproduccion que necesitan texto normalizado y tiempos por palabra.
- Indexacion y busqueda de audio en archivos historicos: la transcripcion local con marcas de tiempo permite construir indices buscables sobre grabaciones sin enviar datos sensibles a servicios externos.
- Cumplimiento y privacidad en entornos regulados: al ejecutarse integramente en la NPU local y no requerir frameworks de inferencia externos, encaja en despliegues donde el audio no puede salir del dispositivo.
- Investigacion en ASR sobre hardware Ascend: los grafos y el runtime publicados sirven como referencia reproducible para medir latencia y throughput en 310B1 con muestras FLEURS.

## Benchmarks y rendimiento

Datos de rendimiento en placa (Ascend 310B1, CANN 8.5.0, OrangePi AIpro 20T), medidos por el autor:

| Audio | Duracion | Tiempo de transcripcion (con marcas de tiempo) | Velocidad en tiempo real |
|---|---:|---:|---:|
| Ingles | 10.02 s | 2.187 s | 4.58x |
| Japones | 10.02 s | 2.171 s | 4.61x |
| Chino | 25.02 s | 4.943 s | 5.06x |
| Flujo de subtitulado en chino | 300 s | 76.215 s | 3.94x |

- Carga inicial del modelo medida en 17.835 s; se recomienda reutilizar la instancia del motor entre ficheros.
- Una muestra publica de FLEURS en chino, japones e ingles coincidio token a token con una referencia independiente en PyTorch FP32.
- La reproducibilidad se verifico repitiendo el audio en ingles dos veces (tokens y marcas de tiempo identicos); japones y chino se ejecutaron una sola vez.
- No se han publicado resultados de benchmarks de precision (WER/CER) en la informacion disponible. La evaluacion de marcas de tiempo no comparo los limites con la referencia oficial.

## Requisitos de hardware

- NPU Ascend 310B1 con CANN 8.5.0 y HDK 25.2.0; validado en OrangePi AIpro 20T. Otros modelos de Ascend requieren recompilar y revalidar.
- Memoria en dispositivo: aproximadamente 1.55 GiB (pesos mas workspace compartido), mas buffers de entrada/salida y memoria de CPU.
- No cabe en GPU de consumo convencional: los grafos `.om` son especificos de Ascend y no se ejecutan en CUDA ni en CPU.
- Despliegue mediante el runtime incluido (`run.sh` + `pyacl`), con `uv` para gestionar dependencias. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Un mismo motor comparte workspace y solo puede ejecutar peticiones en serie; el paralelismo requiere instancias de modelo independientes.
- Throughput observado de 3.94x a 5.06x en tiempo real segun la duracion del audio; la latencia por peticion crece con la longitud del fragmento.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Ascend 310B1) | ~456 M | 14 | Grafos `.om` para Ascend 310B1 | Apache 2.0 | Hugging Face (este repo) |
| CohereLabs/cohere-transcribe-2.0-nano | ~456 M | 14 | Safetensors / Transformers | Apache 2.0 | Hugging Face (modelo base) |
| Whisper large-v3 | ~1550 M | ~99 | Safetensors, GGUF, etc. | MIT | Hugging Face, amplia comunidad |
| Whisper small | ~244 M | ~99 | Safetensors, GGUF, etc. | MIT | Hugging Face |

La comparativa se limita a datos estructurales: no se dispone de resultados de WER/CER del modelo en la informacion proporcionada, por lo que no es posible comparar precision con Whisper ni con otras alternativas. La diferencia principal de esta variante es el formato precompilado para NPU Ascend y su runtime sin dependencias de PyTorch.

## Limitaciones y advertencias

- Solo validado en Ascend 310B1 con CANN 8.5.0; no es portable a otras NPU o GPU sin recompilacion.
- No es un checkpoint de Transformers: no puede cargarse con `from_pretrained` ni con frameworks de inferencia estandar.
- No se ha evaluado la precision (WER/CER) en ningun idioma; solo se verifico la coincidencia token a token con PyTorch FP32 en tres muestras FLEURS.
- Las marcas de tiempo se comprobaron como no vacias, monotonicas y dentro del rango, pero no se midio su error frente a los limites oficiales.
- El modelo original puede presentar sesgos de reconocimiento segun acento, dialecto o calidad del audio; no se documentan analisis de sesgo en esta version.
- Riesgo de alucinacion o transcripcion incorrecta en audio ruidoso o con solapamiento de hablantes, comun en modelos ASR; no hay datos especificos.
- La ventana maxima es de 35 s por fragmento y el chunk por defecto es de 20 s; audios mas largos requieren segmentacion.
- Un solo motor no admite concurrencia: las peticiones se serializan y el paralelismo exige instancias separadas con su propio workspace.
- La licencia Apache 2.0 cubre los pesos y el codigo, pero CANN y `pyacl` se distribuyen aparte bajo los terminos de su proveedor y no se incluyen en el repositorio.
- El autor declara que esta version no es un binario oficial de Cohere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pupa-880/cohere-transcribe-2.0-nano-ascend310b1
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio de codigo y reproduccion: https://github.com/pupa880/orangepi-ascend310b-asr/tree/main/cohere-transcribe-2-nano
- Revision fijada del modelo base: `5c711e69110b7a9759876fe2e1ad4d831ab7bdc8`
- Commit del codigo de inferencia: `fca780a46aef7808e879505445c9b09f9fa3479d`
