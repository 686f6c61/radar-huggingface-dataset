# zeromodels/qwen-image

## Resumen

zeromodels/qwen-image es una conversion al formato Keras 3 del modelo de generacion de imagenes Qwen-Image, desarrollado originalmente por el equipo Qwen de Alibaba. El checkpoint lo publica el proyecto ZeroModels (IMvision12), que reempaqueta los pesos del modelo original en su propio layout de Keras 3 para que una misma implementacion funcione sin cambios sobre TensorFlow, PyTorch o JAX. No se trata de un modelo nuevo: la arquitectura y los valores de los parametros son identicos al release upstream; solo cambian los nombres de los pesos y el formato de fichero.

El modelo resuelve generacion de imagen a partir de texto (text-to-image) mediante un transformer de difusion de tipo MMDiT de doble flujo con 60 capas, un VAE KL de 16 canales con factor de compresion espacial 8x y una torre de texto Qwen2.5-VL de 28 capas y 3584 dimensiones. Utiliza formulacion de rectified flow con el scheduler FlowMatchEulerDiscreteScheduler y desplazamiento dinamico en funcion de la longitud de la secuencia empaquetada.

Es relevante para desarrolladores que quieran ejecutar Qwen-Image en entornos no-PyTorch (JAX o TensorFlow) sin reescribir la inferencia, y para quienes necesiten un checkpoint autocontenido con configuracion y tokenizer incluidos. El checkpoint esta orientado a imagenes de 1024x1024 y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MMDiT de doble flujo (60 capas) con VAE KL y text encoder Qwen2.5-VL; difusion rectified flow |
| Parametros totales | no disponible (repo de 55,3 GB; pesos ~53 GiB en bfloat16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (torre de texto Qwen2.5-VL de 28 capas, 3584-d) |
| Tipos de cuantizacion | no disponible; pesos en bfloat16 (carga en float32 con `load_dtype="float32"`) |
| Idiomas soportados | ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.weights.json`, `model_*.weights.h5`, `zm_config.json`, `tokenizer.json` (Keras 3) |

## Arquitectura y entrenamiento

El denoiser es un `QwenImageTransformer2DModel` con 60 capas MMDiT de doble flujo que opera sobre tokens empaquetados con forma `(B, H/2·W/2, 64)`. El autoencoder es un `AutoencoderKLQwenImage` de estilo Wan, con `z_dim` de 16 canales y factor de compresion espacial 8x, que aplica normalizacion mediante `latents_mean` y `latents_std`. La codificacion del texto corre a cargo de `QwenImageTextEncoderModel`, la torre de texto de Qwen2.5-VL (28 capas, 3584 dimensiones), tokenizada con BPE de Qwen2 bajo la plantilla ChatML de Diffusers.

El scheduler es `FlowMatchEulerDiscreteScheduler` con rectified flow y desplazamiento dinamico derivado de la longitud de la secuencia empaquetada. El checkpoint esta construido para 1024x1024 px (latentes empaquetados 2x2 sobre una rejilla de 128x128x16). No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al release upstream y no se reproducen en esta conversion.

La innovacion de este checkpoint es de ingenieria de portabilidad: una unica implementacion Keras 3 ejecuta el mismo grafo en TensorFlow, PyTorch y JAX mediante la variable de entorno `KERAS_BACKEND`, con los componentes entrenados expuestos como atributos (`.transformer`, `.vae`, `.text_encoder`) invocables por separado.

## Capacidades

- Generacion de imagen a partir de texto (text-to-image) a 1024x1024 px.
- Generacion condicionada por prompt negativo cuando `guidance_scale > 1`.
- Control de la generacion mediante `num_inference_steps`, `guidance_scale` y `seed` para reproducibilidad.
- Aceptacion de latentes empaquetados explicitos para inicializacion o interpolacion.
- Construccion del grafo a otras resoluciones multiplo de 16 px mediante `transformer_sample_size` y `vae_sample_size`.
- Soporte bilingue de prompts en ingles y chino.
- Ejecucion agnostica de backend (TensorFlow, PyTorch, JAX) con el mismo codigo.
- Carga automatica mediante `AutoZModel` / `AutoZMTokenizer`, que resuelven a `ZMDiffusion` / `ZMDiffusionTokenizer`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision de entrada, audio ni modo de razonamiento.

## Casos de uso

- Generacion de ilustraciones para prototipado de producto: el modelo produce imagenes de 1024x1024 en 50 pasos de flow matching con `guidance_scale=4.0`, adecuado para maquetas y pruebas de concepto de interfaces.
- Creacion de material grafico bilingue: al aceptar prompts en ingles y chino, sirve para equipos que generan assets para mercados anglosajon y sinofono con un unico pipeline.
- Investigacion en backend JAX o TensorFlow: el mismo checkpoint se ejecuta sin cambios en tres frameworks, lo que permite comparar rendimiento de inferencia entre backends o integrarlo en stacks que no son PyTorch.
- Experimentacion con control de semilla y pasos: la API expone `seed`, `num_inference_steps` y latentes explicitos, util para estudios de reproducibilidad y barridos de hiperparametros de muestreo.
- Generacion de variaciones controladas: al permitir pasar latentes empaquetados, se pueden encadenar generaciones o partir de estados intermedios para explorar variaciones de una misma composicion.
- Integracion en pipelines de datos sinteticos: la salida es un array `(1024, 1024, 3)` uint8, directamente volcable a disco o a un dataset para aumento de datos de entrenamiento de modelos de vision.
- Ajuste de resolucion para formatos no cuadrados: con `transformer_sample_size` y `vae_sample_size` se puede reconstruir el grafo para otras resoluciones multiplo de 16 px, util para banners o thumbnails.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan aproximadamente 53 GiB en bfloat16, por lo que la inferencia completa en bfloat16 requiere del orden de 53-60 GiB de memoria, sin contar activaciones. La carga en float32 duplica esa cifra.
- GPU recomendadas: para bfloat16 completo, GPUs de 80 GB (A100 80GB, H100 80GB). En GPUs de 40 GB no cabe el checkpoint completo sin cuantizacion o descarga de componentes.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en bfloat16 sin cuantizacion, y la informacion disponible no documenta variantes cuantizadas.
- Opciones de despliegue: la libreria `zeromodels` con Keras 3 y backend seleccionable (`torch`, `jax` o `tensorflow`) mediante `KERAS_BACKEND`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion de este tipo.
- Latencia y throughput: no disponibles. La configuracion por defecto son 50 pasos de flow matching con `guidance_scale=4.0`.
- Nota: la conversion on-the-fly con prefijo `hf:` no esta soportada para modelos de difusion en esta libreria.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| zeromodels/qwen-image | no disponible (~53 GiB bf16) | 1024x1024 | Apache 2.0 | Keras 3 (TF/JAX/PyTorch) | Conversion del checkpoint Qwen-Image |
| Qwen/Qwen-Image (upstream) | no disponible | 1024x1024 | Apache 2.0 | Diffusers / safetensors | Release original de Qwen; referencia de arquitectura y pesos |
| Otros modelos text-to-image de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion relevante es contra el checkpoint upstream: mismos pesos y arquitectura, distinto layout de ficheros y distinta libreria de ejecucion. No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de otros desarrolladores.

## Limitaciones y advertencias

- Es una conversion de formato, no un modelo reentrenado: hereda integramente los sesgos y limitaciones del checkpoint Qwen-Image original, que no se detallan en la informacion disponible.
- Riesgo de alucinacion visual: como todo modelo generativo de difusion, puede producir detalles incoherentes, texto ilegible en la imagen o atributos no solicitados en el prompt.
- Cobertura linguistica limitada a ingles y chino; los prompts en otros idiomas, incluido el castellano, no estan soportados oficialmente y pueden degradar la calidad.
- El grafo esta construido por defecto para 1024x1024; otras resoluciones requieren reconstruir el modelo con los parametros de tamano adecuados.
- El repo pesa 55,3 GB y los pesos ~53 GiB en bfloat16, lo que excluye su despliegue en GPUs de consumo sin cuantizacion, opcion que no esta documentada.
- La licencia Apache 2.0 permite uso comercial, pero se remite a los terminos del checkpoint upstream; conviene revisar la licencia original de Qwen/Qwen-Image antes de un despliegue en produccion.
- La libreria `zeromodels` es un proyecto de terceros: la estabilidad de la API y el soporte a largo plazo no estan garantizados por el equipo Qwen.
- No se soporta conversion on-the-fly desde el Hub (`hf:`) para modelos de difusion en esta libreria.
- El checkpoint tiene muy poca traccion (4 descargas, 0 likes en el momento de la consulta), por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeromodels/qwen-image
- Modelo upstream: https://huggingface.co/Qwen/Qwen-Image
- Paper tecnico: https://arxiv.org/abs/2508.02324
- Repositorio ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Qwen-Image en ZeroModels: https://imvision12.github.io/ZeroModels/diffusers/#qwen-image
- Licencia upstream: https://huggingface.co/Qwen/Qwen-Image/blob/main/LICENSE
