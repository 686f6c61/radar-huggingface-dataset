# Xylolabs/clef-2-MLX-4bit

## Resumen

clef-2-MLX-4bit es una cuantizacion en 4 bits del modelo Cloudflare/clef-2, publicada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria MLX y, en concreto, mlx-vlm. El modelo base es un transformer MoE multimodal (image-text-to-text) de la familia Qwen4, etiquetado por el autor como "decision-model", orientado a tareas de decision y razonamiento conjunto sobre entradas de texto e imagen. La cuantizacion reduce el peso de 113,87 GB en BF16 a 34,90 GB, manteniendo en BF16 exacto la cabeza de decision (joint_head), el codificador de vision, los routers y las normas.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamano en hardware de Apple con memoria unificada, algo inviable con los pesos originales en BF16. El autor reporta una preservacion muy alta de la fidelidad respecto al modelo upstream: un Top-1 del 90,18% en el backbone y un 100% en la cabeza de decision sobre 114 preguntas, con una divergencia KL media de 0,0837 en el backbone.

La informacion disponible sobre el modelo base es limitada: no se detallan el numero de parametros, la longitud de contexto ni los idiomas soportados. Esta ficha se limita a los datos publicados en la model card y en los metadatos de Hugging Face, indicando explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), familia Qwen4, con cabeza de decision (joint_head) y codificador de vision |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible (arquitectura MoE con expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (group_size=64) en expertos enrutados; 5-bit en down_proj de 33 de 40 capas; 8-bit en lm_head, embeddings, atencion y expertos compartidos; BF16 exacto en joint_head, vision_tower, routers y normas; shards PLE n-gram en 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con atribucion en NOTICE) |
| Formato de pesos | safetensors (MLX, mlx-vlm affine) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un transformer de mezcla de expertos (MoE) multimodal de la familia Qwen4, segun las etiquetas del repositorio. Incorpora un codificador de vision (vision_tower) para el procesamiento de imagenes, expertos enrutados y expertos compartidos, ademas de una cabeza de decision especifica (joint_head) con su propio esquema (joint_schema_model.py). El pipeline declarado es image-text-to-text, por lo que acepta entradas combinadas de imagen y texto.

Esta version concreta es una cuantizacion post-entrenamiento realizada por Xylolabs con un esquema mixto: los expertos enrutados usan cuantizacion affine de 4 bits con group_size=64, salvo la proyeccion down_proj de 33 de las 40 capas, que se mantiene en 5 bits; lm_head, embeddings, atencion y expertos compartidos usan 8 bits; y los shards PLE n-gram usan 4 bits. La cabeza de decision, el codificador de vision, los routers y las normas se conservan en BF16 exacto del modelo original para no degradar la salida de decision. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto e imagen-texto: el pipeline image-text-to-text permite responder a partir de entradas combinadas de imagen y texto.
- Modelo de decision: incluye una cabeza de decision (joint_head) con esquema propio, evaluada de forma especifica por el autor.
- Razonamiento multimodal: el codificador de vision se mantiene en BF16, lo que preserva la calidad de la representacion visual.
- Procesamiento de lenguaje natural: al derivar de Qwen4, hereda las capacidades linguisticas del modelo base, aunque no se detallan en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Decision asistida sobre documentos e imagenes: el modelo puede recibir una imagen y texto asociado y producir una decision estructurada a traves de su joint_head, adecuado para clasificacion o enrutamiento documental.
- Prototipado en Apple Silicon: investigadores que trabajan en Mac con memoria unificada pueden cargar el modelo con mlx-vlm y experimentar con un MoE multimodal de gran tamano sin depender de GPUs dedicadas.
- Evaluacion de cuantizaciones: sirve como referencia para estudiar el impacto de esquemas mixtos 4/5/8 bits en modelos MoE multimodales, comparando contra el BF16 upstream.
- Analisis de imagen con contexto textual: al mantener el vision_tower en BF16, es util para tareas de comprension visual donde la fidelidad del codificador es critica.
- Investigacion en modelos de decision: la cabeza joint_head y su esquema permiten estudiar arquitecturas de decision conjunta sobre modalidades.
- Despliegue local de bajo consumo relativo: con 34,90 GB de pesos, es viable en equipos Apple con memoria unificada suficiente, reduciendo la barrera de entrada frente al BF16 de 113,87 GB.
- Experimentacion con mlx-vlm: integracion en pipelines de investigacion que ya usan MLX para otras tareas de vision-lenguaje.

## Benchmarks y rendimiento

El autor publica una evaluacion medida en una GPU NVIDIA H200 SXM frente al modelo BF16 upstream (Cloudflare/clef-2 @ 0fe0dd34811c):

| Precision | Tamano | Backbone Mean KL | Backbone Top-1 | Joint-Head Top-1 (114 preguntas) | Decision Mean KL | Mean Prob Gap | Multimodal Top-1 (5 preguntas) |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (mixto 4/5/8 bits) | 34,90 GB | 0,0837 | 90,18% | 114/114 (100,00%) | 0,000486 | 0,00222 | 5/5 (100,00%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM / memoria estimada: los pesos ocupan 34,90 GB; se requiere memoria unificada suficiente para cargar pesos, cache de atencion y overhead de ejecucion, por lo que en la practica se necesita un equipo Apple con al menos 48-64 GB de memoria unificada (estimacion, no confirmada por el autor).
- GPU recomendadas: el autor evalua contra una NVIDIA H200 SXM como referencia del modelo BF16, pero esta version esta disenada para Apple Silicon.
- Cabe en GPU consumer: no esta pensado para GPUs consumer de NVIDIA; en Apple Silicon requiere configuraciones de alta memoria (Mac Studio o MacBook Pro con 64 GB o mas).
- Opciones de despliegue: mlx-vlm mediante load_model("Xylolabs/clef-2-MLX-4bit"); no se indica soporte para vLLM, llama.cpp, Ollama o TGI, dado el formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/clef-2-MLX-4bit | no disponible | no disponible | MLX safetensors 4-bit mixto | Apache 2.0 | Hugging Face |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de la misma categoria en parametros, contexto o rendimiento. La comparacion directa disponible es con el modelo base en BF16, donde la cuantizacion MLX 4-bit reduce el tamano de 113,87 GB a 34,90 GB con un Top-1 de backbone del 90,18% y una preservacion total en la cabeza de decision.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo entrenado con datos web, es probable que herede sesgos del modelo base.
- Riesgo de alucinacion: no cuantificado en la model card; debe asumirse el riesgo habitual de los modelos generativos multimodales.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion (NOTICE); debe conservarse el aviso de atribucion.
- Caveat de cuantizacion: la perdida de fidelidad respecto al BF16 es medible (KL media de 0,0837 en el backbone, Top-1 del 90,18%), por lo que en tareas sensibles a la precision conviene validar contra el modelo original.
- Dependencia de plataforma: el formato MLX limita la ejecucion a Apple Silicon; no es portable a GPUs NVIDIA sin reconversion.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Datos incompletos: no hay informacion sobre parametros, contexto ni benchmarks estandar, lo que dificulta una evaluacion comparativa rigurosa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clef-2-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/clef-2-MLX-4bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (referenciado en la model card): https://huggingface.co/Xylolabs/clef-2-MLX-4bit/blob/main/accuracy-by-size.csv
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
