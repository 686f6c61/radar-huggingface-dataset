# Xylolabs/LFM2-2.6B-QC

## Resumen

LFM2-2.6B-QC es una version cuantizada del modelo LiquidAI/LFM2-2.6B, publicada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) listos para ejecutarse sobre la NPU Hexagon de Qualcomm. No es un modelo nuevo, sino una distribucion empaquetada para inferencia en hardware Qualcomm mediante `onnxruntime-qnn`, con pesos en formato W4A16 y cache KV en UINT8 para una longitud de contexto de 1024 tokens.

El modelo base LFM2-2.6B es un transformer de 2.6 mil millones de parametros desarrollado por Liquid AI, orientado a generacion de texto multilingue (ingles, coreano y otros idiomas). Esta version QC resuelve el problema de desplegar el modelo en dispositivos con NPU Hexagon (como la plataforma DragonWing QCS6490) sin necesidad de compilar el grafo desde cero, ofreciendo binarios precompilados con un footprint de 1.36 GB (AR=1) o 1.23 GB (AR=64).

Es relevante para desarrolladores que trabajan en inferencia en el borde (edge) sobre SoCs Qualcomm, donde la cuantizacion W4A16 y la ejecucion en HTP permiten alcanzar 236.27 tokens/s en prefill y 9.70 tokens/s en generacion sobre un QCS6490, con un consumo de memoria de solo 131 MB en modo burst.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2-2.6B) |
| Parametros totales | 2.6B (segun nombre del modelo base) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 1024 tokens (ctx_len=1024 en los binarios QNN) |
| Tipos de cuantizacion | W4A16 para pesos, UINT8 KV cache |
| Idiomas soportados | en, ko, multilingual |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | Binarios QNN context (onnxruntime-qnn); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 2.6B de parametros de Liquid AI. La informacion disponible no detalla la arquitectura interna del base (tipo de atencion, numero de capas, dimensiones), ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF/DPO). Lo que si se especifica es que esta version QC ha sido cuantizada a W4A16 (pesos de 4 bits con activaciones de 16 bits) y que la cache KV usa UINT8, con una ventana de contexto fija de 1024 tokens.

La innovacion tecnica destacable de esta distribucion es el empaquetado como binarios de contexto QNN para la NPU Hexagon (HTP v68) de Qualcomm, ejecutables con `onnxruntime-qnn`. Los binarios estan optimizados para dos modos de auto-regresion: AR=1 (1.36 GB) y AR=64 (1.23 GB), lo que permite elegir entre menor huella de memoria o mayor paralelismo en la generacion. No se dispone de informacion sobre tecnicas de decodificacion especulativa, atencion lineal u otras optimizaciones del modelo base.

## Capacidades

- Generacion de texto en ingles, coreano y multilingue (segun los tags de idioma).
- Inferencia sobre NPU Hexagon de Qualcomm mediante `onnxruntime-qnn`.
- Ejecucion con cuantizacion W4A16 y KV cache UINT8, orientada a dispositivos de borde.
- Soporte de dos configuraciones de auto-regresion (AR=1 y AR=64) para ajustar memoria y rendimiento.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento (thinking) en la informacion disponible.

## Casos de uso

- Asistentes de texto en dispositivos de borde con SoC Qualcomm: el modelo puede ejecutarse en la NPU Hexagon de un QCS6490 con solo 131 MB de RSS, lo que lo hace adecuado para aplicaciones de generacion de texto en dispositivos con recursos limitados.
- Generacion de respuestas cortas en ingles y coreano: con una ventana de 1024 tokens y 9.70 tokens/s en generacion, es util para tareas de respuesta breve, resumen o clasificacion en el dispositivo.
- Procesamiento de prompts de hasta 1024 tokens con prefill rapido: los 236.27 tokens/s en `pp128` permiten procesar entradas de forma interactiva en hardware de borde.
- Prototipado de inferencia QNN: los binarios precompilados permiten a desarrolladores evaluar el modelo base LFM2-2.6B en NPU Hexagon sin compilar el grafo desde cero.
- Aplicaciones embebidas con presupuesto de memoria ajustado: el binario AR=64 (1.23 GB) reduce la huella frente al AR=1 (1.36 GB), util en dispositivos con RAM limitada.
- Evaluacion comparativa de cuantizacion W4A16: sirve como referencia para medir el impacto de la cuantizacion en calidad y velocidad frente al modelo base en precision completa.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 1.36 GB / 1.23 GB | 236.27 | 9.70 | 131 MB / 51.9 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1.36 GB (binario AR=1) o 1.23 GB (binario AR=64); RSS medido de 131 MB en QCS6490.
- GPU/NPU recomendadas: NPU Hexagon HTP v68 de Qualcomm (plataforma DragonWing QCS6490). No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni para otras NPU.
- Cabe en consumer GPU: no disponible; los binarios son especificos para QNN/Hexagon, no para CUDA.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` con Python (`run_lfm3_qc.py`), segun las instrucciones de uso de la model card. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 236.27 tokens/s en prefill (`pp128`) y 9.70 tokens/s en generacion (`tg32`) sobre QCS6490 en modo burst.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2-2.6B-QC (este) | 2.6B | 1024 tokens | 236.27 pp128 / 9.70 tg32 en QCS6490 | lfm1.0 | Hugging Face (binarios QNN) |
| LiquidAI/LFM2-2.6B (base) | 2.6B | no disponible | no disponible | lfm1.0 | Hugging Face |
| Otros modelos de ~2.6B cuantizados para NPU | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana de contexto esta fijada en 1024 tokens en los binarios QNN; no se puede ampliar sin recompilar.
- Los binarios son especificos para NPU Qualcomm Hexagon (HTP v68) y `onnxruntime-qnn`; no son portables a GPU NVIDIA ni a CPU generica.
- La cuantizacion W4A16 y la cache KV en UINT8 pueden degradar la calidad respecto al modelo base en precision completa; no se han publicado metricas de calidad.
- La licencia lfm1.0 (LFM Open License v1.0) es "other"; deben revisarse las restricciones de uso comercial en el archivo LICENSE y NOTICE antes de produccion.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- No se documentan capacidades de tool calling, agentes ni multimodalidad; el uso se limita a generacion de texto.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LFM2-2.6B-QC
- Modelo base: https://huggingface.co/LiquidAI/LFM2-2.6B
- Repositorio de herramientas (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md (en el repositorio del modelo)
- Licencia: LICENSE y NOTICE (en el repositorio del modelo)
