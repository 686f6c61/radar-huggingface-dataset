# UGREENDEV/RK182X-ASR-SeaCo-Paraformer

## Resumen

RK182X-ASR-SeaCo-Paraformer es una distribucion del modelo de reconocimiento automatico del habla (ASR) chino SeaCo-Paraformer en formato RKNN, publicada por UGREENDEV para su ejecucion sobre los chips Rockchip RK1820 y RK1828. No es un modelo entrenado desde cero: se trata de una conversion y cuantizacion del modelo original `iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch` de ModelScope, orientado a audio en mandarin a 16 kHz con un vocabulario de 8404 tokens.

La relevancia practica de esta ficha es que cubre el hueco de la inferencia ASR en hardware NPU de bajo consumo: en lugar de depender de GPU o de un servidor en la nube, permite ejecutar el reconocimiento en placas con RK1820/RK1828, con compilacion previa mediante el toolkit RKNN (version de runtime v1.1.0). La precision se mantiene en fp16 en todos los componentes, sin cuantizacion a int8, y cada subgrafo ocupa un nucleo NPU.

El repositorio no documenta numero de parametros, longitud de contexto ni metricas de calidad; la informacion disponible se limita a la arquitectura de despliegue (cinco subgrafos RKNN), los chips soportados, los ficheros de verificacion y la licencia Apache 2.0 heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Paraformer (non-autoregressive) con prediccion de duracion CIF, componente SeACo y ASF scorer; en este repo, cinco subgrafos RKNN: `paraformer_encoder`, `paraformer_decoder`, `paraformer_decoder_hotword`, `seaco_decoder` y `asf_scorer` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (audio de entrada a 16 kHz; duracion maxima no documentada) |
| Tipos de cuantizacion | fp16 en los cinco subgrafos: encoder, decoder, decoder con hotword, seaco_decoder y asf_scorer |
| Idiomas soportados | no disponible en la ficha de tags; el modelo fuente original esta orientado a chino (mandarin, `zh-cn`, 16k, vocab 8404) |
| Licencia | apache-2.0 (licencia del modelo fuente, conservada; se aplican tambien los terminos de RKNN Toolkit y RKNN Runtime) |
| Formato de pesos | RKNN (modelos compilados para Rockchip RK182X, runtime v1.1.0), con `config.json`, `SHA256SUMS`, `LICENSE` y `Notice` |

## Arquitectura y entrenamiento

Paraformer es un reconocedor no autoregresivo: predice el texto completo de una pasada sin decodificacion secuencial autoregresiva, y usa el componente CIF (Continuous Integrate-and-Fire) y un predictor de duracion para alinear frames de audio con tokens. La variante SeaCo (Search-augmented Contextual Paraformer) anade un modulo de contexto para reconocimiento sensible al contexto (hotwords y frases de dominio), y se complementa con el `asf_scorer`. En esta distribucion, el pipeline se parte en cinco subgrafos independientes compilados a RKNN: `paraformer_encoder`, `paraformer_decoder`, `paraformer_decoder_hotword` (decodificador con soporte de hotwords), `seaco_decoder` y `asf_scorer`.

Segun la model card, los componentes CIF y BiasEncoder no se ejecutan en la NPU, sino en la CPU del dispositivo. Cada subgrafo usa un nucleo NPU (1 core) y se compila en fp16. No hay informacion en el repositorio sobre dataset de entrenamiento, numero de tokens de audio, fases de fine-tuning, RLHF/DPO ni ajustes de decodificacion; todo ello corresponde al modelo fuente en ModelScope, cuyos detalles no se reproducen en la ficha. La conversion a RKNN se realizo con RKNN Runtime v1.1.0 y el repositorio publica checksums SHA-256 por fichero para verificar la integridad antes del despliegue.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) para audio de 16 kHz, segun el pipeline declarado `automatic-speech-recognition`.
- Reconocimiento sensible al contexto mediante hotwords, gracias al subgrafo `paraformer_decoder_hotword` y al componente BiasEncoder (ejecutado en CPU).
- Decodificacion no autoregresiva con prediccion de duracion (CIF), orientada a latencia baja y a evitar errores de acumulacion de un decodificador autoregresivo.
- Vocabulario de 8404 tokens del modelo fuente chino (mandarin).
- Ejecucion local en NPU Rockchip RK1820 y RK1828, sin GPU ni conexion a la nube.
- No consta en la informacion disponible soporte de vision, audio streaming, diarizacion, puntuacion restaurada, traduccion, tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripcion offline en dispositivos empotrados: integracion del modelo RKNN en placas con RK1820/RK1828 para dictado o notas de voz sin salida a internet, usando los cinco subgrafos y `rknn-smi -v` para verificar la version del runtime antes de ejecutar.
- Asistentes de voz locales en electrodomesticos o paneles de control: reconocimiento de comandos y frases con hotwords propias del producto (nombres de dispositivos, rutinas, ubicaciones) mediante `paraformer_decoder_hotword` y BiasEncoder en CPU.
- Subtitulado y actas de reuniones en salas con hardware dedicado: transcripcion de audio de 16 kHz capturado por microfonos locales, con el modelo cargado una sola vez y los subgrafos repartidos en un nucleo NPU cada uno.
- Automatizacion de atencion al cliente en kioscos: captura de la solicitud del usuario en chino y envio del texto a un motor de reglas o a un sistema de tickets; el modelo no necesita conexion externa y la verificacion SHA-256 del directorio de configuracion permite desplegar imagenes reproducibles.
- Cumplimiento de privacidad y entornos aislados: hospitales, administraciones publicas o plantas industriales donde el audio no puede salir del dispositivo; el modelo corre integramente en local y la licencia Apache 2.0 facilita la auditoria.
- Pipelines de evaluacion y prototipado: uso del modelo RKNN convertido para comparar calidad de transcripcion frente al modelo fuente en PyTorch, o para comprobar latencia de despliegue en un chip concreto antes de decidir la arquitectura de producto.
- Integracion en firmware con NVIDIA/ARM/RISC-V SoC que incluyan NPU RK182X: el repositorio entrega `config.json`, manifiesto de ficheros y checksums para construir una imagen de sistema con las versiones de RKNN Toolkit y RKNN Runtime v1.1.0 alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye CER/WER, latencia, throughput ni comparaciones numericas; solo describe la configuracion de compilacion (fp16, 1 nucleo NPU por subgrafo, runtime v1.1.0).

## Requisitos de hardware

- Ejecucion sobre NPU Rockchip RK1820 o RK1828; no se admite otra plataforma segun la model card.
- RKNN Runtime v1.1.0 y driver compatible; comprobacion con `rknn-smi -v` antes de arrancar.
- Reparto de recursos: un nucleo NPU para cada uno de los cinco subgrafos (`paraformer_encoder`, `paraformer_decoder`, `paraformer_decoder_hotword`, `seaco_decoder`, `asf_scorer`).
- Precision fp16 en todos los subgrafos; no se publica una variante int8 en esta ficha.
- Los componentes CIF y BiasEncoder se ejecutan en la CPU del dispositivo, por lo que se requiere CPU adicional y memoria para esas fases.
- Tamano del repositorio: 0,5 GB, lo que acota el espacio de almacenamiento necesario para el conjunto de ficheros (revision `v1.1.0`).
- No aplica VRAM de GPU; no hay datos de latencia ni throughput publicados.
- Opciones de despliegue: inferencia propia via RKNN Runtime. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Verificacion previa obligatoria en el directorio de configuracion: `sha256sum -c SHA256SUMS`, y desplegar solo si todas las entradas devuelven `OK`.

## Comparativa con modelos similares

| Modelo | Formato / plataforma | Cuantizacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RK182X-ASR-SeaCo-Paraformer (este repo) | RKNN, NPU RK1820/RK1828 | fp16 | chino (modelo fuente `zh-cn`) | Apache 2.0 | Hugging Face, revision `v1.1.0` |
| `iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch` (modelo fuente) | PyTorch, GPU/CPU | no cuantizado en origen | chino (16k, vocab 8404) | Apache 2.0 segun el repo derivado | ModelScope |
| Otras alternativas ASR en RKNN | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo fuente, ya que la informacion proporcionada no incluye otros reconocedores equivalentes en formato RKNN ni sus datos de rendimiento.

## Limitaciones y advertencias

- El repositorio no publica parametros totales, contexto maximo de audio ni metricas de calidad, lo que impide estimar el rendimiento en produccion sin evaluaciones propias.
- El modelo fuente esta entrenado para chino mandarin a 16 kHz con vocabulario de 8404 tokens; no hay evidencia de soporte de otros idiomas en la documentacion.
- El uso de hotwords y sesgo contextual depende de `paraformer_decoder_hotword` y del BiasEncoder, que corre en CPU; el coste de esa fase no esta medido en la ficha.
- Dependencia estricta de RKNN Runtime v1.1.0 y del driver correspondiente; versiones distintas pueden invalidar los ficheros compilados.
- Los modelos RKNN de este repo no se reparten en una unica configuracion: hay que usar conjuntamente todos los ficheros del directorio `SeaCo-Paraformer-fp16-1/` (encoder, decoder, decoder_hotword, seaco_decoder, asf_scorer) y no mezclar versiones.
- Riesgo de alucinacion y errores de transcripcion en audio con ruido, solapamiento de hablantes o fuera de dominio; no hay medidas de CER publicadas.
- La licencia Apache 2.0 del modelo fuente se conserva, pero se aplican tambien los terminos de licencia de RKNN Toolkit y RKNN Runtime, que deben revisarse antes de distribuir el modelo en un producto.
- No se documenta soporte de streaming, diarizacion ni puntuacion; conviene validar el comportamiento real de la conversion RKNN frente al modelo PyTorch original antes de sustituirlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UGREENDEV/RK182X-ASR-SeaCo-Paraformer
- Modelo fuente en ModelScope: https://modelscope.cn/models/iic/speech_seaco_paraformer_large_asr_nat-zh-cn-16k-common-vocab8404-pytorch
- Ficheros de licencia y atribucion en el repo: `LICENSE` y `Notice` en el directorio raiz de la revision `v1.1.0`
- Manifiesto y checksums: `SeaCo-Paraformer-fp16-1/config.json` y `SeaCo-Paraformer-fp16-1/SHA256SUMS`
- Documentacion de configuracion en el repo: `SeaCo-Paraformer-fp16-1/README.md` y `SeaCo-Paraformer-fp16-1/README_CN.md`
