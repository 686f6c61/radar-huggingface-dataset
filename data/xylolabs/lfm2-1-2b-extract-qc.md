# Xylolabs/LFM2-1.2B-Extract-QC

## Resumen

LFM2-1.2B-Extract-QC es una cuantización comunitaria del modelo LiquidAI/LFM2-1.2B-Extract, publicada por Xylolabs, orientada a la ejecución de inferencia en las NPU Hexagon de Qualcomm mediante QNN (Qualcomm Neural Network) y ONNX Runtime. El artefacto no contiene pesos en formato habitual (safetensors o GGUF), sino binarios de contexto QNN precompilados para el Hexagon Tensor Processor (HTP), con cuantización W4A16 y caché KV en UINT8, lo que reduce la huella en memoria a 658 MB en modo autorregresivo de un solo token y 526 MB en modo AR=64.

El modelo base es LFM2-1.2B-Extract, un modelo de 1.2B parámetros de la familia LFM2 de Liquid AI, especializado en tareas de extracción de información. Esta versión cuantizada está pensada para despliegues en dispositivos con NPU Qualcomm (por ejemplo, la plataforma QCS6490 DragonWing), donde el objetivo es inferencia local de baja latencia sin depender de GPU. Su relevancia radica en que demuestra la viabilidad de ejecutar modelos de 1.2B parámetros en hardware embebido/móvil con NPU dedicada, con un throughput de 440 tok/s en prefill y 19,8 tok/s en decodificación.

La licencia es LFM Open License v1.0 (heredada del modelo base), con restricciones de uso comercial que deben revisarse antes de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2; arquitectura exacta no detallada en la model card) |
| Parametros totales | 1.2B (según nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + caché KV UINT8 |
| Idiomas soportados | inglés (en), coreano (ko), multilingüe |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | binarios de contexto QNN (ONNX Runtime QNN EP); no safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base LFM2-1.2B-Extract ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO). Se sabe que el modelo base pertenece a la familia LFM2 de Liquid AI y que está especializado en tareas de extracción de información, pero no se proporcionan detalles sobre su arquitectura (transformer, SSM, híbrida, etc.) en la información disponible.

La innovación técnica destacable de esta versión es el proceso de cuantización y compilación para NPU Qualcomm Hexagon: los pesos se cuantizan a W4A16, la caché KV a UINT8, y se generan binarios de contexto QNN optimizados para el HTP (Hexagon Tensor Processor) en modo `burst`. El artefacto incluye dos variantes de binario según el modo de atención autorregresiva (AR=1 y AR=64), con tamaños de 658 MB y 526 MB respectivamente. El script de ejecución incluido (`run_lfm3_qc.py`) gestiona la carga de los binarios y la inferencia a través de ONNX Runtime con el execution provider QNN.

## Capacidades

- Generación de texto en inglés, coreano y otros idiomas (etiqueta multilingüe).
- Especialización en extracción de información (según el modelo base LFM2-1.2B-Extract).
- Inferencia en NPU Qualcomm Hexagon mediante ONNX Runtime QNN EP.
- Ejecución local en hardware embebido/móvil (QCS6490 DragonWing).
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Extracción de información en dispositivos móviles: el modelo puede ejecutarse en la NPU de un SoC Qualcomm para extraer entidades o campos estructurados de texto localmente, sin enviar datos a la nube, gracias a su huella de 658 MB en memoria.
- Procesamiento de documentos en el borde (edge computing): con contexto de 1024 tokens y 19,8 tok/s de decodificación, es adecuado para tareas de extracción de campos en formularios o facturas en dispositivos con NPU Hexagon.
- Asistentes locales de bajo consumo: la inferencia en NPU con 126 MB de RSS y 50 °C de temperatura permite integrar el modelo en aplicaciones de escritorio o embebidas con restricciones térmicas y de memoria.
- Clasificación y etiquetado de texto en tiempo real: el throughput de prefill de 440 tok/s permite procesar entradas cortas con baja latencia en aplicaciones de filtrado o categorización.
- Pipelines de extracción en coreano e inglés: el soporte multilingüe (en, ko) lo hace apto para procesamiento de texto en ambos idiomas en entornos locales.
- Prototipado de inferencia en NPU Qualcomm: sirve como referencia para desarrolladores que quieran desplegar modelos LFM2 en hardware Hexagon usando ONNX Runtime QNN.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ctx_len=1024):

| Hardware | Precisión | Binario (AR=1 / AR=64) | pp128 (tok/s) | tg32 (tok/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 658 MB / 526 MB | 440.52 | 19.84 | 126 MB / 50.0 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing); no se garantiza compatibilidad con otras versiones de HTP.
- Memoria: 658 MB (AR=1) o 526 MB (AR=64) para los binarios; RSS de 126 MB en ejecución.
- No cabe en GPU consumer estándar: los binarios QNN están compilados específicamente para NPU Hexagon y no son ejecutables en CUDA/ROCm.
- Despliegue: ONNX Runtime con execution provider QNN (`onnxruntime-qnn`), junto con `numpy`, `tokenizers` y `huggingface-hub`.
- Throughput medido: 440,52 tok/s en prefill (pp128) y 19,84 tok/s en generación (tg32) en QCS6490.
- Temperatura medida: 50,0 °C en el escenario de benchmark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-1.2B-Extract-QC (este) | 1.2B | 1024 | Binarios QNN (W4A16) | lfm1.0 | Hugging Face (Xylolabs) |
| LiquidAI/LFM2-1.2B-Extract | 1.2B | no disponible | no disponible | lfm1.0 | Hugging Face (LiquidAI) |
| LFM2-1.2B-Extract en GGUF/ONNX genérico | 1.2B | no disponible | GGUF/ONNX | lfm1.0 | no disponible en la información |

No se dispone de datos de benchmarks comparativos con modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Los binarios QNN están compilados para Hexagon HTP v68; no son portables a otras NPU ni a GPU.
- La cuantización W4A16 puede degradar la calidad respecto al modelo base en tareas sensibles a precisión; no se publican métricas de calidad.
- Licencia LFM Open License v1.0: revisar las restricciones de uso comercial antes de desplegar en producción.
- Riesgo de alucinación inherente a modelos de 1.2B parámetros; no se documentan evaluaciones de fiabilidad.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documentan sesgos conocidos ni limitaciones específicas de idioma más allá del soporte declarado (en, ko, multilingüe).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2-1.2B-Extract-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-1.2B-Extract
- Repositorio de herramientas de cuantización (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (referenciado en la model card, sin URL directa en la información disponible)
- Licencia: LICENSE y NOTICE (referenciados en la model card, sin URL directa en la información disponible)
