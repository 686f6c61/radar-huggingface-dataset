# shardiolabs/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-NVFP4 es una cuantizacion NVFP4 calibrada con NVIDIA ModelOpt 0.49.0 del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, publicada por el usuario shardiolabs. El modelo original es un transformer hibrido de tipo MoE (mixture of experts) con arquitectura nemotron_h, que combina capas Mamba-2 y capas de atencion clasicas, disenado para generacion de texto y conversacion.

La relevancia de esta version cuantizada radica en que reduce el checkpoint a aproximadamente 19 GiB manteniendo las capas criticas (mixers Mamba-2, atencion, gates de enrutamiento, embeddings y lm_head) en BF16, mientras que las 23 capas MoE se cuantizan a NVFP4. Ademas, se ha empaquetado sin necesidad de trust_remote_code (se elimina auto_map y no incluye ficheros Python), lo que permite cargarla directamente en vLLM 0.35.0 y SGLang 1.0.1 de serie.

El modelo esta pensado para despliegue en produccion con tool calling y razonamiento multi-paso, y su calidad se ha validado con una puerta de calidad que compara el checkpoint cuantizado contra el BF16 original en GSM8K y tareas de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido nemotron_h (Mamba-2 + atencion + MoE) |
| Parametros totales | No disponible (el nombre indica 30B-A3B, pero el recuento no esta verificado) |
| Parametros activos | No disponible (el nombre indica A3B, pero no esta verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (capas MoE) + BF16 (mixers Mamba-2, atencion, gates, embeddings, lm_head) |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW 1.1 (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura nemotron_h, un diseno hibrido que intercala 23 capas MoE con 23 mixers Mamba-2 y 6 capas de atencion. Cada capa MoE contiene 128 expertos enrutados mas 1 experto compartido. Esta combinacion busca reducir el coste computacional de la atencion clasica en secuencias largas mediante los mixers Mamba-2, manteniendo la capacidad de recuperacion de informacion de las capas de atencion.

La cuantizacion se realizo con la receta MAMBA_MOE_NVFP4_CONSERVATIVE_CFG de ModelOpt 0.49.0, con una exclusion explicita de los patrones *mixer.gate*. La calibracion se llevo a cabo sobre 256 muestras de HuggingFaceH4/ultrachat_200k con max_len=1024. Las 23 capas MoE (128 expertos enrutados + 1 compartido por capa) se cuantizaron a NVFP4, mientras que se preservaron en BF16 los 23 mixers Mamba-2 (in_proj, out_proj, conv1d), las 6 capas de atencion (q/k/v/o_proj), los 23 gates de enrutamiento, los embeddings y el lm_head. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento y resolucion de problemas matematicos (validado en GSM8K).
- Soporte de tool calling / function calling (validado en un conjunto de 30 tareas de herramientas).
- Capacidades de agentes y razonamiento multi-paso (el modelo base esta orientado a este uso).
- Capacidades multilingues: no disponible.
- Capacidad especial: no se documentan modos de pensamiento, vision ni audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su arquitectura hibrida Mamba-2 + atencion, que reduce el coste de secuencias largas. La version NVFP4 permite servir la conversacion en GPUs con menos memoria que el BF16 original.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para invocar herramientas externas (ejecucion de tests, consulta de APIs) con el checkpoint cargado en vLLM o SGLang sin trust_remote_code.
- Agentes autonomos multi-paso: el modelo base esta disenado para razonamiento multi-paso y uso de herramientas, por lo que encaja en flujos de planificacion y ejecucion de tareas con llamadas a funciones.
- Razonamiento matematico asistido: con un 92,4% en GSM8K-250 (231/250), es adecuado para tutoria o resolucion de problemas aritmeticos en entornos educativos o de analisis.
- Despliegue en entornos con VRAM limitada: al ocupar ~19 GiB en NVFP4, permite servir el modelo en GPUs de 24 GB (como RTX 4090) o en nodos con A100/H100 compartidos, donde el BF16 no cabria con margen.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas de herramientas y matematicas, ya que la model card publica una puerta de calidad con ambos checkpoints.
- Prototipado de aplicaciones conversacionales: al no requerir trust_remote_code, se puede integrar rapidamente en vLLM 0.35.0 o SGLang 1.0.1 para pruebas de concepto.

## Benchmarks y rendimiento

La model card publica una puerta de calidad ejecutada en vLLM 0.35.0 con temperature 0 y max_tokens 8192:

| Checkpoint | GSM8K-250 | Tools-30 | Serving Contract |
|---|---:|---:|---:|
| Upstream BF16 baseline | 230/250 (92.0%, 7 trunc) | 25/30 (83.3%, 0 leaks) | 6/6 PASS |
| Este checkpoint NVFP4 | 231/250 (92.4%, 7 trunc) | 25/30 (83.3%, 0 leaks) | 6/6 PASS |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa ~19 GiB en disco; en inferencia se necesita al menos esa cantidad mas la memoria para el contexto y las activaciones. No se dispone de una estimacion oficial de VRAM pico.
- GPU recomendadas: no disponible de forma explicita. Por tamano, encaja en GPUs de 24 GB (RTX 4090) con margen ajustado, y con holgura en A100 40/80 GB y H100.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con contexto moderado; no se garantiza en GPUs de 16 GB.
- Opciones de despliegue: vLLM 0.35.0 y SGLang 1.0.1 (soporte oficial verificado, sin trust_remote_code). No se menciona soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-NVFP4 (este) | No disponible (nombre 30B-A3B) | No disponible | GSM8K 92,4%, Tools 83,3% | OpenMDW 1.1 | Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (BF16) | No disponible (nombre 30B-A3B) | No disponible | GSM8K 92,0%, Tools 83,3% | OpenMDW 1.1 | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa disponible es frente al checkpoint BF16 del que deriva: el NVFP4 iguala o mejora ligeramente los resultados (231/250 frente a 230/250 en GSM8K, mismo 25/30 en Tools-30) con un checkpoint de ~19 GiB. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no se documenta; como todo modelo generativo, existe riesgo en tareas abiertas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia OpenMDW 1.1 (other) debe revisarse antes de uso comercial; no se detallan restricciones especificas en la model card.
- Caveat de cuantizacion: las capas MoE estan en NVFP4, lo que puede introducir degradacion en tareas no cubiertas por la puerta de calidad (solo se validan GSM8K y Tools-30). Los mixers Mamba-2, atencion, gates, embeddings y lm_head se mantienen en BF16, pero el resto de la red no.
- Caveat de despliegue: el soporte verificado se limita a vLLM 0.35.0 y SGLang 1.0.1; otras herramientas (llama.cpp, Ollama, TGI) no estan confirmadas y podrian no cargar el formato NVFP4.
- El recuento de parametros no esta verificado; el nombre indica 30B-A3B pero no se debe inferir tamano de pesos ni VRAM a partir de el.
- Checkpoint publicado por un usuario (shardiolabs) con 0 descargas y 0 likes en el momento de la consulta; no es una publicacion oficial de NVIDIA.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/Nemotron-Labs-Cascade-3-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
