# OzzyGT/hunyuan3d_2mini_custom_blocks

## Resumen

Hunyuan3D-2mini en formato Modular Diffusers es una implementación comunitaria de los bloques de pipeline de Diffusers para el modelo de generación de formas 3D a partir de una imagen de Tencent. El repositorio, publicado por el usuario OzzyGT, no contiene pesos: únicamente proporciona el código de orquestación (los "blocks") que permite ejecutar los checkpoints oficiales de Hunyuan3D-2mini dentro del ecosistema Diffusers moderno, con soporte para `ModularPipelineBlocks`.

El modelo subyacente resuelve la tarea de image-to-3D: a partir de una única imagen de un objeto con fondo transparente genera una malla 3D sin texturizar. La variante mini reduce el coste computacional respecto al modelo completo, y esta integración ofrece tres checkpoints con estrategias de muestreo distintas: turbo (destilado por pasos), fast (destilado por guidance) y base (con classifier-free guidance).

Es relevante porque estandariza el acceso a Hunyuan3D-2mini mediante la API modular de Diffusers (`diffusers>=0.41.0`), lo que facilita integrarlo en pipelines existentes de generación 3D, y porque separa claramente el código (Apache-2.0) de los pesos (licencia comunitaria de Tencent), un detalle crítico para uso comercial. La extracción de malla se controla mediante `octree_resolution`, que determina la densidad de triángulos del resultado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de formas 3D (basado en tencent/Hunyuan3D-2mini); este repositorio contiene solo bloques de pipeline, no pesos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible; el ejemplo oficial usa `torch.float16` |
| Idiomas soportados | en (segun metadatos; la tarea es image-to-3D, no linguistica) |
| Licencia | Apache-2.0 para los bloques; los pesos se rigen por Tencent Hunyuan 3D 2.0 Community License |
| Formato de pesos | no aplica en este repositorio (sin pesos); los checkpoints asociados se cargan via `components_repo` |

## Arquitectura y entrenamiento

El repositorio no entrena ni distribuye un modelo nuevo: implementa los bloques modulares de Diffusers que orquestan la inferencia de Hunyuan3D-2mini, un modelo de difusión que genera una representación implícita de la forma 3D y de la que se extrae una malla mediante un esquema de octree. El pipeline acepta una imagen RGBA, recorta el objeto por su canal alfa, lo centra sobre un lienzo blanco y ejecuta el proceso de difusión con el número de pasos indicado; después extrae la malla con la resolución de octree configurada (`octree_resolution=380` en el ejemplo, con 30 pasos y semilla 42).

Los tres checkpoints referenciados reflejan estrategias de entrenamiento distintas: `turbo` está destilado por pasos (menos pasos de inferencia), `fast` está destilado por guidance (evita CFG explícito) y `base` emplea classifier-free guidance clásico, con la escala configurable a través del guider (`pipe.update_components(guider=pipe.guider.new(guidance_scale=5.0))`). No se detallan en la información disponible el número de tokens, la composición del dataset ni si hubo RLHF/DPO, por lo que esos datos deben consultarse en la model card del modelo base de Tencent.

## Capacidades

- Generación de mallas 3D sin texturizar a partir de una única imagen de entrada (image-to-3D).
- Soporte de tres checkpoints con distintos compromisos calidad/velocidad: turbo, fast y base.
- Control de la densidad de la malla mediante `octree_resolution` (valores mayores producen más triángulos y mayor detalle).
- Exportación directa a formatos de malla estándar como GLB mediante `trimesh`.
- Integración con la API Modular Diffusers (`ModularPipelineBlocks`, `init_pipeline`, `load_components`).
- Carga de clases personalizadas desde el repositorio de componentes mediante `trust_components_code=True`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades lingüísticas: es un modelo puramente generativo 3D.

## Casos de uso

- Prototipado rápido de assets 3D: a partir de un render o una foto de un objeto con fondo transparente se obtiene una malla en segundos con el checkpoint turbo, útil para bloques de videojuegos o previsualizaciones.
- Pipelines de diseño de producto: convertir bocetos o renders 2D en mallas base que después se retocan en Blender, usando `octree_resolution` alto para capturar detalles finos.
- Generación de mallas para impresión 3D: exportar a GLB/STL y validar la geometría antes de fabricar, aprovechando que el modelo produce formas cerradas sin textura.
- Automatización de catálogos de e-commerce: generar vistas 3D de productos a partir de fotografías con fondo recortado para visores web interactivos.
- Investigación en generación 3D: usar los bloques como base reproducible para comparar estrategias de muestreo (turbo vs. fast vs. base) dentro del ecosistema Diffusers.
- Integración en herramientas de autoría: incorporar el pipeline en una aplicación Python que reciba imágenes del usuario y devuelva mallas, gracias a la API modular y a la carga por `components_repo`.
- Datos sintéticos para entrenamiento: generar variaciones de mallas 3D a partir de imágenes para aumentar datasets de visión o robótica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el ejemplo oficial carga los componentes en `float16` sobre `cuda`, lo que sugiere que una GPU con al menos 8-16 GB podría ser suficiente para la variante mini, aunque este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible; el ejemplo usa `pipe.to("cuda")` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: Diffusers (`diffusers>=0.41.0`) con `transformers>=5.3.0`, `numpy`, `pillow`, `scikit-image` y `trimesh` para guardar la malla. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; dependen del checkpoint (turbo requiere menos pasos), de `num_inference_steps` y de `octree_resolution`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OzzyGT/hunyuan3d_2mini_custom_blocks (este) | no disponible (solo bloques) | no aplica | image-to-3D | Apache-2.0 (bloques); pesos con licencia Tencent | Hugging Face, 22 descargas |
| tencent/Hunyuan3D-2mini | no disponible en la informacion | no aplica | image-to-3D | Tencent Hunyuan 3D 2.0 Community License | Hugging Face (modelo base) |
| OzzyGT/hunyuan3d_2mini_turbo | no disponible | no aplica | image-to-3D (destilado por pasos) | Tencent Hunyuan 3D 2.0 Community License | Hugging Face |
| OzzyGT/hunyuan3d_2mini_fast | no disponible | no aplica | image-to-3D (destilado por guidance) | Tencent Hunyuan 3D 2.0 Community License | Hugging Face |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no contiene pesos: requiere descargar los checkpoints desde los repositorios `turbo`, `fast` o `base`, cada uno con su propia licencia.
- Los pesos están sujetos a la Tencent Hunyuan 3D 2.0 Community License, no a Apache-2.0; es imprescindible revisar los términos antes de un uso comercial.
- `trust_remote_code=True` y `trust_components_code=True` ejecutan código Python descargado del Hub; solo deben usarse con repositorios de confianza y revisando el código.
- El modelo genera mallas sin texturizar; no produce texturas ni materiales.
- La entrada debe ser una imagen de un único objeto con fondo transparente (canal alfa); imágenes sin transparencia pueden degradar el recorte y el resultado.
- Riesgo de geometrías incompletas o artefactos en objetos ocluidos, con partes no visibles en la imagen de entrada.
- No es un modelo lingüístico: no soporta conversación, código, matemáticas ni tool calling.
- El repositorio tiene muy poca tracción (22 descargas, 0 likes) y no hay benchmarks publicados que validen la calidad frente al pipeline oficial de Tencent.
- Dependencias estrictas: `diffusers>=0.41.0` y `transformers>=5.3.0`, lo que puede limitar la compatibilidad con entornos existentes.

## Enlaces

- Repositorio de bloques: https://huggingface.co/OzzyGT/hunyuan3d_2mini_custom_blocks
- Checkpoint turbo: https://huggingface.co/OzzyGT/hunyuan3d_2mini_turbo
- Checkpoint fast: https://huggingface.co/OzzyGT/hunyuan3d_2mini_fast
- Checkpoint base: https://huggingface.co/OzzyGT/hunyuan3d_2mini_base
- Modelo base oficial: https://huggingface.co/tencent/Hunyuan3D-2mini
- Licencia de los bloques: https://huggingface.co/OzzyGT/hunyuan3d_2mini_custom_blocks/blob/main/LICENSE
- Imagen de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/hunyuan3d_2mini/20261016231355.png
- Vistas de ejemplo generadas: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/hunyuan3d_2mini/hunyuan3d_2mini_turbo_views.png
