# tyfeld/Prax

## Resumen

Prax es un modelo multimodal unificado para generacion y edicion de video e imagen, desarrollado por el usuario tyfeld. Cubre cinco tareas en un mismo checkpoint: texto-a-video, texto-a-imagen, imagen-a-video, edicion de imagen y edicion de video, con una salida de 121 fotogramas a 832x480 y 24 fps (5 segundos) para las tareas de video.

El modelo emplea un diseno en dos etapas denominado plan-then-render. Un Plan Predictor combina el modelo de lenguaje Qwen3.5-4B con una cabeza de flow-matching de 16 capas que predice un plan visual de 512 dimensiones en un espacio latente native-512; a continuacion, un Video Renderer basado en Wan2.2-TI2V-5B (DiT) con codificador de texto UMT5-XXL renderiza el plan mediante muestreo UniPC, condicionando un diseno espacial compacto de 198 tokens independiente de la longitud del clip.

Su relevancia radica en unificar generacion y edicion de imagen y video con un unico checkpoint de pesos abiertos y un layout temporal muy reducido (1+2 key frames), lo que mantiene el coste de computo del plan constante. El repositorio ocupa 20,3 GB y esta publicado en Hugging Face con fecha de creacion del 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos etapas: Plan Predictor (Qwen3.5-4B + cabeza flow-matching de 16 capas) y Renderer (DiT Wan2.2-TI2V-5B + UMT5-XXL) |
| Parametros totales | No disponible (inferible ~4B en el plan predictor + ~5B en el renderer, sin cifra oficial publicada) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible (no se documenta ventana de contexto del modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No especificado en la model card; el repositorio incluye codigo Python y pesos compatibles con PyTorch 2.6 (CUDA 12.4), transformers 5.x y diffusers 0.39 |

Tamano del repositorio: 20,3 GB. Salida de video: 121 fotogramas, 832x480, 24 fps. Salida de imagen: no disponible la resolucion por defecto.

## Arquitectura y entrenamiento

La primera etapa, Plan Predictor, usa Qwen3.5-4B como modelo de lenguaje y codificador de vision, acoplado a una cabeza de flow-matching de 16 capas (`vit_head`) que predice un vector visual de 512 dimensiones en un espacio latente native-512. Para video, el plan se organiza en un layout disperso de 1+2 key frames con los indices temporales `[0, 0, 30, 60, 90, 120]` sobre un clip de 121 fotogramas: tres grupos temporales de 66 tokens espaciales cada uno, es decir, 198 tokens independientes de la longitud del clip. En las tareas de edicion, el plan se condiciona al plan del medio fuente mediante un mapa de alineacion por token (`per-token source-alignment map`).

La segunda etapa, Video Renderer, emplea el transformer DiT de Wan2.2-TI2V-5B junto al codificador de texto UMT5-XXL. El plan predicho se proyecta como claves de cross-attention con RoPE temporal alineado a los key frames (`plan_time_rope`), y se renderiza con muestreo multi-paso UniPC y un flow shift dinamico dependiente del numero de tokens, `alpha(N) = clip(1 + 0.65 log2(N/256), 1, 8)` (aproximadamente 4,62 para un clip de 121 fotogramas a 832x480). Las imagenes fuente entran como tokens de referencia y las fuentes de video lo hacen mediante una ruta de fuente por posicion.

Los pesos del repositorio corresponden al checkpoint final entrenado de forma conjunta de extremo a extremo (step 2500) del modelo de 121 fotogramas. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO; los dos modelos base (Qwen3.5-4B y Wan2.2-TI2V-5B) se mantienen congelados y se descargan del Hub. Los valores por defecto de inferencia indican 20 pasos en el predictor (CFG 2.0 para T2V/T2I, guiado de edicion de tres ramas con source 1.5 e instruction 4.0) y 20-30 pasos en el renderer, con rho en [0.0, 0.3] para T2V y rho = 1.0 en edicion.

## Capacidades

- Generacion de video texto-a-video: clips de 121 fotogramas a 832x480 y 24 fps (5 segundos).
- Generacion de imagen texto-a-imagen.
- Generacion de video imagen-a-video con condicionamiento por primer fotograma.
- Edicion de imagen guiada por instruccion en lenguaje natural.
- Edicion de video guiada por instruccion (por ejemplo, eliminar subtitulos), con preservacion de la fuente mediante plan alineado y ruta de fuente por posicion.
- Guiado de edicion de tres ramas: `v = v_u + s_src (v_s - v_u) + s_instr (v_f - v_s)`.
- Control de la coherencia temporal mediante el parametro rho del sampler del plan (rho = 0.0 favorece movimiento, rho = 0.3 favorece consistencia y calidad).
- Soporte de semilla para reproducibilidad (`seed` en la API y en la CLI).
- No se documentan capacidades de tool calling, function calling, agentes, vision comprensiva ni audio en la informacion disponible.

## Casos de uso

- Prototipado rapido de clips publicitarios de 5 segundos: se genera texto-a-video a 832x480 y 24 fps con una sola llamada a `text_to_video`, util para maquetar ideas antes de producciones mas costosas.
- Creacion de activos visuales fijos para webs y catálogos: la tarea texto-a-imagen produce imagenes directamente desde el mismo pipeline, evitando mantener un segundo modelo de difusion.
- Animacion de fotografias existentes: con imagen-a-video y condicionamiento por primer fotograma se anima un still con instrucciones como "The camera slowly zooms in.".
- Edicion de video para postproduccion ligera: `edit_video` permite eliminar subtitulos o modificar elementos de un clip de hasta 121 fotogramas manteniendo la estructura de la fuente.
- Retoque de imagenes guiado por lenguaje: `edit_image` transforma una imagen segun una instruccion (por ejemplo, convertirla a estilo acuarela) sin mascaras manuales.
- Generacion de variantes de una toma: el parametro rho del sampler del plan permite ajustar de forma directa el compromiso entre movimiento (rho = 0.0) y consistencia y calidad de imagen (rho = 0.3).
- Investigacion sobre planificacion visual latente: el layout 1+2 key frames con 198 tokens independientes de la duracion del clip sirve como base para estudiar planificacion temporal reducida en modelos de video.
- Integracion en pipelines internos mediante CLI (`scripts/generate.py`, `scripts/edit.py`), cargando copias locales de los modelos base con `--qwen_path` y `--wan_path`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU recomendada: una NVIDIA H20-class con 96 GB o mas de memoria, segun la model card ("designed for ... on a single NVIDIA H20-class GPU (96 GB+)").
- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 20,3 GB y el pipeline carga simultaneamente Qwen3.5-4B, Wan2.2-TI2V-5B con su VAE y UMT5-XXL, ademas de los activos de decoding a 121 fotogramas, lo que justifica el requisito de 96 GB+.
- GPU consumer: no disponible en la documentacion. No se indica soporte en RTX 4090 ni en tarjetas de 24 GB; el autor solo documenta el perfil H20-class.
- Opciones de despliegue: pipeline propio de Python (`prax.PraxPipeline`) sobre PyTorch 2.6 (CUDA 12.4), transformers 5.x y diffusers 0.39, con CLI en `scripts/generate.py` y `scripts/edit.py`, e IO de video via ffmpeg a traves de imageio-ffmpeg. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Los costes por defecto son 20 pasos en texto-a-video y texto-a-imagen, y 30 pasos en imagen-a-video y edicion (imagen o video).
- Subsistema de planificacion: no es necesario un segundo paso adicional; el plan se genera con el predictor (20 pasos) y el renderer (20-30 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prax (este modelo) | No disponible oficialmente; componente Qwen3.5-4B + Wan2.2-TI2V-5B (~4B + ~5B) | Salida 121 frames, 832x480, 24 fps; contexto del LLM no disponible | T2V, T2I, I2V, edicion de imagen, edicion de video | No disponible | Hugging Face `tyfeld/Prax` (20,3 GB), descargas 0, likes 0 |
| Wan2.2-TI2V-5B | 5B | No disponible en el material proporcionado | Texto-imagen-a-video y VAE/UMT5 base | No disponible en el material | Hugging Face `Wan-AI/Wan2.2-TI2V-5B-Diffusers` |
| Qwen3.5-4B | 4B | No disponible en el material proporcionado | LLM y codificador de vision base | No disponible en el material | Hugging Face `Qwen/Qwen3.5-4B` |

Los dos modelos comparables son precisamente los componentes base congelados de Prax; no hay comparativa publicada con otros sistemas de edicion unificada en la informacion disponible.

## Limitaciones y advertencias

- La longitud de video esta acotada a 121 fotogramas (5 segundos a 24 fps) y la resolucion de salida documentada es 832x480; el codigo de edicion de video carga el fuente con `max_frames=121`, `resolution=640` y `fps=24.0`.
- No hay datos de licencia en la model card: el uso comercial no puede verificarse y debe considerarse no permitido hasta confirmacion del autor y de las licencias de los modelos base (Qwen3.5-4B y Wan2.2-TI2V-5B).
- No se documentan resultados de benchmarks cuantitativos; las afirmaciones de calidad de salida no estan respaldadas por metricas publicas.
- El modelo depende de dos modelos base descargados del Hub; cualquier restriccion de licencia de esos modelos puede propagarse.
- Requiere `transformers >= 5.x` para el modelado de Qwen3.5, lo que puede provocar incompatibilidades con entornos fijados a versiones anteriores.
- La model card no detalla composicion del dataset ni filtros de contenido; el riesgo de sesgos y alucinaciones en las descripciones generadas no puede evaluarse con los datos disponibles.
- El layout del plan (198 tokens, 3 grupos temporales) es fijo; no se describe soporte para videos mas largos que 121 fotogramas.
- El requisito de hardware indicado (H20-class, 96 GB+) es elevado para experimentacion en consumer GPU.
- `rho` debe mantenerse en el rango [0.0, 0.3] en texto-a-video; valores fuera de rango indicados por el autor no estan documentados.
- El modelo se publico con 0 descargas y 0 likes, por lo que no hay validacion comunitaria ni reportes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tyfeld/Prax
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Wan2.2-TI2V-5B-Diffusers: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B-Diffusers
