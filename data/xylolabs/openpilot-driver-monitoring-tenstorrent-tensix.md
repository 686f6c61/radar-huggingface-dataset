# Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix

## Resumen

Este repositorio contiene ports para hardware Tenstorrent Tensix de los 26 checkpoints activos del sistema de monitorización de conductor (*driver monitoring*) de `commaai/openpilot`, desde la versión `v0.8.2` hasta `Super Leicht 2` (fechado el 16 de noviembre de 2026). Lo publica Xylolabs y no es un modelo de lenguaje: son redes neuronales de visión de pequeño tamaño (en torno a 24-25 MB de pesos por checkpoint) destinadas a inferencia de baja latencia sobre chips Tenstorrent Blackhole.

El formato de pesos empleado es `bf16x2`, una representación propietaria que divide cada matriz de pesos en dos baldosas BF16 (alta y residual) con sesgos en FP32, lo que permite ejecutar los modelos en el intérprete TT-NN de Tenstorrent manteniendo paridad numérica casi exacta frente a ONNX Runtime en FP32. La carpeta raíz `bf16x2/` contiene el checkpoint más reciente (`Super Leicht 2`, commit `f14f4ca608`, PR #39303) y los otros 25 checkpoints se distribuyen en subcarpetas con nombre `<slug>/bf16x2/`.

El interés práctico del repositorio es que ofrece una vía reproducible para desplegar los modelos de monitorización de conductor de openpilot sobre aceleradores Tenstorrent (TT-QuietBox 2 con Blackhole p300c) con latencias de 24-29 ms por inferencia y consumos de 34-36 W, algo relevante para quienes investigan o prototipan sistemas ADAS sobre hardware no-GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de visión para driver monitoring (arquitectura interna no disponible; ports de los checkpoints de commaai/openpilot) |
| Parametros totales | No disponible (tamaño de pesos por checkpoint: entre 24.061.288 y 24.971.808 bytes) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de 48 frames en las pruebas de paridad, 4 semillas x 12 frames) |
| Tipos de cuantizacion | `bf16x2` (matrices divididas en dos tiles BF16, alta y residual, con sesgos FP32) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Formato propio para TT-NN / Tenstorrent Tensix (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Los modelos subyacentes son los checkpoints de monitorización de conductor de `commaai/openpilot`, un proyecto de conducción asistida de código abierto. Xylolabs no entrena los modelos: realiza el port a Tenstorrent Tensix mediante un intérprete `bf16x2` en TT-NN. El esquema `bf16x2` separa cada matriz de pesos en dos bloques BF16 (parte alta y parte residual) y mantiene los sesgos en FP32, lo que permite aproximar la precisión de un modelo FP32 completo usando aritmética BF16 nativa del acelerador.

Las pruebas de paridad se realizaron con 48 frames por checkpoint (4 semillas x 12 frames) frente a ONNX Runtime en FP32 sobre un único chip Tenstorrent Blackhole p300c (TT-QuietBox 2, TT-NN, batch 1), obteniendo un coeficiente de correlación de Pearson (PCC) mínimo de 0,999999996 en los checkpoints más recientes. Los tiempos reportados provienen del intérprete Python eager `bf16x2` sin captura de traza, por lo que están limitados por el despacho desde host. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni técnicas de alineación (RLHF/DPO) de los modelos originales en la información proporcionada.

## Capacidades

- Inferencia de monitorización de conductor a partir de secuencias de frames de cámara (48 frames evaluados en paridad).
- Detección y seguimiento del estado del conductor (atención, somnolencia, distracción) según los checkpoints de openpilot.
- Ejecución sobre aceleradores Tenstorrent Blackhole mediante TT-NN.
- Compatibilidad con 26 checkpoints históricos de openpilot (desde `v0.8.2` hasta `Super Leicht 2`).
- No soporta generación de texto, tool calling, agentes, capacidades multilingües ni modo de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Prototipado de ADAS sobre hardware Tenstorrent: desplegar el checkpoint `Super Leicht 2` en un TT-QuietBox 2 para validar pipelines de monitorización de conductor fuera de GPUs convencionales, aprovechando los 34,83 FPS y 36,3 W medidos.
- Investigación de cuantización `bf16x2`: usar los 26 checkpoints como banco de pruebas para evaluar la pérdida de precisión de la representación BF16 dual frente a FP32 (PCC ≥ 0,999999994 en todos los checkpoints recientes).
- Comparativa de versiones de openpilot: ejecutar distintos checkpoints (`v0.11.2`, `Sleep Shadow Mode`, `Le Mans GT3`, etc.) sobre el mismo hardware para analizar la evolución de la precisión entre versiones.
- Integración en sistemas embebidos de automoción con presupuesto térmico ajustado: el consumo de 34-36 W por chip y las latencias de 24-29 ms encajan en plataformas con límites estrictos de potencia.
- Validación de paridad numérica: emplear el conjunto de 48 frames y las métricas PCC publicadas como referencia para verificar ports propios a otros backends.
- Reproducción de benchmarks: ejecutar el intérprete Python eager tal como se documenta para replicar los tiempos y consumos reportados en `BENCHMARKS.md`.
- Formación y demostración: usar el repositorio como ejemplo de port de modelos de visión de commaai a TT-NN con empaquetado reproducible.

## Benchmarks y rendimiento

Los datos disponibles corresponden a paridad numérica y rendimiento en un chip Tenstorrent Blackhole p300c (TT-QuietBox 2, TT-NN, batch 1, intérprete Python eager sin captura de traza):

| Modelo | Bytes de pesos | FPS Blackhole | Mediana (ms) | Potencia (W) | PCC mínimo (48f) |
|---|---:|---:|---:|---:|---:|
| Super Leicht 2 (último) | 24.971.808 | 34,83 | 28,71 | 36,3 | 0,999999996 |
| Super Leicht (v0.11.2) | 24.971.808 | 39,05 | 25,61 | 34,9 | 0,999999996 |
| Sleep Shadow Mode | 24.259.096 | 40,39 | 24,76 | 33,8 | 0,999999994 |
| v0.11.1 (3e7b31df) | 24.259.096 | 37,78 | 26,47 | 35,1 | 0,999999996 |
| Le Mans GT3 | 24.061.288 | 40,11 | 24,93 | 35,5 | 0,999999996 |

Los FPS se calculan como 1000 dividido por la mediana de latencia. Los resultados completos de los 26 checkpoints están en `BENCHMARKS.md` del repositorio. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) porque no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM equivalente: no aplica; el modelo se ejecuta en memoria del chip Tenstorrent. El tamaño de pesos por checkpoint es de ~24-25 MB.
- GPU recomendadas: ninguna; el repositorio está pensado para aceleradores Tenstorrent Blackhole (probado en Blackhole p300c dentro de TT-QuietBox 2).
- Compatibilidad con GPU de consumo: no disponible; el formato de pesos es específico de TT-NN y no se distribuye en GGUF ni safetensors.
- Opciones de despliegue: TT-NN (intérprete Python eager `bf16x2`) sobre `tenstorrent/tt-metal`; descarga mediante `hf download Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix --include "bf16x2/*"`.
- Latencia y throughput estimados: 24,76-28,71 ms de mediana y 34,83-40,39 FPS en Blackhole p300c con batch 1; consumo de 33,8-36,3 W.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs openpilot-driver-monitoring-Tenstorrent-Tensix | ~24-25 MB de pesos por checkpoint | No aplica (visión) | 34,83-40,39 FPS en Blackhole p300c; PCC ≥ 0,999999994 | MIT | Hugging Face, 38 descargas |
| commaai/openpilot (checkpoints originales) | Mismos checkpoints en formato original | No aplica | Ejecutables en GPU/CPU vía ONNX Runtime; sin datos de FPS en la información disponible | MIT (Copyright Comma.ai) | GitHub commaai/openpilot |
| Otros ports de openpilot a aceleradores | No disponible | No aplica | No disponible | No disponible | No disponible |

No se dispone de información sobre otros ports comparables de los checkpoints de driver monitoring de openpilot a hardware Tenstorrent u otros aceleradores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, ni capacidades multilingües, ni razonamiento multi-paso.
- Los tiempos publicados provienen del intérprete Python eager sin captura de traza y están limitados por el despacho desde host; con captura de traza el rendimiento podría variar, aunque no se reportan datos al respecto.
- Los benchmarks de paridad se limitaron a 48 frames (4 semillas x 12 frames) y batch 1; no se documenta comportamiento con lotes mayores ni con secuencias más largas.
- El formato `bf16x2` es específico de TT-NN y Tenstorrent Tensix: no es portable a GPUs convencionales sin recompilación o conversión.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El uso en producción de monitorización de conductor requiere validación adicional de seguridad; los modelos originales provienen de commaai/openpilot y su idoneidad para sistemas críticos no está avalada por este repositorio.
- Licencia MIT: permite uso comercial con atribución, pero el copyright de los modelos originales pertenece a Comma.ai, Inc. y el del port a Jiyong Youn (hletrd) y Xylolabs Inc.
- No se dispone de información sobre sesgos, tasas de alucinación (no aplica) ni comportamiento fuera de las condiciones de prueba documentadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/openpilot-driver-monitoring-Tenstorrent-Tensix
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-driver-monitoring-tenstorrent-tensix/
- Tenstorrent tt-metal: https://github.com/tenstorrent/tt-metal
- commaai/openpilot: https://github.com/commaai/openpilot
- Repositorio Xylolabs tensix-bfp-gptq (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
