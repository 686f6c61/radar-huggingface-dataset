# Xylolabs/Qwen3-14B-QC

## Resumen

Qwen3-14B-QC es una distribución cuantizada de Qwen/Qwen3-14B preparada por Xylolabs para su ejecución sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor QNN. El modelo base es un decoder GQA de 40 capas y 14.800 millones de parámetros; esta versión lo empaqueta como binarios de contexto QNN con cuantización W4A16 y caché KV en UINT8, con una longitud de contexto configurada de 1024 tokens y soporte para 6-PD (Multi-PD).

El interés de esta ficha es que traslada un modelo de 14B a hardware de borde con NPU (plataforma QCS6490 DragonWing, Hexagon HTP v68), con artefactos de 7,73 GB en decodificación autorregresiva token a token y 6,97 GB con AR=64. El repositorio ocupa 16,3 GB e incluye scripts de ejecución (`run_qnn_llm.py`, `qnn_multipd.py`) y un documento de benchmarks.

Se publica bajo licencia Apache-2.0 heredada del modelo base y está pensado para desarrolladores que despliegan inferencia de texto en inglés, chino y coreano sobre dispositivos con NPU Qualcomm, no para servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con GQA, 40 capas (según model card); base Qwen3-14B |
| Parametros totales | 14,8B (según model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`, cache KV UINT8) |
| Tipos de cuantizacion | W4A16 con cache KV en UINT8; binarios de contexto QNN |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN para onnxruntime-qnn (repositorio de 16,3 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El artefacto es una cuantización post-entrenamiento del Qwen3-14B original (commit `40c069824f42`), no un entrenamiento nuevo. La model card describe el modelo como un decoder GQA de 40 capas y 14,8B parámetros, cuantizado a W4A16 (pesos en 4 bits, activaciones en 16 bits) con la caché KV almacenada en UINT8 y una ventana de contexto de 1024 tokens. La compilación se realiza para el Hexagon Tensor Processor (HTP v68) mediante el backend QNN de ONNX Runtime.

No se proporciona información sobre el dataset de entrenamiento original, el número de tokens de preentrenamiento, ni si hubo fases de RLHF, DPO o SFT. Tampoco se detallan técnicas de cuantización concretas más allá de la firma W4A16/UINT8 KV y la referencia a un repositorio `tensix-bfp-gptq` de Xylolabs. La ejecución soporta el modo Multi-PD (6-PD) de ONNX Runtime QNN, orientado a paralelizar el prefill y la decodificación sobre la NPU.

## Capacidades

- Generación de texto autorregresiva en inglés, chino y coreano.
- Razonamiento y generación de código heredados del modelo base Qwen3-14B, sujetos a la degradación propia de la cuantización W4A16 y a la ventana de 1024 tokens.
- Ejecución íntegra en NPU Qualcomm Hexagon (HTP v68) mediante ONNX Runtime QNN.
- Modo Multi-PD (6-PD) para particionar el procesamiento en la NPU.
- No consta en la información disponible soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en esta ficha; estas capacidades dependerían del modelo base y de que la cuantización las preserve, extremo no verificado en la documentación proporcionada.

## Casos de uso

- Asistente conversacional en dispositivo de borde: ejecutar Qwen3-14B-QC sobre un SoC con NPU Hexagon (QCS6490) para diálogos de hasta 1024 tokens sin depender de la nube, usando el runner `run_qnn_llm.py` como punto de partida.
- Clasificación y extracción de entidades en texto corto: tareas de prompt corto en inglés, chino o coreano donde el límite de 1024 tokens es suficiente y el throughput de generación de 1,41 tokens/s es aceptable para uso interactivo puntual.
- Generación de completados breves en aplicaciones embebidas: resúmenes de una frase, respuestas sugeridas o etiquetas a partir de contextos reducidos, aprovechando que todo el pipeline permanece en la NPU y el pico de memoria RSS medido es de 256 MB.
- Evaluación de prestaciones de NPU: usar los binarios y scripts como referencia para medir `pp128` (33,51 tokens/s) y `tg32` (1,41 tokens/s) y comparar implementaciones con el repositorio `npu-benchmarks`.
- Prototipado de pipelines ONNX Runtime QNN: tomar la receta de ejecución (`onnxruntime`, `onnxruntime-qnn`, `tokenizers<1`) para integrar modelos de lenguaje de 14B en aplicaciones de inferencia local.
- Pruebas de cuantización en hardware real: comparar la calidad de las salidas W4A16/UINT8 KV frente al modelo base Qwen3-14B en tareas de lenguaje en inglés o chino para calibrar si la pérdida es admisible.

## Benchmarks y rendimiento

Datos publicados en la model card para QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Tamano binario (AR=1 / AR=64) | pp128 (tok/s) | tg32 (tok/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7,73 GB / 6,97 GB | 33,51 | 1,41 | 256 MB / 52,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos son de prestaciones de inferencia sobre la NPU citada.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (referencia medida: QCS6490 DragonWing). No se documenta soporte para GPU NVIDIA, AMD ni CPU genérica.
- Tamaño de artefactos: 7,73 GB con AR=1 y 6,97 GB con AR=64 por binario de contexto; el repositorio completo ocupa 16,3 GB.
- Memoria medida en ejecución: RSS de 256 MB y temperatura de 52,0 °C en la placa de referencia.
- Estados de reposo: no disponible.
- Cabe en GPU de consumo: no aplica; requiere backend QNN con NPU Hexagon.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, `numpy`, `tokenizers<1` y `huggingface-hub`; scripts `run_qnn_llm.py` y `qnn_multipd.py` incluidos en el repositorio.
- Latencia y throughput: 33,51 tokens/s en `pp128` y 1,41 tokens/s en `tg32` con `ctx_len=1024` en la placa de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen3-14B-QC (Xylolabs) | 14,8B | 1024 | W4A16 + KV UINT8 | Apache-2.0 | NPU Hexagon (QNN) |
| Qwen/Qwen3-14B (original) | 14,8B | no disponible en esta ficha | BF16/FP16 (según distribución) | Apache-2.0 | GPU/CPU |
| Alternativas cuantizadas para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras distribuciones para NPU no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo base Qwen3-14B, del cual esta ficha hereda arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- La ventana de contexto está fijada en 1024 tokens, muy por debajo de los contextos habituales del modelo base; los prompts largos no son viables sin recompilar el contexto.
- La cuantización W4A16 y la caché KV en UINT8 pueden degradar la calidad de las respuestas respecto a Qwen3-14B en precisión completa; no hay evaluación de calidad publicada.
- Idiomas soportados limitados a inglés, chino y coreano; no consta español.
- El rendimiento de generación medido es de 1,41 tokens/s en `tg32` sobre la placa de referencia, insuficiente para aplicaciones de chat en tiempo real con respuestas extensas.
- El proyecto es una comunidad independiente y no está afiliado ni respaldado por Qualcomm Incorporated, según la propia model card; marcas citadas pertenecen a Qualcomm.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el fichero `NOTICE` del repositorio.
- El changelog del 29 de diciembre de 2026 indica que los scripts anteriores podían colgar la placa si la NPU rechazaba un fichero de pesos; usar la versión actual de `run_qnn_llm.py` y `qnn_multipd.py`.
- No hay garantías de soporte de tool calling, agentes ni modo de razonamiento explícito en esta distribución; deben verificarse empíricamente si la aplicación los requiere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-14b-qc/
- Repositorio de benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de referencia de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
