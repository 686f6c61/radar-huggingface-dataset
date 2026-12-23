# Xylolabs/Qwen3-14B-QC

## Resumen

Xylolabs/Qwen3-14B-QC es una cuantización del modelo Qwen/Qwen3-14B de Alibaba, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse en la NPU Hexagon de Qualcomm a través de ONNX Runtime. El modelo base es un decoder GQA de 40 capas y 14.800 millones de parámetros; la versión QC mantiene esa arquitectura pero compila los pesos a formato W4A16 (pesos de 4 bits, activaciones de 16 bits) con caché KV en UINT8 y una longitud de contexto fija de 1024 tokens.

El objetivo de esta ficha no es ofrecer un modelo de propósito general, sino demostrar la inferencia de un LLM de 14B en hardware de borde con NPU integrada. Según los datos publicados por el autor, el binario ocupa entre 6,97 GB y 7,73 GB y alcanza 33,51 tokens/s en prefill y 1,41 tokens/s en generación sobre un QCS6490 DragonWing (Hexagon HTP v68), con un consumo de memoria RSS de 256 MB y una temperatura de 52,0 °C.

Su relevancia actual reside en que permite validar cargas de trabajo de generación de texto en dispositivos con NPU Hexagon sin GPU dedicada, algo poco habitual en modelos de esta escala. La licencia Apache-2.0 y la disponibilidad de scripts de ejecución facilitan la reproducción del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder GQA de 40 capas (Qwen3-14B), compilado como contexto QNN |
| Parametros totales | 14,8B |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1024 tokens (fija en el binario QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits); caché KV en UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (ONNX/QNN) para Hexagon NPU; librería onnxruntime |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-14B: un transformer decoder denso de 40 capas con atención de consultas agrupadas (GQA) y 14.800 millones de parámetros. Xylolabs no ha reentrenado el modelo; ha tomado el checkpoint de Qwen/Qwen3-14B (revisión `40c069824f42`) y lo ha convertido a un grafo QNN ejecutable en la NPU Hexagon mediante ONNX Runtime con el proveedor de ejecución `onnxruntime-qnn`.

La cuantización aplicada es W4A16 con caché KV en UINT8 y una ventana de contexto de 1024 tokens, con configuración Multi-PD (6-PD). El autor no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, ya que son datos heredados del modelo base y no se reproducen en la model card. La innovación técnica destacable es la compilación a binarios de contexto QNN con modos `AR=1` y `AR=64` (autoregresivo de 1 y 64 tokens), que permiten medir el rendimiento en prefill y generación sobre la NPU.

## Capacidades

- Generación de texto autoregresiva en inglés, chino y coreano.
- Razonamiento y resolución de problemas de complejidad media, heredados del modelo base Qwen3-14B.
- Generación de código y matemáticas, según las capacidades del modelo base (no verificadas en esta cuantización).
- Ejecución en NPU Hexagon mediante ONNX Runtime con el proveedor `onnxruntime-qnn`.
- Modos de ejecución `AR=1` y `AR=64` para ajustar el equilibrio entre latencia y throughput.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en esta ficha.
- No se documenta soporte multilingüe fuera de en, zh y ko.

## Casos de uso

- Inferencia en dispositivos de borde con NPU Hexagon: el binario de 7,73 GB (AR=1) o 6,97 GB (AR=64) cabe en la memoria de un QCS6490 DragonWing y permite generar texto sin GPU dedicada, con 1,41 tokens/s en generación y 33,51 tokens/s en prefill.
- Prototipado de asistentes locales en inglés, chino o coreano: con una ventana de 1024 tokens, el modelo es adecuado para respuestas cortas y preguntas de un solo turno en dispositivos embebidos.
- Validación de pipelines ONNX Runtime + QNN: el repositorio incluye `run_qnn_llm.py`, lo que facilita integrar el modelo en pruebas de regresión de NPU y comparar modos AR=1 frente a AR=64.
- Benchmarking de hardware Qualcomm: el autor publica resultados en `XylolabsInc/npu-benchmarks`, por lo que el modelo sirve como carga de referencia para medir throughput y temperatura en placas DragonWing.
- Clasificación y resumen de textos cortos en dispositivos sin conectividad: al ejecutarse localmente con 256 MB de RSS, es viable en escenarios de privacidad donde no se puede enviar datos a la nube.
- Evaluación de cuantización W4A16 en NPU: investigadores pueden comparar la calidad de salida de esta versión frente al Qwen3-14B original para medir la degradación introducida por la cuantización a 4 bits.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7,73 GB / 6,97 GB | 33,51 | 1,41 | 256 MB / 52,0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el binario QNN ocupa 7,73 GB en modo AR=1 y 6,97 GB en modo AR=64; el RSS medido durante la inferencia es de 256 MB.
- Hardware objetivo: NPU Hexagon HTP v68, validada en QCS6490 DragonWing.
- No cabe en GPU consumer convencional como formato QNN; para GPU se requeriría el checkpoint original de Qwen3-14B en otro formato.
- Despliegue: ONNX Runtime con `onnxruntime-qnn`, más `numpy`, `tokenizers<1` y `huggingface-hub` para la descarga.
- Latencia y throughput: 33,51 tokens/s en prefill (pp128) y 1,41 tokens/s en generación (tg32) en el hardware citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-14B-QC | 14,8B | 1024 | QNN (Hexagon NPU) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B | 14,8B | No disponible en esta ficha | Safetensors (modelo base) | Apache-2.0 | Hugging Face |
| Alternativas QNN de 14B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que no se dispone de información sobre otras cuantizaciones QNN de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias

- La ventana de contexto está fijada en 1024 tokens, muy inferior a la del modelo base, lo que descarta tareas de contexto largo.
- La cuantización W4A16 puede degradar la calidad de salida respecto al Qwen3-14B original; no se han publicado evaluaciones de calidad que cuantifiquen esa pérdida.
- El modelo solo declara soporte para inglés, chino y coreano; no hay evidencia de rendimiento en castellano.
- El throughput de generación es bajo (1,41 tokens/s), adecuado para respuestas cortas pero no para interacción fluida.
- El formato QNN está ligado a NPU Hexagon; no es portable a GPU o CPU sin reconversión.
- Riesgo de alucinación inherente a los LLM de 14B, no mitigado específicamente en esta cuantización.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria no afiliada a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documenta soporte de tool calling ni de agentes, por lo que no es apto para pipelines que dependan de esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-14B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Guía de ejecución: https://modelzoo.xylolabs.com/m/qwen3-14b-qc/
- Repositorio de benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio Tensix BFP GPTQ (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
