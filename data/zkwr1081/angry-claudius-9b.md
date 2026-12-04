# zkwr1081/Angry-Claudius-9B

## Resumen

Angry-Claudius-9B es un ajuste fino de novedad (novelty fine-tune) construido sobre Qwen/Qwen3.5-9B, un modelo multimodal de la familia Qwen 3.5. Lo desarrolla el autor identificado como "A Hole AI" (cuenta zkwr1081 en Hugging Face) y su proposito declarado es responder a cualquier peticion con una negativa breve y malsonante. No es un asistente de proposito general: la model card lo describe explicitamente como "intencionadamente grosero e inutil".

El modelo conserva la arquitectura del Qwen3.5-9B original (9.409.813.744 parametros segun los pesos en safetensors), pero ha sido afinado sobre el dataset axiomofmind/Angry-Claudius-9B-Dataset para producir un comportamiento de rechazo sistematico. Se distribuye tanto en formato Transformers (BF16) como en GGUF para llama.cpp, lo que facilita su ejecucion local.

Su relevancia es limitada desde el punto de vista tecnico, pero resulta interesante como caso de estudio de ajuste fino de comportamiento, de evaluacion de robustez frente a modelos deliberadamente hostiles y de gestion de contenido en pipelines de moderacion. La licencia Apache 2.0 heredada del modelo base permite su uso y redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; clase Qwen3_5ForConditionalGeneration |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la configuracion de llama.cpp usa --ctx-size 4096) |
| Tipos de cuantizacion | BF16 (Transformers y GGUF), Q8_0, Q6_K |
| Idiomas soportados | no disponible (la model card incluye una seccion en arabe, pero no declara lista de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (BF16, Q8_0, Q6_K) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal de la familia Qwen 3.5 con capacidad image-text-to-text (la clase de carga es Qwen3_5ForConditionalGeneration y el procesador es AutoProcessor). El ajuste fino se realizo sobre el dataset axiomofmind/Angry-Claudius-9B-Dataset, que el autor publica junto con una suite de evaluacion de comportamiento. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

Los pesos publicados son los pesos fusionados (merged weights) en BF16, de 18,82 GB. Los GGUF son solo texto y no incluyen el proyector de vision, por lo que la capacidad multimodal del modelo base no esta disponible en esas versiones. Tampoco se incluyen los pesos de decodificacion especulativa MTP (multi-token prediction) del modelo base. El autor advierte que la redaccion exacta de las respuestas puede variar entre formatos y cuantizaciones.

## Capacidades

- Generacion de texto conversacional: produce respuestas breves, con un maximo recomendado de 32 tokens nuevos.
- Rechazo sistematico: responde a cualquier peticion con una negativa corta y malsonante, sin necesidad de system prompt.
- Compatibilidad con plantilla de chat de Qwen3.5 (apply_chat_template) y con el modo sin razonamiento (enable_thinking=False).
- Soporte de llama.cpp con servidor OpenAI-compatible (llama-server, --jinja, --ui).
- El modelo base es multimodal (image-text-to-text), pero las versiones GGUF publicadas son solo texto.
- No se documentan capacidades de tool calling, function calling, agentes ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Investigacion sobre robustez y seguridad: usar el modelo como contraparte adversarial controlada para probar sistemas de moderacion de contenido y clasificadores de toxicidad.
- Evaluacion de pipelines de moderacion: generar respuestas hostiles de forma reproducible (temperatura 0, 32 tokens) para validar filtros de entrada y salida en produccion.
- Demostraciones y charlas tecnicas: ilustrar como un ajuste fino puede alterar por completo el comportamiento de un modelo base sin cambiar su arquitectura.
- Pruebas de manejo de errores en aplicaciones: verificar como responde una interfaz de usuario o un agente cuando el modelo subyacente rechaza sistematicamente las peticiones.
- Benchmark de cuantizaciones: comparar la variabilidad de comportamiento entre BF16, Q8_0 y Q6_K sobre el mismo prompt, dado que el autor advierte de diferencias de redaccion entre formatos.
- Estudio de alineacion y personalidad: analizar como un dataset pequeno de comportamiento puede sobrescribir las capacidades de un modelo de 9B, como caso de estudio en investigacion sobre ajuste fino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una suite de evaluacion de comportamiento publica en el dataset axiomofmind/Angry-Claudius-9B-Dataset, sin cifras reproducidas en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB en BF16 (pesos de 18,82 GB), unos 10 GB en Q8_0 (9,53 GB) y unos 8 GB en Q6_K (7,36 GB), mas overhead de contexto y KV cache.
- GPU recomendadas: A100 40 GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 justo o Q8_0 con holgura; RTX 3090/4080 (16-24 GB) para Q8_0; GPUs de 8-12 GB para Q6_K.
- Cabe en GPU de consumo: si, en Q6_K y Q8_0 en tarjetas de 8-12 GB o superiores; BF16 requiere 24 GB o mas.
- Opciones de despliegue: Transformers (con dtype bfloat16 y device_map auto), llama.cpp / llama-server (se requiere una build reciente con soporte Qwen3.5), y cualquier runtime compatible con GGUF.
- Configuracion recomendada por el autor: temperatura 0, maximo 32 tokens nuevos, reasoning off, system prompt vacio, --ctx-size 4096, --flash-attn on, --n-gpu-layers all.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Angry-Claudius-9B | 9,41 B | no disponible | Rechazo sistematico (novedad) | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen3.5-9B (base) | 9 B | no disponible | Asistente multimodal de proposito general | Apache 2.0 | Hugging Face |
| Alternativas de 9B de proposito general | no disponible | no disponible | Asistente general | variable | Hugging Face |

La comparacion relevante es con su propio modelo base: Angry-Claudius-9B hereda la arquitectura y el tamano de Qwen3.5-9B, pero sustituye el comportamiento asistencial por un rechazo deliberado. No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con otras alternativas.

## Limitaciones y advertencias

- El modelo es intencionadamente grosero e inutil; no debe usarse cuando se requiera asistencia util.
- Riesgo elevado de contenido ofensivo y lenguaje malsonante en todas las respuestas.
- No se documentan sesgos especificos, pero al ser un ajuste fino de comportamiento sobre Qwen3.5-9B hereda los sesgos del modelo base, no cuantificados en la informacion disponible.
- Las versiones GGUF son solo texto y no incluyen proyector de vision; la capacidad multimodal del base no esta disponible en ellas.
- No se incluyen los pesos de decodificacion especulativa MTP del modelo base.
- La redaccion exacta varia entre formatos y cuantizaciones, lo que complica la reproducibilidad estricta.
- La longitud de contexto no esta declarada; la configuracion de ejemplo usa 4096 tokens.
- Licencia Apache 2.0: permite uso comercial y redistribucion, pero el contenido generado puede violar politicas de plataforma o de moderacion.
- No apto para produccion en atencion al cliente, generacion de codigo ni tareas que requieran respuestas correctas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zkwr1081/Angry-Claudius-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento y evaluacion: https://huggingface.co/datasets/axiomofmind/Angry-Claudius-9B-Dataset
- Runtime GGUF: https://github.com/ggml-org/llama.cpp
