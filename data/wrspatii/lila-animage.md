# wrspatii/lila-animage

## Resumen

Lila-Animage es un modelo experimental de generacion de imagenes texto-a-imagen con estetica anime desarrollado por el autor independiente Wrspati. Se trata de un modelo de difusion latente con arquitectura transformer propia (Latent Diffusion Transformer), disenado desde cero y no derivado de Stable Diffusion, con un total de 31.932.224 parametros. El modelo genera imagenes de 512 x 512 pixeles a partir de descripciones textuales en ingles e indonesio.

El modelo es relevante como ejercicio de investigacion y como referencia tecnica de como construir un pipeline de difusion completo (text encoder CLIP, VAE, transformer de difusion y scheduler DDPM) con un presupuesto de computo muy reducido: dos GPU NVIDIA Tesla T4. No obstante, el propio autor lo clasifica como experimental y advierte explicitamente de que no esta pensado para uso en produccion.

La arquitectura emplea un transformer compacto de 8 capas con dimension oculta 512, atencion con 8 cabezas de consulta y 2 cabezas clave/valor (GQA), normalizacion RMSNorm, activacion SwiGLU y embeddings posicionales 2D RoPE. El checkpoint no es compatible con los pipelines estandar de Stable Diffusion y requiere una implementacion de inferencia propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Latent Diffusion Transformer (custom) |
| Parametros totales | 31.932.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (text encoder CLIP ViT-L/14, limite de 77 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/FP8) |
| Idiomas soportados | en, id |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Resolucion de salida | 512 x 512 |
| Dimension oculta | 512 |
| Capas del transformer | 8 |
| Cabezas de atencion | 8 (query) / 2 (key-value) |
| Tamano de parche | 4 |
| Canales latentes | 4 |
| Tamano latente | 64 x 64 |
| Dimension FFN | 1.664 |
| Dimension de embedding de texto | 768 |
| Text encoder | openai/clip-vit-large-patch14 |
| VAE | stabilityai/sd-vae-ft-mse |
| Normalizacion | RMSNorm |
| Feed-forward | SwiGLU |
| Embedding posicional | 2D RoPE |
| Atencion | GQDA custom |
| Tipo de prediccion | V-prediction |
| Scheduler | DDPM, 1.000 pasos |

## Arquitectura y entrenamiento

El modelo es un diffusion transformer (DiT) de latentes con procesamiento basado en parches: los latentes de 4 canales y 64 x 64 se dividen en parches de 4 x 4 y se proyectan a una dimension oculta de 512. El bloque transformer incorpora self-attention bidireccional custom (denominada GQDA en la model card), cross-attention con el embedding de texto de 768 dimensiones procedente de CLIP ViT-L/14, embeddings de timestep y una FFN con SwiGLU de dimension 1.664. La prediccion es de tipo V-prediction sobre un scheduler DDPM de 1.000 pasos, lo que mejora la estabilidad en rangos de ruido alto respecto a la prediccion epsilon clasica.

El entrenamiento se realizo sobre el dataset Rupastra Dataset 512, con 2 GPU NVIDIA Tesla T4, batch por GPU de 2 (batch efectivo 4), learning rate 1e-4, weight decay 0.01, clipping de norma de gradiente 1.0, precision mixta FP16 y checkpoint cada 1.000 pasos. La model card no indica el numero total de pasos de entrenamiento ni el volumen de tokens o imagenes del dataset. No se menciona uso de RLHF, DPO ni fine-tuning por preferencias; tampoco se activo Classifier-Free Guidance durante el entrenamiento reportado.

## Capacidades

- Generacion de imagenes texto-a-imagen a 512 x 512 en estilo anime.
- Control parcial de combinaciones de color en la salida (limitado segun el autor).
- Procesamiento de prompts en ingles e indonesio (via CLIP ViT-L/14).
- Muestreo con DDIM y con muestreo estandar (segun las muestras de previsualizacion publicadas).
- No soporta tool calling, function calling ni comportamiento agentico.
- No dispone de modo de razonamiento (thinking mode), vision de entrada, audio ni capacidades multimodales mas alla del texto-a-imagen.
- No se documentan capacidades de edicion, inpainting, outpainting ni control estructural (ControlNet, LoRA).

## Casos de uso

- Investigacion sobre difusion latente con presupuesto minimo: sirve como referencia reproducible de un pipeline DiT completo entrenado en 2 GPU T4, util para estudiar el efecto del tamano de modelo en la calidad de generacion.
- Docencia y formacion: permite explicar de forma tangible cada componente de un sistema texto-a-imagen (text encoder, VAE, scheduler, V-prediction) con un codigo y unos pesos manejables.
- Prototipado de pipelines de inferencia custom: dado que el checkpoint no es compatible con Stable Diffusion, es un banco de pruebas para implementar carga de safetensors, scheduler DDPM y decodificacion VAE propios.
- Experimentos de ablation sobre atencion: la combinacion GQA (8/2 cabezas) y self-attention bidireccional permite estudiar el impacto de estas decisiones en modelos pequenos.
- Generacion de bocetos exploratorios de baja fidelidad para moodboards internos, siempre que se acepte la calidad limitada y no se use en produccion.
- Benchmark de referencia para comparar tecnicas de muestreo (DDIM frente a muestreo estandar) en modelos de menos de 32 millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye rejillas de imagenes de previsualizacion (DDIM y muestreo estandar) y advierte de que no representan calidad lista para produccion. No se proporcionan FID, CLIP score, Inception Score ni comparaciones cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 2 GB en FP16 para los pesos del transformer (32 M de parametros, ~64 MB), mas el text encoder CLIP ViT-L/14 (~1,7 GB en FP16) y el VAE SD (~335 MB). En la practica, cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090). El entrenamiento reportado se hizo en Tesla T4.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas con 4 GB o mas.
- Opciones de despliegue: no hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje ni un pipeline estandar). Requiere implementacion custom en PyTorch a partir de `model.py` y `config.json`.
- Latencia y throughput: no disponibles. Al usar DDPM con 1.000 pasos y no estar validado CFG, la latencia dependera fuertemente del scheduler y del numero de pasos efectivos elegidos.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Contexto de texto | Licencia | Estado |
|---|---|---|---|---|---|
| Lila-Animage | 31,9 M | 512 x 512 | CLIP ViT-L/14 (77 tokens) | Apache 2.0 | Experimental |
| Stable Diffusion 1.5 | ~860 M (UNet) | 512 x 512 | CLIP ViT-L/14 (77 tokens) | CreativeML OpenRAIL-M | Produccion |
| Stable Diffusion XL Turbo | ~2.600 M (UNet) | 512-1024 | CLIP + OpenCLIP | CreativeML OpenRAIL++-M | Produccion |
| PixArt-alpha | ~610 M (DiT) | 512-1024 | T5-XXL | OpenRAIL | Investigacion/produccion |

La diferencia de escala es de uno a dos ordenes de magnitud en parametros frente a los modelos de referencia, lo que explica la brecha de calidad descrita por el autor. Lila-Animage no es directamente comparable en rendimiento por ausencia de metricas publicadas.

## Limitaciones y advertencias

- Calidad de imagen muy limitada: estructura, composicion y coherencia visual debiles, segun el propio autor.
- Generacion de personajes: principal debilidad; los personajes no son facilmente reconocibles ni anatomicamente consistentes.
- Aderencia al prompt baja: las imagenes pueden no seguir con precision la descripcion textual.
- Capacidad representacional restringida por los ~31,9 M de parametros.
- Classifier-Free Guidance no se activo en el entrenamiento reportado; escalas de guia superiores a 1.0 no estan validadas.
- Checkpoint no compatible con pipelines estandar de Stable Diffusion; requiere implementacion de inferencia propia.
- El repositorio ocupa 67 GB, un tamano desproporcionado frente a los 32 M de parametros, lo que sugiere artefactos de entrenamiento o versiones multiples; conviene revisar los ficheros antes de descargar.
- Idiomas limitados a ingles e indonesio; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion visual y de artefactos propios de modelos de difusion poco entrenados.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la baja calidad desaconsejan cualquier despliegue en produccion.
- No se documentan sesgos del dataset Rupastra; al ser un dataset de anime, es probable que herede sesgos estilisticos y demograficos no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrspatii/lila-animage
- Dataset de entrenamiento: https://huggingface.co/datasets/wrspatii/rupastra-dataset-512
- Text encoder: https://huggingface.co/openai/clip-vit-large-patch14
- VAE: https://huggingface.co/stabilityai/sd-vae-ft-mse
- Previsualizacion DDIM: https://huggingface.co/wrspatii/lila-animage/resolve/main/previews/LILA_ANIMAGE_DDIM_50K_RANDOM_10_GRID.png
- Previsualizacion estandar: https://huggingface.co/wrspatii/lila-animage/resolve/main/previews/LILA_ANIMAGE_RANDOM_10_GRID.png
