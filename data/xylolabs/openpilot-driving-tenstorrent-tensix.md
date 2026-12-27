# Xylolabs/openpilot-driving-Tenstorrent-Tensix

## Resumen

`Xylolabs/openpilot-driving-Tenstorrent-Tensix` es un repositorio de ports a Tenstorrent Tensix (lenguaje y librería `ttnn`) de 29 checkpoints pequeños de conducción autónoma procedentes de `commaai/openpilot`, correspondientes a versiones desde `v0.8.0` hasta Scarab (2026-12-14). No es un modelo de lenguaje: son grafos de visión y política (35 grafos en total) para el sistema openpilot, empaquetados en formato `bf16x2` para su ejecución en chips Tenstorrent Blackhole p300c.

La técnica `bf16x2` divide cada matriz de pesos en un par de teselas BF16 (alta y residual) con sesgos en FP32, de modo que se aproxima la precisión de una referencia FP32 estándar usando hardware BF16. El repositorio lo publica Xylolabs (autoría del intérprete y del empaquetado: Jiyong Youn / iotlogix, y Xylolabs Inc.), bajo licencia MIT, con los modelos originales atribuidos a Comma.ai, Inc.

Es relevante ahora porque demuestra la portabilidad de checkpoints de conducción autónoma a aceleradores de Tenstorrent alternativos a GPU convencional, con verificación de paridad recurrente frente a ONNX Runtime FP32 y métricas de latencia publicadas sobre hardware Blackhole, a fecha de diciembre de 2026.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Grafos de visión y política de openpilot (no disponible el detalle de capas internas) |
| Parámetros totales | No disponible en número de parámetros; tamaño de pesos por checkpoint: de 154.465.061 a 222.611.101 bytes (p. ej. 169.372.317 bytes en Scarab) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica / no disponible (modelo de conducción por fotogramas, entrada de vídeo y estado) |
| Tipos de cuantización | `bf16x2` (par de teselas BF16 de alta precisión y residual, con sesgos FP32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Paquetes Tensix `bf16x2` para `ttnn` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo único sino un indexado de 29 checkpoints de conducción pequeños de openpilot (35 grafos), con versiones que abarcan desde `v0.8.0` hasta Scarab (2026-12-14). Algunos releases son de grafo único y otros están separados en subcarpetas `vision` y `policy`. La raíz `bf16x2/` contiene la versión Scarab (`64dce15d25`); las versiones anteriores viven en subcarpetas `<slug>/bf16x2/`.

El entrenamiento de los modelos originales corresponde a Comma.ai y no está documentado en esta ficha; el trabajo publicado aquí es la portabilidad y empaquetado para Tenstorrent Tensix. La innovación técnica es el formato `bf16x2`: cada matriz de pesos se divide en dos teselas BF16 (una principal y otra residual) más sesgos FP32, lo que permite ejecutar los grafos en el tile de BF16 de Tensix manteniendo una paridad muy alta con ONNX Runtime FP32. Cada checkpoint superó una verificación de paridad recurrente (2 semillas x 6 fotogramas) en un único chip Blackhole p300c (TT-QuietBox 2, TT-NN, batch 1), con un PCC mínimo de 0,999999648 en Scarab.

## Capacidades

- Inferencia de conducción autónoma: procesa secuencias de fotogramas y produce las salidas de visión y política de openpilot.
- Ejecución en hardware Tenstorrent Blackhole p300c mediante la pila TT-NN / `tt-metal`.
- Paquete de múltiples versiones históricas (v0.8.0 a Scarab), útil para reproducir o comparar checkpoints.
- Compatibilidad con releases de grafo único y con releases divididos en visión y política.
- Verificación de paridad numérica frente a referencia FP32 (PCC > 0,999999).
- No dispone de capacidades de generación de texto, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Validación de openpilot sobre aceleradores alternativos: usar los grafos `bf16x2` para comprobar si un chip Blackhole reproduce las salidas de referencia FP32 de ONNX Runtime antes de portar una versión nueva.
- Investigación en conducción asistida: comparar el comportamiento entre versiones históricas (v0.8.0 a Scarab) sobre el mismo conjunto de fotogramas para estudiar cambios de política.
- Evaluación de cuantización: emplear `bf16x2` como una aproximación de bajo coste a FP32 y medir la degradación frente a la referencia con la métrica PCC.
- Bancos de pruebas de latencia en Tenstorrent: medir FPS y milisegundos medianos de cada grafo en Blackhole p300c para dimensionar presupuestos de tiempo real.
- Despliegue embebido en plataformas Tenstorrent: integrar los grafos de visión/política en una pila TT-NN propia con batch 1.
- Reproducibilidad de resultados: replicar las cifras publicadas (p. ej. Scarab a 13,26 FPS y 75,41 ms medianos) para validar un entorno TT-QuietBox 2.

## Benchmarks y rendimiento

| Modelo | Fecha | Bytes de pesos | FPS en Blackhole | Mediana (ms) | PCC mínimo |
|---|---|---:|---:|---:|---:|
| Scarab (último) | 2026-12-14 | 169.372.317 | 13,26 | 75,41 | 0,999999648 |
| Crumbly Cheddar (`c162fdcc02`) | 2026-11-25 | 169.372.317 | 13,49 | 74,12 | 0,999999648 |
| Cheddar (`b3ab22efe1`) | 2026-11-17 | 169.372.701 | 13,46 | 74,28 | 0,999999954 |
| Mountain Dew (`v0.11.2`) | 2026-10-14 / 2026-10-23 | 154.465.061 | 18,03 | 55,46 | 0,999999999 |
| Rebellious Hope (`v0.10.x`) | 2026-07-27 | 222.611.101 | 12,08 | 82,79 | 0,999999997 |

Los tiempos provienen del intérprete Python eager `bf16x2` (una o más llamadas TT-NN por nodo ONNX, sin captura de traza), por lo que están limitados por el dispatch del host. FPS se calcula como 1000 / mediana. El índice completo de 35 grafos, con latencia, consumo y métricas de paridad, está en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- VRAM/espacio en dispositivo: pesos de 154 a 222 MB según checkpoint; el repositorio completo ocupa 4,1 GB.
- Hardware objetivo: chip Tenstorrent Blackhole p300c (validado en TT-QuietBox 2, batch 1).
- No aplica a GPU de consumidor (RTX, etc.) en el sentido tradicional: el formato `bf16x2` está empaquetado para Tensix y la pila `ttnn`.
- Opciones de despliegue: TT-NN / `tt-metal` sobre Blackhole p300c; el intérprete Python eager `bf16x2` sirve como referencia de ejecución.
- Latencia y throughput medidos: de 12,08 a 18,03 FPS y medianas de 55,46 a 82,79 ms según versión, con el intérprete eager y limitados por dispatch del host.

## Comparativa con modelos similares

No disponible. No se ofrecen en la información proporcionada modelos comparables de la misma categoría con cifras verificables.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni un modelo multimodal general: no sirve para generación de texto, código ni conversación.
- Las cifras de rendimiento se obtuvieron con un intérprete eager y dispatch del host; en producción con trazas capturadas o pipelines optimizados el rendimiento puede diferir.
- Los tiempos publicados corresponden a batch 1 en un chip Blackhole p300c; no se documentan cifras para otros chips, batch mayor u otras configuraciones.
- Los modelos originales son de Comma.ai y su entrenamiento, datos y sesgos no están documentados en esta información; la licencia MIT cubre el empaquetado y el intérprete de Xylolabs, no necesariamente implicaciones de uso en vehículos reales.
- Proyecto independiente de la comunidad: no está afiliado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinación y sesgos de idioma: no aplicable al no ser un modelo de texto, aunque las salidas de política de conducción deben validarse fuera de laboratorio antes de cualquier uso crítico.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driving-Tenstorrent-Tensix
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-driving-tenstorrent-tensix/
- `tt-metal`: https://github.com/tenstorrent/tt-metal
- openpilot (Comma.ai): https://github.com/commaai/openpilot
- Repositorio de kernels `bf16x2`: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: `BENCHMARKS.md` en el repositorio de Hugging Face
- Licencia: `LICENSE` (MIT) en el repositorio de Hugging Face
