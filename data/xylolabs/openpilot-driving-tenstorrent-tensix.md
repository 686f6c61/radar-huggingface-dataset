# Xylolabs/openpilot-driving-Tenstorrent-Tensix

## Resumen

Xylolabs/openpilot-driving-Tenstorrent-Tensix es una colección de ports en formato `ttnn` de los checkpoints de conducción autónoma de comma.ai/openpilot, adaptados para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante la librería ttnn y el stack tt-metal. El repositorio agrupa 29 checkpoints pequeños (35 grafos en total), desde la versión v0.8.0 hasta Scarab (2026-12-14), y el directorio raíz `bf16x2/` incluye por defecto la versión más reciente, Scarab (`64dce15d25`).

El problema que resuelve es doble: por un lado, permitir la inferencia de los modelos de conducción de openpilot en hardware de Tenstorrent, que no cuenta con soporte nativo desde el ecosistema de PyTorch/ONNX; por otro, hacerlo con una técnica propia de cuantización (`bf16x2`) que divide cada matriz de pesos en tiles pareados de BF16 (parte alta y residual) con sesgos en FP32, reduciendo el uso de memoria sin perder precisión significativa respecto a ONNX Runtime FP32 (correlación mínima reportada de 1.000000 en los últimos checkpoints).

Es relevante ahora porque el ecosistema de Tenstorrent está creciendo (Blackhole p300c, Wormhole) y la comunidad necesita ports funcionales de modelos reales de producción. Este repo, con licencia MIT y ~4.1 GB de tamaño, ofrece un punto de entrada reproducible con un script de ejemplo que corre sobre un único chip Blackhole a 13,26-18,03 FPS según checkpoint.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conducción de openpilot (arquitectura interna no detallada en la card); empaquetado como grafo Tensix con kernel `ttnn` |
| Parametros totales | 169.372.317 (Scarab, 2026-12-14); varía según checkpoint: 154.465.061 (Mountain Dew v0.11.2), 222.611.101 (Rebellious Hope v0.10.x) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de conducción por frame, sin ventana de contexto textual) |
| Tipos de cuantizacion | `bf16x2` (tiles pareados de BF16 para cada matriz de pesos con sesgos FP32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `bf16x2` para `ttnn` (safetensors-like tiles Tensix) + archivos `oracle/references/*.npz` para validación |

## Arquitectura y entrenamiento

Los checkpoints son ports de los modelos `commaai/openpilot` (Copyright 2018, Comma.ai), que en openpilot sirven para inferencia de percepción y política de conducción en tiempo real desde vídeo de cámara. La model card no detalla la arquitectura interna (capas, atención, convoluciones), paramétricos por checkpoint ni el dataset de entrenamiento; solo indica el tamaño de los pesos y que existen variantes `vision` y `policy` en algunas releases divididas.

La innovación técnica destacable es el empaquetado `bf16x2` implementado por Xylolabs: cada matriz se descompone en dos tiles BF16 (alta y residual) con sesgos FP32, un esquema de doble precisión efectiva que reduce el tamaño de pesos manteniendo correlación prácticamente unitaria contra la referencia ONNX FP32. El repo incluye kernels Tensix propios, un intérprete `TensixModel` y referencias NPZ por seed para validar que la salida del hardware coincide con la referencia. No se ha publicado información sobre entrenamiento, uso de RLHF/DPO ni composición del dataset de origen.

## Capacidades

- Inferencia de conducción autónoma de extremo a extremo compatible con los modelos de openpilot (percepción y política).
- Soporte de hardware Tenstorrent Tensix (Blackhole, Wormhole) a través de la librería `ttnn` y el stack `tt-metal`.
- Validación numérica contra referencias ONNX Runtime FP32 con métrica PCC por entrada de test.
- Ejecución por grafos independientes (35 grafos catalogados) y variantes `vision`/`policy` en releases divididas.
- Carga reproducible mediante `hf download` y ejecución con un único chip Blackhole (ejemplo oficial a batch 1).
- Compatibilidad con entorno Python 3.10 y 3.12, numpy, ml_dtypes, safetensors y huggingface_hub.
- No se reportan capacidades de generación de texto, tool calling, agentes, visión general, audio, ni multilingüismo.

## Casos de uso

- Prototipado de inferencia de conducción en hardware Tenstorrent: ejecutar los checkpoints de openpilot sobre un Blackhole p300c para medir viabilidad de despliegue fuera de GPU, usando el script oficial con `oracle/references/seed-0.npz`.
- Validación de paridad numérica: comparar la salida del interpreter `bf16x2` contra la referencia ONNX FP32 mediante correlación de Pearson, útil para pipelines de portado y verificación de kernels Tensix.
- Investigación en cuantización `bf16x2`: usar los checkpoints como banco de pruebas para evaluar el esquema de tiles pareados BF16 + sesgos FP32 en modelos de producción.
- Benchmarking de latencia y throughput en Blackhole/Wormhole: los FPS reportados (13,26-18,03 a batch 1 sin trace capture) permiten comparar checkpoints y optimizaciones de kernel.
- Integración en stacks `tt-metal`: usar `ttnn==0.83.0` y el intérprete `TensixModel` como base para portar otros modelos de openpilot o comparar contra implementaciones ONNX.
- Reproducción histórica de releases de openpilot: el repo indexa 29 checkpoints desde v0.8.0 hasta Scarab, lo que permite reproducir experimentos con versiones concretas (`v0-10-x`, `v0-11-2-65a08adc`, etc.).

## Benchmarks y rendimiento

| Modelo | Fecha | Bytes de pesos | FPS en Blackhole (batch 1, sin trace) | Min PCC vs ONNX FP32 |
|---|---|---:|---:|---:|
| Scarab (`64dce15d25`) | 2026-12-14 | 169.372.317 | 13,26 | 1,000000 |
| Crumbly Cheddar (`c162fdcc02`) | 2026-11-25 | 169.372.317 | 13,49 | 1,000000 |
| Cheddar (`b3ab22efe1`) | 2026-11-17 | 169.372.701 | 13,46 | 1,000000 |
| Mountain Dew (`v0.11.2`) (`65a08adc`) | 2026-10-14 / 2026-10-23 | 154.465.061 | 18,03 | 1,000000 |
| Rebellious Hope (`v0.10.x`) | 2026-07-27 | 222.611.101 | 12,08 | 1,000000 |

El índice completo de 35 grafos con latencias y consumo eléctrico está referenciado en `BENCHMARKS.md` del repositorio, pero esos datos no están incluidos en la información proporcionada. No se reportan MMLU, HumanEval, GSM8K ni benchmarks de texto estándar por tratarse de un modelo de conducción.

## Requisitos de hardware

- VRAM/BRAM del acelerador: los pesos por checkpoint ocupan entre ~154 y ~223 MB (BF16 pareado en dos tiles), muy por debajo de la capacidad de un solo chip Blackhole p300c; el repo completo pesa 4,1 GB porque agrupa múltiples checkpoints.
- Hardware objetivo: Tenstorrent Blackhole p300c (métricas oficiales a batch 1) y Wormhole (soportados por `tt-metal`; sin cifras de rendimiento en la card).
- GPU convencional (A100, H100, RTX 4090): no soportadas de forma nativa por este port, que depende de kernels Tensix; para ejecutar los modelos originales en GPU habría que usar las releases de `commaai/openpilot`.
- Despliegue: `ttnn==0.83.0`, `numpy`, `ml_dtypes`, `safetensors` y `huggingface_hub`; el ejemplo oficial usa `ttnn.open_device` + `TensixModel(device).run(feed)`.
- Latencia/throughput: 13,26-18,03 FPS con un solo chip Blackhole p300c a batch 1 sin trace capture (ver tabla de benchmarks); el uso de trace capture puede mejorar el rendimiento pero no se reportan cifras.
- Entorno recomendado: Linux con Python 3.10 o 3.12.

## Comparativa con modelos similares

| Modelo | Parametros | Hardware objetivo | Licencia | Rendimiento |
|---|---|---|---|---|
| Xylolabs/openpilot-driving-Tenstorrent-Tensix | ~154-223 M por checkpoint | Tenstorrent Blackhole/Wormhole (`ttnn`) | MIT | 12,08-18,03 FPS, Min PCC 1,000000 vs ONNX FP32 |
| commaai/openpilot (checkpoints originales) | Mismos tamaños, sin cuantización `bf16x2` | GPU/CPU (PyTorch/ONNX) | MIT (Comma.ai, Inc.) | No disponible en la información proporcionada |
| ONNX Runtime FP32 (referencia del repo) | Mismos pesos en FP32 | CPU/GPU genérica | No aplica | Uso como oráculo de precisión (PCC) |

No se dispone de otros ports comparables a Tensix en la información proporcionada; la comparativa se limita a la versión original de openpilot y a la referencia ONNX Runtime FP32.

## Limitaciones y advertencias

- Alcance restringido: el modelo es un port de inferencia para conducción; no es un modelo de lenguaje general ni soporta tareas de texto, tool calling o agentes.
- Acoplamiento al ecosistema Tenstorrent: requiere `ttnn==0.83.0` y `tt-metal`; no se ejecuta en CUDA, ROCm ni CPU estándar sin una reimplementación.
- Rendimiento modesto en FPS (13-18 FPS a batch 1 sin trace capture) para lo que un sistema de conducción en producción podría requerir; la card no aclara si es suficiente para uso real en vehículo.
- Sin datos de entrenamiento ni de sesgos publicados; la model card no describe composición del dataset ni metodologías de evaluación subjetiva.
- Cuantización `bf16x2`: aunque el Min PCC reportado es 1,000000 frente a ONNX FP32, la métrica es correlación global sobre las entradas de test; podría no capturar errores localizados en regiones críticas de conducción.
- Licencia MIT del port, pero los pesos derivan de `commaai/openpilot` (MIT también). Se debe respetar la atribución a Comma.ai y a Jiyong Youn/Xylolabs; el proyecto es comunidad independiente sin afiliación con Tenstorrent.
- Uso de marcas: Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.; la card advierte que no hay patrocinio ni respaldo oficial.
- Sin métricas de consumo eléctrico, latencia por capa ni comportamiento con batch > 1 incluidas en la información proporcionada; habría que consultar `BENCHMARKS.md`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/openpilot-driving-Tenstorrent-Tensix
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-driving-tenstorrent-tensix/
- Repositorio ttnn/tt-metal: https://github.com/tenstorrent/tt-metal
- Repositorio openpilot (modelos originales): https://github.com/commaai/openpilot
- Repositorio `tensix-bfp-gptq` (assets citados en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla completa de benchmarks (referenciada en la card): BENCHMARKS.md dentro del repo
