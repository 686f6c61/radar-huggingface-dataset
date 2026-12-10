# smsont/sd1.5-MMXXVI-an

## Resumen

MMXXVI-an es un modelo de generacion de imagenes texto-a-imagen derivado de Stable Diffusion 1.5, publicado por el usuario smsont en Hugging Face. Se trata de un fine-tune completo del U-Net (no un LoRA) partiendo del checkpoint DreamShaper 8 de digiplay, que a su vez es un derivado de SD 1.5. El objetivo declarado es capturar un perfil de estilo artistico general ("artstyle") orientado a ilustracion.

El modelo se entreno con el script `fine_tune.py` de kohya en una GPU Colab T4, con un conjunto de datos muy pequeno (66 imagenes) y 40 epocas (unos 680 pasos de optimizacion). El checkpoint publicado corresponde a la epoca 32. No requiere palabra de activacion y emplea CLIP skip 1.

Su relevancia es limitada: se trata de un experimento de fine-tuning de estilo sobre SD 1.5, sin benchmarks publicados, sin descargas ni likes en el momento de la consulta, y con un dataset de entrenamiento minimo. Resulta util como ejemplo de pipeline de fine-tuning ligero y como modelo de estilo para prototipos, pero no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Stable Diffusion 1.5 (U-Net + VAE + text encoder CLIP), difusion latente |
| Parametros totales | no disponible (arquitectura SD 1.5, aproximadamente 860M en U-Net; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; limite de 77 tokens de prompt en CLIP) |
| Tipos de cuantizacion | no disponible (pesos guardados en fp16; cuantizaciones GGUF/ONNX no documentadas) |
| Idiomas soportados | no disponibles (prompts en ingles por herencia de CLIP) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | safetensors (checkpoint completo, fp16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de Stable Diffusion 1.5: un autoencoder variacional (VAE) que comprime imagenes a un espacio latente, un U-Net que realiza el proceso de difusion denoising en ese espacio latente, y un text encoder CLIP que condiciona la generacion mediante embeddings de prompt. El checkpoint es un fine-tune completo del U-Net y del text encoder, no un adaptador.

El entrenamiento se realizo con kohya `fine_tune.py` sobre 66 imagenes, 40 epocas (aproximadamente 680 pasos de optimizacion) y checkpoints cada 8 epocas; el publicado es el de la epoca 32. Se uso AdamW8bit, min-SNR gamma 5, flip augmentation, caption dropout de 0,05, precision mixta fp16, learning rate de 5e-06 para el U-Net (coseno con 34 pasos de warmup) y 1e-06 para el text encoder. La resolucion de entrenamiento fue de 512 px de area con buckets de 256 a 768 y sin upscaling, con batch 1 y acumulacion de gradientes 4. No se documenta RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de imagenes texto-a-imagen con estilo artistico e ilustracion.
- Control de composicion mediante prompt descriptivo (sin palabra de activacion).
- Soporte de negative prompt para filtrar baja calidad, desenfoque o marcas de agua.
- Generacion en resoluciones compatibles con SD 1.5 (por ejemplo 512x768) y posibilidad de hires fix o inpaint posterior.
- No soporta tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues no documentadas; el condicionamiento CLIP funciona mejor en ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Prototipado de estilos artisticos: sirve para generar ilustraciones de referencia rapidas y evaluar si el estilo entrenado encaja con un proyecto antes de invertir en un fine-tune mayor.
- Generacion de concept art: con prompts descriptivos de contenido y composicion se obtienen bocetos para iterar sobre direccion visual.
- Pruebas de pipeline de difusion: util para validar integraciones con `diffusers`, `from_single_file` y schedulers como DPMSolverMultistep antes de pasar a modelos mayores.
- Experimentos academicos de fine-tuning: ejemplo reproducible de entrenamiento con kohya en hardware consumer (T4) y dataset pequeno.
- Generacion de assets para maquetas: imagenes de relleno para prototipos web o presentaciones donde no se requiere calidad final.
- Investigacion sobre sobreajuste en datasets pequenos: con 66 imagenes y 40 epocas es un caso de estudio de como un fine-tune de estilo puede memorizar o degradar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-6 GB en fp16 para SD 1.5 a 512x512, con picos mayores a resoluciones superiores o con hires fix.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; T4, RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema.
- Cabe en GPU consumer: si, en la mayoria de GPUs consumer modernas con 6 GB o mas.
- Opciones de despliegue: `diffusers` (StableDiffusionPipeline con `from_single_file`), Automatic1111, ComfyUI, InvokeAI; llama.cpp y Ollama no aplican a modelos de difusion.
- Latencia y throughput estimados: no disponibles; dependen de la GPU y del numero de pasos (la model card sugiere 28 pasos con DPMSolverMultistep y guidance 6.5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MMXXVI-an | SD 1.5 (~860M U-Net) | 512 px area, buckets 256-768 | sin benchmarks | creativeml-openrail-m | Hugging Face, 0 descargas |
| DreamShaper 8 (base) | SD 1.5 | 512-768 px | ampliamente validado por la comunidad | creativeml-openrail-m | Hugging Face, muy popular |
| Stable Diffusion 1.5 | SD 1.5 | 512 px | referencia de la familia | creativeml-openrail-m | Hugging Face |
| SDXL | ~2.6B U-Net | 1024 px | superior en calidad general | creativeML Open RAIL++-M | Hugging Face |

## Limitaciones y advertencias

- Dataset de entrenamiento muy pequeno (66 imagenes) y 40 epocas: alto riesgo de sobreajuste y de degradacion de la diversidad del modelo base.
- Sin benchmarks ni validacion externa; la calidad es incierta y no esta cuantificada.
- Riesgo de alucinacion visual: puede generar anatomia incorrecta, texto ilegible y artefactos, especialmente en manos y rostros; la model card recomienda una pasada de detalle facial (ADetailer o inpaint) o hires fix.
- Limitacion de idioma: el text encoder CLIP esta entrenado principalmente en ingles; los prompts en castellano pueden rendir peor.
- Restricciones de licencia: creativeml-openrail-m incluye clausulas de uso responsable y restricciones sobre ciertos usos; ademas debe respetarse la licencia del modelo base DreamShaper 8, segun advierte el propio autor.
- No apto para produccion sin evaluacion previa: cero descargas y cero likes indican ausencia de validacion por la comunidad.
- CLIP skip debe fijarse en 1 para reproducir el comportamiento de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smsont/sd1.5-MMXXVI-an
- Modelo base DreamShaper 8: https://huggingface.co/digiplay/DreamShaper_8
- Repositorio kohya-ss/sd-scripts (script de entrenamiento): https://github.com/kohya-ss/sd-scripts
- Documentacion de diffusers: https://huggingface.co/docs/diffusers
- Licencia CreativeML Open RAIL-M: https://huggingface.co/spaces/CompVis/stable-diffusion-license
