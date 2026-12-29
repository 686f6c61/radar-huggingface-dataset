# Xylolabs/whisper-large-v3-turbo-QC

## Resumen

Whisper large-v3-turbo-QC es una version cuantizada del modelo de reconocimiento automatico del habla openai/whisper-large-v3-turbo, publicada por Xylolabs (organizacion independiente, sin afiliacion con Qualcomm). El paquete contiene context binaries QNN para la NPU Hexagon de Qualcomm, junto con pesos en formato ONNX y un script de ejecucion basado en onnxruntime-qnn. El modelo esta pensado para ejecutar transcripcion multilingue en hardware con acelerador NPU en lugar de depender exclusivamente de CPU o GPU.

La cuantizacion aplicada es W8A16 tanto en el encoder (32 capas) como en el decoder (4 capas), lo que reduce el tamano del binario a 1.090,9 MB y permite una tasa en tiempo real (RTF) de 0,105 para ventanas de 30 segundos sobre una placa QCS6490 DragonWing (Hexagon HTP v68, modo burst). Con 27,24 tokens/s de decodificacion autorregresiva y una WER en LibriSpeech de 2,39 % (frente al 2,28 % del modelo FP32), la perdida de precision es marginal.

Su relevancia actual radica en que permite desplegar un modelo ASR de la familia Whisper large en dispositivos edge con NPU Hexagon, con una huella de memoria RSS de 256 MB y una temperatura de 56,2 grados C, lo que abre la puerta a asistencia por voz en local sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer: 32 capas de encoder, 4 capas de decoder) |
| Parametros totales | no disponible en la informacion proporcionada |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s (log-mel) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | Multilingue; etiquetado explicitamente en, ko, multilingual |
| Licencia | MIT (heredada de openai/whisper-large-v3-turbo) |
| Formato de pesos | QNN context binaries (para Hexagon NPU) + ONNX (libreria onnxruntime) |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura encoder-decoder transformer de Whisper large-v3-turbo: un encoder de 32 capas que procesa la representacion log-mel de 30 segundos de audio y un decoder de 4 capas que genera tokens de texto de forma autorregresiva. Sobre la NPU Hexagon, el encoder ejecuta LayerNorm y GELU como operaciones nativas del acelerador, lo que evita caidas a CPU en esas capas. La cuantizacion W8A16 se aplica de forma simetrica en encoder y decoder, y el paquete incluye los pesos convertidos por Xylolabs a partir de la revision 41f01f3fe87f de openai/whisper-large-v3-turbo.

La model card no detalla datos de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron etapas de RLHF o DPO; estos datos corresponden al modelo base original de OpenAI y no se reproducen en la ficha de la version cuantizada. La innovacion tecnica principal es la compilacion de los grafos a QNN context binaries ejecutables en la NPU Hexagon HTP, con la restriccion de que encoder y decoder deben tomarse de la misma revision.

## Capacidades

- Reconocimiento automatico del habla multilingue con deteccion y transcripcion en ingles y coreano de forma explicita, y soporte multilingue general heredado de Whisper large-v3-turbo.
- Transcripcion de audio de hasta 30 segundos por ventana (log-mel), con procesado segmentado para audios mas largos.
- Decodificacion autorregresiva (AR=1) optimizada para NPU Hexagon.
- Ejecucion nativa de LayerNorm y GELU en NPU, evitando operaciones hifbridas.
- Integracion mediante onnxruntime-qnn desde Python; el script run_whisper_qc.py facilita la inferencia sobre ficheros WAV.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio-a-audio; la tarea es ASR pura.

## Casos de uso

- Transcripcion local en dispositivos edge con NPU Hexagon: el modelo se ejecuta sobre placas como QCS6490 DragonWing con 256 MB de RSS y 1,09 GB de binario, lo que permite transcribir audio en tiempo real (RTF 0,105) sin subir datos a la nube y preservando la privacidad.
- Asistentes de voz en kioscos o dispositivos de punto de venta: al soportar transcripcion multilingue y coreano, un asistente puede gestionar consultas de usuarios en varios idiomas ejecutandose localmente y liberando CPU para otras tareas.
- Subtitulado offline de contenido en lote: la decodificacion a 27,24 tokens/s por ventana de 30 s permite procesar grabaciones grabadas y generar transcripciones o subtitulos sin limitaciones de cuota de API.
- Flujos de postprocesado en transcriptores de reuniones: integrar el modelo como etapa ASR previa a un resumen o indexado en buscadores, usando las ventanas de 30 s para dividir audio largo y conservar la calidad WER cercana al FP32 (2,39 % en LibriSpeech).
- Investigacion en aceleracion de ASR en NPU: el repositorio npu-benchmarks y BENCHMARKS.md permiten reproducir mediciones de latencia y precision en Hexagon HTP v68, util para evaluar estrategias de cuantizacion W8A16 frente a FP32.
- Evaluacion de robustez en coreano: el modelo incluye medicion CER de 3,12 % en 100 clips de FLEURS, adecuado para proyectos que necesiten validar calidad en ese idioma antes de integrar ASR en produccion.
- Prototipado rapido en Python: el quickstart con onnxruntime-qnn y hf download permite iterar sobre ficheros WAV en pocos comandos, util para validar casos de uso de voz antes de construir una aplicacion completa.

## Benchmarks y rendimiento

Los datos publicados en la model card son los siguientes. Se midieron en QCS6490 DragonWing con Hexagon HTP v68, modo burst, ventana log-mel de 30 s.

| Hardware | Precision | Binario | Encoder (30 s) | Decoder (AR=1, tokens/s) | RTF 30 s | RSS / Temp. |
|---|---:|---:|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A16 | 1.090,9 MB | 1.480 ms | 27,24 | 0,105 | 256 MB / 56,2 °C |

| Metrica de error | Estos ficheros | FP32 |
|---|---:|---:|
| WER en ingles (207 clips LibriSpeech) | 2,39 % | 2,28 % |
| CER en coreano (100 clips FLEURS) | 3,12 % | 3,06 % |

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP (se reporta funcionamiento en HTP v68; otros modelos de Hexagon no se detallan en la informacion disponible).
- VRAM/RAM: el binario ocupa 1.090,9 MB y el RSS durante inferencia es de 256 MB; no se inhibe en GPU convencional.
- No cabe en GPU consumer (RTX 4090, etc.) porque los context binaries estan compilados para Hexagon; para ejecucion en GPU seria necesario recompilar los grafos ONNX a ese backend.
- Despliegue: onnxruntime-qnn; requisitos indicados: onnxruntime, onnxruntime-qnn, numpy, tokenizers<1 y huggingface-hub.
- Latencia y throughput: encoder 1.480 ms para 30 s de audio; decoder 27,24 tokens/s; RTF 0,105; temperatura 56,2 °C en la placa de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-turbo-QC | no disponible (heredado de whisper-large-v3-turbo) | 30 s por ventana | WER 2,39 % LibriSpeech, CER 3,12 % FLEURS, RTF 0,105 en QCS6490 | MIT | Hugging Face (1,2 GB) |
| openai/whisper-large-v3-turbo | no disponible en esta informacion | 30 s por ventana | Base FP32 de referencia para las metricas anteriores | MIT | Hugging Face |
| openai/whisper-large-v3-turbo (FP32) | no disponible | 30 s por ventana | WER 2,28 %, CER 3,06 % (segun tabla de esta ficha) | MIT | Hugging Face |

No se han documentado comparaciones contra otras variantes cuantizadas para NPU Hexagon en la informacion disponible.

## Limitaciones y advertencias

- Al ser una cuantizacion W8A16, el WER aumenta ligeramente respecto a FP32 (2,39 % frente a 2,28 % en LibriSpeech).
- Los context binaries estan compilados para Hexagon HTP; no son portables a otros backends sin recompilacion.
- Encoder y decoder deben proceder de la misma revision, segun indica la model card; mezclar revisiones puede producir errores.
- La model card advierte de un bug corregido el 2026-12-29 en run_whisper_qc.py: la version antigua podia colgar la placa si la NPU rechazaba un fichero de pesos; usar siempre la version actualizada del script.
- El modelo esta etiquetado explicitamente para ingles y coreano en la model card; el soporte multilingue general heredado de Whisper large-v3-turbo no se ha validado en la informacion disponible.
- La licencia MIT se hereda de openai/whisper-large-v3-turbo; revisar NOTICE para atribuciones adicionales.
- Proyecto comunitario independiente, sin afiliacion, respaldo ni patrocinio de Qualcomm; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- Riesgo de alucinacion tipico de Whisper en audio con ruido o silencios largos, no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-QC
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo (revision 41f01f3fe87f: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9)
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia Tensix: https://github.com/XylolabsInc/tensix-bfp-gptq
