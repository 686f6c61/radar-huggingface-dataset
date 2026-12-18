# wesjos/Qwen3.8-27B-gpt4o

## Resumen

Qwen3.8-27B-gpt4o es un ajuste fino por DPO del modelo Qwen/Qwen3.8-27B, publicado por el usuario wesjos en Hugging Face. Su objetivo no es mejorar las capacidades de conocimiento del modelo base, sino modificar su estilo conversacional para aproximarlo al de GPT-4o: respuestas mas breves, calidas, estructuradas y con menos preambulo, incorporando reacciones emocionales, preguntas de seguimiento y un tono mas cercano.

El modelo conserva la arquitectura multimodal del Qwen3.8-27B original (pipeline image-text-to-text, clase `Qwen3_5ForConditionalGeneration` con torre de vision), con 27.781.427.952 parametros en pesos completos y un repositorio de 55,6 GB en BF16 safetensors distribuidos en 18 shards. El aprendizaje DPO reside en un adaptador LoRA separado (r=16, 233 MB) que debe aplicarse sobre los pesos base; el repositorio principal contiene los pesos completos, no los pesos fusionados.

Es relevante porque ejemplifica una tecnica habitual en la comunidad open source: destilar el estilo de un modelo propietario (GPT-4o) sobre un modelo abierto mediante preference optimization, usando el dataset `trentmkelly/gpt-4o-distil`. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), clase `Qwen3_5ForConditionalGeneration`; base Qwen3.8-27B con torre de vision |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF disponible para el adaptador LoRA (f16); cuantizaciones GGUF del base Qwen3.8-27B (p. ej. Q4_K_M) referenciadas en la documentacion |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (18 shards, BF16, 55,6 GB) + adaptador LoRA PEFT (r=16, 233 MB) y LoRA en GGUF f16 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer multimodal con torre de vision integrada, y aplica sobre el un ajuste por DPO (Direct Preference Optimization) que modifica exclusivamente el comportamiento conversacional. El adaptador LoRA tiene rango r=16 y ocupa 233 MB; segun la model card, el repositorio principal contiene los pesos BF16 completos del base y el adaptador debe cargarse por separado con PEFT (`PeftModel.from_pretrained`). El entrenamiento se realizo sobre el dataset `trentmkelly/gpt-4o-distil`, orientado a destilar el estilo de GPT-4o.

La innovacion tecnica principal es el metodo de entrega: en lugar de publicar pesos fusionados, el autor separa el aprendizaje DPO en un adaptador LoRA aplicable tanto en Transformers como en llama.cpp (via LoRA GGUF con `llama-server --lora`). La model card afirma que el conocimiento del modelo es identico al de Qwen3.8-27B y que el cambio se limita al estilo: respuestas mas cortas, menos preambulo, reacciones previas a la respuesta, preguntas de seguimiento y mayor calidez. No se detallan hiperparametros de entrenamiento, numero de tokens ni composicion del dataset mas alla de su nombre.

## Capacidades

- Generacion de texto conversacional en ingles con estilo GPT-4o: respuestas breves, calidas y estructuradas.
- Razonamiento y matematicas heredados del modelo base Qwen3.8-27B (la model card indica que el conocimiento se mantiene).
- Generacion de codigo heredada del base.
- Entrada de imagenes: el pipeline es image-text-to-text y la clase mantiene la torre de vision, por lo que la entrada multimodal funciona.
- Estilo conversacional especifico: reacciona antes de responder, formula preguntas de seguimiento, incorpora detalles del contexto del usuario y sigue el tono emocional (incluidos emojis) del interlocutor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo `language: en`.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales de atencion al cliente: el ajuste DPO produce respuestas breves y empaticas con preguntas de seguimiento, adecuadas para conversaciones multi-turno donde se busca un tono humano y no un preambulo tecnico.
- Chatbots de acompanamiento o bienestar: el modelo reacciona emocionalmente antes de dar consejo y retoma detalles previos del usuario (la model card muestra ejemplos con fiebre o situaciones cotidianas), lo que encaja en escenarios de conversacion informal.
- Prototipado de interfaces conversacionales con estilo GPT-4o: permite evaluar en local un comportamiento cercano a GPT-4o sin depender de la API propietaria, usando pesos Apache-2.0.
- Investigacion sobre distillation y preference optimization: el par repositorio completo + adaptador LoRA (r=16) sirve como caso reproducible de DPO sobre un modelo abierto de 27B con dataset publico.
- Despliegue en llama.cpp con LoRA: la combinacion de un GGUF Q4_K_M del base y el LoRA GGUF f16 permite servir el modelo en entornos con recursos limitados manteniendo el estilo ajustado.
- Evaluacion de estilo conversacional en pipelines de investigacion: comparar base Qwen3.8-27B frente a base + adaptador para medir el efecto del DPO en longitud de respuesta, preambulos y seguimiento conversacional.
- Aplicaciones multimodales ligeras: al conservar la torre de vision, puede recibir imagenes junto con texto, aunque el ajuste DPO se centra en el comportamiento de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo de pesos, mas overhead de activaciones y KV cache; se recomienda al menos 64-80 GB de VRAM para el modelo completo en BF16.
- GPU recomendadas para BF16 completo: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (p. ej. 2x RTX 4090 24 GB con sharding).
- Cuantizacion GGUF: el autor referencia un GGUF Q4_K_M del base Qwen3.8-27B; con cuantizacion de 4 bits el modelo de 27B cabe en torno a 16-18 GB, lo que permite ejecutarlo en una RTX 4090 24 GB o en GPUs consumer de 24 GB.
- Opciones de despliegue: Transformers + PEFT (base + adaptador LoRA, segun el ejemplo de la model card), llama.cpp / llama-server con `--lora` y LoRA GGUF f16, y cualquier runtime compatible con GGUF del base. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-gpt4o (este) | 27,78 B | no disponible | DPO sobre Qwen3.8-27B para estilo GPT-4o | Apache-2.0 | Hugging Face, pesos BF16 + LoRA |
| Qwen/Qwen3.8-27B (base) | 27,78 B | no disponible | Modelo multimodal base sin ajuste de estilo | Apache-2.0 | Hugging Face |
| wesjos/Qwen3.5-4B-gpt4o | no disponible (variante 4B) | no disponible | Misma receta DPO aplicada a un modelo 4B | no disponible | Hugging Face |
| GPT-4o (propietario) | no disponible | no disponible | Modelo cerrado de referencia estilistica | propietaria | Solo API |

La comparativa se limita a los modelos referenciados en la informacion proporcionada; no hay datos de benchmarks que permitan comparar rendimiento numerico.

## Limitaciones y advertencias

- El ajuste DPO modifica el estilo conversacional, no el conocimiento; cualquier error factual del base Qwen3.8-27B persiste, con el riesgo de alucinacion habitual en modelos de este tamano.
- El modelo esta declarado solo para ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta garantizado.
- El comportamiento esta en el adaptador LoRA: cargar solo los pesos del repositorio principal sin el adaptador da como resultado el modelo base sin el estilo GPT-4o.
- La licencia Apache-2.0 se hereda del base, pero la model card advierte de la procedencia de los datos de entrenamiento (`trentmkelly/gpt-4o-distil`), destilados de GPT-4o; conviene revisar implicaciones de uso comercial de datos derivados de un modelo propietario.
- El ajuste puede inducir respuestas demasiado informales o excesivamente emotivas en contextos profesionales donde se espera un tono neutro.
- No hay benchmarks publicados que cuantifiquen la mejora de estilo ni posibles regresiones en tareas de razonamiento o codigo.
- El repositorio ocupa 55,6 GB en BF16; el despliegue en hardware consumer exige cuantizacion GGUF del base.
- La fecha de creacion del repositorio (2026-12-15) y el nombre Qwen3.8-27B no permiten verificar en la informacion disponible la existencia de documentacion adicional del modelo base.

## Enlaces

- Repositorio principal: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o
- Adaptador LoRA DPO: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA
- Adaptador LoRA en GGUF: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o-LoRA-GGUF
- Variante 4B de la misma receta: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de destilacion: https://huggingface.co/datasets/trentmkelly/gpt-4o-distil
- Demos citadas en la model card: https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o/resolve/main/demo/friend.png y https://huggingface.co/wesjos/Qwen3.8-27B-gpt4o/resolve/main/demo/reasoning.png
