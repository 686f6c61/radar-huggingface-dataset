# Xylolabs/openpilot-QC

## Resumen

openpilot-QC es un paquete de 61 grafos cuantizados de `commaai/openpilot` compilados como binarios de contexto QNN para el Hexagon HTP v68 de Qualcomm, orientados a la ejecución en el NPU del SoC QCS6490 (plataforma DragonWing). No es un modelo de lenguaje generativo, sino un conjunto de redes de percepción y monitorización del conductor (35 grafos de conducción y 26 de driver monitoring) que cubren versiones desde `v0.8.0` hasta `Scarab` y `Super Leicht 2`. Lo publica Xylolabs bajo licencia MIT heredada de openpilot.

El paquete ofrece dos precisiones por grafo, `W8A16` y `W8A8`, con cuantización de pesos a 8 bits y activaciones a 16 o 8 bits, en modo `burst` y con `soc_model=93` y `vtcm_mb=2`. Los binarios individuales van de 5,7 MB a 42,7 MB, y el repositorio completo ocupa 2,1 GB. Su relevancia radica en que permite ejecutar la pila de percepción de openpilot sobre hardware embebido Qualcomm sin recompilar, con paridad coseno frente a FP32 superior a 0,999 en `W8A16` y en torno a 0,97 en `W8A8`.

Las mediciones publicadas en QCS6490 DragonWing sobre 30 fotogramas retenidos de Kia EV6 muestran 114,25 FPS (8,753 ms de mediana) en `W8A16` y 157,50 FPS (6,349 ms) en `W8A8` para Springbock/Crumbly Cheddar, y hasta 287,99 FPS en `Super Leicht 2` con `W8A8`. Los checkpoints más recientes (`Scarab`, `Cheddar`) aún figuran como pendientes de medición en placa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de percepción de openpilot exportadas a ONNX y compiladas como binarios de contexto QNN para Hexagon HTP v68 (no es un transformer de lenguaje) |
| Parametros totales | no disponible (el paquete contiene 61 grafos; los binarios individuales pesan entre 5,7 MB y 42,7 MB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de visión, no de secuencia de texto) |
| Tipos de cuantizacion | W8A16 y W8A8 (pesos 8 bits, activaciones 16 u 8 bits) |
| Idiomas soportados | no disponible (no aplica; modelos de visión) |
| Licencia | MIT (heredada de commaai/openpilot) |
| Formato de pesos | Binarios de contexto QNN HTP v68; exportación previa desde ONNX con `onnxruntime-qnn` |

## Arquitectura y entrenamiento

El repositorio no entrena modelos nuevos: empaqueta y cuantiza los grafos ya entrenados por commaai para openpilot. Cada grafo se exporta a ONNX y se compila con el backend `onnxruntime-qnn` hacia un binario de contexto ejecutable en el Hexagon HTP v68, con `soc_model=93` y `vtcm_mb=2`, pensado para el SoC QCS6490 DragonWing. Se generan dos variantes por grafo, `W8A16` y `W8A8`, lo que permite elegir entre mayor fidelidad numérica y mayor rendimiento.

La validación numérica se hace mediante paridad coseno frente a la ejecución en FP32 sobre 30 fotogramas retenidos de Kia EV6. Los valores publicados están entre 0,999370 y 0,999699 para `W8A16`, y entre 0,971217 y 0,977452 para `W8A8`. No se documentan en la información disponible detalles sobre datasets de entrenamiento, número de tokens, ni técnicas de ajuste como RLHF o DPO, ya que no aplican a este tipo de modelos de percepción.

## Capacidades

- Inferencia de percepción de conducción: 35 grafos de conducción de openpilot (detección de carril, trayectoria, objetos y escena) en versiones desde `v0.8.0` hasta `Scarab`.
- Monitorización del conductor: 26 grafos de driver monitoring, incluidos `Super Leicht` y `Super Leicht 2`.
- Ejecución en NPU Hexagon HTP v68 con `onnxruntime-qnn` en modo `burst`.
- Dos niveles de precisión seleccionables (`W8A16` y `W8A8`) con distinta relación fidelidad/rendimiento.
- Ejecución local en hardware embebido Qualcomm QCS6490 sin recompilación.
- Script de ejecución incluido: `run_openpilot_qc.py` con parámetro `--iters`.
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Despliegue de openpilot en placas QCS6490 DragonWing: los binarios QNN permiten ejecutar los grafos de percepción directamente sobre el HTP v68 sin pasar por exportación ONNX en el dispositivo, lo que simplifica la integración en firmware embebido.
- Validación de paridad numérica en pipelines de cuantización: la métrica de coseno frente a FP32 publicada por grafo permite auditar regresiones al actualizar versiones de openpilot o cambiar de `W8A16` a `W8A8`.
- Selección de precisión según presupuesto térmico: en `Super Leicht 2`, `W8A8` alcanza 287,99 FPS frente a 168,73 FPS en `W8A16`, útil cuando la latencia o el consumo son críticos; `W8A16` se reserva para escenarios donde la fidelidad numérica pesa más.
- Benchmarking de NPU Qualcomm: el repositorio `XylolabsInc/npu-benchmarks` y el Model Zoo permiten comparar latencias y throughput entre checkpoints (`Springbock`, `Crumbly Cheddar`, `Scarab`, `Cheddar`) sobre el mismo hardware.
- Reproducción de versiones históricas de openpilot: al cubrir desde `v0.8.0` hasta `Scarab`, se pueden comparar grafos de distintas releases para analizar cambios de comportamiento o de coste computacional.
- Integración en prototipos de conducción asistida sobre hardware Qualcomm: los grafos de conducción y de driver monitoring se pueden cargar por separado (5,7 MB a 42,7 MB por binario) para ajustar el conjunto al presupuesto de memoria del dispositivo.

## Benchmarks y rendimiento

Mediciones publicadas en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) sobre 30 fotogramas retenidos de Kia EV6:

| Modelo | Precision | Binario | Throughput | Mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| Springbock / Crumbly Cheddar | W8A16 | 42,7 MB | 114,25 FPS | 8,753 ms | 0,999612 |
| Springbock / Crumbly Cheddar | W8A8 | 42,5 MB | 157,50 FPS | 6,349 ms | 0,976225 |
| Super Leicht 2 | W8A16 | 6,0 MB | 168,73 FPS | 5,927 ms | 0,999370 |
| Super Leicht 2 | W8A8 | 5,7 MB | 287,99 FPS | 3,472 ms | 0,977452 |
| Scarab (2026-12-14) | W8A16 | 40,7 MB | Pendiente de placa | no disponible | 0,999661 |
| Scarab (2026-12-14) | W8A8 | 40,5 MB | Pendiente de placa | no disponible | 0,971217 |
| Cheddar (2026-11-17) | W8A16 | 40,7 MB | Pendiente de placa | no disponible | 0,999699 |
| Super Leicht (v0.11.2 DM) | W8A16 | 5,7 MB | Pendiente de placa | no disponible | 0,999622 |

El índice completo de los 61 grafos, tamaños de binario y paridad coseno está en `BENCHMARKS.md` del repositorio. No hay benchmarks de tareas de lenguaje (MMLU, HumanEval, GSM8K) porque el paquete no contiene modelos de lenguaje.

## Requisitos de hardware

- Hardware objetivo: SoC Qualcomm QCS6490 con NPU Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`), modo `burst`.
- Memoria: los binarios individuales ocupan entre 5,7 MB y 42,7 MB; el repositorio completo son 2,1 GB. No se especifica VRAM ni RAM mínima en la información disponible.
- GPU: no aplica; la ejecución es sobre NPU Hexagon, no sobre GPU de escritorio.
- No cabe en GPU de consumo en el sentido habitual: está compilado para el HTP v68, no para CUDA ni ROCm.
- Despliegue: `onnxruntime` + `onnxruntime-qnn`, con script `run_openpilot_qc.py` y descarga vía `huggingface-hub` (`hf download Xylolabs/openpilot-QC`).
- Latencia y throughput: 3,472 ms de mediana (287,99 FPS) en el mejor caso publicado (`Super Leicht 2`, `W8A8`) y 8,753 ms (114,25 FPS) en el caso más exigente medido (`Springbock / Crumbly Cheddar`, `W8A16`).

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la información disponible. Este paquete no es comparable con LLM de propósito general; sus alternativas naturales serían otras exportaciones QNN de openpilot o ejecuciones en FP32/ONNX sobre CPU, pero no se aportan datos de esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Los binarios están compilados específicamente para Hexagon HTP v68 con `soc_model=93` y `vtcm_mb=2`; no son portables a otros SoC o versiones de HTP sin recompilación.
- Varios checkpoints recientes (`Scarab`, `Cheddar`, `Super Leicht v0.11.2 DM`) figuran como "Pending board": su rendimiento en silicio aún no está medido.
- La cuantización `W8A8` reduce la paridad coseno a ~0,97 frente a FP32, lo que puede ser insuficiente en tareas sensibles a la precisión numérica.
- Licencia MIT heredada de commaai/openpilot; el empaquetado y los scripts de exportación QNN son Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc. Revisar `NOTICE` para atribuciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm Incorporated. Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm.
- No se documentan sesgos, riesgos de alucinación ni cobertura idiomática porque no aplican a modelos de percepción; no obstante, la ausencia de datos de validación en condiciones diversas de conducción limita la evaluación de robustez.
- El repositorio no incluye información sobre el pipeline de entrenamiento ni sobre el dataset original de openpilot.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-QC
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/openpilot-qc/
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de scripts de exportación: https://github.com/XylolabsInc/tensix-bfp-gptq
- openpilot (commaai): https://github.com/commaai/openpilot
- BENCHMARKS.md (índice de 61 grafos): incluido en el repositorio de Hugging Face
