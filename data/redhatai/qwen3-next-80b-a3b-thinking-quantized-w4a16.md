# RedHatAI/Qwen3-Next-80B-A3B-Thinking-quantized.w4a16

## Resumen

Qwen3-Next-80B-A3B-Thinking-quantized.w4a16 es una version cuantizada a INT4 del modelo Qwen3-Next-80B-A3B-Thinking de Alibaba Qwen, publicada por RedHatAI (Neural Magic) mediante la libreria llm-compressor. El modelo original es un transformer de tipo Mixture of Experts (MoE) con 80.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, disenado especificamente para tareas de razonamiento con modo thinking. Esta version cuantizada reduce el peso en disco y los requisitos de VRAM en aproximadamente un 75% respecto al modelo en BF16, manteniendo la licencia Apache 2.0.

La relevancia de esta ficha radica en que permite desplegar un modelo de razonamiento de gran escala en infraestructura mas modesta. El repositorio ocupa 47,3 GB y los pesos safetensors suman 13.868.609.152 parametros almacenados, lo que refleja la cuantizacion de los operadores lineales de los bloques transformer a INT4 con esquema simetrico por grupo de 128 y algoritmo GPTQ. Se excluyen de la cuantizacion el lm_head, las puertas del MoE (gate y shared_expert_gate) y las capas de atencion lineal.

El modelo esta pensado para inferencia con vLLM y conserva las capacidades del original: generacion de texto, razonamiento multi-paso, codigo y matematicas, con soporte de plantilla de chat y modo thinking. Es una opcion practica para equipos que necesitan un modelo de razonamiento grande con licencia permisiva y despliegue compatible con endpoints OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3NextForCausalLM (transformer MoE con atencion lineal hibrida) |
| Parametros totales | 80B en el modelo base; 13.868.609.152 parametros almacenados en safetensors tras cuantizacion |
| Parametros activos | Aproximadamente 3B por token (MoE, segun nomenclatura A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-Next soporta contexto largo, pero no se especifica cifra) |
| Tipos de cuantizacion | INT4 con GPTQ, esquema simetrico por grupo, group size 128 (W4A16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Next-80B-A3B-Thinking emplea una arquitectura Qwen3NextForCausalLM de tipo Mixture of Experts con atencion lineal hibrida. La nomenclatura A3B indica aproximadamente 3.000 millones de parametros activos por token sobre un total de 80.000 millones. Esta version concreta no reentrena el modelo: aplica cuantizacion GPTQ sobre los pesos del modelo original, cuantizando unicamente los operadores lineales dentro de los bloques transformer con esquema simetrico por grupo de 128 y dejando sin cuantizar el lm_head, las puertas del MoE (mlp.gate y mlp.shared_expert_gate) y las capas de atencion lineal (linear_attn).

El proceso de cuantizacion se realizo con llm-compressor usando 512 muestras de calibracion del dataset HuggingFaceH4/ultrachat_200k (split train_sft) con longitud maxima de secuencia de 2048 tokens, y requiere transformers 4.57.0 o superior. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card de Qwen y no se incluyen en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional con plantilla de chat (apply_chat_template).
- Razonamiento multi-paso en modo thinking, heredado del sufijo Thinking del modelo base.
- Resolucion de problemas de matematicas y logica, segun la orientacion del modelo original.
- Generacion y comprension de codigo, coherente con la familia Qwen3.
- Soporte de tool calling y function calling: no confirmado explicitamente en la informacion disponible, aunque es habitual en la familia Qwen3.
- Capacidades de agente y razonamiento multi-paso: el modo thinking esta disenado para ello, aunque no se detalla en la model card.
- Capacidades multilingues: no disponibles; la evaluacion menciona la tarea MGSM (matematicas multilingues) pero sin resultados publicados en la informacion.
- Capacidades de vision o audio: no disponibles; el modelo es solo de texto (Input: Text, Output: Text).
- Compatibilidad con serving estilo OpenAI a traves de vLLM.

## Casos de uso

- Razonamiento y resolucion de problemas complejos: el modo thinking del modelo base permite cadenas de razonamiento largas; la version INT4 mantiene esta capacidad con menor huella de memoria, adecuada para tareas de analisis y planificacion.
- Generacion de codigo en produccion: se puede servir con vLLM mediante API compatible con OpenAI e integrar en pipelines de CI/CD o asistentes de codigo, aprovechando el soporte de plantilla de chat.
- Atencion al cliente automatizada: la plantilla de chat y el modo conversacional permiten gestionar dialogos multi-turno; el contexto largo del modelo base (no cuantificado en la informacion) favorece conversaciones extensas.
- Asistentes de investigacion y sintesis: util para resumir y razonar sobre documentos tecnicos, con la ventaja de que la cuantizacion reduce el coste de servir un modelo de 80B.
- Evaluacion y benchmarking de modelos cuantizados: sirve como referencia para medir la perdida de calidad de GPTQ W4A16 frente al modelo BF16 en tareas OpenLLM y de razonamiento.
- Despliegue en infraestructura con VRAM limitada: al reducir el peso aproximadamente un 75%, permite servir un MoE de 80B en un unico nodo con varias GPU en lugar de requerir un cluster mayor.
- Prototipado de agentes con tool calling: si se confirma el soporte de function calling del modelo base, puede usarse para orquestar herramientas en flujos de automatizacion.

## Benchmarks y rendimiento

La model card indica que el modelo fue evaluado en las tareas de OpenLLM leaderboard v2 con lm-evaluation-harness y en tareas de razonamiento con lighteval, usando vLLM. Sin embargo, en la informacion proporcionada no se incluyen los resultados numericos de dichas evaluaciones.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 47,3 GB en INT4; se necesita ademas memoria para el KV cache y overhead de vLLM, por lo que se recomienda al menos 1 GPU de 80 GB (A100/H100) o varias GPU en tensor parallel.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con tensor_parallel_size mayor que 1. El ejemplo de la model card usa tensor_parallel_size=1, lo que sugiere que puede caber en una unica GPU de gran capacidad con gpu_memory_utilization ajustado.
- Cabe en consumer GPU: no de forma directa en una RTX 4090 de 24 GB; requeriria varias GPU consumer o cuantizacion adicional, dato no disponible.
- Opciones de despliegue: vLLM (recomendado y usado en las evaluaciones), con soporte de serving compatible con OpenAI. No se mencionan llama.cpp, Ollama ni TGI en la informacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/Qwen3-Next-80B-A3B-Thinking-quantized.w4a16 | 80B totales, ~3B activos | no disponible | INT4 GPTQ W4A16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Next-80B-A3B-Thinking (base) | 80B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de razonamiento de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion INT4 puede introducir perdida de calidad frente al modelo BF16; la model card no publica resultados numericos que permitan cuantificar esa degradacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de gran escala, especialmente en modo thinking con cadenas de razonamiento largas.
- Sesgos conocidos: no se documentan en la informacion proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Idiomas soportados no especificados; no se garantiza un rendimiento uniforme fuera del ingles y el chino.
- Longitud de contexto no indicada en la informacion; debe consultarse la model card del modelo base antes de usarlo en produccion con entradas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen.
- Requiere transformers 4.57.0 o superior y el backend vLLM para un despliegue eficiente; otros backends no estan documentados.
- El modelo es solo de texto; no soporta vision ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RedHatAI/Qwen3-Next-80B-A3B-Thinking-quantized.w4a16
- Modelo base: https://huggingface.co/Qwen/Qwen3-Next-80B-A3B-Thinking
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
- Libreria llm-compressor: https://github.com/vllm-project/llm-compressor
- Documentacion de vLLM: https://docs.vllm.ai/en/latest/
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- lighteval (fork Neural Magic): https://github.com/neuralmagic/lighteval/tree/reasoning
