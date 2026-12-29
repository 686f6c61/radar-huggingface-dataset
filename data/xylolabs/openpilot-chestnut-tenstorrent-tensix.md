# Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix

## Resumen

openpilot Chestnut para Tenstorrent Tensix es un port comunitario de los 18 checkpoints oficiales de conduccion de commaai/openpilot_driving_models al formato `bf16x2` para hardware Tenstorrent (arquitectura Tensix). Lo publica Xylolabs, un proyecto independiente no afiliado a Tenstorrent ni a comma.ai. El modelo resuelve la inferencia de la politica de conduccion de openpilot (prediccion de trayectoria, salidas de control y estado) sobre aceleradores Tenstorrent Blackhole y Wormhole en lugar de GPU NVIDIA u otros aceleradores convencionales.

El repo pesa 16,2 GB e incluye los 18 checkpoints de la familia "big driving" (Chestnut), desde Cinque v2 hasta Impala (`0468a55e`, 2026-12-17). El checkpoint raiz `bf16x2/` corresponde a Impala. Cada checkpoint pesa aproximadamente 1,75 GB en pesos, con salida de forma `(1, 18452)` en batch 1. La libreria de ejecucion es `ttnn` (Tenstorrent Neural Network), con un interprete propio `TensixModel` incluido en el repo.

La relevancia actual es que permite ejecutar los modelos de conduccion de openpilot sobre silicio Tenstorrent con precision numerica muy alta respecto a ONNX Runtime FP32 (PCC minimo 0,999999240 en Impala), lo que abre la puerta a despliegues de conduccion asistida sobre hardware no-NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoints de conduccion de commaai/openpilot_driving_models; el port usa tiles `bf16x2` con sesgos FP32) |
| Parametros totales | no disponible (pesos por checkpoint: ~1,75 GB en BF16, lo que sugiere del orden de ~875 M parametros, dato no confirmado por el autor) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (modelo de conduccion, no de lenguaje) |
| Tipos de cuantizacion | `bf16x2` (matriz dividida en tiles BF16 alto + residual BF16, con sesgos FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `ttnn`, interprete `TensixModel`) |

## Arquitectura y entrenamiento

No se dispone de detalles de arquitectura interna en la informacion proporcionada. El modelo base es `commaai/openpilot_driving_models`, la familia de modelos de conduccion de openpilot, y el port cubre los 18 checkpoints "big driving" (Chestnut): Cinque v2, Impala, Impala v2, Behavior Conditioning, Warthog, Springbock, Mountain Dew y anteriores. La salida del modelo en batch 1 tiene forma `(1, 18452)`.

La innovacion tecnica del port es el esquema `bf16x2`: cada matriz de pesos se divide en tiles BF16 de alta precision y residual, con sesgos en FP32, para acercar la precision a FP32 sobre hardware Tensix sin duplicar el coste de almacenamiento. El repo incluye un interprete `TensixModel`, kernels y empaquetado propios (Copyright 2026 Jiyong Youn / Xylolabs Inc.). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO; el modelo base es de conduccion, no de lenguaje.

## Capacidades

- Prediccion de trayectoria y salidas de control para conduccion asistida (openpilot), con vector de salida de 18.452 valores por paso en batch 1.
- Ejecucion sobre hardware Tenstorrent Tensix (Blackhole p300c, Wormhole) mediante `ttnn` 0.83.0.
- Port de 18 checkpoints oficiales de commaai, seleccionables por slug (`bf16x2/` para Impala, `<slug>/bf16x2/` para versiones anteriores).
- Alta fidelidad numerica frente a ONNX Runtime FP32 (PCC minimo 0,999999240 en Impala; 0,999999961 en varios checkpoints).
- Incluye un input de prueba (`oracle/references/seed-0.npz`) para validacion rapida.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Validacion de ports en hardware Tenstorrent: ejecutar `drive.py` con el input de prueba y comprobar que la correlacion con ONNX Runtime supera 0,999999, como paso previo a integrar el modelo en una pipeline de conduccion.
- Investigacion de cuantizacion `bf16x2`: usar el repo como referencia para estudiar la perdida de precision de tiles BF16 + residual frente a FP32 en modelos de conduccion.
- Benchmarking de silicio Tenstorrent: medir FPS en Blackhole p300c (2,09 FPS en Impala, 2,24 FPS en Impala v2 y Warthog) para evaluar el rendimiento de la arquitectura Tensix en cargas de vision/conduccion.
- Comparacion de checkpoints de openpilot: ejecutar los 18 checkpoints con el mismo input y comparar salidas para estudiar la evolucion de la politica de conduccion entre versiones (Cinque v2 a Impala).
- Prototipado de conduccion asistida sobre hardware no-NVIDIA: desplegar el modelo en una placa Tenstorrent para experimentar con openpilot fuera del ecosistema CUDA.
- Analisis de consumo y latencia: el repo publica latencia y potencia en `BENCHMARKS.md`, util para dimensionar sistemas embebidos de conduccion con restricciones termicas y de energia.
- Reproducibilidad de inferencia: usar el input `seed-0.npz` y la correlacion con ONNX Runtime como test de regresion en CI para cambios en kernels o empaquetado.

## Benchmarks y rendimiento

Datos publicados en la model card (Blackhole p300c, batch 1, sin trace capture):

| Checkpoint | Fecha | Bytes de pesos | FPS en Blackhole | Min PCC vs ONNX FP32 |
|---|---|---:|---:|---:|
| Impala (`0468a55e`, raiz) | 2026-12-17 | 1.747.750.140 | 2,09 | 0,999999240 |
| Impala v2 (`3b61cf0d`) | 2026-12-15 | 1.752.781.804 | 2,24 | 0,999999961 |
| Behavior Conditioning | 2026-12-09 | 1.755.010.356 | 2,15 | 0,999999951 |
| Warthog | 2026-12-09 | 1.752.781.804 | 2,24 | 0,999999961 |
| Springbock | 2026-12-09 | 1.752.781.804 | 1,88 | 0,999999961 |
| Mountain Dew (`v0.11.2`) | 2026-10-13 | 1.804.221.300 | 2,01 | 0,999999961 |

El indice completo de 18 checkpoints, latencia y potencia esta en `BENCHMARKS.md` del repo. No se han publicado resultados de benchmarks de conduccion (por ejemplo, errores de trayectoria o metricas de openpilot) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: cada checkpoint pesa ~1,75 GB en `bf16x2`; el repo completo ocupa 16,2 GB en disco.
- Hardware objetivo: Tenstorrent Blackhole (medido en p300c) y, segun el autor, arquitectura Tensix en general (Blackhole y Wormhole).
- No cabe en GPU consumer NVIDIA: el formato y la libreria (`ttnn`) son especificos de Tenstorrent; no hay pesos GGUF ni safetensors estandar para llama.cpp/Ollama.
- Despliegue: `ttnn==0.83.0`, `numpy`, `ml_dtypes`, `safetensors`, `huggingface_hub`; interprete `TensixModel` incluido en el repo. No se menciona soporte para vLLM, TGI ni llama.cpp.
- Latencia/throughput: 2,09 FPS (Impala) a 2,24 FPS (Impala v2, Warthog) en un Blackhole p300c a batch 1 sin trace capture. Con trace capture no se proporcionan datos.
- Entorno: Linux con Python 3.10 o 3.12.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Hardware | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs openpilot-Chestnut-Tenstorrent-Tensix | ~1,75 GB por checkpoint en bf16x2 | Tenstorrent Blackhole/Wormhole | 1,88-2,24 FPS en Blackhole p300c; PCC >= 0,999999240 | MIT | Hugging Face (Xylolabs) |
| commaai/openpilot_driving_models (original) | no disponible | GPU NVIDIA (ONNX Runtime) | no disponible | MIT (segun el repo del port) | Hugging Face (commaai) |
| Otros ports de openpilot a aceleradores alternativos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de conduccion, no un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- Solo funciona sobre hardware Tenstorrent con `ttnn`; no hay ruta de despliegue en GPU NVIDIA, CPU o Apple Silicon documentada.
- El rendimiento medido (2-2,24 FPS) es bajo para conduccion en tiempo real en un unico chip Blackhole p300c; no se documenta si con trace capture o varios chips se alcanzan tasas mayores.
- El port es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent ni por comma.ai; el soporte y mantenimiento dependen de Xylolabs.
- La licencia MIT cubre el port, pero el modelo base tiene Copyright (c) 2018 Comma.ai, Inc.; conviene revisar los terminos del modelo original antes de uso comercial.
- No se documentan sesgos, tasas de alucinacion ni limitaciones de idioma porque no aplican a un modelo de conduccion; no obstante, no se publican metricas de seguridad de conduccion en la informacion disponible.
- El checkpoint raiz corresponde a Impala; usar versiones anteriores requiere descargar el slug correspondiente, lo que aumenta el espacio en disco (16,2 GB el repo completo).
- No se especifica la arquitectura interna del modelo base ni el proceso de entrenamiento, lo que limita la evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/commaai/openpilot_driving_models
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/openpilot-chestnut-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio tensix-bfp-gptq (assets y kernels): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (indice de 18 checkpoints, latencia y potencia): incluido en el repo de Hugging Face
- LICENSE (MIT): incluido en el repo de Hugging Face
