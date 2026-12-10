# RhizomeResearch/siglip2-vitgiantopt16-256

## Resumen

`siglip2-vitgiantopt16-256` es una conversión no oficial de los pesos del codificador de imagen SigLIP 2 de Google, publicada por RhizomeResearch para su uso con Meristax, una biblioteca de modelos multimodales escrita en JAX y Equinox. El modelo original, `google/siglip2-giant-opt-patch16-256`, es un encoder visión-lenguaje de tipo ViT con pérdida sigmoidea, pensado para extracción de características visuales y alineamiento imagen-texto. Esta ficha describe la conversión a formato JAX/Equinox en safetensors, no un modelo nuevo entrenado desde cero.

SigLIP 2 amplía el preentrenamiento imagen-texto con pérdida sigmoidea de SigLIP incorporando objetivos de captioning, autodestilación y predicción enmascarada, lo que mejora la comprensión semántica, la localización y la calidad de las características densas. El checkpoint aquí publicado corresponde únicamente al encoder de imagen, con variante `vit`, parche de 16x16 y resolución de entrada de 256x256, y un total de 1.134.838.272 parámetros según los tensores safetensors.

La relevancia de esta ficha es acotada: se trata de una conversión técnica para el ecosistema JAX/Equinox de Meristax, con cero descargas y cero likes en el momento de la consulta, y sin benchmarks propios publicados. Su interés principal es permitir usar los pesos de SigLIP 2 giant en pipelines JAX sin depender de PyTorch, manteniendo la licencia Apache 2.0 del modelo upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT (Vision Transformer) de SigLIP 2, variante `vit` |
| Parametros totales | 1.134.838.272 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (encoder de imagen; resolución de entrada 256x256, parche 16x16) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (encoder de imagen; el modelo upstream SigLIP 2 es multilingüe, pero esta ficha no lo detalla) |
| Licencia | Apache 2.0 (heredada del upstream; no es la licencia de Meristax) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con parches de 16x16 sobre imágenes de 256x256, correspondiente al codificador de imagen de SigLIP 2 en tamaño "giant". SigLIP 2 parte del preentrenamiento imagen-texto con pérdida sigmoidea de SigLIP y añade objetivos de captioning, autodestilación y predicción enmascarada, orientados a mejorar la semántica, la localización y las características densas. Esta conversión no reentrena ni modifica los pesos: los traslada al layout de parámetros de Meristax (JAX/Equinox) y los almacena en safetensors.

La procedencia declarada es un archivo Equimo 0.2.3 del repositorio `poiretclement/equimo`, con SHA-256 `68f5b65142589ad07bcc476c847954a0cafdfc412c25a36f50d3345a5f595107`, convertido desde el checkpoint upstream `google/siglip2-giant-opt-patch16-256`. La carga en Meristax construye la arquitectura sin asignar pesos aleatorios y verifica cada fichero descargado contra su digest SHA-256. No se documentan en la información disponible detalles sobre el dataset de entrenamiento, número de tokens ni fases de RLHF/DPO, más allá de lo descrito en el paper de SigLIP 2.

## Capacidades

- Extracción de características visuales (image feature extraction), tarea declarada en el pipeline del repositorio.
- Codificador de imagen utilizable en pipelines visión-lenguaje que requieran embeddings visuales alineados con texto (el encoder de texto no forma parte de este repositorio).
- Características densas y localización, según las mejoras descritas en SigLIP 2.
- Uso en JAX/Equinox mediante Meristax, con carga desde `config.json` o constructor directo `siglip2_vitgiantopt16_256(pretrained=True)`.
- Procesamiento de un ejemplo no batcheado por llamada; el batching se realiza con `jax.vmap`.
- Carga con `dtype=` o `device=` para otra precisión o acelerador.
- Capacidades multilingües: no disponible en esta ficha (dependen del modelo upstream completo, no del encoder de imagen aislado).

## Casos de uso

- Búsqueda visual y recuperación imagen-texto: usar los embeddings del encoder para indexar imágenes y recuperarlas por similitud con embeddings de texto generados por el encoder de texto correspondiente de SigLIP 2.
- Clasificación de imágenes por zero-shot: comparar el embedding de la imagen con embeddings de descripciones textuales de clases, sin reentrenamiento.
- Moderación y filtrado de contenido visual: calcular embeddings de imágenes entrantes y compararlos contra prototipos de categorías no deseadas en un pipeline JAX.
- Deduplicación y clustering de imágenes: agrupar imágenes por similitud en el espacio de características para limpiar datasets de entrenamiento.
- Preprocesamiento para modelos generativos multimodal: servir como encoder visual congelado en arquitecturas de captioning o VQA implementadas en JAX.
- Investigación en JAX: reproducir o adaptar experimentos de SigLIP 2 sin salir del ecosistema JAX/Equinox, aprovechando la verificación SHA-256 de pesos.
- Extracción de características densas para segmentación o localización débilmente supervisada, apoyándose en las mejoras de SigLIP 2 en características densas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta conversión no incluye métricas propias ni comparaciones numéricas; cualquier cifra de rendimiento debería consultarse en el paper de SigLIP 2 y en la model card del modelo upstream `google/siglip2-giant-opt-patch16-256`.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 4,54 GB en safetensors; en fp32 la huella ronda los 4,5 GB y en bf16/fp16 se reduce a unos 2,3 GB, antes de activaciones.
- GPU recomendadas: A100, H100 o GPUs con al menos 8-16 GB de memoria para inferencia cómoda; el tamaño giant y la resolución 256x256 implican activaciones no triviales.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más (por ejemplo RTX 3060 12 GB, RTX 4070, RTX 4090), siempre que se use bf16/fp16 y batching moderado.
- Opciones de despliegue: Meristax sobre JAX/Equinox (soporte nativo de este repositorio); para otros runtimes habría que reconvertir los pesos, ya que el formato es específico de Meristax.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / parche | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitgiantopt16-256 (esta ficha) | 1.134.838.272 | 256 / 16 | safetensors JAX/Equinox | Apache 2.0 | Hugging Face, 0 descargas |
| google/siglip2-giant-opt-patch16-256 | no disponible en esta ficha | 256 / 16 | pesos originales (PyTorch/Flax) | Apache 2.0 | Hugging Face, modelo upstream |
| google/siglip2-base-patch16-256 | no disponible en esta ficha | 256 / 16 | pesos originales | Apache 2.0 | Hugging Face, versión base |

La comparación relevante es con el modelo upstream: mismos pesos y misma licencia, pero distinto layout y ecosistema (JAX/Equinox frente a PyTorch/Flax). Los datos de rendimiento comparado no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: no cuenta con el respaldo de los autores de SigLIP 2 y no debe presentarse como release oficial.
- Solo incluye el encoder de imagen; no incorpora el encoder de texto, por lo que no puede usarse por sí solo para tareas imagen-texto completas.
- Licencia Apache 2.0 heredada del upstream; los términos pueden cambiar en origen, por lo que conviene verificar la versión vigente antes de uso comercial. No aplica la licencia de Meristax.
- Sin benchmarks ni validación de rendimiento publicados para esta conversión; el comportamiento numérico frente al upstream no está documentado en la información disponible.
- Riesgo de sesgos y alucinaciones: no evaluado en esta ficha; al ser un encoder visual, el riesgo principal es de representaciones sesgadas heredadas del preentrenamiento, no de generación de texto.
- Idiomas soportados: no disponible; el encoder de imagen no procesa texto directamente.
- Ecosistema limitado: requiere Meristax/JAX/Equinox; no es directamente cargable en transformers, vLLM o llama.cpp sin reconversión.
- Repositorio con cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia de uso en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitgiantopt16-256
- Modelo upstream: https://huggingface.co/google/siglip2-giant-opt-patch16-256
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Big Vision (Google Research): https://github.com/google-research/big_vision
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
