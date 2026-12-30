# Pezcador/Qwen-Image-Edit

## Resumen

Qwen-Image-Edit es la variante de edición de imágenes de la familia Qwen-Image, desarrollada por el equipo Qwen de Alibaba. Se construye sobre el modelo base Qwen-Image de 20B parámetros y extiende sus capacidades de renderizado de texto a tareas de edición de imágenes, permitiendo edición precisa de texto bilingüe (chino e inglés) directamente sobre la imagen.

El modelo aborda dos tipos de edición: edición de apariencia (nivel bajo, como añadir, eliminar o modificar elementos manteniendo el resto de la imagen inalterada) y edición semántica (nivel alto, como creación de IP, rotación de objetos o transferencia de estilo). Para ello, la imagen de entrada se introduce simultáneamente en Qwen2.5-VL (control semántico visual) y en el codificador VAE (control de apariencia visual).

Es relevante porque, según la model card, alcanza rendimiento estado del arte en tareas de edición de imágenes en múltiples benchmarks públicos. Esta ficha corresponde a la réplica publicada por el usuario Pezcador en Hugging Face, que replica el repositorio original de Qwen con licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para edición de imágenes basado en Qwen-Image (20B), con doble codificación: Qwen2.5-VL (control semántico) y VAE Encoder (control de apariencia) |
| Parámetros totales | 20.430.401.088 (aproximadamente 20,4B, según metadatos del Hub) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada (pesos en safetensors; el ejemplo de uso emplea bfloat16) |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería diffusers; pipeline QwenImageEditPipeline) |

## Arquitectura y entrenamiento

Qwen-Image-Edit es un modelo de difusión para edición de imágenes construido sobre el modelo base Qwen-Image de 20B parámetros. La innovación principal es la doble vía de entrada: la imagen se procesa a través de Qwen2.5-VL para el control semántico visual y a través del VAE Encoder para el control de apariencia visual, lo que permite tanto ediciones de bajo nivel (modificar elementos concretos preservando el resto de píxeles) como ediciones de alto nivel (rotaciones de objetos, transferencia de estilo, creación de contenido IP).

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones de inferencia como decodificación especulativa. El uso recomendado en el ejemplo oficial es con `num_inference_steps=50`, `true_cfg_scale=4.0` y precisión bfloat16.

## Capacidades

- Edición de apariencia visual de bajo nivel: añadir, eliminar o modificar elementos manteniendo inalteradas el resto de regiones de la imagen.
- Edición semántica de alto nivel: creación de contenido IP, rotación de objetos (90 y 180 grados, incluyendo síntesis de vistas noveles) y transferencia de estilo (por ejemplo, estilo Studio Ghibli).
- Edición precisa de texto bilingüe (chino e inglés) directamente sobre la imagen, preservando fuente, tamaño y estilo originales.
- Generación de imágenes a partir de texto y de edición guiada por prompt (pipeline image-to-image).
- Soporte de prompt negativo y control de escala CFG (`true_cfg_scale`).
- Integración nativa con la librería diffusers mediante `QwenImageEditPipeline`.
- Capacidad demostrada de mantener consistencia de personaje en series de ediciones (ejemplo de la mascota Capybara y packs de emojis temáticos MBTI).
- No se menciona soporte de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Edición de texto en materiales de marketing: el modelo permite añadir, borrar o modificar texto en chino e inglés sobre imágenes existentes conservando la tipografía y el estilo originales, lo que simplifica la localización de creatividades sin rediseñar desde cero.
- Creación y expansión de IP: a partir de una imagen de referencia de un personaje, se pueden generar variaciones semánticas (poses, expresiones, escenarios) manteniendo la consistencia del personaje, útil para merchandising y packs de stickers.
- Síntesis de vistas noveles para comercio electrónico: rotar objetos 90 o 180 grados para mostrar caras traseras o laterales de productos sin necesidad de nuevas sesiones de fotografía.
- Transferencia de estilo para avatares virtuales: transformar retratos a estilos artísticos concretos para perfiles, comunidades o aplicaciones de personalización.
- Retoque fotográfico selectivo: eliminar o añadir elementos en una fotografía manteniendo intactas las regiones no editadas, adecuado para flujos de postproducción semiautomatizados.
- Automatización de pipelines de diseño gráfico: integración vía diffusers en scripts de generación por lotes para producir variantes de una imagen base con cambios controlados de color, fondo o texto.

## Benchmarks y rendimiento

La model card afirma que Qwen-Image-Edit alcanza rendimiento estado del arte (SOTA) en tareas de edición de imágenes en múltiples benchmarks públicos, pero no incluye tablas con valores numéricos concretos en la información proporcionada.

No se han publicado resultados de benchmarks detallados en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 20,4B parámetros en bfloat16, los pesos ocupan aproximadamente 40,8 GB, por lo que se requiere una GPU con al menos 48 GB de VRAM para cargar el modelo completo en bfloat16 junto con los componentes auxiliares (VAE y Qwen2.5-VL).
- GPU recomendadas: no disponibles en la información. Por tamaño de pesos, serían necesarias GPU de clase数据中心 como A100 80GB o H100; no cabe en GPUs de consumo como RTX 4090 (24 GB) en bfloat16 sin cuantización.
- Opciones de despliegue: diffusers con `QwenImageEditPipeline` (ejemplo oficial), precisión bfloat16 y ejecución en CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El ejemplo oficial emplea 50 pasos de inferencia.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada para construir una comparativa con cifras verificables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Image-Edit (esta réplica) | 20,4B | No disponible | No disponible (SOTA según model card) | Apache 2.0 | Hugging Face (Pezcador/Qwen-Image-Edit) |
| Qwen-Image (base) | 20B | No disponible | No disponible | Apache 2.0 | Hugging Face (Qwen/Qwen-Image) |
| Alternativas de edición de imágenes | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada; al ser un modelo entrenado con datos web, es esperable la presencia de sesgos no especificados.
- Riesgo de alucinación visual: la model card no cuantifica tasas de error; como todo modelo generativo de imágenes, puede producir ediciones que no respetan fielmente la instrucción.
- Limitaciones de idioma: el soporte de edición de texto está limitado a chino e inglés; no se garantiza el correcto renderizado de texto en otros idiomas, incluido el español.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar los términos completos antes de producción.
- Caveat de procedencia: esta ficha corresponde a una réplica publicada por el usuario Pezcador (0 descargas, 0 likes, creada el 2026-12-30), no al repositorio oficial de Qwen; se recomienda usar el repositorio oficial `Qwen/Qwen-Image-Edit` para producción.
- Tamaño del repositorio: 57,7 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga.
- Requisitos de hardware elevados: 20,4B parámetros en bfloat16 exigen GPUs de centro de datos; no es viable en GPUs de consumo sin cuantización no documentada.

## Enlaces

- Repositorio en Hugging Face (réplica): https://huggingface.co/Pezcador/Qwen-Image-Edit
- Repositorio oficial en Hugging Face: https://huggingface.co/Qwen/Qwen-Image-Edit
- ModelScope: https://modelscope.cn/models/Qwen/Qwen-Image-Edit
- Qwen Chat: https://chat.qwen.ai/
- Informe técnico (PDF): https://qianwen-res.oss-cn-beijing.aliyuncs.com/Qwen-Image/Qwen_Image.pdf
- Blog: https://qwenlm.github.io/blog/qwen-image-edit/
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Qwen/Qwen-Image-Edit
- GitHub: https://github.com/QwenLM/Qwen-Image
- Discord: https://discord.gg/CV4E9rpNSD
- WeChat: https://github.com/QwenLM/Qwen-Image/blob/main/assets/wechat.png
- arXiv: 2508.02324
