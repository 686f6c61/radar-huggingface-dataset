# sk4l/GovorBG-Parakeet-0.6B-NeMo

## Resumen

GovorBG-Parakeet-0.6B-NeMo es un modelo de reconocimiento automatico del habla (ASR) para bulgaro con soporte de code-switching bulgaro-ingles, desarrollado por el usuario sk4l y publicado en Hugging Face. Se trata de un fine-tuning de nvidia/parakeet-tdt-0.6b-v3, un modelo FastConformer-TDT de 600 millones de parametros con vocabulario SentencePiece de 8.192 tokens, adaptado al habla coloquial bulgara contemporanea con terminologia tecnica en ingles.

El problema que aborda es concreto: los modelos ASR genericos para bulgaro suelen estar entrenados con habla leida o de locutor de informativos, y fallan cuando el hablante mezcla terminos tecnicos en ingles dentro de frases bulgaras (por ejemplo, "data center-а" o "developer-ски"). El modelo base transcribe esos terminos de forma defectuosa o los translitera a cirilico roto. Segun la model card, GovorBG reduce los errores en ese escenario real en un 42,5 % y mejora ademas el bulgaro estandar limpio (FLEURS) en un 22,4 %.

Es relevante porque demuestra que un modelo de 0,6B fine-tuneado con datos especificos de dominio puede superar a un ensemble docente de 90B en el benchmark objetivo, y porque cubre un nicho poco atendido: podcasts tecnicos, reuniones de ingenieria y charlas en vivo en bulgaro con code-switching.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (transducer) |
| Parametros totales | 600M (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ASR; ventana de audio segun NeMo) |
| Tipos de cuantizacion | no disponible (formato nativo NeMo; el repo MLX companion exporta a bf16) |
| Idiomas soportados | bulgaro (bg), ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | .nemo (archivo NeMo nativo, 2,5 GB); companion en MLX |
| Modelo base | nvidia/parakeet-tdt-0.6b-v3 |
| Vocabulario | SentencePiece, 8.192 tokens |
| Entrada de audio | WAV/FLAC mono a 16 kHz |
| Libreria | NeMo (nemo_toolkit[asr]) |
| Tamano del repo | 2,5 GB |

## Arquitectura y entrenamiento

El modelo parte de nvidia/parakeet-tdt-0.6b-v3, un transducer FastConformer-TDT de 0,6B parametros con vocabulario SentencePiece de 8.192 tokens. La arquitectura TDT (Token-and-Duration Transducer) predice simultaneamente tokens y su duracion, lo que reduce el coste computacional frente a transducers clasicos y permite decodificacion rapida en tiempo real.

El fine-tuning se realizo sobre un corpus de 433,84 horas y 128.650 segmentos, con 0 tokens `<unk>`. Del total, 401,01 horas corresponden a bulgaro hablado con diarizacion y eliminacion de solapamientos, cubriendo charlas de ingenieria de software, podcasts de negocios y startups, entrevistas tecnicas y clases educativas, con diversidad de hablantes y microfonos. Se aplico aislamiento estricto de hablantes y canales entre train y eval usando pyannote/speaker-diarization-community-1. La model card menciona un "Top-3 Model Soup" de pesos exportados a bf16 MLX para evaluacion. No se detalla en la informacion disponible si hubo RLHF, DPO ni la composicion exacta del resto del corpus.

## Capacidades

- Transcripcion de voz a texto en bulgaro hablado moderno y coloquial.
- Code-switching bulgaro-ingles: reconoce terminos tecnicos y de producto en ingles dentro de frases bulgaras, incluyendo sufijos gramaticales bulgaros adjuntos a palabras inglesas (por ejemplo, "data center-а", "developer-ски").
- Recuperacion de marcas y nombres propios en habla natural (la model card cita "Claude" como ejemplo de recuperacion frente al modelo base).
- Reconocimiento de particulas discursivas y muletillas bulgaras ("нали", "ами", "такова").
- Transcripcion por lotes en GPU con NeMo.
- Exportacion a ONNX y TensorRT desde el archivo .nemo.
- Companion MLX para Apple Silicon (M1-M5) con 51x-77x tiempo real.
- Soporte de hotwords IT en modo de decodificacion `tsbeam4` (mejora adicional de terminos tecnicos).
- No se mencionan capacidades de vision, audio generativo, tool calling ni agentes.

## Casos de uso

- Transcripcion de podcasts tecnicos en bulgaro con terminologia inglesa: el modelo mantiene los terminos en ingles en lugar de transliterarlos a cirilico roto, lo que reduce la correccion manual posterior en flujos de publicacion de episodios.
- Actas de reuniones de ingenieria en vivo: con audio de microfonos imperfectos y salas con ruido, el modelo transcribe discusiones con nombres de productos y jerga tecnica, adecuado para generar resumenes y notas de reunion.
- Subtitulado de charlas y meetups: la arquitectura TDT y el companion MLX (51x-77x tiempo real) permiten transcripcion cercana a tiempo real en portatiles Apple Silicon para charlas presenciales.
- Entrevistas tecnicas y procesos de seleccion: transcripcion de conversaciones mixtas bulgaro-ingles donde el candidato mezcla terminos de software, util para evaluacion y documentacion.
- Clases y material educativo: transcripcion de lecturas con habla coloquial y prestamos del ingles, con recall mejorado de muletillas discursivas que aportan contexto en la transcripcion literal.
- Pipeline de analisis de contenido en bulgaro: integracion via NeMo en servidores CUDA para procesar lotes de audio de canales de YouTube o archivos de podcast, con exportacion a ONNX/TensorRT para despliegue optimizado.
- Investigacion en ASR code-switching: benchmark de referencia para evaluar tecnicas de fine-tuning en escenarios de mezcla de idiomas con un modelo pequeno (0,6B).

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados sobre dos benchmarks no vistos: `gold_v0_5` (84 clips verificados por humanos, 21,8 min, podcasts y meetups tecnicos bulgaro-ingles de canales y hablantes no vistos) y `google/fleurs` `bg_bg/test` (658 clips, 111,4 min, bulgaro estandar leido).

| Benchmark y metrica | Stock parakeet-tdt-0.6b-v3 | GovorBG (Greedy) | GovorBG (tsbeam4 + hotwords IT) | Mejora vs. stock |
|---|---|---|---|---|
| gold_v0_5 Clean WER | 17,47 % | 10,36 % | 10,04 % | -7,43 pts (42,5 % menos errores) |
| gold_v0_5 Clean CER | 8,50 % | 4,93 % | 4,72 % | -3,78 pts (44,5 % menos errores de caracter) |
| gold_v0_5 Latin F1 (terminos ingleses en bulgaro) | 43,48 % | 74,81 % | 77,27 % | +33,79 pts |
| Tasa de ingles cirilizado (menor es mejor) | 25,95 % | 3,05 % | 2,29 % | -91 % palabras inglesas deformadas |
| Recall de muletillas discursivas | 28,12 % | 46,88 % | 50,00 % | +21,88 pts |
| Tokens latinos falsos en bulgaro puro | 0 | 0 | 0 | sin regresiones |
| FLEURS bg_bg/test Strict WER | 13,73 % | 10,77 % | 10,66 % | -3,07 pts (22,4 % menos errores) |
| FLEURS bg_bg/test Strict CER | 3,94 % | 3,05 % | 3,00 % | -23,9 % menos errores de caracter |

La model card destaca ademas que, en `gold_v0_5`, este estudiante de 0,6B supera al ensemble docente de 90B en GPU multi-etapa (12,28 % Clean WER) por mas de 2,2 puntos de WER.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 0,6B parametros en bf16 el peso del modelo ronda 1,2 GB, por lo que la inferencia en GPU requiere aproximadamente 2-4 GB de VRAM segun el lote y el backend.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible con NeMo; la model card indica Linux/CUDA como entorno de referencia. No se especifican modelos concretos (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, por el tamano del modelo; no se detallan modelos concretos verificados.
- Opciones de despliegue: NVIDIA NeMo (`nemo_toolkit[asr]`), exportacion a ONNX y TensorRT desde el archivo `.nemo`, transcripcion por lotes en GPU. Para Apple Silicon existe el companion `sk4l/GovorBG-Parakeet-0.6B-MLX` (1,2 GB, 51x-77x tiempo real).
- Latencia y throughput: no disponibles para la version NeMo; el companion MLX reporta 51x-77x tiempo real en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GovorBG-Parakeet-0.6B-NeMo | 0,6B | ventana segun NeMo | bg, en (code-switching) | CC-BY-4.0 | Hugging Face (NeMo y MLX) |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6B | ventana segun NeMo | multilingue (incluye bg, en) | CC-BY-4.0 | Hugging Face |
| GovorBG-Parakeet-0.6B-MLX | 0,6B | ventana segun MLX | bg, en | no disponible en la informacion | Hugging Face (companion) |

Frente al modelo base, GovorBG mejora el WER en habla real bulgaro-ingles en 7,43 puntos y en FLEURS en 3,07 puntos, con la misma licencia CC-BY-4.0. No se dispone de datos de otros modelos ASR bulgaros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; el entrenamiento se centra en habla tecnica y de podcasts, lo que puede sesgar el rendimiento hacia ese dominio.
- Riesgo de alucinacion: la model card reporta 0 tokens latinos falsos en bulgaro puro, pero no se documentan tasas de alucinacion en otros escenarios.
- Limitaciones de contexto o idioma: soporta solo bulgaro e ingles; el code-switching se evalua en la direccion bulgaro con inserciones en ingles. No hay datos sobre otros pares de idiomas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion; no se indican restricciones adicionales.
- Caveats para produccion: el formato nativo es `.nemo` y requiere NeMo en Linux/CUDA; la entrada debe ser audio mono a 16 kHz en WAV/FLAC. El modelo tiene solo 8 descargas y 0 likes en Hugging Face, por lo que la validacion comunitaria es minima. No se detallan requisitos de hardware especificos ni latencias para la version NeMo.

## Enlaces

- Hugging Face (NeMo): https://huggingface.co/sk4l/GovorBG-Parakeet-0.6B-NeMo
- Hugging Face (companion MLX): https://huggingface.co/sk4l/GovorBG-Parakeet-0.6B-MLX
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Libreria NeMo ASR: no disponible (sin enlace explicito en la informacion proporcionada)
