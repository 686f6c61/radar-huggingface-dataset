# trkmnu/pixel-dit

## Resumen

Pixel DiT es un Diffusion Transformer (DiT) de 58,3 millones de parámetros desarrollado por Uğur Türkmen (trkmnu) que genera sprites de pixel art de 64×64 píxeles a partir de una descripción textual. Su particularidad es que todos los pesos del generador de imágenes se han entrenado desde cero en una única GPU, sin partir de un modelo de difusión preexistente, lo que lo convierte en un caso de estudio interesante sobre el coste real de entrenar un modelo generativo pequeño y especializado.

El modelo resuelve un nicho muy concreto: la generación de assets de pixel art con estética consistente para videojuegos, prototipado rápido o ilustración. Usa una arquitectura DiT de 12 bloques con anchura 512, 8 cabezas de atención y parches de 4×4 (256 tokens por imagen), condicionada mediante adaLN-Zero sobre el timestep y un embedding de texto CLIP ViT-B/32 congelado. El objetivo de entrenamiento es rectified flow (flow matching con predicción de velocidad).

Es relevante ahora por dos motivos: demuestra que un modelo de difusión útil para una tarea acotada cabe en 58M de parámetros y 8,5 horas de entrenamiento en una NVIDIA L4, y publica pesos, código y receta de entrenamiento completos bajo licencia CC BY 4.0. La contrapartida es una fidelidad al prompt limitada, derivada de usar un único vector de texto agrupado en lugar de condicionamiento por token.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT), 12 bloques, anchura 512, 8 cabezas, parche 4×4 (256 tokens por imagen) |
| Parámetros totales | 58.341.424 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (condicionamiento por un único embedding CLIP de 512 dimensiones) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | No disponible (el codificador de texto es CLIP ViT-B/32, entrenado principalmente en inglés; la model card no declara idiomas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (model.safetensors, pesos EMA) + model.py + config.json |
| Resolución de salida | 64×64 RGB |
| Codificador de texto | CLIP ViT-B/32 text tower congelado, embedding agrupado de 512 dimensiones |
| Objetivo de entrenamiento | Rectified flow / flow matching (predicción de velocidad), muestreo de timesteps logit-normal |
| Sampler | Euler, 50 pasos |
| Guiado | Classifier-free guidance (cfg por defecto 4.0), 10 % de dropout de texto con embedding nulo aprendido |
| Tamaño del repo | 11,8 GB |

## Arquitectura y entrenamiento

La arquitectura es un DiT estándar con 12 bloques transformer, dimensión oculta 512 y 8 cabezas de atención. La imagen de 64×64 se tokeniza en parches de 4×4, produciendo 256 tokens por muestra. El condicionamiento se realiza con adaLN-Zero aplicado conjuntamente sobre el timestep y el texto; el texto entra como un único embedding agrupado de 512 dimensiones extraído de la torre de texto de CLIP ViT-B/32, que permanece congelada. El objetivo es rectified flow (flow matching con predicción de velocidad) con muestreo de timesteps logit-normal, y la inferencia usa sampler Euler a 50 pasos con classifier-free guidance. Durante el entrenamiento se aplica un 10 % de dropout de texto con un embedding nulo aprendido.

El entrenamiento se realizó sobre el dataset Chan-Y/pixelart-308k (308.765 imágenes con caption), reescaladas de 256 a 64 píxeles con filtro de caja. Las imágenes y sus embeddings CLIP se precalcularon una sola vez y se almacenaron en shards; el dataset completo (~4 GB) se mantuvo en memoria de GPU, eliminando el data loader y el cuello de botella de CPU. Se usó AdamW con lr 3e-4, betas (0.9, 0.99), sin weight decay, warmup lineal de 1.000 pasos y grad clip 1.0, con batch de 128 durante 60.000 pasos (aproximadamente 25 épocas). La precisión fue bf16 con autocast y matmuls TF32. El entrenamiento completo se ejecutó en una NVIDIA L4 de 24 GB en unas 8,5 horas, con EMA de decay 0.9999 (los pesos publicados son los EMA) y una pérdida final de entrenamiento de aproximadamente 0,039. Antes del run completo se validó el pipeline sobreajustando 8 imágenes en una T4.

## Capacidades

- Generación de imágenes de pixel art de 64×64 píxeles a partir de prompts de texto en inglés.
- Estilo consistente con el dataset de entrenamiento; los prompts funcionan mejor con el formato `<sujeto> on <color> background, pixel art`.
- Control de adherencia al prompt mediante el parámetro `cfg` (por defecto 4.0).
- Reproducibilidad y variación mediante `seed`.
- Ejecución automática en CUDA, MPS o CPU a través de la clase `PixelArtGenerator`.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües no documentadas; el codificador CLIP está orientado a inglés.

## Casos de uso

- Generación de sprites para prototipos de videojuegos: el modelo produce assets de 64×64 con estética pixel art coherente a partir de una frase, útil para maquetar un juego antes de encargar arte final.
- Exploración de ideas de personajes y objetos: con `seed` y `cfg` se pueden generar variaciones rápidas de un mismo concepto para elegir una dirección artística.
- Generación de iconos y elementos de interfaz retro: prompts del tipo `"a potion on dark background, pixel art"` producen iconos pequeños listos para escalar con nearest-neighbour.
- Creación de assets para game jams: el coste computacional es mínimo (58M de parámetros, inferencia en CPU o MPS viable), lo que permite iterar en local durante un fin de semana.
- Docencia y experimentación en difusión: al publicarse código, config y receta de entrenamiento completos, sirve para estudiar un pipeline DiT + flow matching de principio a fin.
- Reproducción de investigación: el modelo permite reentrenar o modificar la arquitectura en una sola GPU consumer o de gama de entrada, algo inviable con modelos de difusión de gran escala.
- Generación de fondos y patrones simples de pixel art para ilustración o merchandising, siempre que la licencia y los términos del dataset lo permitan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la pérdida final de entrenamiento (aproximadamente 0,039) y no incluye métricas como FID, CLIP score ni evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 58M de parámetros en bf16 los pesos ocupan aproximadamente 117 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU moderna; el autor entrenó en una NVIDIA L4 de 24 GB, pero la inferencia funciona en GPU de gama baja, Apple Silicon (MPS) y CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el código oficial (`model.py` con la clase `PixelArtGenerator`) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusión de este tipo).
- Latencia y throughput estimados: no disponibles. El sampler Euler a 50 pasos sobre 256 tokens sugiere una inferencia rápida, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Contexto de texto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pixel DiT (trkmnu) | 58,3M | 64×64 | Embedding CLIP agrupado 512-d | CC BY 4.0 | Pesos + código en Hugging Face |
| Stable Diffusion 1.5 | ~860M (UNet) | 512×512 | Cross-attention por token | CreativeML OpenRAIL-M | Pesos ampliamente disponibles |
| PixArt-α | ~610M | 512×512+ | Cross-attention por token (T5) | OpenRAIL++-M | Pesos en Hugging Face |
| Modelos DiT originales (Peebles y Xie) | 33M–675M | 256×256 / 512×512 | Condicionamiento por clase | Investigación | Pesos y código públicos |

La comparación es orientativa: Pixel DiT está especializado en pixel art a 64×64 y entrena desde cero, mientras que los modelos citados son generadores de propósito general a mayor resolución. No se dispone de métricas comparativas publicadas para Pixel DiT.

## Limitaciones y advertencias

- Atribución de atributos débil: al comprimir el prompt en un único vector CLIP agrupado, el sujeto principal y los colores suelen acertar, pero los detalles secundarios se pierden (por ejemplo, `"a cat wearing a crown"` tiende a producir solo un gato).
- Deriva en sujetos poco frecuentes: conceptos raros pueden colapsar hacia formas comunes (el autor cita que un cohete puede salir como una estrella).
- Resolución fija de 64×64; no hay soporte para otras resoluciones ni para inpainting o edición.
- Entrenado sobre un dataset totalmente sintético, por lo que hereda su estilo y sus sesgos.
- El dataset Chan-Y/pixelart-308k tiene captions generados con modelos Gemma e imágenes generadas con FLUX.2-klein-4B; deben revisarse los términos de esos modelos para uso comercial, aunque la licencia del modelo sea CC BY 4.0.
- La licencia CC BY 4.0 exige atribución al autor y al dataset en usos derivados.
- No hay información sobre sesgos demográficos ni sobre comportamiento multilingüe; se recomienda usar prompts en inglés.
- Riesgo de alucinación visual inherente a los modelos de difusión: el resultado puede no corresponder al prompt sin que haya forma de detectarlo automáticamente.
- El autor anuncia una v2 con condicionamiento por token mediante cross-attention, modelo mayor y 128×128, lo que sugiere que la versión actual es una prueba de concepto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trkmnu/pixel-dit
- Dataset: https://huggingface.co/datasets/Chan-Y/pixelart-308k
- Web del autor: https://ugurturkmen.com
- Cita del dataset (BibTeX en la model card): PixelArt-308K, Chan-Y, Hugging Face, 2026
