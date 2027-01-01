# Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix

## Resumen

openpilot-Chestnut-Tenstorrent-Tensix es un port a hardware Tenstorrent (arquitectura Tensix, chips Blackhole) de los 18 checkpoints oficiales de conduccion autonoma de commaai/openpilot (familia "big driving", conocida como Chestnut), desde Cinque v2 hasta Impala (0468a55e, 17 de diciembre de 2026). Lo publica Xylolabs como proyecto comunitario independiente y no esta afiliado a Tenstorrent Inc. El repositorio raiz incluye el checkpoint Impala en formato `bf16x2`.

El modelo no es un LLM: es un modelo de conduccion extremo a extremo que produce una salida de 18.452 valores por paso (trayectorias y predicciones del sistema openpilot) a partir de las entradas del vehiculo. El port utiliza la libreria `ttnn` (tt-metal) y un esquema de cuantizacion propietario `bf16x2`, que descompone cada matriz de pesos en dos mosaicos BF16 (parte alta y residuo) con sesgos en FP32 para aproximar la precision FP32 del modelo original.

Su relevancia radica en que demuestra la ejecucion de un modelo de conduccion de ~1.750 millones de parametros en un unico chip Blackhole p300c a batch 1, con una correlacion minima (PCC) frente a ONNX Runtime FP32 de 0,999999 o superior y velocidades de 1,88 a 2,24 FPS segun checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de conduccion de commaai, portado a Tensix/ttnn) |
| Parametros totales | no disponible (pesos de Impala: 1.747.750.140 bytes en bf16x2) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16x2 (pares de mosaicos BF16 alto + residuo, con sesgos FP32) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y npz (referencias oraculo), empaquetado para ttnn |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base de commaai; se limita a indicar que se portan los 18 checkpoints oficiales de `commaai/openpilot_driving_models` (familia big driving, "Chestnut"). El checkpoint raiz corresponde a Impala (hash 0468a55e, 17-12-2026) y existen subdirectorios por checkpoint: impala-v2-3b61cf0d, behavior-conditioning, warthog, springbock, mountain-dew (v0.11.2), entre otros hasta completar los 18.

La innovacion tecnica del port es el formato `bf16x2`, que divide cada matriz de pesos en dos mosaicos BF16 —parte alta y residuo— con sesgos en FP32, de modo que la inferencia en Tensix reproduce el comportamiento del modelo en FP32 con una correlacion minima (PCC) de 0,999999 a 1,000000 frente a ONNX Runtime sobre todos los inputs de prueba. El paquete incluye un interprete `TensixModel` y kernels propios (Copyright 2026 Jiyong Youn / Xylolabs Inc.). No se detalla en la informacion disponible el proceso de entrenamiento (tokens, datos, RLHF) del modelo base.

## Capacidades

- Inferencia de conduccion extremo a extremo: genera una salida de forma `(1, 18452)` por paso, correspondiente a las predicciones de trayectoria y estado del sistema openpilot.
- Ejecucion en hardware Tenstorrent Tensix (Blackhole) mediante `ttnn` 0.83.0, con batch 1 y sin captura de traza.
- Precision numerica equivalente a FP32 del modelo original: PCC >= 0,999999 frente a ONNX Runtime en todos los inputs de prueba.
- Multiples checkpoints seleccionables: 18 versiones oficiales, incluida la variante "Behavior Conditioning" y versiones como Impala, Warthog, Springbock o Mountain Dew.
- Verificacion reproducible: el paquete incluye una entrada de prueba (`oracle/references/seed-0.npz`) con su salida de referencia para validar la inferencia.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades multilingues: es un modelo de conduccion, no un modelo de lenguaje.
- No se menciona vision, audio ni modos de razonamiento en la informacion disponible.

## Casos de uso

- Validacion de ports en hardware Tenstorrent: ejecutar `drive.py` con la entrada oraculo y comprobar que la correlacion con la referencia ONNX Runtime es >= 0,999999 antes de desplegar un checkpoint.
- Investigacion en conduccion autonoma sobre acceleradores: comparar el comportamiento de distintos checkpoints (Impala, Warthog, Springbock, Behavior Conditioning) en un chip Blackhole sin depender de GPUs NVIDIA.
- Integracion en pipelines de simulacion: alimentar el modelo con secuencias de entrada sinteticas o de simulador y obtener trayectorias a ~2 FPS para evaluar escenarios de conduccion.
- Benchmarking de rendimiento y consumo: usar la tabla de FPS, latencia y potencia del repositorio para medir el rendimiento de un Blackhole p300c con cada checkpoint.
- Prototipado de sistemas openpilot en plataformas no x86/GPU: emplear el interprete `TensixModel` como referencia para portar el pipeline a otros acceleradores Tensix (por ejemplo Wormhole, aunque no hay datos de rendimiento en la card).
- Evaluacion comparativa de cuantizacion: analizar el impacto de `bf16x2` frente a FP32 usando la metrica PCC minima publicada por checkpoint y los archivos de referencia incluidos.
- Reproducibilidad academica: disponer de pesos fijados por hash de checkpoint (0468a55e, 3b61cf0d, etc.) para replicar experimentos de conduccion de commaai sobre hardware alternativo.

## Benchmarks y rendimiento

Datos publicados en la model card para un chip Blackhole p300c, batch 1, sin captura de traza:

| Modelo | Fecha | Bytes de pesos | FPS (Blackhole) | PCC minima |
|---|---|---:|---:|---:|
| Impala (0468a55e) | 2026-12-17 | 1.747.750.140 | 2,09 | 0,999999 |
| Impala v2 (3b61cf0d) | 2026-12-15 | 1.752.781.804 | 2,24 | 1,000000 |
| Behavior Conditioning | 2026-12-09 | 1.755.010.356 | 2,15 | 1,000000 |
| Warthog | 2026-12-09 | 1.752.781.804 | 2,24 | 1,000000 |
| Springbock | 2026-12-09 | 1.752.781.804 | 1,88 | 1,000000 |
| Mountain Dew (v0.11.2) | 2026-10-13 | 1.804.221.300 | 2,01 | 1,000000 |

No se han publicado resultados de benchmarks en la informacion disponible para el modelo base de commaai (metricas de conduccion como desplazamiento lateral, colisiones, etc.); el repositorio remite a BENCHMARKS.md para el indice completo de 18 checkpoints, latencia y potencia, que no se reproduce en la informacion proporcionada.

## Requisitos de hardware

- Hardware objetivo: un chip Tenstorrent Blackhole (probado en Blackhole p300c), con batch 1.
- Memoria: el checkpoint Impala ocupa 1.747.750.140 bytes en `bf16x2` (~1,63 GiB de pesos), segun la columna "Weight Bytes"; no se especifica el pico de memoria durante la inferencia.
- No cabe en GPU consumer: el modelo esta empaquetado para `ttnn` y kernels Tensix, no para CUDA, ROCm ni llama.cpp/Ollama.
- Software: Python 3.10 o 3.12 en Linux, `ttnn==0.83.0`, numpy, ml_dtypes, safetensors y huggingface_hub.
- Despliegue: interprete `TensixModel` sobre `ttnn.open_device(device_id=0)`; no se mencionan vLLM, TGI ni otros servidores de inferencia.
- Rendimiento: 1,88 - 2,24 FPS por chip segun checkpoint, sin captura de traza (lo que, segun la card, implicaria margen de mejora con traza).
- La descarga completa del repositorio es de 16,2 GB al incluir los 18 checkpoints; cada checkpoint individual se descarga con `--include "<slug>/bf16x2/*"`.

## Comparativa con modelos similares

| Modelo | Parametros (bytes de pesos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix (Impala) | 1.747.750.140 bytes | no disponible | 2,09 FPS (Blackhole p300c), PCC 0,999999 vs ONNX FP32 | MIT | Hugging Face, 104 descargas |
| commaai/openpilot_driving_models (upstream) | no disponible | no disponible | referencia FP32 en ONNX Runtime; sin datos de FPS | no disponible en la informacion | Hugging Face |
| Otros ports a aceleradores (p. ej. GPU/CUDA) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros ports ni de modelos de conduccion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de conduccion, no un LLM: la mayor parte de las capacidades tipicas (texto, codigo, razonamiento, tool calling) no aplican.
- Solo funciona en hardware Tenstorrent Tensix con `ttnn==0.83.0`; no hay soporte documentado para CUDA ni CPU.
- El checkpoint raiz corresponde solo a Impala; usar otra version exige descargar el subdirectorio `<slug>/bf16x2/` correspondiente.
- No se describe el proceso de entrenamiento, datos, sesgos ni limitaciones del modelo base de commaai en la informacion disponible; las limitaciones de seguridad de la conduccion autonoma (alucinacion de trayectorias, fallos ante escenarios no vistos) no se evaluan en la card.
- Las cifras de FPS son de un unico chip Blackhole p300c a batch 1 y sin captura de traza; no existen datos para otros chips (Wormhole, Grayskull) en la informacion proporcionada.
- Proyecto comunitario independiente, no afiliado a Tenstorrent Inc.; "Tenstorrent", "Tensix", "Blackhole" y "Wormhole" son marcas de Tenstorrent Inc.
- La licencia MIT se aplica al port y al empaquetado; los modelos upstream son Copyright (c) 2018 Comma.ai, Inc. No se detalla en la informacion si hay restricciones adicionales de uso comercial de los modelos de conduccion upstream.
- No se dispone de datos de idiomas, contexto ni parametros activos; cualquier uso que dependa de esas cifras debe consultarse en la ficha de los modelos upstream.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/commaai/openpilot_driving_models
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-chestnut-tenstorrent-tensix/
- Repositorio tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md local: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/openpilot-Chestnut-Tenstorrent-Tensix/blob/main/LICENSE
