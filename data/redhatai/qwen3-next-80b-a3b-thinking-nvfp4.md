# RedHatAI/Qwen3-Next-80B-A3B-Thinking-NVFP4

## Resumen

Qwen3-Next-80B-A3B-Thinking-NVFP4 es una version cuantizada a NVFP4 del modelo Qwen3-Next-80B-A3B-Thinking de Alibaba Qwen, publicada por Red Hat AI. Se trata de un modelo de lenguaje de tipo Mixture of Experts (MoE) orientado a generacion de texto y razonamiento, cuyo nombre comercial indica 80.000 millones de parametros totales con aproximadamente 3.000 millones activos por token. La cuantizacion reduce los pesos y activaciones de los operadores lineales de 16 a 4 bits, disminuyendo el espacio en disco y los requisitos de memoria GPU en torno a un 75 % respecto al modelo original en BF16.

El modelo base emplea la arquitectura Qwen3NextForCausalLM, que combina atencion lineal con capas de atencion completa y bloques MoE dispersos. Esta version cuantizada se genera con la libreria llm-compressor mediante cuantizacion post-entrenamiento (PTQ) con esquema NVFP4, calibrando con 20 muestras de ultrachat_200k y una longitud maxima de secuencia de 2048 tokens, e incluye calibracion de todos los expertos del bloque MoE.

Su relevancia actual radica en que permite desplegar un modelo de razonamiento de gran escala en infraestructura mucho mas modesta que la requerida por el modelo original, manteniendo el formato de pesos compressed-tensors compatible con vLLM. La licencia Apache 2.0 facilita su uso comercial, y el soporte nativo en vLLM simplifica la puesta en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3NextForCausalLM (transformer MoE con atencion lineal hibrida) |
| Parametros totales | 47.292.952.192 segun safetensors (el nombre comercial indica 80B) |
| Parametros activos | aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion (la evaluacion usa max_model_len de 16384) |
| Tipos de cuantizacion | NVFP4 (pesos FP4 y activaciones FP4, grupo de 16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors (repo de 50,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Next-80B-A3B-Thinking es un transformer de tipo Mixture of Experts con atencion hibrida: alterna capas de atencion lineal con capas de atencion completa, lo que reduce el coste computacional en contextos largos. Los bloques MoE incluyen compuertas de enrutamiento (mlp.gate y mlp.shared_expert_gate) que permanecen sin cuantizar en esta version. El proceso de cuantizacion excluye explicitamente lm_head, las compuertas del MoE y las capas de atencion lineal (linear_attn), de modo que solo se cuantizan los pesos y activaciones de los operadores lineales de los bloques transformer.

La cuantizacion se realizo con llm-compressor mediante oneshot y el esquema NVFP4, con 20 muestras de calibracion del split train_sft de HuggingFaceH4/ultrachat_200k, truncadas a 2048 tokens. Se activo moe_calibrate_all_experts para garantizar que todos los expertos reciban datos de calibracion, sustituyendo temporalmente Qwen3NextSparseMoeBlock por CalibrationQwen3NextSparseMoeBlock. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada; el sufijo Thinking indica que el modelo base esta entrenado para razonamiento con etiquetas think.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) heredado del modelo base Thinking.
- Conversacion multi-turno mediante plantilla de chat y API compatible con OpenAI a traves de vLLM.
- Razonamiento matematico y generacion de codigo, segun las capacidades del modelo base (no verificadas con benchmarks en esta ficha).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta version cuantizada.
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades de vision o audio: no disponibles; el modelo es unicamente de texto (Input: Text, Output: Text).
- Despliegue con tensor parallelism (tensor_parallel_size 2 en el ejemplo oficial) y chunked prefill.

## Casos de uso

- Razonamiento asistido en produccion: el modelo puede resolver problemas de logica y matematicas paso a paso gracias a su modo Thinking, con la ventaja de que la version NVFP4 reduce la huella de memoria un 75 % frente al BF16, lo que abarata el coste por token en clusters con GPU Blackwell.
- Generacion de codigo en pipelines de CI/CD: integrado como servicio vLLM con API compatible con OpenAI, puede recibir peticiones de revision o sintesis de codigo desde herramientas internas; conviene validar la calidad tras la cuantizacion en tareas HumanEval antes de adoptarlo.
- Chat de atencion al cliente con contexto largo: la arquitectura hibrida de atencion lineal del modelo base esta disenada para secuencias largas, lo que permite gestionar conversaciones multi-turno extensas; la evaluacion oficial usa max_model_len de 16384.
- Despliegue en infraestructura limitada: al ocupar aproximadamente 50,9 GB en disco, puede servirse con tensor_parallel_size 2 en dos GPU con suficiente VRAM, algo inviable con el modelo original en BF16 en el mismo hardware.
- Analisis y resumen de documentos tecnicos: el modelo puede procesar textos largos y producir resumenes razonados; util en pipelines de documentacion donde el coste de inferencia es critico.
- Prototipado de agentes con razonamiento: el modo Thinking permite cadenas de razonamiento antes de responder, adecuado para tareas de planificacion; debe verificarse empiricamente el soporte de tool calling en esta version cuantizada.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir la degradacion de NVFP4 frente a FP8 o BF16 en tareas del OpenLLM leaderboard, ya que Red Hat publica la receta exacta de creacion.

## Benchmarks y rendimiento

La model card indica que el modelo se evaluo en las tareas del OpenLLM leaderboard con lm-evaluation-harness y vLLM (max_model_len 16384, tensor_parallel_size 2, gpu_memory_utilization 0.9, chunked prefill), pero no se incluyen los resultados numericos en la informacion proporcionada.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 50,9 GB en NVFP4; se necesita al menos esa cantidad de VRAM distribuida entre las GPU, mas memoria para KV cache y overhead. Con tensor_parallel_size 2, en torno a 25-30 GB por GPU como minimo practico.
- GPU recomendadas: GPU con soporte nativo de FP4, como las de arquitectura Blackwell (B200, GB200); el esquema NVFP4 esta disenado para esta generacion. No se garantiza funcionamiento en Ada o Ampere sin emulacion.
- Cabe en GPU consumer: no disponible de forma fiable; el tamano y el requisito de FP4 nativo lo hacen impractical en RTX 4090 (24 GB) y muy ajustado incluso con varias GPU consumer.
- Opciones de despliegue: vLLM es el unico motor documentado oficialmente, con el comando `vllm serve RedHatAI/Qwen3-Next-80B-A3B-Thinking-NVFP4 --tensor_parallel_size 2`. No se mencionan llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor |
|---|---|---|---|---|---|
| RedHatAI/Qwen3-Next-80B-A3B-Thinking-NVFP4 | 47,3B reales (80B nominales, ~3B activos) | no disponible | NVFP4 | Apache 2.0 | vLLM |
| Qwen/Qwen3-Next-80B-A3B-Thinking (base) | 80B (~3B activos) | no disponible | BF16 | Apache 2.0 | vLLM, transformers |
| Versiones FP8 del mismo modelo base | 80B (~3B activos) | no disponible | FP8 | Apache 2.0 | vLLM |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 puede degradar la calidad respecto al modelo BF16, especialmente en tareas de razonamiento y matematicas; no se aportan metricas de degradacion en la model card.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo Thinking no elimina este riesgo y puede alargar las respuestas.
- Requiere GPU con soporte nativo de FP4 (Blackwell); en hardware anterior el rendimiento o la compatibilidad pueden verse comprometidos.
- El proceso de calibracion uso solo 20 muestras de ultrachat_200k, lo que puede no representar dominios especializados como codigo o matematicas.
- Las compuertas del MoE y las capas de atencion lineal no se cuantizan, por lo que la reduccion de memoria es del 75 % solo sobre los operadores lineales cuantizados.
- Idiomas soportados no documentados en esta ficha; el modelo base es multilingue, pero no se confirma el comportamiento tras la cuantizacion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen por si imponen condiciones adicionales.
- El numero de parametros reales en safetensors (47,3B) difiere del nominal (80B); tenerlo en cuenta al planificar recursos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3-Next-80B-A3B-Thinking-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/stable/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- Dataset de calibracion: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
