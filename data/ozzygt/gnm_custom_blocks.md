# OzzyGT/gnm_custom_blocks

## Resumen

`OzzyGT/gnm_custom_blocks` es un conjunto de bloques modulares para la librería `diffusers` (>=0.41.0) que envuelven los modelos GNM (Generative Head and Body Models) de Google para generar cabezas 3D a partir de una fotografía y cabezas animadas a partir de un vídeo. El autor, OzzyGT, publica estos bloques como puente entre los pesos de su repositorio `OzzyGT/gnm_diffusers` y la API `ModularPipelineBlocks` de Diffusers, de modo que cualquier desarrollador pueda exportar un archivo GLB listo para Blender u otras herramientas 3D.

El componente resuelve la conversión imagen-a-3D y vídeo-a-3D con una sola llamada al pipeline, e incluye un modo `avatar=True` que añade un cuerpo completo con esqueleto y sliders faciales parametrizables por altura (`height`) y complexión (`build`). Es relevante porque la reproducción de avatares humanos con animación facial a partir de entrada 2D es un problema habitual en producción de contenido, videojuegos y entornos virtuales, y esta implementación se apoya en arquitecturas de Google (gnm-v4, gmr-v4, glr-v4) con licencia Apache-2.0 y requisitos de VRAM reducidos.

Los datos disponibles no indican el número de parámetros, la longitud de contexto ni los tipos de cuantización; toda la información se limita a la model card del autor, los tags del Hub y el código de ejemplo del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (bloques modulares de Diffusers sobre modelos GNM de Google; el pipeline image-to-3d carga un `mesh_regressor` en bfloat16 y el resto en float32) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; la entrada es una imagen o un vídeo) |
| Tipos de cuantizacion | no disponible; el ejemplo usa `torch.float32` y `torch.bfloat16` |
| Idiomas soportados | inglés (`en`) en la metadata del repositorio; el modelo no procesa texto |
| Licencia | Apache-2.0 para los bloques; licencia de los pesos no detallada en la información disponible |
| Formato de pesos | no disponible en este repositorio (los pesos se cargan desde `OzzyGT/gnm_diffusers`); salida en GLB |

## Arquitectura y entrenamiento

La información no detalla la arquitectura interna de los modelos GNM de Google, aunque los tags y la model card permiten inferir un pipeline image-to-3d/video-to-3d en el que convergen cuatro modelos base: `google/gnm-v4`, `google/gmr-v4`, `google/glr-v4` y `google/gnm-expression-mapper-v4`. Los bloques de este repositorio actúan como envoltorio modular: `ModularPipelineBlocks.from_pretrained` primero y `blocks.init_pipeline()` después construyen un pipeline de Diffusers que carga los componentes desde `OzzyGT/gnm_diffusers` y aplica, sobre la imagen o el vídeo de entrada, el `mesh_regressor` y el mapeador de expresiones.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF o DPO, ni innovaciones técnicas como decodificación especulativa o atención lineal. La única información sobre el entrenamiento se reduce a los nombres de los modelos base y a la referencia al repositorio `google/GNM` en GitHub, presumiblemente el origen de los pesos originales que el autor ha convertido a formato Diffusers.

## Capacidades

- Generación de una malla 3D de cabeza humana (formato GLB) a partir de una única fotografía, con la cara en posición vertical. Acepta `upright=True` para forzar la orientación frontal.
- Generación de una cabeza 3D animada a partir de un vídeo: el modelo reproduce los movimientos de cabeza, ojos y expresiones faciales presentes en el vídeo.
- Modo avatar de cuerpo completo (`avatar=True`) con parámetros de estatura (`height`, en metros) y complexión (`build`, entre -3 y 3). El avatar incluye un esqueleto y sliders faciales listos para animar.
- Exportación directa a GLB, compatible con Blender y otros programas 3D.
- Soporte de entrada en imagen o vídeo; en el caso del vídeo se requiere la frecuencia de fotogramas (`fps`) y las librerías `imageio` y `imageio-ffmpeg`.
- No tiene capacidad de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo: el modelo no procesa lenguaje natural.

## Casos de uso

- **Avatares para videojuegos y motores 3D:** a partir de una foto de referencia de un actor o personaje, el pipeline devuelve un GLB con malla facial y esqueleto que puede importarse en Unity, Unreal o Blender para animación de personajes.
- **Creación de contenido para redes y presentadores virtuales:** a partir de un vídeo de una persona hablando, se genera una cabeza animada que replica las expresiones y movimientos oculares, útil para doblaje o presentadores digitales.
- **Prototipado rápido en personajes virtuales:** el modo `avatar=True` con `height` y `build` permite generar variantes de complexión de un mismo avatar para pruebas de diseño de producto.
- **Herramientas de accesibilidad o identidad digital:** capturar una imagen frontal de una persona y convertirla en un avatar 3D importable en entornos de videoconferencia con representación inmersiva.
- **Previsualización de animaciones faciales:** validar antes de un render final que el mapeo de expresiones (sonrisas, parpadeo, apertura de boca) se reproduce correctamente a partir de un vídeo de prueba.
- **Generación de assets para e-commerce de moda o cosmética:** desde una imagen del rostro de un modelo, obtener una cabeza 3D con sliders faciales para mostrar productos o gestos en un visor web.
- **Flujos de trabajo de captura de movimiento simplificada:** emplear un vídeo de baja resolución para obtener una malla animada con la que inicializar pipelines de retargeting en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB para la inferencia, según indica la model card.
- GPU recomendadas: no se detallan modelos concretos; con ~3 GB de VRAM cualquier GPU contemporánea con soporte CUDA debería ser suficiente.
- Cabe en GPU de consumo: sí, siempre que disponga de al menos ~3 GB de VRAM libres (por ejemplo, GTX 1060 6 GB, RTX 3060, RTX 4060). No se ha detallado el comportamiento en tarjetas con menos memoria.
- Opciones de despliegue: `diffusers>=0.41.0` con `ModularPipelineBlocks` y `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y probablemente no son aplicables porque se trata de un pipeline image-to-3d y no de un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.
- Dependencias adicionales para vídeo: `imageio` y `imageio-ffmpeg`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| OzzyGT/gnm_custom_blocks | no disponible | no aplica (entrada 2D imagen/vídeo) | Apache-2.0 (bloques) | Hugging Face, `diffusers` | Cabezas y avatares 3D en GLB; requiere `trust_remote_code=True` |
| google/gnm-v4 | no disponible | no aplica | no disponible | repo base de los bloques | Uno de los cuatro modelos base que carga este pipeline |
| google/gmr-v4 | no disponible | no aplica | no disponible | repo base de los bloques | Modelo base de regresión de malla |
| google/glr-v4 | no disponible | no aplica | no disponible | repo base de los bloques | Modelo base de localización/landmarks según la nomenclatura |

No se dispone en la información proporcionada de otros modelos comparables de terceros (por ejemplo, implementaciones de imagen-a-cabeza-3D basadas en SMPL o FLAME); por tanto, no se incluyen alternativas ajenas al ecosistema GNM.

## Limitaciones y advertencias

- No se reconstruyen pelo, ropa ni color de piel a partir de la foto: la malla generada omite esas características.
- Algunas expresiones del vídeo se simplifican, sobre todo cuando el sujeto saca la lengua.
- La entrada debe ser una foto de una sola persona, con la cara en posición vertical; el pipeline no está pensado para imágenes con múltiples sujetos.
- En modo avatar con vídeo, el cuerpo no se anima: solo la cabeza sigue los movimientos del vídeo.
- El uso de `trust_remote_code=True` ejecuta código Python descargado del Hub; solo debe emplearse con repositorios de confianza y revisando el código.
- La licencia de los pesos cargados desde `OzzyGT/gnm_diffusers` no está detallada en la información de este repositorio, por lo que conviene verificarla antes de un uso comercial.
- El modelo no tiene capacidad de generación de texto ni razonamiento; no es comparable con modelos de lenguaje y no admite instrucciones en lenguaje natural.
- No hay información publicada sobre sesgos ni sobre rendimiento cuantitativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OzzyGT/gnm_custom_blocks
- Pesos que cargan los bloques: https://huggingface.co/OzzyGT/gnm_diffusers
- Repositorio de Google GNM: https://github.com/google/GNM
- Vídeo de ejemplo (dataset): https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/gnm/gnm_video_wireframe.mp4
- Licencia de los bloques: https://huggingface.co/OzzyGT/gnm_custom_blocks/blob/main/LICENSE
- Modelo base 1: https://huggingface.co/google/gnm-v4
- Modelo base 2: https://huggingface.co/google/glr-v4
- Modelo base 3: https://huggingface.co/google/gmr-v4
- Modelo base 4: https://huggingface.co/google/gnm-expression-mapper-v4
