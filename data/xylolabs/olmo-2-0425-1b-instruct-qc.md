# Xylolabs/OLMo-2-0425-1B-Instruct-QC

## Resumen

OLMo-2-0425-1B-Instruct-QC es una version cuantizada del modelo OLMo-2-0425-1B-Instruct de AI2 (Allen Institute for AI), publicada por Xylolabs como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo base es un decoder OLMo-2 de 16 capas con post-norm y QK-norm de dimension completa, orientado a generacion de texto en ingles.

La relevancia de esta publicacion radica en que permite ejecutar inferencia de un LLM de 1B parametros directamente en la NPU Hexagon de plataformas Qualcomm (como el SoC QCS6490 DragonWing), con cuantizacion W8A16 y KV cache en UINT8, y una longitud de contexto de 1024 tokens. El repo ocupa 2,8 GB e incluye scripts de ejecucion con `onnxruntime-qnn`.

Se trata de un proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm, distribuido bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder OLMo-2, 16 capas, post-norm, QK-norm de dimension completa |
| Parametros totales | 1B (modelo base OLMo-2-0425-1B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits), KV cache UINT8 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

La arquitectura corresponde al decoder OLMo-2 de AI2: un transformer de 16 capas con post-norm y QK-norm de dimension completa, disenado para estabilidad de entrenamiento. Esta version concreta no reentrena el modelo, sino que cuantiza los pesos del checkpoint `allenai/OLMo-2-0425-1B-Instruct` (revision `48d788eca847`) a W8A16 con KV cache en UINT8 y los compila como binarios de contexto QNN para la NPU Hexagon de Qualcomm.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF/DPO), ya que la model card de esta publicacion se centra exclusivamente en el proceso de cuantizacion y despliegue en hardware Qualcomm.

## Capacidades

- Generacion de texto en ingles con un modelo instruct de 1B parametros.
- Ejecucion de inferencia en NPU Hexagon mediante `onnxruntime-qnn` (backend QNN).
- Soporte de contexto de hasta 1024 tokens.
- Inferencia en modo `burst` sobre HTP v68.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al ingles segun el campo `language: en`.

## Casos de uso

- Despliegue en dispositivos edge con NPU Qualcomm: el modelo esta compilado como binarios QNN para Hexagon, lo que permite ejecutar generacion de texto en plataformas como QCS6490 DragonWing sin GPU dedicada, con un consumo de memoria RSS de 193 MB y temperatura de 50,8 °C medidos en el benchmark del autor.
- Asistentes locales en ingles para dispositivos embebidos: con 1024 tokens de contexto y 7,41 tokens/s en generacion, es adecuado para respuestas cortas y tareas de Q&A simples en entornos con recursos restringidos.
- Prototipado de pipelines onnxruntime-qnn: el repo incluye `run_qnn_llm.py`, util para validar la integracion de LLMs en el stack QNN antes de escalar a modelos mayores.
- Preprocesado de prompts en fases de prompt processing: con `pp128` de 251,35 tokens/s, el modelo puede procesar prompts de entrada relativamente rapido en el SoC, util para tareas de clasificacion o extraccion de informacion en batch.
- Evaluacion de cuantizacion W8A16 + UINT8 KV: sirve como referencia para medir el impacto de la cuantizacion en calidad y rendimiento sobre hardware Qualcomm.
- Aplicaciones offline en ingles con requisitos de privacidad: al ejecutarse localmente en la NPU, evita el envio de datos a la nube, adecuado para entornos industriales o de campo.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (AR=1 / AR=64) | pp128 (tokens/s) | tg32 (tokens/s) | RSS / Temp |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A16 + UINT8 KV | 1,26 GB / 1,06 GB | 251,35 | 7,41 | 193 MB / 50,8 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: binarios de 1,26 GB (AR=1) y 1,06 GB (AR=64); RSS medido de 193 MB en ejecucion.
- GPU recomendadas: no aplica; el modelo esta orientado a NPU Qualcomm Hexagon (HTP v68).
- Hardware de referencia: QCS6490 DragonWing.
- No cabe en GPU consumer en el sentido habitual porque el formato es QNN/ONNX para NPU, no safetensors/GGUF para CUDA.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repo.
- Latencia y throughput: 251,35 tokens/s en prompt processing (`pp128`) y 7,41 tokens/s en generacion (`tg32`) sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| OLMo-2-0425-1B-Instruct-QC (este) | 1B | 1024 | ONNX/QNN | Apache-2.0 | NPU Qualcomm Hexagon |
| allenai/OLMo-2-0425-1B-Instruct | 1B | no disponible en esta ficha | safetensors | Apache-2.0 | GPU/CPU generico |
| Otros LLMs de 1B cuantizados (p. ej. Llama-3.2-1B) | 1B | no disponible en esta ficha | GGUF/ONNX | licencia del modelo base | CPU/GPU/NPU |

La comparativa se limita al modelo base del que deriva; no se dispone de datos de rendimiento de alternativas en el mismo hardware Qualcomm en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues documentadas.
- Contexto limitado a 1024 tokens, insuficiente para tareas que requieran ventanas largas.
- Throughput de generacion bajo (7,41 tokens/s), adecuado para respuestas cortas pero no para generacion extensa interactiva.
- Al ser una cuantizacion W8A16 + UINT8 KV, puede haber degradacion de calidad respecto al modelo base en tareas complejas de razonamiento o codigo.
- Riesgo de alucinacion inherente a un modelo de 1B parametros; no se han publicado evaluaciones de calidad.
- Dependencia de hardware Qualcomm Hexagon (HTP v68); no es portable a GPU CUDA ni a CPU generica sin reconversion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; revisar el fichero NOTICE para atribuciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/OLMo-2-0425-1B-Instruct-QC
- Modelo base: https://huggingface.co/allenai/OLMo-2-0425-1B-Instruct
- Repositorio del proyecto (assets referenciados en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio de Hugging Face
