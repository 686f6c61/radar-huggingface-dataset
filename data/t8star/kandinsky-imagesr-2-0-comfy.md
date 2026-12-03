# t8star/Kandinsky-ImageSR-2.0-Comfy

## Resumen

Kandinsky-ImageSR-2.0-Comfy es un reempaquetado comunitario de un solo archivo del modelo de superresolución de imagen Kandinsky ImageSR 2.0, desarrollado originalmente por Kandinsky Lab. Lo publica el usuario t8star con el objetivo de facilitar su uso dentro de ComfyUI: condensa en un único `.safetensors` de 10,42 GB el DiT original, la VAE de FLUX y la configuración de inferencia, de modo que no hace falta descargar por separado ni el VAE ni un codificador de texto.

El modelo resuelve la tarea de superresolución de imagen (image-to-image) con factores de escala ×2 y ×4, partiendo de una imagen de baja resolución y generando una versión de alta resolución. Es relevante para flujos de trabajo de restauración, escalado y mejora de imágenes dentro del ecosistema ComfyUI, donde el nodo específico "Kandinsky ImageSR 2.0 Upscale" sustituye al cargador genérico de checkpoints.

No es un modelo de lenguaje ni un modelo multimodal de texto: se trata de un modelo de difusión basado en transformer (DiT) orientado exclusivamente a imagen. No hay información sobre número de parámetros, longitud de contexto ni idiomas en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con VAE de FLUX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible (el reempaquetado es sin cuantizar, "lossless") |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT (DiT) y Apache-2.0 (VAE FLUX.1-schnell); empaquetado comunitario independiente |
| Formato de pesos | safetensors (archivo único, 10,42 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Kandinsky ImageSR 2.0 de Kandinsky Lab, construido sobre una arquitectura DiT (diffusion transformer) para superresolución de imagen. El reempaquetado incluye el DiT original, la VAE de FLUX.1-schnell (licencia Apache-2.0) y la configuración de inferencia en un único archivo, sin fine-tuning ni cuantización. Según la model card, los hashes de origen y los bytes de los tensores empaquetados fueron verificados contra la revisión oficial `7d5b5ed`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del reempaquetado no detalla el proceso de entrenamiento del modelo original. La innovación principal del empaquetado es la integración de todos los componentes en un solo archivo para su uso directo en ComfyUI, con verificación de identidad de píxeles frente a la release original por shards.

## Capacidades

- Superresolución de imagen con factores ×2 y ×4 (image-to-image).
- Generación de salidas RGB de alta resolución a partir de imágenes de entrada.
- Integración nativa con ComfyUI mediante el nodo "Kandinsky ImageSR 2.0 Upscale".
- No requiere codificador de texto ni VAE separado (todo incluido en el archivo).
- Modo `low_vram` para ejecución en GPUs de consumo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Restauración y escalado de fotografías en flujos de ComfyUI: el modelo permite duplicar o cuadruplicar la resolución de una imagen de entrada dentro de un grafo de nodos, usando el nodo específico de upscale en lugar del cargador genérico.
- Mejora de imágenes para impresión: útil para aumentar la resolución de material gráfico antes de enviarlo a imprenta, con factores ×2 o ×4 según la necesidad.
- Preparación de assets para pipelines de generación: escalar imágenes de referencia de baja resolución antes de usarlas como entrada en otros modelos de difusión o de edición.
- Archivado y recuperación de material antiguo: aumentar la resolución de imágenes históricas o de baja calidad para su conservación digital.
- Integración en flujos de trabajo de diseño gráfico: los usuarios de ComfyUI pueden encadenar el upscale con otros nodos de posprocesado dentro del mismo grafo.
- Prototipado rápido en GPUs de consumo: con el modo `low_vram` y una RTX 4060 Ti de 16 GB se ha verificado la ejecución tanto en ×2 como en ×4, lo que permite probar el modelo en hardware asequible.
- Verificación de reproducibilidad: al ser un empaquetado verificado con hash SHA-256, puede usarse en entornos donde se requiere trazabilidad de los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta una verificación cualitativa: en una RTX 4060 Ti de 16 GB, las salidas RGB en ×2 y ×4 fueron idénticas píxel a píxel a la release original por shards en el flujo de trabajo probado, en modo `low_vram`.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo pesa 10,42 GB y se ha verificado su funcionamiento en una GPU de 16 GB en modo `low_vram`.
- GPU recomendadas: RTX 4060 Ti 16 GB (verificada por el autor); se desconoce el comportamiento en GPUs con menos VRAM.
- Cabe en GPU de consumo: sí, al menos en la RTX 4060 Ti 16 GB citada; no hay datos para GPUs de 8 o 12 GB.
- Opciones de despliegue: ComfyUI con el nodo T8star ComfyUI Kandinsky ImageSR 2.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de imagen de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de superresolución de imagen.

## Limitaciones y advertencias

- Es un reempaquetado comunitario, no una release oficial de Kandinsky Lab; el autor lo declara explícitamente como "independent community release".
- La licencia es compuesta: MIT para el DiT y Apache-2.0 para la VAE de FLUX.1-schnell; debe revisarse el archivo LICENSE.md antes de uso comercial.
- El modelo está diseñado exclusivamente para superresolución de imagen; no admite texto, código, razonamiento ni otras tareas.
- No hay información sobre sesgos, riesgo de alucinación visual o comportamiento en dominios específicos.
- El rendimiento en GPUs con menos de 16 GB de VRAM no está documentado.
- La fecha de creación indicada (2026-11-27) es posterior a la fecha actual, lo que puede indicar un error en los metadatos; conviene verificarlo.
- Solo se ha verificado la identidad de píxeles en un flujo de trabajo concreto y en una GPU concreta; no hay garantía de reproducibilidad en otras configuraciones.
- Requiere instalar un nodo de terceros (T8star) y no funciona con el nodo genérico Load Checkpoint de ComfyUI.

## Enlaces

- [Hugging Face: t8star/Kandinsky-ImageSR-2.0-Comfy](https://huggingface.co/t8star/Kandinsky-ImageSR-2.0-Comfy)
- [Modelo base: kandinskylab/Kandinsky-ImageSR-2.0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0)
- [Pesos oficiales, revisión 7d5b5ed](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0/tree/7d5b5ed7def0b45b98f398c0b295a6b1658863db)
- [Nodo ComfyUI: Comfyui-Kandinsky-ImageSR-2.0-T8](https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8)
- [Flujo de trabajo de ejemplo](https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8/blob/main/example_workflows/Kandinsky-ImageSR-2.0-single.json)
- [Documentación de verificación](https://github.com/T8mars/Comfyui-Kandinsky-ImageSR-2.0-T8/blob/main/docs/verification.md)
- [Archivo de pesos](https://huggingface.co/t8star/Kandinsky-ImageSR-2.0-Comfy/resolve/main/Kandinsky-ImageSR-2.0-single.safetensors)
- [Bilibili de T8star](https://space.bilibili.com/385085361)
- [YouTube de T8star](https://www.youtube.com/@T8star-Aix/)
- [Hugging Face de T8star](https://huggingface.co/t8star)
