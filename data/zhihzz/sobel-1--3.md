# zhihzz/sobel-1.-3

## Resumen

`zhihzz/sobel-1.-3` es un adaptador LoRA de generación de texto a imagen entrenado sobre `stabilityai/stable-diffusion-xl-base-1.0` (SDXL 1.0), publicado por el usuario `zhihzz` el 28 de diciembre de 2026 en Hugging Face. No es un modelo completo, sino pesos de ajuste fino que se cargan junto al modelo base SDXL dentro de un pipeline de `diffusers`. El repositorio ocupa 3,0 GB y la model card fue generada automáticamente por el script de entrenamiento, sin revisión posterior del autor.

El adaptador resuelve la personalización de la generación de imágenes sobre SDXL, permitiendo incorporar un estilo o concepto concreto sin reentrenar el modelo base. Es relevante porque SDXL sigue siendo una de las bases de difusión más utilizadas en flujos de trabajo locales y porque el formato LoRA reduce el coste de almacenamiento y de cómputo de ajuste frente a un fine-tuning completo, aunque en este caso el repositorio incluye el conjunto de pesos completo del pipeline en lugar de un único archivo LoRA compacto.

La información técnica disponible es mínima: la model card no documenta el dataset, no incluye ejemplos de código y deja marcadores `TODO` en las secciones de limitaciones y de detalles de entrenamiento. Las evaluaciones de calidad y el comportamiento real deben verificarse directamente con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | U-Net de difusion con encoder de texto dual (arquitectura SDXL 1.0) adaptada mediante LoRA |
| Parametros totales | No disponible (pesos base SDXL 1.0 + adaptador LoRA; el repositorio ocupa 3,0 GB) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (entrada de prompt de texto, sin contexto conversacional) |
| Tipos de cuantizacion | No disponible en la model card; el formato de entrenamiento usa VAE fp16 (`madebyollin/sdxl-vae-fp16-fix`) |
| Idiomas soportados | No disponibles (los prompts se procesan con los text encoders de SDXL, orientados principalmente a ingles) |
| Licencia | creativeml-openrail-m |
| Formato de pesos | Pesos de difusion compatibles con `diffusers` (repositorio de 3,0 GB; safetensors no confirmado) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `stabilityai/stable-diffusion-xl-base-1.0`, un modelo de difusión latente de tipo U-Net que combina dos text encoders (CLIP ViT-L y OpenCLIP ViT-bigG) para condicionar la generación a partir de un prompt de texto. El ajuste se realizó con la técnica LoRA, que inserta matrices de bajo rango en las capas del modelo en lugar de actualizar todos sus pesos. Según la model card, el LoRA del text encoder está desactivado (`LoRA for the text encoder was enabled: False`), por lo que únicamente se adapta la parte de la U-Net. Para el entrenamiento se empleó el VAE `madebyollin/sdxl-vae-fp16-fix`, que evita los problemas numéricos del VAE original en precisión fp16.

No hay información sobre el número de pasos de entrenamiento, el ranking de LoRA, la tasa de aprendizaje, la resolución de las imágenes de entrenamiento ni la composición del dataset: la model card indica literalmente que los pesos se ajustaron sobre el dataset `None`. Tampoco consta el uso de técnicas de preferencia (RLHF, DPO) ni innovaciones técnicas adicionales. El repositorio incluye ocho imágenes de ejemplo (`image_0.png` a `image_7.png`) que sirven de referencia visual del resultado del ajuste.

## Capacidades

- Generación de imágenes a partir de prompts de texto (pipeline `text-to-image`).
- Personalización de estilo, concepto o sujeto concreto sobre SDXL 1.0 mediante LoRA.
- Compatibilidad con el ecosistema `diffusers` y con los pipelines estándar de SDXL.
- Soporte de prompts negativos y de parámetros habituales de los pipelines de difusión (guidance scale, número de pasos, scheduler, semilla).
- No dispone de soporte de tool calling ni de function calling.
- No dispone de capacidades de agentes ni de razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo thinking, entrada de audio ni salida multimodal.

## Casos de uso

- Ilustración editorial con estilo propio: el adaptador se carga junto a SDXL con `pipe.load_lora_weights("zhihzz/sobel-1.-3")` y se generan imágenes consistentes con el estilo aprendido, útil para series de artículos o portadas de blog.
- Generación de assets para videojuegos o prototipado visual: permite producir variantes de personajes u objetos manteniendo una estética coherente sin reentrenar la base.
- Creación de material gráfico para redes sociales y marketing: con prompts estilizados se generan banners y piezas ilustrativas en lote, usando SDXL como base y el LoRA para fijar la identidad visual.
- Exploración creativa local en escritorio: el adaptador puede cargarse en un flujo local de `diffusers` en GPUs de consumo con cuantización en fp16, sin depender de APIs externas.
- Integración en pipelines de previsualización de concepto: artistas y diseñadores pueden iterar rápidamente sobre ideas visuales antes de llevarlas a producción, aprovechando el bajo coste de aplicar un LoRA en lugar de un fine-tuning completo.
- Experimentación en investigación sobre difusión: el adaptador sirve como caso de estudio para analizar el efecto de un LoRA entrenado solo en la U-Net (sin el text encoder) sobre la fidelidad al prompt y la adherencia al estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas (FID, CLIP score, evaluación humana ni análisis comparativo) ni detalle alguno del proceso de entrenamiento que permita derivarlas.

## Requisitos de hardware

- VRAM estimada para inferencia: SDXL 1.0 en fp16 requiere aproximadamente 8-10 GB de VRAM para el pipeline completo; el adaptador LoRA añade una sobrecarga mínima (decenas de megabytes), aunque el repositorio de 3,0 GB incluye además el conjunto completo de pesos.
- GPU recomendadas: NVIDIA A100, H100 o L40S para producción con throughput alto; RTX 4090 o RTX 3090 para generación local rápida.
- GPU de consumo: cabe en GPUs de 12-16 GB (RTX 3060 de 12 GB, RTX 4070 Ti, RTX 4080) con fp16 y `enable_model_cpu_offload`; en tarjetas de 8 GB puede requerir cuantización o descarga de componentes a CPU.
- Opciones de despliegue: `diffusers` con PyTorch (ruta principal, ya que el repositorio tiene `library_name: diffusers`), ComfyUI o Automatic1111/Forge convirtiendo el adaptador a formato compatible (no confirmado en la información disponible), y Diffusers-based APIs (OpenAI-compatible servidores no disponibles por defecto).
- Latencia y throughput estimados: no disponibles en la documentación; dependen de la GPU, del número de pasos y del scheduler empleado (valores típicos de SDXL en RTX 4090: ~2-4 s por imagen de 1024x1024 con 25-30 pasos, no verificado para este adaptador).

## Comparativa con modelos similares

| Modelo | Tipo | Base | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `zhihzz/sobel-1.-3` | LoRA de difusión | SDXL 1.0 | No disponible (repo 3,0 GB) | No disponible | creativeml-openrail-m | Hugging Face (`zhihzz/sobel-1.-3`) |
| `stabilityai/stable-diffusion-xl-base-1.0` | Modelo de difusión completo | - | ~3,5 mil millones (U-Net + text encoders) | N/A | creativeml-openrail-m | Hugging Face, ampliamente distribuido |
| `madebyollin/sdxl-vae-fp16-fix` | VAE auxiliar | - | No disponible | N/A | MIT (según fuente original, no confirmado aquí) | Hugging Face |
| `stabilityai/stable-diffusion-3.5-large` | Modelo de difusión (DiT) | - | ~8 mil millones | N/A | stabilityai-community (no disponible en esta ficha) | Hugging Face |

No se dispone de comparativas de calidad (FID, CLIP score) entre `zhihzz/sobel-1.-3` y otros adaptadores SDXL, ya que el autor no publica evaluaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Hereda los sesgos del modelo base SDXL, que tienden a reproducir estereotipos de género, etnia y profesión en los prompts.
- Riesgo de alucinación: inherente a los modelos de difusión; pueden aparecer artefactos anatómicos (manos, rostros, texto en imágenes) y detalles incoherentes con el prompt.
- Limitaciones de contexto o idioma: no hay información sobre el idioma de entrenamiento ni de los prompts; los text encoders de SDXL están orientados principalmente al inglés, por lo que prompts en castellano pueden degradar la fidelidad.
- Restricciones de licencia: `creativeml-openrail-m` permite uso comercial con restricciones (no redistribuir el modelo si se supera la umbral de usuarios activos mensuales de la licencia; consultar los términos completos del modelo base). Revisar también la licencia de SDXL 1.0, que el adaptador hereda.
- Caveat importante para producción: la model card está sin terminar, con marcadores `TODO` y el dataset indicado como `None`, por lo que no hay trazabilidad del origen de los datos de entrenamiento ni garantías sobre su idoneidad legal o de calidad.
- El repositorio tiene 0 descargas y 0 likes, y el autor no documenta los parámetros de entrenamiento (rango, pasos, learning rate), lo que dificulta reproducir el ajuste.
- El LoRA está entrenado únicamente sobre la U-Net (text encoder desactivado), por lo que la adherencia al prompt complejo depende exclusivamente del text encoder original de SDXL.
- Existen enlaces a ocho imágenes de ejemplo en la model card, pero faltan métricas objetivas que permitan verificar el rendimiento del adaptador en escenarios fuera del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhihzz/sobel-1.-3
- Modelo base: https://huggingface.co/stabilityai/stable-diffusion-xl-base-1.0
- VAE utilizado en entrenamiento: https://huggingface.co/madebyollin/sdxl-vae-fp16-fix
- Documentación de `diffusers` para LoRA: https://huggingface.co/docs/diffusers/using-diffusers/load_loras
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de SDXL: https://arxiv.org/abs/2307.01952
