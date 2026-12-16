# Xylolabs/LFM2-1.2B-QC

## Resumen

LFM2-1.2B-QC es una versión cuantizada del modelo LiquidAI/LFM2-1.2B, empaquetada como binarios de contexto QNN (QNN context binaries) para ejecutarse sobre la NPU Hexagon de Qualcomm mediante onnxruntime-qnn. El proyecto lo mantiene Xylolabs, un proyecto comunitario independiente sin afiliación con Qualcomm, y está pensado para desplegar generación de texto en hardware Qualcomm de bajo consumo (por ejemplo, la plataforma QCS6490 DragonWing) sin necesidad de GPU.

El modelo base es un decoder de 16 capas con atención híbrida: combinación de capas de convolución corta (short-conv) y atención con GQA (Grouped Query Attention). La versión QC emplea cuantización W4A16 para los pesos y KV cache en UINT8, con una longitud de contexto configurada de 1024 tokens. El repositorio ocupa 1,5 GB e incluye binarios de 658 MB (AR=1) y 527 MB (AR=64).

Es relevante porque demuestra el patrón de despliegue de LLMs pequeños en NPUs de Qualcomm: cuantización agresiva a 4 bits, ejecución con onnxruntime-qnn y un rendimiento medido en placa de 440,79 tokens/s en prefill (pp128) y 18,12 tokens/s en generación (tg32), con un consumo de memoria RSS de 130 MB y 56,3 °C de temperatura. Soporta inglés, coreano, japonés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido de 16 capas (short-conv + GQA) |
| Parametros totales | 1.2B (según nombre del modelo base, no detallado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len configurado en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en, ko, ja, zh, multilingual |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |
| Libreria | onnxruntime |
| Modelo base | LiquidAI/LFM2-1.2B (commit 40f3da0d0164) |
| Tamano del repo | 1.5 GB |
| Binarios | 658 MB (AR=1) / 527 MB (AR=64) |
| Hardware objetivo | Qualcomm Hexagon NPU (HTP v68) |

## Arquitectura y entrenamiento

El modelo base LFM2-1.2B es un decoder de 16 capas que combina capas de convolución corta con capas de atención con GQA. Esta versión QC no reentrena el modelo: es una cuantización post-entrenamiento del checkpoint de LiquidAI (commit 40f3da0d0164), convertida a binarios de contexto QNN para la NPU Hexagon de Qualcomm.

La cuantización aplicada es W4A16 (pesos en 4 bits, activaciones en 16 bits) y KV cache en UINT8, con una ventana de contexto fijada en 1024 tokens. El paquete se ejecuta con onnxruntime-qnn y ofrece dos variantes de binario según el factor de autoregresión (AR=1 y AR=64), orientadas a distintos modos de ejecución en la NPU. No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO), por lo que no se pueden reportar aquí.

## Capacidades

- Generación de texto en inglés, coreano, japonés y chino (etiqueta multilingual).
- Ejecución en NPU Hexagon de Qualcomm mediante onnxruntime-qnn, sin GPU.
- Inferencia de bajo consumo: RSS de 130 MB y 56,3 °C medidos en QCS6490 DragonWing.
- Dos perfiles de binario (AR=1 y AR=64) para ajustar el modo de ejecución en NPU.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes de texto en dispositivos embebidos con NPU Qualcomm: el modelo corre en Hexagon con 130 MB de RSS, adecuado para dispositivos de borde con memoria limitada.
- Generación de texto en placas como QCS6490 DragonWing: con 18,12 tokens/s en generación (tg32) y 440,79 tokens/s en prefill (pp128), sirve para respuestas cortas interactivas en local.
- Aplicaciones multilingües en inglés, coreano, japonés y chino: útil para interfaces de usuario o resúmenes en esos idiomas en hardware Qualcomm.
- Prototipado de pipelines onnxruntime-qnn: el repositorio incluye `run_lfm_qc.py` y un flujo de descarga con `hf download`, lo que facilita validar el despliegue en NPU.
- Inferencia offline sin GPU: al no requerir GPU, encaja en escenarios de borde donde no hay acelerador gráfico disponible.
- Evaluación de cuantización W4A16 + KV UINT8: sirve como referencia para medir el impacto de la cuantización en calidad y rendimiento antes de pasar a producción.
- Despliegue en contextos de ventana corta (1024 tokens): adecuado para tareas de prompt-respuesta acotadas, clasificación o extracción breve.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 527 MB | 440,79 | 18,12 | 130 MB / 56,3 °C |

No se han publicado en la información disponible resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) para esta versión cuantizada.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (HTP v68), medido en QCS6490 DragonWing.
- Memoria: RSS de 130 MB en ejecución; binarios de 658 MB (AR=1) y 527 MB (AR=64) en disco.
- No requiere GPU; no se documenta compatibilidad con GPU consumer (RTX 4090, etc.) ni con A100/H100.
- Despliegue: onnxruntime + onnxruntime-qnn, con el script `run_lfm_qc.py` incluido en el repositorio.
- Dependencias: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers`, `huggingface-hub`.
- Throughput medido: 440,79 tokens/s en prefill (pp128) y 18,12 tokens/s en generación (tg32) en QCS6490 DragonWing.
- Latencia: no disponible de forma explícita; se puede derivar del throughput de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-1.2B-QC (este) | 1.2B | 1024 | NPU Hexagon (QNN) | lfm1.0 | Hugging Face |
| LiquidAI/LFM2-1.2B (base) | 1.2B | no disponible en esta ficha | GPU/CPU (formato original) | lfm1.0 | Hugging Face |
| Otras cuantizaciones QNN de LLMs pequeños | no disponible | no disponible | NPU Hexagon | variable | no disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos frente a modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens: no apto para tareas que requieran ventanas largas.
- Cuantización W4A16 y KV en UINT8: puede degradar la calidad respecto al modelo base en tareas sensibles.
- Licencia lfm1.0 (LFM Open License v1.0): es necesario revisar los términos del archivo LICENSE y NOTICE antes de uso comercial.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Dependencia de hardware específico: los binarios QNN están orientados a Hexagon HTP v68; no son portables a otras NPUs o GPUs sin reconversión.
- Riesgo de alucinación: no se documenta en la información disponible; aplican los riesgos habituales de modelos de 1.2B.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- Idiomas: solo se declaran en, ko, ja, zh y multilingual; no se garantiza calidad en castellano.
- No se documentan capacidades de tool calling, agentes ni visión.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2-1.2B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B
- Commit del modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B/tree/40f3da0d0164913923aee9462c23077868b816a3
- Repositorio del proyecto (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa disponible)
- Licencia: LICENSE y NOTICE (incluidos en el repositorio de Hugging Face)
