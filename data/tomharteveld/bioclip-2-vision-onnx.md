# TomHarteveld/bioclip-2-vision-onnx

## Resumen

BioCLIP 2 vision ONNX es una exportación del codificador de imágenes de BioCLIP, un modelo de visión fundacional desarrollado por el Imageomics Institute y publicado originalmente en CVPR 2024 (Stevens et al.). Este repositorio concreto, mantenido por TomHarteveld, contiene únicamente el encoder visual convertido a formato ONNX con pesos cuantizados a int8, pensado para ejecutarse en el navegador o en dispositivos móviles mediante Transformers.js con el tipo de dato `q8`.

El modelo original BioCLIP se entrenó sobre el árbol de la vida (TreeOfLife-10M) para alinear imágenes de organismos con descripciones taxonómicas, lo que lo hace especialmente útil en tareas de identificación de especies, clasificación biológica y búsqueda multimodal en dominios de biodiversidad. Esta exportación no incluye el encoder de texto ni el resto del pipeline CLIP completo, sino solo la torre visual con proyección (`CLIPVisionModelWithProjection`).

Su relevancia actual radica en que permite llevar inferencia de visión biológica a entornos con recursos limitados (móvil, edge, navegador) sin depender de servidores, manteniendo la licencia MIT del modelo base. El tamaño del repositorio es de 0,3 GB, coherente con un encoder ViT cuantizado a int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo CLIP, encoder visual con proyección (`CLIPVisionModelWithProjection`) |
| Parametros totales | no disponible (el repo pesa 0,3 GB en int8; el modelo base es un ViT-B/16 de CLIP, ~86 M de parámetros, dato no confirmado en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | int8 (`dtype: 'q8'` en Transformers.js) |
| Idiomas soportados | no disponible (el encoder visual no procesa texto; el modelo base CLIP soporta inglés en su torre textual, no incluida aquí) |
| Licencia | MIT |
| Formato de pesos | ONNX (cuantizado int8) |

## Arquitectura y entrenamiento

La arquitectura corresponde al encoder visual de CLIP, es decir, un Vision Transformer que procesa la imagen en parches y produce un embedding proyectado en el espacio compartido con el texto. En este repositorio se ha exportado a ONNX y se ha cuantizado a int8 para su uso con Transformers.js. No se incluye la torre de texto, por lo que no es posible realizar zero-shot classification directa con este artefacto aislado: se necesita el encoder textual correspondiente o comparar embeddings contra vectores precalculados.

El entrenamiento subyacente es el de BioCLIP (Stevens et al., CVPR 2024), que parte de CLIP y se afina sobre el dataset TreeOfLife-10M, compuesto por millones de imágenes de organismos con anotaciones taxonómicas. La model card no detalla el número exacto de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO (no aplicables en un modelo contrastivo de visión-lenguaje). La innovación principal del modelo base es el ajuste de dominio biológico sobre CLIP para mejorar la separación de especies y taxones frente a vocabulario generalista.

## Capacidades

- Extracción de embeddings visuales de imágenes de organismos (plantas, animales, hongos, etc.) en el espacio latente de BioCLIP.
- Similitud imagen-texto si se combina con el encoder textual de BioCLIP o con embeddings de texto precalculados.
- Identificación y sugerencia de especies a partir de una foto, tal como se usa en la app Animal Bucket List.
- Inferencia en dispositivo (on-device) y en navegador gracias a ONNX + Transformers.js.
- Ejecución con pesos int8 para reducir memoria y latencia en móvil.
- No incluye generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades de audio.
- Capacidades multilingües: no disponibles en este artefacto (solo visión).

## Casos de uso

- Identificación de especies en aplicaciones móviles: el encoder genera un embedding de la foto y se compara contra una base de embeddings de especies precalculada; encaja por su tamaño reducido y ejecución local, sin enviar imágenes a un servidor.
- Clasificación biológica en campo sin conectividad: investigadores o ciudadanos pueden usar la app en zonas remotas, ya que el modelo corre en el dispositivo.
- Búsqueda visual en catálogos de biodiversidad: indexar imágenes de colecciones biológicas y recuperar las más similares mediante similitud de coseno sobre los embeddings.
- Filtrado y curaduría de datasets de imágenes de organismos: detectar duplicados o imágenes mal etiquetadas comparando embeddings.
- Educación ambiental interactiva: apps que muestran información de una especie tras fotografiar un ejemplar, usando el embedding para recuperar la ficha correspondiente.
- Prototipado rápido en web con Transformers.js: integrar el encoder en una demo de navegador sin backend, útil para validar ideas de visión biológica antes de pasar a producción.
- Preprocesamiento en pipelines de ciencia ciudadana: generar embeddings de observaciones (por ejemplo, de plataformas tipo iNaturalist) para agrupamiento y análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, latencia ni throughput para esta exportación ONNX int8.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 0,3 GB, por lo que la inferencia int8 debería caber holgadamente en GPUs consumer con 4-8 GB, aunque no se confirma en la información.
- GPU recomendadas: no disponible; al ser un modelo pequeño y cuantizado, es apto para ejecución en CPU y en GPU integrada.
- Cabe en GPU consumer: probablemente sí en cualquier GPU con al menos 2-4 GB libres, pero el dato no está confirmado.
- Despliegue: Transformers.js (navegador/Node), runtime ONNX (onnxruntime-web, onnxruntime), y potencialmente llama.cpp no aplica (no es un LLM).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| BioCLIP 2 vision ONNX (este) | no disponible (~86 M estimado) | no aplica | MIT | ONNX int8 | Solo encoder visual, optimizado para Transformers.js |
| imageomics/bioclip (base) | no disponible | no aplica | MIT | safetensors/PyTorch | Pipeline CLIP completo (visión + texto) |
| CLIP ViT-B/16 (OpenAI) | ~86 M (visual) | no aplica | MIT | PyTorch/ONNX | Generalista, sin ajuste biológico |
| SigLIP (Google) | variable | no aplica | Apache 2.0 | PyTorch | Alternativa contrastiva visión-lenguaje, no específica de biodiversidad |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo incluye el encoder visual: no puede generar texto ni realizar zero-shot classification sin la torre textual o embeddings de texto precalculados.
- Es una exportación de terceros (TomHarteveld), no oficial del Imageomics Institute; puede haber diferencias de precisión respecto al modelo original en PyTorch.
- La cuantización int8 puede degradar ligeramente la calidad de los embeddings frente a fp32/fp16; no se han publicado métricas de esa pérdida.
- Sesgos: hereda los del dataset TreeOfLife-10M y de CLIP; puede tener cobertura desigual entre taxones y sesgos geográficos en las imágenes de entrenamiento.
- Riesgo de confusión entre especies visualmente similares; conviene usar umbrales de confianza y validación humana en aplicaciones críticas.
- Licencia MIT permite uso comercial, pero se debe citar BioCLIP (Stevens et al., CVPR 2024) según indica la model card.
- No hay información sobre idiomas, ya que el artefacto no procesa texto.
- Fecha de creación del repo (2026-12-03) y 0 descargas/likes: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TomHarteveld/bioclip-2-vision-onnx
- Modelo base BioCLIP: https://huggingface.co/imageomics/bioclip
- Paper BioCLIP (Stevens et al., CVPR 2024): no disponible en la información proporcionada
- Repositorio Transformers.js: no disponible en la información proporcionada
- App Animal Bucket List: no disponible en la información proporcionada
