# samsungzone/HiDream-E1-Full

## Resumen

HiDream-E1-Full es un modelo de edicion de imagenes guiada por instrucciones en lenguaje natural, desarrollado por el equipo de HiDream.ai (publicado en el espacio `samsungzone`). Se construye como un fine-tuning del modelo generativo HiDream-I1-Full y resuelve la tarea de edicion de imagenes "any-to-any": recibe una imagen de entrada y una instruccion textual, y devuelve una imagen editada que respeta tanto la instruccion como el contenido original. Es relevante porque ofrece una alternativa abierta (licencia MIT) a editores propietarios como Gemini-2.0-Flash, con resultados competitivos en los benchmarks EmuEdit y ReasonEdit.

Tecnicamente es un pipeline de difusion basado en un Sparse Diffusion Transformer (DiT) de aproximadamente 17.100 millones de parametros, combinado con multiples codificadores de texto (T5-v1_1-xxl y Llama-3.1-8B-Instruct) y un VAE heredado de FLUX.1 [schnell]. El modelo acepta instrucciones en un formato estructurado con "Editing Instruction" y "Target Image Description", lo que permite un control fino sobre la edicion deseada.

Su publicacion se produce en un momento de gran interes por los modelos de edicion de imagen open source, y su licencia permisiva (MIT para los transformers) facilita su integracion en productos comerciales, aunque con las salvedades de licencia de los componentes preentrenados que reutiliza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse Diffusion Transformer (DiT) con pipeline de edicion de imagenes |
| Parametros totales | 17.105.733.184 (~17,1 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 en la referencia) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT (transformers); componentes con licencias propias (VAE FLUX.1 [schnell], T5-v1_1-xxl, Llama-3.1-8B-Instruct) |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

HiDream-E1-Full se basa en HiDream-I1, un modelo generativo de imagenes descrito en el informe tecnico "HiDream-I1: A High-Efficient Image Generative Foundation Model with Sparse Diffusion Transformer" (arXiv:2505.22705). La arquitectura emplea un Sparse Diffusion Transformer, disenado para ser eficiente en computo manteniendo calidad generativa. Sobre esta base, HiDream-E1 se entrena como un modelo de edicion por instrucciones, incorporando la imagen de entrada como condicion adicional y utilizando multiples codificadores de texto: T5-v1_1-xxl y Llama-3.1-8B-Instruct, ademas de un VAE procedente de FLUX.1 [schnell].

El pipeline `HiDreamImageEditingPipeline` de diffusers orquesta estos componentes. El texto se procesa con el tokenizador y el modelo Llama-3.1-8B-Instruct (con `output_hidden_states=True` y `output_attentions=True`), y la generacion se controla mediante `guidance_scale` (por defecto 5.0), `image_guidance_scale` (4.0) y `num_inference_steps` (28 en el ejemplo). El modelo acepta un formato de prompt especifico con "Editing Instruction" y "Target Image Description", y se proporciona un script de refinamiento de instrucciones (`instruction_refinement.py`) que requiere una clave de API de un VLM (vLLM local u OpenAI). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Edicion de imagenes guiada por instrucciones en lenguaje natural: transforma una imagen de entrada segun una instruccion textual (por ejemplo, convertir a estilo Ghibli).
- Control fino mediante el formato "Editing Instruction" + "Target Image Description", que separa la accion de edicion de la descripcion del resultado deseado.
- Soporte de prompt negativo (`negative_prompt`) para penalizar artefactos como baja resolucion o desenfoque.
- Ajuste de la fuerza de la instruccion y de la fidelidad a la imagen original mediante `guidance_scale` e `image_guidance_scale`.
- Generacion de imagenes condicionada por multiples codificadores de texto (T5 y Llama-3.1-8B), lo que permite instrucciones complejas y descripciones detalladas.
- Capacidades any-to-any segun el pipeline tag, orientadas a entrada imagen + texto y salida imagen.
- Soporte de demo interactiva mediante Gradio (`gradio_demo.py`).
- Idioma: ingles unicamente.
- No se documentan capacidades de tool calling, agentes, audio ni vision mas alla de la edicion de imagen.

## Casos de uso

- Edicion fotografica automatizada en flujos de produccion: el modelo permite aplicar transformaciones de estilo (por ejemplo, conversion a estilo Ghibli o acuarela) sobre imagenes de entrada, integrable en pipelines de postproduccion mediante la API de diffusers y el script de inferencia.
- Retoque y modificacion de fondos: gracias al formato de instruccion con descripcion del objetivo, se puede indicar "cambiar el fondo a una playa" y describir el resultado esperado, util para estudios de fotografia y comercio electronico.
- Generacion de variantes de producto: a partir de una imagen base de un articulo, se pueden generar versiones con distintos estilos, colores o entornos, manteniendo la identidad del objeto, lo que resulta adecuado para catalogos de e-commerce.
- Creacion de contenido para redes sociales: conversion de fotos personales o de marca a estilos artisticos con control mediante prompt negativo para evitar baja calidad, usando la demo Gradio como interfaz de prueba rapida.
- Prototipado de conceptos visuales en diseno: los disenadores pueden partir de un boceto o imagen de referencia y aplicar instrucciones de edicion iterativas, refinando con el script de refinamiento de instrucciones asistido por VLM.
- Investigacion en edicion de imagenes: al ser un modelo abierto con licencia MIT para los transformers y publicado con informe tecnico, sirve como base para experimentacion academica en edicion guiada por instrucciones y para comparativas con modelos propietarios.
- Integracion en herramientas creativas de terceros: el pipeline de diffusers y los pesos en safetensors permiten incorporar el modelo en aplicaciones de escritorio o web que requieran edicion de imagen local sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados en los benchmarks EmuEdit y ReasonEdit (cuanto mas alto, mejor), segun la model card:

| Modelo | EmuEdit Global | EmuEdit Add | EmuEdit Text | EmuEdit BG | EmuEdit Color | EmuEdit Style | EmuEdit Remove | EmuEdit Local | EmuEdit Average | ReasonEdit |
|---|---|---|---|---|---|---|---|---|---|---|
| OmniGen | 1,37 | 2,09 | 2,31 | 0,66 | 4,26 | 2,36 | 4,73 | 2,10 | 2,67 | 7,36 |
| MagicBrush | 4,06 | 3,54 | 0,55 | 3,26 | 3,83 | 2,07 | 2,70 | 3,28 | 2,81 | 1,75 |
| UltraEdit | 5,31 | 5,19 | 1,50 | 4,33 | 4,50 | 5,71 | 2,63 | 4,58 | 4,07 | 2,89 |
| Gemini-2.0-Flash | 4,87 | 7,71 | 6,30 | 5,10 | 7,30 | 3,33 | 5,94 | 6,29 | 5,99 | 6,95 |
| HiDream-E1 | 5,32 | 6,98 | 6,45 | 5,01 | 7,57 | 6,49 | 5,99 | 6,35 | 6,40 | 7,54 |

HiDream-E1 obtiene la mejor media en EmuEdit (6,40) y el mejor resultado en ReasonEdit (7,54), superando a Gemini-2.0-Flash en la media global y en estilo, color, texto, eliminacion y edicion local, aunque queda por debajo en "Add" y "BG".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 17,1 mil millones de parametros en bfloat16, los pesos del transformer ocupan aproximadamente 34 GB, a lo que hay que sumar los codificadores de texto (T5-v1_1-xxl y Llama-3.1-8B-Instruct) y el VAE, por lo que se requiere una GPU de alta capacidad.
- GPU recomendadas: A100 (40/80 GB) o H100 para ejecucion holgada; no se documentan pruebas en GPUs de consumo.
- Cabe en GPU de consumo: no disponible; por el tamano combinado de componentes es poco probable en tarjetas de 24 GB sin tecnicas de offload o cuantizacion no documentadas.
- Opciones de despliegue: diffusers (pipeline `HiDreamImageEditingPipeline`), con Flash Attention y CUDA 12.4 recomendados; tambien se ofrece demo Gradio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EmuEdit Average | ReasonEdit | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HiDream-E1 | ~17,1 mil millones | No disponible | 6,40 | 7,54 | MIT (transformers) | Hugging Face, diffusers |
| Gemini-2.0-Flash | No disponible | No disponible | 5,99 | 6,95 | Propietaria | API de Google |
| UltraEdit | No disponible | No disponible | 4,07 | 2,89 | No disponible | No disponible |
| OmniGen | No disponible | No disponible | 2,67 | 7,36 | No disponible | No disponible |

HiDream-E1 destaca por combinar pesos abiertos con licencia MIT para los transformers y resultados superiores en la media de EmuEdit frente a alternativas propietarias y abiertas listadas.

## Limitaciones y advertencias

- Solo soporta instrucciones en ingles; no se documenta soporte multilingue.
- No se han publicado datos sobre sesgos del modelo; al entrenarse sobre datos no especificados, puede heredar sesgos de esos corpus.
- Riesgo de alucinacion visual: como modelo generativo, puede introducir elementos no solicitados o distorsionar el contenido original, especialmente con instrucciones ambiguas.
- La licencia MIT cubre los transformers, pero el VAE procede de FLUX.1 [schnell] y los codificadores de texto de T5-v1_1-xxl y Llama-3.1-8B-Instruct, cuyas licencias deben respetarse; en particular, el uso de Llama-3.1-8B-Instruct requiere aceptar su licencia en Hugging Face y autenticarse.
- El script de refinamiento de instrucciones depende de una clave de API de un VLM (vLLM local u OpenAI), lo que anade una dependencia externa.
- Requiere Flash Attention y versiones recientes de diffusers y CUDA 12.4, lo que puede complicar el despliegue en entornos no actualizados.
- No se documentan resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) por tratarse de un modelo de imagen, no de texto.
- El repositorio tiene un numero bajo de descargas (95) y cero likes en el momento de la consulta, lo que sugiere una adopcion limitada y menor validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/samsungzone/HiDream-E1-Full
- Modelo base: https://huggingface.co/HiDream-ai/HiDream-I1-Full
- Version actualizada HiDream-E1.1: https://huggingface.co/HiDream-ai/HiDream-E1-1
- Repositorio GitHub HiDream-I1: https://github.com/HiDream-ai/HiDream-I1
- Informe tecnico (arXiv): https://arxiv.org/abs/2505.22705
- Producto Vivago: https://vivago.ai/
- Diffusers: https://github.com/huggingface/diffusers
- Flash Attention: https://github.com/Dao-AILab/flash-attention
- Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
