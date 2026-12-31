# Saurhb353/pi-H3

## Resumen

pi-H3 es un conjunto de adaptadores de destilación few-step para MiniMax H3, un modelo de generación de vídeo con audio sincronizado. Lo desarrolla un equipo de Stanford University (Hansheng Chen, Shengqu Cai, Gordon Wetzstein, Leonidas Guibas) en colaboración con Luma AI (Jiaming Song, Xinchen Yan), y se publica bajo el identificador `Saurhb353/pi-H3` en Hugging Face. El objetivo es reducir la inferencia de MiniMax H3 a 2 o 4 pasos de muestreo, manteniendo la generación conjunta de vídeo y audio a partir de texto, primera imagen y última imagen.

La innovación principal es la combinación de pi-Flow v2 (destilación few-step) con DWD (Decoding Without a Decoder), una técnica que predice directamente los píxeles del fotograma final en el último paso y evita el decodificador VAE para la salida de vídeo. La versión 1.5 añade autodestilación para mitigar el parpadeo heredado del VAE nativo y mejorar la consistencia en image-to-video. El repositorio ocupa 26,0 GB y se distribuye como adaptadores en safetensors compatibles con Diffusers (mediante LakonLab) y con ComfyUI en variante INT8 ConvRot.

Es relevante ahora porque ataca dos cuellos de botella típicos de los modelos de vídeo de gran escala: el número de pasos de denoising y el coste del decodificador VAE, lo que abarata tanto la generación en producción como la ejecución en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores de destilación sobre MiniMax H3 (transformer de difusión con flow matching, attention densa y sparse Sol, cabezal DWD de predicción directa de píxeles) |
| Parametros totales | No disponible (el adaptador hereda los parámetros de MiniMax H3, que no se especifican) |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (contexto condicionado por prompt, primera imagen y última imagen) |
| Tipos de cuantizacion | FP8 W8A8 en el transformer y el text encoder; adaptadores INT8 ConvRot para ComfyUI |
| Idiomas soportados | No disponible |
| Licencia | minimax-h3-community-license-agreement (licencia "other" con nombre propio) |
| Formato de pesos | safetensors (adaptadores LoRA-like; variantes `pi_h3_1_5_*_adapter` y `pi_h3_1_5_*_dwd_adapter`, más `_int8_convrot.safetensors`) |

## Arquitectura y entrenamiento

pi-H3 no es un modelo de base sino una familia de adaptadores (2 pasos y 4 pasos) que se cargan sobre el pipeline MiniMax H3. El adaptador LoRA-like se aplica al transformer de difusión, que opera con flow matching y utiliza un planificador `FlowEulerODEScheduler` con `shift=12.0` para vídeo y `shift=3.0` para audio, además de `max_raw_t=1.0` y `final_step_size_scale=0.5` en la versión 1.5. La atención puede ser densa o sparse: los bloques a partir del segundo pueden usar `MiniMaxH3SolAttnProcessor` con backend de atención "short" para las filas de consulta del prefijo.

El entrenamiento combina dos técnicas. pi-Flow v2 destila la trayectoria flow-matching en 2 o 4 pasos de Euler ODE. DWD (Decoding Without a Decoder) sustituye la decodificación VAE del último paso por una cabeza lineal `dwd_linear_head` y un `dwd_pixel_refiner` que predicen los píxeles directamente mediante atención de ventana variable; el VAE solo codifica los keyframes de entrada. En pi-H3 1.5 se añade autodestilación (descrita en el paper de DWD, arXiv:2611.22287) para reducir el parpadeo que en 1.0 se heredaba del VAE nativo, y se reajusta pi-Flow v2 para que la imagen inicial se degrade menos a lo largo del vídeo. No se documentan el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de vídeo con audio sincronizado a partir de texto (text-to-audio-video).
- Condicionamiento por primera imagen (image-to-audio-video), por última imagen y combinaciones de ambas.
- Sampling en 2 o 4 pasos, con variante DWD (sin decodificador VAE) y variante con decodificador VAE.
- Generación de píxeles directamente en el último paso mediante el cabezal DWD y el refiner de ventana variable.
- Atención sparse Sol para bloques intermedios, orientada a reducir el coste de atención.
- Integración con ComfyUI mediante adaptadores INT8 ConvRot.
- Integración con Diffusers a través de LakonLab v0.3, con FP8 W8A8 para transformer y text encoder.
- No se documentan capacidades de tool calling, uso como agente, razonamiento multi-paso ni otros idiomas distintos del inglés implícito en los prompts de ejemplo.

## Casos de uso

- Publicidad y contenido corto: generar clips de vídeo con audio a partir de un prompt en 2 pasos reduce el coste por petición en un pipeline de producción donde el throughput importa más que el máximo detalle.
- Prototipado de storyboards: usar condicionamiento por primera y última imagen para generar transiciones consistentes entre planos antes de pasar a renderizado final.
- Iteración creativa en ComfyUI: los adaptadores INT8 ConvRot permiten que artistas sin GPU de centro de datos prueben variantes de prompt en flujos nodales.
- Animación de personajes a partir de una imagen fija: el modo image-to-audio-video de pi-H3 1.5 reduce la deriva respecto a la imagen de entrada, lo que es útil para bucle de planos cortos.
- Generación de audio y vídeo de forma conjunta en un mismo paso: evita sincronizar dos pipelines separados (vídeo y TTS/música) en tareas de locución o doblaje.
- Investigación en destilación de modelos de difusión: el repositorio sirve como referencia reproducible de pi-Flow v2 + DWD con código de LakonLab y adaptadores separados por número de pasos.
- Evaluación comparativa de decodificación directa de píxeles frente a VAE: permite medir calidad y parpadeo con y sin DWD cargando adaptadores distintos sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo de adaptadores ocupa 26,0 GB y el ejemplo carga el transformer en `bfloat16` junto con text encoder, VAE de vídeo y VAE de audio, además de cuantizar el transformer y el text encoder a FP8 W8A8 (excluyendo `lora`, `norm_out`, `proj_out`, `dwd_linear_head` y `lm_head`).
- GPU recomendadas: no disponibles. El código de ejemplo usa CUDA con backends de atención "dense", "short" y "varlen", lo que presupone una GPU con kernels de atención rápida tipo FlashAttention; no se cita un modelo concreto (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: no disponible; no se indica si el pipeline completo cabe en una GPU de 24 GB.
- Opciones de despliegue: Diffusers con LakonLab v0.3 (`MiniMaxH3DWDBlocks`, `FlowEulerODEScheduler`, `load_lakonlab_adapter`) y ComfyUI mediante los archivos `*_int8_convrot.safetensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Relación con pi-H3 | Pasos | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax H3 (`MiniMaxAI/MiniMax-H3`) | Modelo base; pi-H3 son adaptadores de destilación sobre él | No disponible | Vídeo con audio (VAE) | minimax-h3-community-license-agreement | Hugging Face |
| MiniMax-H3-Pruned (`multimodalart/MiniMax-H3-Pruned`) | Base recortada usada por el pipeline DWD en el ejemplo | No disponible | Vídeo con audio | No disponible | Hugging Face |
| pi-H3 1.0 | Versión anterior; menor consistencia image-to-video y más parpadeo | 2 / 4 | DWD y VAE | minimax-h3-community-license-agreement | Hugging Face |

No se dispone de datos de otros modelos de vídeo con audio sincronizado en la información proporcionada.

## Limitaciones y advertencias

- La licencia es `minimax-h3-community-license-agreement` (etiquetada como "other"); las restricciones concretas de uso comercial no se detallan en la información disponible y deben revisarse en `LICENSE.md`.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de validación comunitaria independiente.
- pi-H3 1.5 es más sensible al prompt que 1.0: prompts cortos o mal formateados pueden dar resultados peores que la versión anterior; se recomienda el formato oficial de MiniMax H3.
- El modo DWD evita el decodificador VAE, pero en 1.0 heredaba su parpadeo; la mitigación de 1.5 se basa en autodestilación descrita como experimental.
- La atención sparse Sol y los kernels "short"/"varlen" del DWD requieren dependencias opcionales (`lakonlab[sol]`) y backends de atención instalados; sin ellos hay que usar atención densa, con mayor coste.
- Uso de `trust_remote_code=True` en el pipeline de ejemplo, lo que implica ejecutar código del repositorio.
- No hay datos de idiomas soportados ni de sesgos; tampoco de benchmarks.
- Los adaptadores INT8 ConvRot están indicados solo para ComfyUI, no para el flujo de Diffusers.
- No se documentan requisitos de hardware ni siquiera VRAM mínima para el pipeline completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saurhb353/pi-H3
- Modelo base MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Guía de prompting de MiniMax H3: https://huggingface.co/MiniMaxAI/MiniMax-H3#prompting-guidance
- Base recortada usada en el ejemplo: https://huggingface.co/multimodalart/MiniMax-H3-Pruned
- Blog de pi-H3: https://hanshengchen.com/blog/pi-h3/
- Artículo DWD (arXiv:2611.22287): https://arxiv.org/abs/2611.22287
- Blog de DWD: https://hanshengchen.com/dwd/
- Código LakonLab: https://github.com/Lakonik/LakonLab/blob/main/docs/piH3.md
- Documentación pi-H3 en LakonLab: https://github.com/Lakonik/LakonLab/blob/main/docs/piH3.md#installation
- Integración ComfyUI (piFlow): https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Lakonik/pi-H3
- Perfil del autor Hansheng Chen: https://lakonik.github.io/
- Perfil de Shengqu Cai: https://primecai.github.io/
- Perfil de Jiaming Song: https://tsong.me/
- Perfil de Gordon Wetzstein: http://web.stanford.edu/~gordonwz/
- Perfil de Xinchen Yan: https://sites.google.com/site/skywalkeryxc/
- Perfil de Leonidas Guibas: https://geometry.stanford.edu/?member=guibas
