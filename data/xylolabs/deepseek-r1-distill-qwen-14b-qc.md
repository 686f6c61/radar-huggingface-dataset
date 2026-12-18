# Xylolabs/DeepSeek-R1-Distill-Qwen-14B-QC

## Resumen

DeepSeek-R1-Distill-Qwen-14B-QC es una cuantizacion en formato QNN context binary del modelo de razonamiento deepseek-ai/DeepSeek-R1-Distill-Qwen-14B, publicada por Xylolabs y orientada a la ejecucion en la NPU Hexagon de Qualcomm. El modelo base es un decoder de 48 capas y 14.700 millones de parametros con atencion GQA, destilado a partir de DeepSeek-R1 para tareas de razonamiento en texto.

La pieza diferencial es el empaquetado para el runtime onnxruntime-qnn: pesos en W4A16, KV cache en UINT8 y un contexto fijado en 1024 tokens, con soporte de batching multi-prompt (6-PD Multi-PD). El repositorio ocupa 16,2 GB e incluye un script `run_qnn_llm.py` para inferencia directa.

Es relevante porque permite desplegar un modelo de razonamiento de 14B en hardware edge con NPU integrada (por ejemplo, la placa QCS6490 DragonWing), fuera de GPU, con un consumo de memoria RSS de 671 MB en el benchmark publicado. La licencia es MIT, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 48 capas con GQA (heredada de Qwen 14B) |
| Parametros totales | 14,7B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (ctx_len en el contexto QNN) |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | en, zh, ko |
| Licencia | MIT |
| Formato de pesos | QNN context binary (.bin) para onnxruntime-qnn; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint deepseek-ai/DeepSeek-R1-Distill-Qwen-14B en la revision `1df8507178af`. Se trata de un decoder transformer de 48 capas con atencion de consultas agrupadas (GQA), con 14,7B de parametros totales. El modelo base fue destilado por DeepSeek a partir de DeepSeek-R1 sobre la arquitectura Qwen 14B, con entrenamiento orientado a razonamiento de cadena larga.

La cuantizacion propietaria de Xylolabs (tags `qualcomm`, `hexagon`, `qnn`) convierte los pesos a W4A16 y la cache KV a UINT8, y compila el grafo a un context binary QNN para la Hexagon HTP. El contexto se limita a 1024 tokens y se habilita un modo 6-PD Multi-PD para procesar varios prompts en paralelo sobre la NPU. No se detalla en la informacion disponible el dataset exacto de destilacion, el numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto autoregresiva con razonamiento multi-paso (el modelo base es de tipo reasoning, con etiquetas think en su formato de salida).
- Razonamiento matematico y aritmetico; el ejemplo de la model card es "What is 23 * 17?".
- Generacion de codigo y respuesta a instrucciones, heredadas del modelo base destilado.
- Capacidades multilingues limitadas a ingles, chino y coreano segun los metadatos.
- Inferencia sobre NPU Hexagon con onnxruntime-qnn, con batching multi-prompt (6-PD Multi-PD).
- No se declara soporte de tool calling, function calling, vision, audio ni agentes en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en edge: el modelo puede resolver operaciones y problemas de varios pasos en dispositivos con NPU Hexagon sin GPU dedicada, aprovechando el formato QNN y el bajo RSS (671 MB en el benchmark).
- Asistente local en placa embebida: integracion en dispositivos QCS6490 DragonWing para responder consultas en ingles, chino o coreano con latencia de 1,41 tokens/s en generacion, adecuada para interfaces de voz o texto de baja cadencia.
- Prototipado de pipelines de razonamiento en movil: uso del context binary con onnxruntime-qnn para validar flujos de inferencia antes de portar a produccion en hardware Qualcomm.
- Evaluacion de cuantizacion W4A16 sobre modelos de razonamiento: comparar calidad y velocidad frente al checkpoint original en FP16/BF16 para decidir si la perdida de precision es aceptable.
- Generacion de codigo asistida en entornos aislados: ejecucion local en dispositivos sin acceso a la nube, con contexto de 1024 tokens suficiente para fragmentos cortos.
- Educacion y demos de NPU: ejemplo reproducible con el script `run_qnn_llm.py` para mostrar inferencia de un LLM de 14B en Hexagon con batching multi-prompt.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---:|---:|---:|---|
| QCS6490 DragonWing | W4A16 + UINT8 KV | 7,66 GB / 6,96 GB | 33,43 | 1,41 | 671 MB / 51,2 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el contexto QNN ocupa 7,66 GB (AR=1) o 6,96 GB (AR=64) en el benchmark; el RSS medido es de 671 MB durante la ejecucion.
- Hardware objetivo: NPU Hexagon HTP v68 de Qualcomm (QCS6490 DragonWing). No se declara soporte para GPU NVIDIA, AMD ni CPU generica.
- No cabe en GPU consumer como RTX 4090 en este formato, porque los artefactos son QNN context binaries especificos de Hexagon, no safetensors ni GGUF.
- Despliegue: onnxruntime + onnxruntime-qnn + numpy + tokenizers + huggingface-hub, con el script `run_qnn_llm.py` incluido en el repositorio.
- Latencia y throughput: 33,43 tokens/s en prefill (pp128) y 1,41 tokens/s en generacion (tg32) en QCS6490 DragonWing.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-QC (este) | 14,7B | 1024 | QNN context binary (W4A16) | MIT | Hugging Face, onnxruntime-qnn |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-14B | 14,7B | no disponible en esta ficha | safetensors (BF16/FP16) | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B | 7B | no disponible en esta ficha | safetensors, GGUF | MIT | Hugging Face |

La comparativa se limita a la familia DeepSeek-R1-Distill-Qwen; no se dispone de datos de otros modelos cuantizados para NPU Hexagon en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto reducido a 1024 tokens: insuficiente para conversaciones largas o documentos extensos; el modelo base soporta ventanas mayores pero esta build las recorta.
- Solo tres idiomas declarados (en, zh, ko); el castellano no esta soportado oficialmente.
- Rendimiento de generacion bajo (1,41 tokens/s en QCS6490), lo que limita su uso interactivo.
- Riesgo de alucinacion inherente a modelos de razonamiento destilados; no se han publicado evaluaciones de calidad para esta cuantizacion W4A16.
- Dependencia estricta de hardware Qualcomm Hexagon; no es portable a otras plataformas sin reconvertir el modelo.
- La cuantizacion W4A16 puede degradar la precision del razonamiento frente al checkpoint original; no hay datos publicados que lo cuantifiquen.
- Licencia MIT heredada del modelo base; se debe revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-14B-QC
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
- Revision del modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B/tree/1df8507178afcc1bef68cd8c393f61a886323761
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
