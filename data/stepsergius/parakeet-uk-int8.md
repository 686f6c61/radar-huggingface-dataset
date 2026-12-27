# stepsergius/parakeet-uk-int8

## Resumen

Parakeet UK int8 es una conversion a ONNX y cuantizacion a 8 bits del modelo de reconocimiento automatico del habla (ASR) `ihnatov-yuri/parakeet-tdt-0.6b-v3-uk`, un fine-tuning del NVIDIA Parakeet TDT 0.6B v3 orientado a ucraniano e ingles. El modelo lo publica el usuario stepsergius y esta empaquetado para el runtime sherpa-onnx, pensado para integrarse en la aplicacion Klavko para Windows.

La pieza original es un transductor TDT (Token-and-Duration Transducer) de la familia NeMo, con aproximadamente 0,6 mil millones de parametros y arquitectura encoder-decoder-joiner. Esta variante reduce el peso del repositorio a unos 0,7 GB mediante cuantizacion int8 selectiva, lo que la hace apta para inferencia en CPU y en equipos de consumo sin GPU dedicada.

Su relevancia radica en que permite desplegar ASR ucraniano-ingles de forma local y sin dependencias de framework de Python, gracias al formato ONNX y al runtime sherpa-onnx. La licencia CC BY 4.0 del modelo base se mantiene, lo que facilita el uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (encoder-decoder-joiner), NeMo TDT; encoder y decoder en ONNX |
| Parametros totales | ~0,6 B (heredados del base `parakeet-tdt-0.6b-v3`) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (MatMul y convoluciones pointwise del encoder, y joiner); depthwise y primeras convoluciones del encoder y decoder completo en fp32 |
| Idiomas soportados | ucraniano (uk), ingles (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX int8 (`encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx`) + `tokens.txt` |
| Tamano del repositorio | 0,7 GB |
| Runtime | sherpa-onnx (libreria `sherpa-onnx`) |
| Pipeline | automatic-speech-recognition |
| Modelo base | `ihnatov-yuri/parakeet-tdt-0.6b-v3-uk` (version 3, 30 de octubre de 2026) |

## Arquitectura y entrenamiento

El modelo es un transductor TDT de NeMo: un encoder que procesa la señal de audio, un decoder que genera la secuencia de tokens y un joiner que combina ambas representaciones y predice el simbolo y su duracion en un solo paso. El fine-tuning original parte de NVIDIA Parakeet TDT 0.6B v3 y lo especializa en ucraniano e ingles.

La conversion realizada aqui coloca los pesos en un grafo ONNX con la misma arquitectura (`make_uk_onnx.py`) y aplica cuantizacion a 8 bits sobre las operaciones MatMul y convoluciones pointwise del encoder, asi como sobre el joiner. Las convoluciones depthwise, las primeras convoluciones del encoder y el decoder completo permanecen en fp32, a pesar del nombre del fichero `decoder.int8.onnx`. No se publican datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla en ucraniano e ingles.
- Salida de texto a partir de audio, con transcripcion con marcas de tiempo implícitas del propio modelo TDT.
- Inferencia local sin GPU dedicada gracias al formato ONNX int8 y al runtime sherpa-onnx.
- Integracion en aplicaciones de escritorio y moviles mediante las APIs de sherpa-onnx (C++, Python, etc.).
- Soporte multilingue limitado a ucraniano e ingles.
- No se documentan capacidades de vision, audio-vision, tool calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripcion de reuniones en ucraniano y ingles: el modelo convierte audio en texto en local, sin enviar datos a la nube, util en entornos con requisitos de privacidad.
- Subtitulado de video para contenido ucraniano: el ASR permite generar subtitulos de forma automatizada en un pipeline de postproduccion.
- Asistentes de voz de escritorio: al empaquetarse como ONNX y funcionar con sherpa-onnx, se puede incrustar en aplicaciones Windows como Klavko para dictado y comandos de voz.
- Atencion al cliente en zonas con bajo ancho de banda: al ejecutarse en CPU, permite transcripcion local sin depender de servicios externos.
- Accesibilidad para personas sordas: transcripcion en tiempo real de conversaciones en ucraniano e ingles.
- Procesamiento de llamadas y archivos de audio en servidor sin GPU: el int8 reduce la huella de memoria, aunque el throughput en CPU depende del hardware.
- Generacion de notas a partir de grabaciones academicas o periodisticas en ucraniano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de WER, WER relativo, MMLU ni otras metricas en la model card ni en la informacion del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser int8 con partes en fp32, el repositorio ocupa 0,7 GB; el pico de memoria en inferencia es del orden de 1-2 GB, dependiendo del tamano del audio y del runtime.
- GPU recomendadas: no disponible para esta conversion concreta; el modelo original Parakeet TDT 0.6B suele ejecutarse en GPUs NVIDIA, pero esta version esta pensada para CPU.
- Cabida en consumer GPU: si, aunque el objetivo es ejecucion en CPU; funciona en cualquier portatil o equipo de escritorio reciente sin GPU dedicada.
- Opciones de despliegue: sherpa-onnx (runtime principal), exportacion a otros motores ONNX Runtime; no se mencionan vLLM, llama.cpp ni TGI (no aplican a ASR).
- Latencia y throughput estimados: no disponibles en la informacion suministrada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stepsergius/parakeet-uk-int8 | ~0,6 B | ucraniano, ingles | ONNX int8 | CC BY 4.0 | Hugging Face |
| ihnatov-yuri/parakeet-tdt-0.6b-v3-uk | ~0,6 B | ucraniano, ingles | NeMo / PyTorch | CC BY 4.0 | Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | ingles y otros (no se detalla) | NeMo / PyTorch | CC BY 4.0 | Hugging Face |

La comparacion con Whisper (OpenAI) u otros modelos ASR no se puede detallar con datos de la informacion disponible. La diferencia principal de esta ficha es la cuantizacion int8 y el formato ONNX para sherpa-onnx, que no ofrecen el modelo base ni el original de NVIDIA.

## Limitaciones y advertencias

- Solo cubre ucraniano e ingles; otros idiomas ucranianos o mezclas con otros idiomas no estan soportados.
- La cuantizacion int8 puede introducir degradacion en la precision de la transcripcion respecto al modelo fp32 original; no se publican metricas de WER comparativas.
- El decoder completo esta en fp32 a pesar del nombre `decoder.int8.onnx`, por lo que el ahorro de memoria es menor de lo que sugiere el nombre.
- La licencia CC BY 4.0 exige atribucion y puede aplicarse a usos comerciales, pero hay que citar adecuadamente a los autores originales; los autores del modelo base no respaldan esta conversion.
- Es un modelo puramente ASR: no admite tool calling, razonamiento ni otros modos generativos.
- Las etiquetas de idioma del repositorio (uk, en) son las unicas documentadas; no hay informacion sobre robustez ante ruido, acentos o audio de baja calidad.
- No se publican datos de latencia ni de consumo de memoria en escenarios reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stepsergius/parakeet-uk-int8
- Modelo base: https://huggingface.co/ihnatov-yuri/parakeet-tdt-0.6b-v3-uk
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Sitio del autor original: https://ihnatov.nl
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
