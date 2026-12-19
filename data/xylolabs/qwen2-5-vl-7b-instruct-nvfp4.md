# Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 es una version cuantizada en NVFP4 (formato de 4 bits de NVIDIA) del modelo multimodal Qwen2.5-VL-7B-Instruct de Alibaba Qwen. La cuantizacion se ha realizado con NVIDIA ModelOpt bajo el esquema W4A16_NVFP4: los pesos de las proyecciones del decodificador de lenguaje se almacenan en FP4 con grupo de 16, mientras que las activaciones, el codificador de vision, los sesgos, los embeddings, las normalizaciones y el `lm_head` permanecen en BF16.

El modelo resuelve el problema de desplegar un VLM de 7B en GPUs con soporte de FP4 nativo (Blackwell y posteriores) reduciendo el peso del checkpoint a 7,204 GB, con una divergencia media de KL de 0,015474 frente a la referencia BF16 y un 94,46% de coincidencia top-1. Es relevante porque permite servir tareas de image-text-to-text con vLLM o TensorRT-LLM en menos memoria y con mayor throughput que la version BF16, manteniendo la licencia Apache 2.0 del modelo original.

La ficha se centra en la variante cuantizada; los detalles de arquitectura y entrenamiento corresponden al modelo base Qwen2.5-VL-7B-Instruct, ya que la model card de esta variante no los documenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL: codificador de vision + decodificador de lenguaje); cuantizacion NVFP4 W4A16 con ModelOpt |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; la model card no lo indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (FP4, grupo de 16) en 196 proyecciones del decodificador; BF16 en 390 tensores del codificador de vision, sesgos, embeddings, norms y `lm_head` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria modelopt) |

## Arquitectura y entrenamiento

La variante cuantizada parte de Qwen/Qwen2.5-VL-7B-Instruct (revision `cc594898137f`). El proceso de cuantizacion aplica NVFP4 con tamano de grupo 16 a las 196 proyecciones del decodificador de lenguaje, dejando en BF16 los 390 tensores del codificador de vision, los sesgos de atencion, los token embeddings, las capas de normalizacion y la cabeza `lm_head`. El esquema es W4A16_NVFP4: pesos en 4 bits, activaciones en 16 bits. La model card menciona tambien una ablacion W4A4 en BENCHMARKS.md, pero no se detallan sus resultados en la informacion disponible.

No se proporcionan datos sobre el numero de tokens de entrenamiento del modelo base, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales de la cuantizacion mas alla del esquema W4A16_NVFP4 y su integracion con vLLM, TensorRT-LLM y CUDA.

## Capacidades

- Generacion de texto e image-text-to-text: el pipeline declarado es `image-text-to-text`, por lo que acepta imagenes y texto como entrada y produce texto.
- Conversacion multi-turno: etiquetado como `conversational` en los tags del repo.
- Razonamiento y comprension visual: heredadas del modelo base Qwen2.5-VL-7B-Instruct, aunque la model card de esta variante no las detalla.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta publicado).
- Modo thinking, audio u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente con soporte visual: el modelo puede recibir capturas de pantalla, fotos de productos o documentos escaneados y responder en conversaciones multi-turno; la cuantizacion NVFP4 reduce el coste por peticion en GPUs Blackwell.
- Extraccion de informacion de documentos: procesar facturas, albaranes o formularios en imagen y devolver campos estructurados en texto, aprovechando el pipeline image-text-to-text y el menor peso del checkpoint (7,204 GB) para desplegar varias instancias por GPU.
- Moderacion de contenido visual: clasificar imagenes acompanadas de texto en pipelines de revision, con latencia menor que la version BF16 al residir los pesos en FP4.
- Asistentes de accesibilidad: describir imagenes o leer texto en capturas para usuarios con discapacidad visual, integrado en una API servida con `vllm serve`.
- Analisis de imagenes medicas o industriales de baja criticidad: inspeccion visual de defectos o triaje preliminar, siempre con revision humana, aprovechando el throughput de FP4 en H200 o B200.
- Prototipado de agentes multimodales: usar el modelo como componente de percepcion en un pipeline mayor, con tool calling implementado en la capa de orquestacion (el modelo base lo soporta, aunque esta variante no lo documenta explicitamente).
- Evaluacion comparativa de cuantizaciones: servir esta variante junto a la BF16 para medir el impacto de NVFP4 en tareas concretas antes de pasar a produccion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion medidas en NVIDIA H200 frente a la referencia PyTorch BF16, sobre WikiText-2, chat y texto reservado (held-out). No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans33 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7.204 GB | 0.016453 | 0.015801 | 0.014168 | 0.015474 | 94.46% | 27/33 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 7,204 GB en disco; con overhead de runtime (KV cache, activaciones BF16, buffers de vLLM) se puede estimar en torno a 9-12 GB para contextos moderados, aunque la model card no publica cifras de VRAM. No se infiere tamano de pesos del recuento de parametros no verificado.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precision) y GPUs con soporte nativo de FP4 (familia Blackwell, como B200). La model card cita vLLM, TensorRT-LLM y CUDA como backends.
- Cabe en consumer GPU: no disponible; el soporte de NVFP4 en GPUs de consumo no esta documentado en la informacion proporcionada.
- Opciones de despliegue: `vllm serve Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 --dtype bfloat16`; tambien TensorRT-LLM y CUDA segun la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 | No disponible (base 7B) | No disponible | NVFP4 W4A16, 7,204 GB | Apache 2.0 | Hugging Face, 71 descargas |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B (modelo base) | No disponible en la informacion | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones de Qwen2.5-VL-7B (p. ej. GPTQ/AWQ) | 7B | No disponible | 4/8 bits | Apache 2.0 (heredada) | No disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a cuantizaciones genericas, ya que la informacion proporcionada no incluye resultados de terceros.

## Limitaciones y advertencias

- La cuantizacion introduce divergencia respecto a BF16: KL media de 0,015474 y 94,46% de coincidencia top-1; en tareas sensibles a precision puede haber degradacion no medida en benchmarks de tareas.
- El codificador de vision permanece en BF16, por lo que el ahorro de memoria se concentra en el decodificador; el checkpoint (7,204 GB) no es tan pequeno como un 4 bits completo.
- Requiere hardware con soporte NVFP4 (Blackwell o posterior) y backends compatibles (vLLM, TensorRT-LLM); no es portable a GPUs sin FP4 nativo.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero se deben respetar LICENSE y NOTICE del repo.
- El recuento de parametros del repo no esta verificado; no se debe usar para estimar VRAM.
- El modelo tiene muy poca traccion (71 descargas, 0 likes) y la model card no documenta evaluaciones de tareas; conviene validar en el caso de uso concreto antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Benchmarks de la cuantizacion: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4/blob/main/NOTICE
