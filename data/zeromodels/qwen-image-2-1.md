# zeromodels/qwen-image-2.1

## Resumen

Qwen-Image-2.1 es un modelo de difusion texto-a-imagen desarrollado por el equipo Qwen (Hangzhou Tongyi Laboratory). Esta ficha cubre la conversion a Keras 3 publicada por zeromodels bajo el identificador `zeromodels/qwen-image-2.1`, que reempaqueta los pesos originales en un formato multiplataforma capaz de ejecutarse sin cambios sobre TensorFlow, PyTorch o JAX. El modelo resuelve tanto generacion texto-a-imagen como edicion de imagenes, con soporte nativo de salida RGBA.

La arquitectura combina un denoiser DiT de 32 capas single-stream con un VAE residual RGBA de 64 canales y compresion espacial 16x, mas un text encoder basado en la torre Qwen3-VL de 36 capas y 4096 dimensiones. El scheduler es un FlowMatchEulerDiscreteScheduler de rectified flow con desplazamiento dinamico segun la longitud de la secuencia de imagen. El checkpoint esta pensado para generar a 1024x1024 pixeles.

La relevancia de esta publicacion es de infraestructura: permite evaluar y desplegar el modelo original de Qwen desde un unico conjunto de pesos en tres backends distintos, con pesos en bfloat16 (precision nativa) y un total de aproximadamente 28 GiB en shards. La licencia es Qwen Research, no comercial, lo que condiciona fuertemente su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT single-stream de 32 capas (denoiser) + VAE residual RGBA + text encoder Qwen3-VL; difusion con rectified flow |
| Parametros totales | no disponible (pesos ~28 GiB en bfloat16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el text encoder Qwen3-VL tiene 36 capas, 4096-d, 32 cabezas / 8 KV) |
| Tipos de cuantizacion | bfloat16 nativo; carga opcional en float32 (`load_dtype="float32"`); no se documentan GGUF ni int8/int4 |
| Idiomas soportados | en (ingles) |
| Licencia | Qwen Research License (no comercial salvo licencia comercial separada de Qwen) |
| Formato de pesos | `model.weights.json`, `model_*.weights.h5`, `zm_config.json`, `tokenizer.json` (formato Keras 3 de zeromodels) |

## Arquitectura y entrenamiento

El denoiser es un transformer de difusion (DiT) de 32 capas single-stream con atencion block-causal y atencion de granularidad mixta. Opera sobre tokens sin parchear de forma `(B, H·W, 64)`, es decir, un latente de 64x64x64 para 1024x1024. La modulacion de texto se realiza mediante `causal_condition`. El autoencoder es un VAE residual RGBA con `z_dim` de 64 canales y compresion espacial 16x, con normalizacion mediante `latents_mean` y `latents_std`. El text encoder es la torre Qwen3-VL, que aporta caracteristicas pre-norm (antes de la RMSNorm final). El scheduler es FlowMatchEulerDiscreteScheduler con rectified flow, desplazamiento dinamico de resolucion (`mu` derivado de la longitud de la secuencia de imagen) y `shift_terminal`.

La model card de esta conversion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden a la model card upstream de Qwen y no se incluyen en la informacion disponible. La innovacion tecnica destacable de esta publicacion es la portabilidad: una unica implementacion en Keras 3 ejecuta el mismo grafo en TensorFlow, PyTorch y JAX, con soporte de `channels_last` y `channels_first`, y pesos independientes de la resolucion (los grafos se construyen a 1024px pero admiten otros multiplos de 32px mediante `transformer_sample_size` y `vae_sample_size`).

## Capacidades

- Generacion texto-a-imagen a 1024x1024 pixeles con 40 pasos de flow-matching por defecto.
- Edicion de imagenes (tag `image-editing` en el repositorio).
- Salida RGBA en el VAE, recortada a RGB en la API `generate` (devuelve `(batch, H, W, 3)` uint8).
- Classifier-free guidance opcional: `guidance_scale=1.0` desactiva CFG; valores mayores requieren prompt negativo tokenizado (`negative_input_ids`).
- Control de semilla (`seed`) y de pasos de inferencia (`num_inference_steps`).
- Aceptacion de latentes explicitos de forma `(batch, H·W, 64)`.
- Procesamiento por lotes de varios prompts.
- Ejecucion en tres backends (TensorFlow, PyTorch, JAX) seleccionables con `KERAS_BACKEND`.
- No se documenta tool calling, function calling, modo agente ni capacidades de audio o video.

## Casos de uso

- Generacion de imagenes de producto para catalogos de comercio electronico: el modelo produce 1024x1024 en 40 pasos con control de semilla, lo que permite reproducir variaciones consistentes de una misma referencia visual.
- Edicion de imagenes en flujos de diseno grafico: el tag de edicion y la salida RGBA permiten modificar composiciones con transparencia, util para maquetacion sobre fondos variables.
- Prototipado de interfaces y mockups: la generacion por lotes de varios prompts en una sola llamada acelera la exploracion de variantes de una pantalla o cartel.
- Investigacion en difusion y rectified flow: al ser pesos en Keras 3 ejecutables en JAX, PyTorch y TensorFlow, sirve para comparar comportamiento numerico entre backends con el mismo checkpoint.
- Evaluacion de modelos generativos en entornos academicos: la licencia Qwen Research cubre investigacion y evaluacion, que es el uso previsto declarado.
- Generacion de material visual con texto integrado (rotulos, carteles): el ejemplo de la model card genera un letrero de neón con la cadena "QWEN IMAGE 2.1", lo que indica cierta capacidad de renderizar texto en imagen.
- Pruebas de integracion de pipelines de difusion en produccion interna: la API `ZMDiffusion.from_weights` y los `AutoZModel`/`AutoZMTokenizer` facilitan sustituir el backend sin reescribir el codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversion no incluye metricas FID, CLIP score ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- Peso del checkpoint: aproximadamente 28 GiB en bfloat16, distribuidos en shards `model.weights.json`; el repositorio completo ocupa 30,0 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los pesos en bfloat16, se requiere al menos un acelerador con memoria suficiente para el checkpoint mas activaciones del DiT y el VAE, lo que descarta GPUs de consumo de 24 GB en bfloat16 sin tecnicas adicionales.
- Carga en float32: `load_dtype="float32"` duplica el requisito de memoria respecto a bfloat16.
- GPU recomendadas: no especificadas en la informacion disponible; por volumen de pesos, el rango objetivo son aceleradores de centro de datos (A100, H100 y equivalentes).
- Cabe en GPU de consumo: no confirmado; con 28 GiB en bfloat16 no cabe en una RTX 4090 de 24 GB sin cuantizacion, y no se documentan formatos cuantizados.
- Opciones de despliegue: la libreria `zeromodels` sobre Keras 3 con backend `torch`, `jax` o `tensorflow`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM, no a difusion).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| zeromodels/qwen-image-2.1 | no disponible (~28 GiB bf16) | 1024x1024, multiples de 32px | Qwen Research (no comercial) | Keras 3 (`model.weights.json`, `.h5`) | Hugging Face, 5 descargas |
| Qwen/Qwen-Image-2.1 (upstream) | no disponible | 1024x1024 | Qwen Research (no comercial) | formato original de Qwen | Hugging Face |
| Otros modelos texto-a-imagen de la familia Qwen-Image | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion proporcionada solo permite comparar esta conversion con su checkpoint upstream. No se dispone de datos de benchmarks ni de especificaciones de terceros alternativos para establecer una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no comercial: la Qwen Research License restringe el uso a investigacion y evaluacion salvo que se obtenga una licencia comercial separada de Qwen. Cualquier redistribucion debe incluir una copia de `LICENSE`.
- Idiomas: solo se declara ingles; los prompts en castellano no estan cubiertos por la documentacion.
- Resolucion: los grafos se construyen por defecto para 1024px; otras resoluciones requieren reconstruir con `transformer_sample_size` y `vae_sample_size` como multiplos de 32px.
- Riesgo de alucinacion visual: no se documentan tasas de error ni evaluaciones de fidelidad al prompt; como todo modelo generativo, puede producir contenido incorrecto o no solicitado.
- Sesgos: no se documenta ningun analisis de sesgos en la informacion disponible.
- Formato propietario de la conversion: los pesos usan el layout de zeromodels, no safetensors ni GGUF; no hay conversion `hf:` sobre la marcha para modelos de difusion, los checkpoints se convierten una sola vez y se alojan en el Hub.
- Madurez: 5 descargas y 0 likes en el momento de la consulta, lo que indica adopcion muy baja y poca validacion externa.
- Dependencia de la libreria `zeromodels`: requiere fijar `KERAS_BACKEND` antes de importar Keras o zeromodels; un orden incorrecto provoca fallos de carga.
- No se documentan metodos de cuantizacion para reducir memoria, lo que limita el despliegue en hardware de gama media.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zeromodels/qwen-image-2.1
- Modelo base upstream: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia upstream: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Repositorio GitHub de ZeroModels: https://github.com/IMvision12/ZeroModels
- Documentacion de Qwen-Image-2.1 en ZeroModels: https://imvision12.github.io/ZeroModels/diffusers/#qwen-image-2-1
