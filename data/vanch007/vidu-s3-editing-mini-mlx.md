# vanch007/Vidu-S3-Editing-Mini-mlx

## Resumen

Vidu S3 Editing Mini MLX es una conversión y cuantización nativa para Apple Silicon del modelo de edición de vídeo Vidu S3, desarrollada por el usuario vanch007 a partir de los pesos originales de GensPI/Vidu-S3. El modelo resuelve la tarea de video-to-video editing: recibe un vídeo fuente, imágenes de referencia (sujeto y fondo) y un prompt textual, y genera un vídeo editado coherente a 512p o 1080p. Es relevante porque permite ejecutar un pipeline completo de edición de vídeo de forma offline en hardware Apple, algo poco habitual en modelos de esta categoría.

El repositorio empaqueta los cinco componentes necesarios para la inferencia end-to-end: un backbone de edición cuantizado a 4 bits, un refiner a 8 bits, un text encoder derivado de T5Gemma 9B, un VAE causal 3D de Wan2.2 y un decodificador streaming LightVAE. La conversión adapta los tensores de PyTorch a layout MLX (NDHWC/NHWC) y precalcula las modulaciones AdaLN, eliminando parámetros en tiempo de inferencia.

El modelo se distribuye bajo la licencia comunitaria Vidu S3, con componentes de terceros sujetos a Apache 2.0 (Wan2.2) y a los términos de uso de Gemma (T5Gemma). El tamaño total del repositorio es de 11 GB, aunque el conjunto de componentes ocupa unos 16,3 GiB descomprimidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de difusion para edicion de video: backbone + refiner + text encoder T5Gemma + VAE causal 3D + decodificador LightVAE |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX affine (group_size=64) en backbone y text encoder; 8-bit MLX affine (group_size=64) en refiner; BF16 en VAE y LightVAE |
| Idiomas soportados | no disponible |
| Licencia | vidu-s3-community-model-license (con componentes Apache 2.0 y Gemma Terms of Use) |
| Formato de pesos | safetensors en layout MLX (NDHWC/NHWC), AdaLN precalculado |

## Arquitectura y entrenamiento

El modelo es un pipeline de edición de vídeo compuesto por cinco módulos. El `editing_mini_backbone` (unos 5,0 GiB, 4-bit) procesa la representación latente del vídeo fuente junto con el condicionamiento textual y las referencias visuales. El `editing_refiner` (unos 4,9 GiB, 8-bit, con upscaler en FP32) refina la salida para alcanzar 1080p. El `text_encoder` es una porción encoder-only de google/t5gemma-9b-9b-prefixlm-it cuantizada a 4 bits (unos 6,1 GiB). El `wan22_vae` es un encoder causal 3D BF16 de Wan2.2-TI2V-5B (unos 286 MiB) y el `lightvae` es un decodificador streaming BF16 con poda del 75% (unos 67 MiB).

La conversión realizada por vanch007 descomprime los checkpoints INT8/W4A8 originales, transforma los pesos Conv3d/Conv2d de PyTorch al layout MLX y precalcula las modulaciones AdaLN (`x_modulation`, `c_modulation`, `final_layer.scale`), eliminando los parámetros `adamod` y `timestep_embed`. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF/DPO.

## Capacidades

- Edición de vídeo video-to-video condicionada por prompt textual.
- Condicionamiento por imágenes de referencia de sujeto y de fondo.
- Generación de salida en 512p (modo rápido con `--skip-refiner`) y 1080p (pipeline completo con refiner).
- Ejecución totalmente offline en Apple Silicon mediante MLX.
- Modo de bajo consumo de memoria con `--keep-quantized` (pico de 6,70 GiB en MLX).
- Soporte de duración variable del clip (ejemplo con `--duration 5.0`).
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo thinking.

## Casos de uso

- Postproducción de vídeo en estaciones Mac: sustitución de sujetos o fondos en clips existentes sin enviar material a servicios en la nube, gracias a la ejecución offline sobre Apple Silicon.
- Prototipado rápido de edición creativa: el modo `--skip-refiner` genera previsualizaciones a 512p en unos 33 segundos, útil para iterar sobre prompts antes del render final.
- Edición de contenido para redes sociales: generación de variantes de un clip con distintos fondos o sujetos de referencia a 1080p en unos 72 segundos por clip de 0,5 s en un M3 Max.
- Investigación en modelos de difusión de vídeo: el repositorio permite reproducir y modificar el pipeline MLX para experimentar con cuantización y layouts en hardware Apple.
- Sustitución de fondo en vídeo corporativo o formativo: uso de `--reference-image background.png` para reemplazar el entorno preservando la coherencia temporal del sujeto.
- Automatización de pipelines de edición por lotes: la CLI `vidu-s3-mlx edit` permite integrar la edición en scripts locales sin dependencia de API externa.
- Demostraciones y docencia: ejecución en un único equipo Apple de un pipeline completo de edición de vídeo con componentes cuantizados, útil para explicar difusión de vídeo en cursos prácticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de rendimiento de inferencia medidas en un Apple M3 Max con 128 GB:

| Medicion | Resultado |
|---|---|
| Clip 0,5 s a 512p | 33,00 s |
| Clip 0,5 s a 1080p | 72,35 s |
| MAE de píxel vs baseline MLX previo | 0,000/255 |
| Backbone en regimen estacionario | 3,35–4,81 s/chunk |
| Refiner en regimen estacionario | 11,37–12,47 s/chunk |
| Refiner con `--keep-quantized` | 12,77–13,10 s/chunk (pico 6,70 GiB MLX) |

## Requisitos de hardware

- Hardware objetivo: Apple Silicon con MLX; el autor reporta mediciones en un Apple M3 Max con 128 GB de memoria unificada.
- Memoria: el conjunto de componentes ocupa unos 16,3 GiB; con `--keep-quantized` el pico medido en MLX es de 6,70 GiB.
- No se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) ni CUDA; el repositorio es específico de MLX.
- Despliegue: CLI `vidu-s3-mlx` instalada desde el repositorio de GitHub (pip install -e .), con descarga vía `hf download`.
- No se dispone de datos de latencia o throughput para otros equipos Apple distintos del M3 Max 128 GB.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base GensPI/Vidu-S3 podría considerarse la referencia directa (pesos originales en PyTorch, sin cuantizar para MLX), pero no se han facilitado sus especificaciones ni métricas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia comunitaria Vidu S3 con territorios excluidos y umbrales de ingresos comerciales (Sección IV); es imprescindible revisar el archivo LICENSE antes de cualquier uso comercial.
- Los componentes T5Gemma están sujetos a los Gemma Terms of Use y a la Gemma Prohibited Use Policy, que imponen restricciones adicionales de uso y distribución.
- Los componentes Wan2.2 VAE y LightVAE están bajo Apache 2.0, con obligaciones de aviso.
- El modelo está limitado a Apple Silicon y MLX; no es portable directamente a CUDA sin conversión adicional.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; los idiomas soportados figuran como no disponibles.
- El rendimiento medido corresponde a un único equipo (M3 Max 128 GB); en equipos con menos memoria unificada el pipeline completo a 1080p podría no caber.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- Al ser una conversión de pesos de terceros, la fidelidad respecto al modelo original no está verificada más allá del MAE reportado frente al baseline MLX previo del propio autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanch007/Vidu-S3-Editing-Mini-mlx
- Repositorio de inferencia MLX: https://github.com/vanch007/vidu-s3-mlx
- Modelo base Vidu S3: https://huggingface.co/GensPI/Vidu-S3
- Repositorio original Vidu S3: https://github.com/shengshu-ai/Vidu-S3
- Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- T5Gemma text encoder: https://huggingface.co/google/t5gemma-9b-9b-prefixlm-it
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
