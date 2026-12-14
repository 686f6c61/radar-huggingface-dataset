# Stych1/Wan2.2-Animate-2-14B

## Resumen

Wan-Animate-2 es un framework de animación de personajes desarrollado por el equipo Wan-Video (Wan-AI) que genera vídeo de alta fidelidad a partir de una imagen de referencia y un vídeo de conducción. A diferencia de los pipelines clásicos, elimina los extractores de movimiento intermedios y consume directamente el vídeo de conducción en un Diffusion Transformer rediseñado, lo que mejora la preservación de identidad y la calidad del movimiento generado. La versión publicada en este repositorio, Wan2.2-Animate-2-14B, corresponde al checkpoint base de 14 000 millones de parámetros.

La innovación principal es el control de punto de vista guiado por texto, que desacopla la perspectiva de cámara del vídeo de conducción, permitiendo reencuadrar la animación sin alterar el movimiento del sujeto. El equipo publica además una variante Lite destilada orientada a animación en streaming con latencias próximas al tiempo real, y checkpoints de destilación que reducen el número de pasos de muestreo.

El modelo es relevante porque aborda una tarea de creciente demanda en producción audiovisual (animación de personajes con identidad consistente) con una licencia Apache 2.0 permisiva y con integraciones ya disponibles en Diffusers, DiffSynth-Studio y ComfyUI. El repositorio ocupa 82,5 GB y está pensado para despliegues multi-GPU en resolución 720p.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT) end-to-end para animación de personajes |
| Parámetros totales | 14 000 millones (según el identificador del modelo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vídeo, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (el prompt de ejemplo y las instrucciones de caption están en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 82,5 GB; variantes Diffusers y nativas) |

## Arquitectura y entrenamiento

Wan-Animate-2 se construye sobre un Diffusion Transformer que recibe directamente el vídeo de conducción, la imagen de referencia del personaje y un prompt textual descriptivo. La eliminación de los extractores de movimiento intermedios (presentes en aproximaciones anteriores como pipelines de pose o keypoints) simplifica el grafo de inferencia y evita la pérdida de información que introducen esos módulos. El control de cámara se introduce mediante condicionamiento textual, lo que permite elegir la perspectiva de salida independientemente de la del vídeo original.

El equipo publica dos checkpoints: Base, con el muestreo completo, y Distillation, optimizado para menos pasos (el ejemplo de la model card usa 10 pasos y `sample_guide_scale` de 1.0). La variante Lite, mencionada en la introducción pero no incluida en este repositorio, reduce la latencia hasta umbrales de tiempo real para animación en streaming. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Animación de personajes a partir de una imagen de referencia y un vídeo de conducción, con preservación de identidad.
- Generación de vídeo en resolución 720p (configuración por defecto) y 480p (probada en 2× A800).
- Control de punto de vista de cámara guiado por texto, desacoplado del vídeo de conducción.
- Variante de destilación con muestreo reducido (10 pasos en el ejemplo oficial).
- Integración con Diffusers (`WanAnimate2Pipeline`), DiffSynth-Studio y ComfyUI.
- Entrada de prompt textual descriptivo del personaje y del fondo, generado preferentemente con un LLM auxiliar (el ejemplo cita Qwen3.7-Plus).
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de audio.

## Casos de uso

- Producción de vídeo publicitario: animar un personaje o mascota de marca a partir de una sola imagen de referencia y un vídeo de actor, manteniendo la identidad visual en todos los planos y eligiendo la cámara por prompt.
- Doblaje y localización audiovisual: transferir el movimiento de un actor a un personaje virtual conservando la sincronía labial y gestual, con reencuadre de cámara independiente para adaptar el formato a distintos mercados.
- Creación de contenido para redes sociales: generar clips de un avatar consistente a partir de material de archivo, usando el checkpoint de destilación para reducir coste por iteración.
- Previsualización en animación y videojuegos: animar bocetos o modelos conceptuales con vídeo de referencia antes de pasar a producción final, gracias a la integración con ComfyUI y DiffSynth-Studio.
- Avatares conversacionales en streaming: la variante Lite (no incluida en este repositorio) está diseñada para latencias de tiempo real, adecuada para asistentes virtuales en directo.
- Investigación en generación de vídeo condicionada: el pipeline Diffusers permite experimentar con condicionamiento de identidad y cámara en un marco reproducible.
- Reconstrucción y restauración de material histórico: animar fotografías de personajes con un vídeo de conducción para divulgación o documentales, con control explícito de la perspectiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Configuración de referencia: 8× A800 para 720p; 2× A800 para 480p.
- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio (82,5 GB) y la necesidad de paralelismo multi-GPU en 720p indican que no cabe en una GPU de consumo para la configuración por defecto.
- GPU recomendadas: A800 (referencia oficial), presumiblemente A100/H100 por proximidad de memoria; no se documentan pruebas en RTX 4090.
- GPU de consumo: no se confirma compatibilidad; requeriría ajustar la configuración de paralelismo de los YAML y probablemente cuantización no documentada.
- Despliegue: scripts de inferencia nativos (`wan_animate_2_demo.py`), Diffusers (`WanAnimate2Pipeline`), DiffSynth-Studio y ComfyUI.
- Dependencias: Python 3.11, PyTorch 2.7.0 con CUDA 12.6, `flash-attn`.
- Latencia y throughput: no disponibles; la variante Lite se describe como próxima a tiempo real, pero no se incluye en este repositorio.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|
| Wan2.2-Animate-2-14B | 14 000 M | 720p (8× A800) | Apache 2.0 | Hugging Face, ModelScope |
| Wan-Animate-2-Lite | no disponible | streaming tiempo real | Apache 2.0 (según proyecto) | no disponible en este repositorio |
| Otros modelos de animación de personajes | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El prompt debe describir el personaje y el fondo siguiendo un formato concreto (en chino en los ejemplos); no se documenta soporte multilingüe del condicionamiento textual.
- Requiere hardware de gama alta (8× A800 para 720p); el despliegue en GPU de consumo no está validado.
- Riesgo de artefactos en identidad o movimiento en vídeos de conducción con oclusiones, poses extremas o resoluciones bajas; no se documentan métricas de robustez.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento (no detalladas) y de los modelos auxiliares recomendados (por ejemplo, el LLM para generar captions).
- El repositorio pertenece a un usuario tercero (Stych1) que replica el modelo oficial de Wan-AI; para producción se recomienda usar el repositorio oficial `Wan-AI/Wan2.2-Animate-2-14B`.
- No se documentan sesgos demográficos ni evaluaciones de seguridad.
- La variante Lite y los pesos de destilación pueden tener condiciones de uso distintas; verificar antes de desplegar.

## Enlaces

- Repositorio Hugging Face (réplica): https://huggingface.co/Stych1/Wan2.2-Animate-2-14B
- Repositorio oficial en Hugging Face: https://huggingface.co/Wan-AI/Wan2.2-Animate-2-14B
- Repositorio oficial en ModelScope: https://modelscope.cn/models/Wan-AI/Wan2.2-Animate-2-14B
- Paper (arXiv): https://arxiv.org/pdf/2608.06009
- Página del proyecto: https://humanaigc.github.io/wan-animate-2
- Repositorio GitHub: https://github.com/Wan-Video/Wan-Animate-2
- Demo en ModelScope: https://www.modelscope.cn/studios/Wan-AI/Wan2.2-Animate
- Integración Diffusers (PR): https://github.com/huggingface/diffusers/pull/14412
- Flash Attention: https://github.com/Dao-AILab/flash-attention
