# ritik12/wspx-anime-wan2.2-i2v

## Resumen

`wspx-anime-wan2.2-i2v` es una edición experimental del modelo Wan2.2-I2V-A14B de Wan-AI, un modelo de generación de vídeo a partir de imagen (image-to-video) con arquitectura de difusión. El autor, ritik12, ha modificado únicamente seis tensores convolucionales del codificador de imagen del VAE, lo que representa aproximadamente 6,75 millones de valores (el 0,02 % de los parámetros totales del pipeline), para inducir un estilo anime en los vídeos generados cuando el prompt lo solicita. El resto del modelo, incluidos los dos transformers de 14B (alta y baja frecuencia de ruido), el decodificador del VAE y el codificador de texto UMT5-XXL, permanece idéntico al modelo base.

La edición se realizó mediante un agente autónomo (GPT-6.3 Astra) que operaba sobre la herramienta wspx con ediciones de pesos sin gradientes, a partir de una única fotografía y un único prompt, en cinco sesiones sobre una sola GPU H100. El resultado es un artefacto de investigación que demuestra que es posible modificar el comportamiento estilístico de un modelo de difusión de vídeo editando un subconjunto muy pequeño de pesos del VAE, sin reentrenamiento ni ajuste fino supervisado.

El modelo es relevante como prueba de concepto de "weight space programming": edición quirúrgica de pesos para alterar el estilo de salida con un coste computacional mínimo y sin acceso a grandes datasets. No obstante, el propio autor advierte que no es un modelo de producción: los fondos pierden detalle, el primer fotograma se degrada y ningún test convirtió una escena completa a anime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión (Wan2.2 I2V): VAE con encoder/decoder causal 3D, dos transformers de 14B (high-noise y low-noise), text encoder UMT5-XXL |
| Parametros totales | 14.288.901.184 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de difusión de vídeo, no de texto) |
| Tipos de cuantizacion | No disponible (pesos en bfloat16 para transformers, float32 para VAE) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Diffusers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Wan2.2-I2V-A14B: un pipeline de difusión para image-to-video compuesto por un VAE con encoder y decoder causales 3D, dos transformers de 14B parámetros cada uno (uno para alta frecuencia de ruido y otro para baja), y un codificador de texto UMT5-XXL. La edición afecta únicamente a seis tensores del codificador de imagen del VAE: `encoder.down_blocks.7.conv2.weight`, `encoder.down_blocks.9.conv2.weight`, `encoder.down_blocks.10.conv2.weight`, `encoder.mid_block.resnets.0.conv2.weight`, `encoder.mid_block.resnets.1.conv2.weight` y `encoder.conv_out.weight`. Solo se modificó el slice temporal actual de cada kernel causal 3×3×3, sumando 6,75 millones de valores.

El proceso de edición no utilizó backpropagation, descenso de gradiente, ejemplos externos, modelos profesor ni cambios en el prompt. El agente inspeccionó la arquitectura, midió activaciones, ejecutó código Python propio, editó pesos, renderizó clips y aplicó control de versiones con wspx. Tras descartar ediciones en la atención cruzada de texto y en el condicionamiento de imagen (que cambiaban timing y encuadre pero no el estilo), el agente aprovechó un fotograma de un render fallido donde Wan dibujó al sujeto con cel shading y las ramas entintadas, lo registró contra la fotografía original y resolvió un problema de mínimos cuadrados regularizado (`min_D ‖W^½ (X D − R)‖² + λ ‖D‖²`) para cada convolución editada. El VAE se mantiene en float32 como en el modelo original; el resto de archivos son byte-idénticos al upstream (revisión `596658f`), con SHA-256 verificado antes de la subida.

## Capacidades

- Generación de vídeo a partir de una imagen (image-to-video) con 81 fotogramas a 16 fps en resoluciones como 1280×720.
- Inducción de estilo anime cuando el prompt lo solicita explícitamente ("Anime. A scene from a modern Japanese anime series, with anime character design, cel shading and clean line art...").
- Control mediante prompt positivo y negativo (el autor recomienda un negative prompt que excluya "photorealistic, photograph, real photo, 3D render, CGI, realistic skin texture").
- Compatible con el pipeline `WanImageToVideoPipeline` de Diffusers y con vLLM-Omni 0.34.0.
- Edición de pesos limitada al codificador del VAE: no altera el decodificador, los transformers ni el text encoder.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo de difusión de vídeo, no un LLM).
- Capacidad multilingüe limitada al inglés en el prompt.

## Casos de uso

- **Prototipado de estilo anime en vídeo**: convertir una fotografía de una persona en un clip con estética anime cuando el prompt lo pide, usando el pipeline de Diffusers con el VAE editado. Útil para explorar estilos antes de entrenar un modelo dedicado.
- **Investigación en edición de pesos**: reproducir el experimento de "weight space programming" con los traces, datos y código publicados en GitHub para estudiar cómo cambios del 0,02 % de los parámetros alteran el estilo de salida.
- **Generación de clips cortos para previsualización**: renderizar 81 fotogramas a 16 fps (unos 5 segundos) en una H100 para evaluar cualitativamente el efecto de la edición antes de invertir en un fine-tuning completo.
- **Comparación base vs. editado**: usar el mismo seed, prompt y configuración para generar pares de vídeos (base Wan vs. este modelo) y medir la diferencia estilística en el fotograma 40, como hace el autor en su blog.
- **Carga selectiva del VAE**: si ya se dispone del modelo base Wan2.2-I2V-A14B, cargar solo el VAE de este repo y pasarlo a `WanImageToVideoPipeline.from_pretrained` para ahorrar ancho de banda y almacenamiento (el repo completo ocupa 126,2 GB).
- **Docencia y demostración de difusión**: ilustrar en un curso o taller cómo un agente autónomo puede modificar el comportamiento de un modelo de difusión sin reentrenamiento, con trazas completas y control de versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta evaluaciones cualitativas: en el fotograma 40, con la misma fotografía, prompt, seed y configuración, el modelo base mantiene el aspecto fotográfico y este modelo dibuja a la persona como personaje anime en muchos casos. No se han comparado las salidas de Diffusers con los renders de vLLM-Omni.

## Requisitos de hardware

- **VRAM estimada**: el pipeline completo tiene 14.288.901.184 parámetros; en bfloat16 para los transformers y float32 para el VAE, se necesita aproximadamente 28-30 GB solo para pesos, más activaciones. El autor indica que cabe en una GPU de 80 GB o más con `pipe.to("cuda")`, y que en GPUs menores debe usarse `pipe.enable_model_cpu_offload()`.
- **GPU recomendadas**: H100 (usada por el autor para todos los renders), A100 80 GB. En GPUs consumer (RTX 4090 de 24 GB) no cabe sin offloading agresivo; con `enable_model_cpu_offload()` puede ejecutarse pero con latencia muy alta.
- **Opciones de despliegue**: Diffusers (`WanImageToVideoPipeline` + `AutoencoderKLWan`) y vLLM-Omni 0.34.0 (usado por el autor). No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponibles. El autor solo indica que realizó cinco sesiones de edición sobre una H100 y que los renders se hicieron a 1280×720, 81 fotogramas, 16 fps, 40 pasos de inferencia y guidance 3.5.
- **Almacenamiento**: el repo ocupa 126,2 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Estilo anime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ritik12/wspx-anime-wan2.2-i2v` | 14,29B | 1280×720, 81 frames, 16 fps | Inducido por edición de 6 tensores del VAE | Apache 2.0 | Hugging Face (34 descargas, 0 likes) |
| `Wan-AI/Wan2.2-I2V-A14B-Diffusers` (base) | 14,29B | 1280×720, 81 frames, 16 fps | No (fotográfico por defecto) | Apache 2.0 | Hugging Face (oficial) |
| Modelos I2V anime dedicados | No disponible | No disponible | Sí (entrenados para ello) | Variable | No disponible en la información proporcionada |

La única comparación directa disponible es con el modelo base Wan2.2-I2V-A14B, del que este modelo difiere exclusivamente en seis tensores del codificador del VAE. No se dispone de datos sobre alternativas de la misma categoría (image-to-video con estética anime) en la información proporcionada.

## Limitaciones y advertencias

- **Artefacto de investigación, no de producción**: el propio autor lo declara explícitamente. No usar en pipelines productivos sin validación exhaustiva.
- **Degradación de calidad**: los fondos pierden detalle y el primer fotograma se degrada respecto al modelo base.
- **Conversión incompleta**: ningún test convirtió una escena completa a anime; el efecto se observa principalmente en el sujeto cuando el prompt pide anime.
- **Dependencia del prompt**: el efecto solo aparece cuando el prompt solicita anime de forma explícita; con prompts neutros el comportamiento puede ser similar al base.
- **Riesgo de alucinación visual**: como todo modelo de difusión, puede generar anatomías deformes (manos, dedos, rostros), parpadeo temporal y artefactos; el autor recomienda un negative prompt específico.
- **Idioma**: solo inglés en el prompt.
- **Licencia**: Apache 2.0, permisiva para uso comercial, pero el modelo base Wan2.2 tiene su propia licencia que debe respetarse.
- **Tamaño**: 126,2 GB de repo, inviable en muchos entornos sin almacenamiento dedicado.
- **Reproducibilidad**: el autor no ha comparado las salidas de Diffusers con los renders de vLLM-Omni; los resultados pueden variar entre backends.
- **Sesgos**: no se han documentado sesgos específicos, pero al derivar del modelo base hereda los suyos; no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ritik12/wspx-anime-wan2.2-i2v
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers
- Revisión upstream del modelo base: https://huggingface.co/Wan-AI/Wan2.2-I2V-A14B-Diffusers/tree/596658fd9ca6b7b71d5057529bbf319ecbc61d74
- Blog post "The Art of Weight Space Programming": https://ritik.io/blog/art-of-weight-space-programming/
- GitHub con traces, datos y código: https://github.com/RITIK-12/wspx-anime
- Repositorio de la herramienta wspx: https://github.com/RITIK-12/wspx
- vLLM-Omni: https://github.com/vllm-project/vllm-omni
- Paper referenciado (arXiv:2503.20314): https://arxiv.org/abs/2503.20314
