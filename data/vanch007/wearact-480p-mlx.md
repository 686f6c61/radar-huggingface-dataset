# vanch007/WearAct-480p-MLX

## Resumen

WearAct-480p-MLX es una conversión a MLX (el framework de Apple para Apple Silicon) del modelo WearAct-480p de TaobaoTmall-AlgorithmProducts, orientado a virtual try-on en vídeo en streaming. El modelo original se construye sobre Wan2.2-TI2V-5B de Wan-AI, un modelo de difusión vídeo image-to-video de 5.000 millones de parámetros, y lo adapta a la tarea de sustituir la prenda de una persona en un vídeo manteniendo su identidad, movimiento y fondo.

La conversión, publicada por vanch007, elimina por completo la dependencia de PyTorch en inferencia: todos los pesos de Conv2d y Conv3d se pretransponen al layout nativo Metal NTHWC, de modo que el pipeline corre íntegramente en MLX en bfloat16 sobre Macs con chip Apple Silicon. El repositorio ocupa 22,8 GB e incluye el DiT, el codificador de texto UMT5-XXL, el VAE 3D causal de Wan2.2 y el tokenizador.

Su relevancia radica en que permite ejecutar un modelo de difusión vídeo de 5B en hardware de consumo de Apple sin GPU dedicada, con un rendimiento medido de 6 minutos y 33 segundos para un vídeo de 15 segundos a 832×480 en un M3 Max de 128 GB, y un pico de memoria de 31,3 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) CausalWan22Model TokenCat de 30 capas, con VAE 3D causal de 48 canales y codificador de texto UMT5-XXL |
| Parametros totales | 5B en el DiT (Wan2.2-TI2V-5B); UMT5-XXL adicional como text encoder |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de difusión vídeo; ventana temporal por chunks de 8 frames) |
| Tipos de cuantizacion | bfloat16 (conversion nativa MLX); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dit.safetensors, t5.safetensors, vae.safetensors) en layout MLX/Metal NTHWC |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de Wan2.2-TI2V-5B: un Diffusion Transformer causal de 30 capas y 5.000 millones de parámetros que genera vídeo condicionado por una imagen de referencia y una instrucción de texto. El pipeline completo incluye un codificador de texto UMT5-XXL (10,58 GB en bfloat16), un VAE 3D causal de 48 canales de Wan2.2 (1,31 GB) y el DiT (9,31 GB), más el tokenizador SentencePiece de google/umt5-xxl. La generación es por chunks de 8 frames, lo que permite el modo streaming.

La adaptación de WearAct-480p introduce el módulo TokenCat sobre el DiT de Wan2.2 para la tarea de virtual try-on: la imagen de la prenda se incorpora como condición adicional junto al vídeo de entrada y el prompt. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La innovación destacable de esta conversión es de tipo de despliegue: pretransposición de pesos convolucionales al layout NTHWC de Metal, inferencia sin PyTorch y descarga de UMT5-XXL tras la codificación del prompt para reducir el pico de memoria.

## Capacidades

- Generación de vídeo image-to-video condicionada por texto e imagen de referencia.
- Virtual try-on en vídeo: sustitución de la prenda superior de una persona preservando identidad, movimiento y fondo.
- Procesamiento en streaming por chunks de 8 frames, apto para vídeos largos (hasta 330 frames / 15 s documentados).
- Condicionamiento multimodal: vídeo de entrada, imagen de prenda y prompt de texto.
- Ejecución nativa en Apple Silicon vía MLX, sin PyTorch en inferencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del inglés en los prompts de ejemplo.

## Casos de uso

- Probador virtual en comercio electrónico: el modelo sustituye la prenda de un vídeo del cliente o modelo por la prenda del catálogo, generando un vídeo de 480p utilizable en fichas de producto sin sesión de fotos.
- Previsualización de colecciones para marcas: generar vídeos de pasarela o catálogo con distintas prendas sobre el mismo vídeo base, aprovechando que la identidad y el fondo se preservan entre chunks.
- Integración en apps de moda para macOS: al correr en MLX sobre Apple Silicon, permite probadores virtuales locales en Macs sin GPU dedicada, con procesamiento privado de vídeo del usuario.
- Creación de contenido para redes sociales: generar clips cortos de 15 s a 22 FPS con cambios de prenda para campañas, usando el modo streaming por chunks.
- Prototipado de investigación en difusión vídeo: el repositorio mlx-wearact expone el pipeline y los pesos en bfloat16, útil para experimentar con condicionamiento TokenCat en Apple Silicon.
- Evaluación de modelos de try-on en entornos sin CUDA: sirve como referencia de despliegue de un DiT de 5B en Metal para comparar latencia y memoria frente a implementaciones PyTorch.

## Benchmarks y rendimiento

Datos publicados en la model card (Apple M3 Max 128 GB, 832×480):

| Metrica | Valor |
|---|---|
| Vídeo de 15 s (330 frames a 22 FPS, 42 chunks) | 6 min 33 s |
| Tiempo por chunk de 8 frames | 7,0–8,5 s |
| Pico de memoria | 31,3 GiB (25,1 GiB RSS) con descarga de UMT5-XXL tras la codificación |

No se han publicado resultados de benchmarks de calidad (métricas de fidelidad de try-on, FID, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 31,3 GiB de pico en bfloat16 con el pipeline completo; los pesos suman aproximadamente 21,2 GB (9,31 + 10,58 + 1,31 GB).
- Hardware objetivo: Apple Silicon con memoria unificada suficiente; el benchmark oficial usa un M3 Max de 128 GB.
- En GPUs consumer NVIDIA no es un despliegue directo: los pesos están en layout MLX/Metal NTHWC y el pipeline es MLX, no CUDA.
- Opciones de despliegue: librería mlx y el CLI mlx-wearact del repositorio vanch007/mlx-wearact; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 7,0–8,5 s por chunk de 8 frames a 832×480 en M3 Max 128 GB; 6 min 33 s para 330 frames.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| WearAct-480p-MLX | 5B (DiT) + UMT5-XXL | chunks de 8 frames; vídeos de hasta 330 frames documentados | Apache 2.0 | Hugging Face, MLX |
| TaobaoTmall-AlgorithmProducts/WearAct-480p | 5B (DiT) + UMT5-XXL | no disponible | no disponible | Hugging Face (modelo base) |
| Wan-AI/Wan2.2-TI2V-5B | 5B | no disponible | no disponible | Hugging Face (modelo base) |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo ejecuta en Apple Silicon con MLX; no es portable a CUDA sin reconversión de pesos y pipeline.
- Requiere memoria unificada elevada (pico de 31,3 GiB); Macs con 32 GB o menos pueden no completar el pipeline completo.
- Resolución limitada a 480p (832×480 en el benchmark); no se documenta soporte de resoluciones mayores.
- Solo se documenta la tarea de sustitución de prenda superior con un prompt de ejemplo en inglés; el comportamiento multilingüe no está verificado.
- Riesgo de artefactos y alucinación visual propio de los modelos de difusión vídeo, especialmente en oclusiones, manos y cambios bruscos de movimiento; no se publican métricas de calidad.
- La licencia Apache 2.0 del repositorio de conversión no garantiza por sí sola los términos de los modelos base (WearAct-480p y Wan2.2-TI2V-5B), cuyas licencias no están detalladas en la información disponible; conviene verificar antes de uso comercial.
- Repositorio con pocas descargas (95) y likes (3): ecosistema de soporte reducido y sin garantías de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/WearAct-480p-MLX
- Repositorio de código e inferencia: https://github.com/vanch007/mlx-wearact
- Modelo base WearAct-480p: https://huggingface.co/TaobaoTmall-AlgorithmProducts/WearAct-480p
- Modelo base Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
