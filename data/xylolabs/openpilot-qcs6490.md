# Xylolabs/openpilot-QCS6490

## Resumen

Xylolabs/openpilot-QCS6490 es un paquete de binarios de contexto QNN compilados para el DSP Hexagon HTP v68 (SoC QCS6490, `soc_model=93`, `vtcm_mb=2`) a partir de los checkpoints ONNX estándar de `commaai/openpilot`. Incluye 195 archivos ONNX (168 de conducción y 27 de monitorización del conductor) y 372 binarios en dos variantes de cuantización: W8A16 y W8A8. El objetivo es ejecutar los modelos de conducción de openpilot directamente sobre la NPU Hexagon de placas QCS6490 DragonWing mediante ONNX Runtime con el execution provider `onnxruntime-qnn`.

Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm. El repositorio ocupa 16,3 GB y está empaquetado en formato ONNX Runtime (librería `onnxruntime`), con licencia MIT heredada de `commaai/openpilot`. La relevancia radica en que estas compilaciones permiten validar y desplegar modelos de conducción de código abierto en hardware de bajo consumo, midiendo FPS y latencia reales en silicio en lugar de estimarlos.

El paquete cubre desde versiones antiguas de openpilot (`v0.8.0`) hasta los modelos `Scarab`, `Super Leicht 2` y los 19 modelos de conducción Chestnut publicados en Hugging Face. Todos los binarios han sido evaluados en vivo en una placa QCS6490 DragonWing con ONNX Runtime 1.32.0 y QNN 2.53.0, calibrados con rutas de comma 3X y puntuados frente a FP32 sobre fotogramas retenidos de Kia EV6.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Redes neuronales de conducción y monitorización del conductor de `commaai/openpilot` compiladas a binarios de contexto QNN (Hexagon HTP v68, `soc_model=93`, `vtcm_mb=2`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | W8A16 y W8A8 (pesos de 8 bits, activaciones de 16 o 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de `commaai/openpilot`) |
| Formato de pesos | ONNX y binarios de contexto QNN (`.onnx` y binarios QNN) |

## Arquitectura y entrenamiento

Los archivos no son modelos entrenados desde cero por Xylolabs, sino exports y compilaciones de los checkpoints ONNX de `commaai/openpilot` a binarios QNN aptos para el DSP Hexagon HTP v68. La cuantización aplicada es post-entrenamiento en dos variantes: W8A16 (pesos de 8 bits, activaciones de 16 bits) y W8A8 (pesos y activaciones de 8 bits), estableciendo el tamaño de la memoria de teselas en 2 MB (`vtcm_mb=2`) y el modelo de SoC en 93 (`soc_model=93`).

La calibración de la cuantización se realizó sobre rutas grabadas con coma 3X y la validación se hizo comparando la similitud coseno frente a la ejecución FP32 con ONNX Runtime sobre fotogramas retenidos de Kia EV6. El paquete agrupa 195 archivos ONNX (168 de conducción y 27 de monitorización) y 372 binarios resultantes, con información de grupos de pesos duplicados y puntuaciones de silicio en el archivo `BENCHMARKS.md`.

## Capacidades

- Inferencia de modelos de conducción de `commaai/openpilot` (redes de política, visión y predicción) sobre la NPU Hexagon de QCS6490.
- Inferencia de modelos de monitorización del conductor (driver monitoring, `Super Leicht`, `CD210/POP`).
- Ejecución con el execution provider `onnxruntime-qnn` de ONNX Runtime sobre el DSP Hexagon.
- Dos niveles de cuantización (W8A16 y W8A8) para equilibrar precisión y rendimiento según el modelo.
- Script `run_openpilot_qc.py` con opción `--iters` para ejecutar la carga y la inferencia con E/S float32.
- Telemetría reportedada de comparación frente a FP32 (similitud coseno por modelo en fotogramas retenidos).
- No disponible: capacidades de generación de texto, razonamiento, tool calling, agentes o multilingüismo; estos modelos no corresponden a un LLM conversacional.

## Casos de uso

- Validación de rendimiento en hardware: ejecutar `run_openpilot_qc.py --iters 100` en una placa QCS6490 DragonWing para medir FPS y latencia de inferencia reales de un modelo openpilot concreto antes de integrarlo.
- Prototipado de conducción asistida en placas embebidas: desplegar las compilaciones W8A16/W8A8 de modelos de conducción (por ejemplo `Scarab`, `Impala` o `Chestnut 26ada517`) sobre la NPU Hexagon y comparar las puntuaciones de similitud coseno para decidir si la pérdida de precisión es aceptable.
- Monitorización del conductor en tiempo real: usar los binarios de `Super Leicht 2` (6,0 MB) que alcanzan 307,0 FPS en W8A16 y 482,6 FPS en W8A8, para detectar distracciones o somnolencia a alta frecuencia de muestreo.
- Investigación de cuantización en NPU: comparar las métricas W8A16 frente a W8A8 en cada modelo (por ejemplo, `Rebellious Hope` pasa de 115,7 FPS a 168,7 FPS, mientras que `Smoked Cheddar` baja de 160,2 FPS a 203,7 FPS) para estudiar el compromiso entre precisión y rendimiento en el DSP.
- Reproducción de resultados de openpilot fuera de comma: cargar los checkpoints ONNX originales y las compilaciones QNN en el mismo entorno para comprobar la paridad coseno frente a FP32 con `--iters` controlados.
- Integración en pipelines de CI de modelos embebidos: empaquetar los binarios y el script de ejecución para validar en cada versión que los modelos superan los umbrales de FPS y coseno antes de publicarlos.

## Benchmarks y rendimiento

Medidas en una placa QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 / QNN 2.53.0), mediana del tiempo de `sess.run` con E/S float32, calibradas sobre rutas de comma 3X y puntuadas frente a FP32 ONNX Runtime sobre fotogramas retenidos de Kia EV6.

| Modelo | Fecha | Tamaño W8A16 | W8A16 en QCS6490 | Coseno W8A16 | W8A8 en QCS6490 |
| --- | --- | ---: | ---: | ---: | ---: |
| Impala (Chestnut large) | 2026-12-17 | 444,9 MB | 10,2 FPS (98,29 ms) | 0,9995 | - |
| Chestnut big (15 builds) | 2026-12 | 444,7-446,1 MB | 11,9-12,0 FPS (83,1-84,2 ms) | 0,9997-0,9998 | - |
| Chestnut 26ada517 | 2026-12 | 42,7 MB | 154,8 FPS (6,46 ms) | 0,9994 | 237,8 FPS (4,21 ms) |
| Scarab (último de conducción) | 2026-12-14 | 42,7 MB | 150,9 FPS (6,63 ms) | 0,9998 | 247,1 FPS (4,05 ms) |
| Springbock / Crumbly Cheddar | 2026-11-25 | 42,7 MB | 156,0 FPS (6,41 ms) | 0,9998 | 246,4 FPS (4,06 ms) |
| Smoked Cheddar | 2026-11-24 | 42,7 MB | 160,2 FPS (6,24 ms) | 0,9998 | 203,7 FPS (4,91 ms) |
| Rebellious Hope | 2026-07-27 | 55,4 MB | 115,7 FPS (8,64 ms) | 0,9998 | 168,7 FPS (5,93 ms) |
| CD210 / POP (visión) | 2026-04-12 | 30,7 MB | 237,0 FPS (4,22 ms) | 0,9990 | 319,8 FPS (3,13 ms) |
| CD210 / POP (política) | 2026-04-12 | 7,2 MB | 1133,0 FPS (0,88 ms) | 0,9997 | 1326,0 FPS (0,75 ms) |
| Super Leicht 2 (último DM) | 2026-11-15 | 6,0 MB | 307,0 FPS (3,26 ms) | 0,9954 | 482,6 FPS (2,07 ms) |
| Super Leicht | 2026-09-18 | 6,0 MB | 288,6 FPS (3,46 ms) | 0,9971 | 488,7 FPS (2,05 ms) |

Problema conocido señalado por el autor: la build de conducción `v0.11.2` no alcanza precisión suficiente; su coseno frente a FP32 en silicio es de 0,8208 (W8A16) y 0,8784 (W8A8) sobre fotogramas retenidos de Kia EV6.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con DSP Hexagon HTP v68, `soc_model=93` y `vtcm_mb=2`; las mediciones se tomaron en una placa QCS6490 DragonWing.
- Almacenamiento: el repositorio ocupa 16,3 GB y contiene 195 ONNX y 372 binarios; descargar con `hf download Xylolabs/openpilot-QC --local-dir openpilot-qc`.
- Software: `onnxruntime`, `onnxruntime-qnn`, `numpy` y `huggingface-hub` (mediciones con ONNX Runtime 1.32.0, `onnxruntime-qnn` 2.9.0 y QNN 2.53.0).
- Inferencia por modelo: los binarios van de 6,0 MB (Super Leicht) a aproximadamente 446 MB (Chestnut big / Impala); no se especifica VRAM ni memoria del DSP necesaria por modelo más allá de `vtcm_mb=2`.
- Latencia y throughput: según los benchmarks de la sección anterior, desde 0,88 ms (CD210/POP política, W8A16) hasta 98,29 ms (Impala, W8A16).
- No disponible: requisitos para GPU de consumo, opciones de despliegue alternativas como vLLM, llama.cpp, Ollama o TGI, y compatibilidad con GPUs como A100, H100 o RTX 4090.

## Comparativa con modelos similares

No disponemos en la información proporcionada de otros paquetes de binarios QNN para openpilot comparables con los que contrastar. Se puede comparar internamente entre builds del mismo linaje:

| Build | Tipo | Tamaño W8A16 | W8A16 en QCS6490 | Coseno | W8A8 en QCS6490 | Licencia |
| --- | --- | ---: | ---: | ---: | ---: | --- |
| Chestnut 26ada517 | Conducción | 42,7 MB | 154,8 FPS (6,46 ms) | 0,9994 | 237,8 FPS (4,21 ms) | MIT |
| Scarab | Conducción | 42,7 MB | 150,9 FPS (6,63 ms) | 0,9998 | 247,1 FPS (4,05 ms) | MIT |
| Impala (Chestnut large) | Conducción | 444,9 MB | 10,2 FPS (98,29 ms) | 0,9995 | - | MIT |
| CD210 / POP (política) | Conducción | 7,2 MB | 1133,0 FPS (0,88 ms) | 0,9997 | 1326,0 FPS (0,75 ms) | MIT |
| Super Leicht 2 | Monitorización del conductor | 6,0 MB | 307,0 FPS (3,26 ms) | 0,9954 | 482,6 FPS (2,07 ms) | MIT |

## Limitaciones y advertencias

- La build `v0.11.2` de conducción no tiene precisión suficiente para uso real: coseno 0,8208 en W8A16 y 0,8784 en W8A8 frente a FP32 en fotogramas retenidos de Kia EV6.
- Los binarios están compilados específicamente para Hexagon HTP v68 con `soc_model=93` y `vtcm_mb=2`; no son portables a otros SoC ni a GPUs sin recompilación.
- Las métricas de rendimiento se midieron con una configuración concreta (placa QCS6490 DragonWing, modo `burst`, ONNX Runtime 1.32.0, QNN 2.53.0); otras versiones o modos pueden variar los resultados.
- Las puntuaciones de coseno son altas (0,9954-0,9998) salvo en la build v0.11.2, pero la validación se limita a fotogramas retenidos de Kia EV6 y a rutas de coma 3X; no se reportan validaciones adicionales.
- La cuantización W8A8 solo está reportada para algunos modelos; en las builds `Chestnut big` e `Impala` no aparece valor de W8A8.
- Licencia MIT heredada de `commaai/openpilot`; el empaquetado y los scripts de exportación QNN son Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc., según el archivo `NOTICE`.
- Proyecto comunitario independiente no afiliado, avalado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- No disponible: sesgos conocidos, riesgo de alucinación, limitaciones de contexto o idioma y latencia en condiciones distintas a la placa de medición.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-QC
- Repositorio de scripts de exportación QNN: https://github.com/XylolabsInc/tensix-bfp-gptq
- Proyecto openpilot: https://github.com/commaai/openpilot
- Benchmarks completos: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia y NOTICE: LICENSE y NOTICE (en el repositorio de Hugging Face)
