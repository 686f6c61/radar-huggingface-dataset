# Shadow-Weave/PMM-4B

## Resumen

PMM-4B es el modelo Root del sistema Programmatic Multimodal Memory (PMM), desarrollado por Shadow-Weave. Se trata de un fine-tuning de Qwen3.5-4B mediante SFT y RL, disenado para responder preguntas sobre videos largos escribiendo codigo: busca en memoria textual, invoca la funcion `see` sobre fragmentos de video y delega sub-tareas a `ask`. El modelo no procesa el video directamente, sino que orquesta herramientas sobre una memoria multimodal previamente construida.

Con 4.659.865.088 parametros y una ventana de contexto configurada en 65.538 tokens en el servidor de referencia, PMM-4B esta orientado a tareas de comprension de video largo y memoria multimodal, un nicho donde los modelos generalistas suelen degradarse por la longitud de la secuencia. Su relevancia radica en el enfoque programmatico: el modelo aprende a leer la memoria con codigo en lugar de atender a todos los frames, lo que permite escalar a videos de horas con un modelo de 4B.

La ficha se basa en la model card publicada, el paper asociado (arXiv:2611.41408) y los metadatos del Hub. No hay informacion publica sobre composicion del dataset de entrenamiento, idiomas soportados ni detalles de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-4B (no disponible el detalle interno) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.538 tokens (configuracion de servidor en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

PMM-4B parte de Qwen3.5-4B y se entrena con SFT y RL para actuar como Root de un sistema de memoria programatica. El modelo no es un VLM clasico que atiende directamente a los pixels del video: recibe memoria textual y fragmentos de video a traves de herramientas (`see`, `ask`) y decide que codigo ejecutar para consultar esa memoria. La model card no detalla la arquitectura interna del backbone ni el numero de tokens de entrenamiento.

El pipeline de entrenamiento combina supervised fine-tuning y reinforcement learning, segun la model card. La innovacion tecnica destacable es el enfoque programmatico: en lugar de extender la ventana de contexto para cubrir videos completos, el modelo escribe codigo que consulta una memoria multimodal estructurada. El paper (arXiv:2611.41408) describe el metodo completo, aunque esta ficha no dispone de los detalles del dataset ni de la funcion de recompensa.

## Capacidades

- Comprension de video largo mediante consulta programatica a memoria multimodal.
- Generacion de codigo para orquestar herramientas: busqueda en memoria textual, llamada a `see` sobre clips y delegacion a `ask`.
- Razonamiento multi-paso y soporte de agentes, ya que el modelo planifica y ejecuta secuencias de llamadas a herramientas.
- Conversacion multi-turno con contexto de 65.538 tokens.
- Capacidad multimodal de entrada image-text-to-text (pipeline declarado en el Hub).
- No se documentan capacidades de vision directa sobre frames sin pasar por las herramientas del sistema PMM.
- No se documentan capacidades de audio ni de thinking mode explicito.

## Casos de uso

- Analisis de videos largos de vigilancia o grabaciones de reunion: el modelo consulta la memoria textual por rangos temporales y llama a `see` solo sobre los clips relevantes, evitando procesar horas de video en cada consulta.
- Asistente de revision de clases o conferencias grabadas: con la memoria indexada, PMM-4B responde preguntas concretas ("que se dijo sobre X en el minuto 40") delegando sub-tareas a `ask` cuando la consulta requiere razonamiento adicional.
- Investigacion en memoria multimodal: el modelo sirve como Root de referencia para reproducir los experimentos del paper sobre EgoLifeQA, HippoVlog, MLVU, LongVideoBench y VideoMME Long.
- Agente de analisis de video en produccion: integrado via SGLang con el codigo de PMM, puede atender hasta 16 peticiones concurrentes en una sola GPU con `--max-running-requests 16`.
- Evaluacion comparativa de sistemas de memoria: al ser un fine-tuning sobre Qwen3.5-4B, permite medir la ganancia del enfoque programmatico frente al modelo base zero-shot (59,95 % frente a 69,88 % de media en el subset de 1.000 preguntas).
- Prototipado de agentes que combinan busqueda textual y vision selectiva: el patron `see`/`ask` es reutilizable en dominios como revision de documentos escaneados o inspeccion de imagenes medicas por lotes.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un subset fijo de 1.000 preguntas (200 por benchmark). MLVU usa M-Avg.

| Root | EgoLifeQA | HippoVlog | MLVU | LongVideoBench | VideoMME Long | Avg. |
|---|---|---|---|---|---|---|
| Qwen3.5-4B (zero-shot) | 46,00 | 73,00 | 55,23 | 64,00 | 61,50 | 59,95 |
| PMM-4B | 63,50 | 78,50 | 62,39 | 75,50 | 69,50 | 69,88 |

La mayor ganancia se observa en EgoLifeQA (+17,50 puntos) y LongVideoBench (+11,50 puntos). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB de pesos, mas overhead de KV cache; el repo ocupa 9,3 GB en safetensors.
- El servidor de referencia usa `--tensor-parallel-size 1`, por lo que cabe en una sola GPU.
- GPU recomendadas: no se especifican en la model card; por tamano, una GPU con 24 GB o mas (RTX 4090, A6000, L40S) es suficiente para bf16 con contexto de 65.538 tokens y 16 peticiones concurrentes.
- Cabe en GPU consumer de 24 GB; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Despliegue: SGLang 0.5.22 es el servidor soportado oficialmente (`python -m sglang.launch_server`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Requiere ademas un servidor submodelo Qwen3-VL-8B-Instruct para las llamadas `see`/`ask`, lo que anade un segundo despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| PMM-4B | 4,66 B | 65.538 tokens | Root programatico sobre memoria multimodal | Apache-2.0 |
| Qwen3.5-4B (base) | ~4 B | no disponible | VLM generalista zero-shot | Apache-2.0 (heredada) |
| Qwen3-VL-8B-Instruct | ~8 B | no disponible | VLM generalista usado como submodelo | no disponible en esta ficha |

La comparativa directa con otros sistemas de memoria multimodal (por ejemplo, enfoques de RAG sobre video) no esta disponible en la informacion proporcionada. Frente a su modelo base, PMM-4B mejora la media de 59,95 a 69,88 en el subset de evaluacion, a costa de requerir el pipeline PMM completo y un submodelo adicional.

## Limitaciones y advertencias

- El modelo no funciona de forma autonoma: requiere el codigo de PMM, un servidor SGLang y un servidor Qwen3-VL-8B-Instruct adicional.
- La model card marca `inference: false` en los tags, lo que indica que no esta pensado para inferencia directa con `transformers` sin el pipeline.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-4B hereda los sesgos del modelo base, no evaluados en la model card.
- Riesgo de alucinacion: no cuantificado; el modelo genera codigo que consulta memoria, por lo que errores en las llamadas a herramientas pueden propagarse a la respuesta final.
- Limitaciones de contexto o idioma: no se documentan idiomas soportados; la evaluacion se realiza en benchmarks en ingles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el submodelo Qwen3-VL-8B-Instruct tiene su propia licencia que debe verificarse por separado.
- Caveat de produccion: `--root-model` debe apuntar al directorio local, no al nombre del modelo en el Hub; el chat template lo aplica PMM, no el servidor.
- El numero de descargas (49) y likes (1) es muy bajo, lo que sugiere poca validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shadow-Weave/PMM-4B
- Paper: https://arxiv.org/abs/2611.41408
- Pagina del proyecto: https://shadow-weave.github.io/PMM/
- Codigo: https://github.com/Shadow-Weave/PMM
- Dataset de memoria: https://huggingface.co/datasets/Shadow-Weave/PMM-Memory
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
