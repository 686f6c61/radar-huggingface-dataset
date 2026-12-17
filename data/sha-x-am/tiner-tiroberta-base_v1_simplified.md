# Sha-X-aM/TiNER-TiRoBERTa-base_v1_simplified

## Resumen

TiNER-TiRoBERTa-base_v1_simplified es un modelo de reconocimiento de entidades nombradas (NER) para tigriña, desarrollado por Sham Kidane y Fitsum Gaim y publicado bajo el identificador Sha-X-aM/TiNER-TiRoBERTa-base_v1_simplified. Se trata de un ajuste fino del encoder TiRoBERTa-base (familia RoBERTa adaptada al tigriña) con una cabeza lineal de clasificación de tokens, orientado a la tarea de token-classification. El modelo reconoce y clasifica varias clases de entidades en texto en tigriña, un idioma de bajos recursos, lo que lo convierte en una pieza relevante para el procesamiento del lenguaje natural en lenguas etíopes.

El modelo se apoya en el trabajo publicado en Language Resources and Evaluation (2025) sobre un sistema neuronal de NER en tigriña con un conjunto de datos a gran escala, lo que aporta contexto académico y un marco de evaluación documentado en el artículo asociado. La ficha del modelo en Hugging Face es todavía una plantilla sin completar en muchas secciones, por lo que numerosos detalles técnicos y de entrenamiento no están disponibles.

Su relevancia actual radica en cubrir una carencia clara: la práctica totalidad de los modelos NER de alto rendimiento se centra en inglés y en un puñado de idiomas mayoritarios, mientras que el tigriña cuenta con muy pocos recursos anotados y modelos disponibles. Este checkpoint ofrece una base reutilizable y con licencia permisiva para tareas de extracción de información en tigriña.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TiRoBERTa-base (RoBERTa, 12 capas, 768 de dimensión oculta, 12 cabezas de atención) con cabeza lineal de clasificación de tokens |
| Parametros totales | ~125M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tigriña (ti) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de TiRoBERTa-base, un encoder de tipo RoBERTa con 12 capas, 768 de dimensión oculta, 12 cabezas de atención y aproximadamente 125M de parámetros, adaptado al tigriña. Sobre este encoder se añade una cabeza lineal de clasificación de tokens con 25 etiquetas (esquema BIO más la etiqueta O), y el objetivo de entrenamiento es la entropía cruzada a nivel de token sobre las etiquetas de entidad. Las clases de entidad incluidas en las etiquetas del modelo son ART, B, CR, L, N, OR, P y MISC.

El ajuste fino se realizó en una única GPU NVIDIA GeForce RTX 4070 Laptop con 8 GB de VRAM, con un consumo aproximado de 0,25 horas (unos 15 minutos) y unas emisiones estimadas de 0,017 kg de CO2eq. El entorno de software fue Python 3.10, PyTorch 2.x, transformers, datasets, seqeval y accelerate. No se dispone de información sobre el número de tokens de entrenamiento, la composición del conjunto de datos, el uso de técnicas de optimización como DPO o RLHF (no aplicables en un encoder de clasificación) ni sobre hiperparámetros concretos como la tasa de aprendizaje o el número de épocas.

## Capacidades

- Reconocimiento de entidades nombradas en tigriña sobre texto plano, con 25 etiquetas BIO más O y clases como ART, B, CR, L, N, OR, P y MISC.
- Clasificación a nivel de token mediante una cabeza lineal sobre el encoder TiRoBERTa-base.
- Procesamiento de secuencias de hasta 512 tokens.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de soporte de tool calling, function calling ni capacidades de agente.
- No dispone de capacidades multimodales (visión, audio) ni de modo de razonamiento explícito.
- Capacidad multilingüe limitada al tigriña; no se documenta soporte para otros idiomas.

## Casos de uso

- Extracción de entidades en artículos periodísticos en tigriña: el modelo puede identificar personas, organizaciones y lugares en noticias, facilitando la indexación y búsqueda semántica de contenido informativo en tigriña.
- Anotación asistida de corpus: como primer paso de un flujo de anotación humana, el modelo preetiqueta entidades en documentos y reduce el esfuerzo de revisión manual en proyectos de creación de recursos para el tigriña.
- Procesamiento de documentos legales o administrativos: detección de nombres de partes, fechas y organizaciones en expedientes en tigriña, con la ventaja de una ventana de 512 tokens suficiente para párrafos y secciones.
- Enriquecimiento de bases de datos y catálogos: extracción de entidades de descripciones de productos o registros para poblar campos estructurados y mejorar la búsqueda facetada.
- Análisis de redes sociales y foros: identificación de entidades mencionadas en publicaciones en tigriña para monitorización de temas, marcas o figuras públicas.
- Integración en pipelines de búsqueda y recuperación de información: el modelo puede servir como componente de extracción en un sistema de preguntas y respuestas o de resumen extractivo sobre documentos en tigriña.
- Investigación lingüística y sociolingüística: análisis de la distribución de entidades en corpus en tigriña para estudiar patrones de mención de personas, lugares y organizaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara métricas de evaluación (F1, accuracy, precision y recall) pero no incluye valores numéricos ni tablas de resultados. Tampoco se dispone de comparaciones con modelos similares en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de ~125M de parámetros, la inferencia en precisión completa (fp32) requiere aproximadamente 0,5 GB de VRAM; en fp16 o bf16, alrededor de 0,25 GB, más el espacio para activaciones y el lote de entrada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; se ha entrenado en una RTX 4070 Laptop de 8 GB, y funciona sin problemas en GPUs de gama media como RTX 3060, RTX 4060 o T4.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: transformers (pipeline de token-classification), ONNX Runtime, y servidores de inferencia compatibles con modelos de transformers como TGI o vLLM (aunque para un encoder de este tamaño la ganancia de vLLM es limitada). No se documenta conversión a GGUF ni soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, TiNER-TiRoBERTa-base_v1_simplified se basa en TiRoBERTa-base (~125M de parámetros, contexto de 512 tokens, licencia apache-2.0) y comparte arquitectura con la familia RoBERTa-base, por lo que su huella de recursos es comparable a la de otros encoders BERT/RoBERTa de tamaño base. No se conocen en la información disponible otros modelos NER específicos para tigriña con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- La model card está mayoritariamente sin completar: faltan detalles de sesgos, riesgos, datos de entrenamiento y evaluación, lo que dificulta una validación rigurosa antes de usarlo en producción.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens, no genera texto, pero puede asignar etiquetas de entidad incorrectas o inventar límites de entidad en texto ambiguo o fuera de dominio.
- Limitación de idioma: el modelo está entrenado únicamente para tigriña; su uso en otros idiomas o en texto mezclado con inglés no está respaldado por datos.
- Limitación de contexto: la ventana de 512 tokens obliga a trocear documentos largos, lo que puede partir entidades en los límites de los fragmentos.
- Restricciones de licencia: la licencia apache-2.0 permite uso comercial y modificación, pero conviene conservar los avisos de atribución y revisar la licencia del modelo base TiRoBERTa-base.
- Caveat de producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo (5,0 GB) es desproporcionado para un modelo de ~125M de parámetros, lo que sugiere que puede contener artefactos adicionales; conviene inspeccionar los archivos antes de desplegarlo.
- No se documenta el esquema completo de las 25 etiquetas ni la definición de clases como ART, B, CR, L, N, OR, P y MISC, lo que exige consultar el artículo asociado para interpretar correctamente las salidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sha-X-aM/TiNER-TiRoBERTa-base_v1_simplified
- Modelo base: https://huggingface.co/fgaim/tiroberta-base
- Artículo: https://link.springer.com/article/10.1007/s10579-025-09825-4
- DOI del artículo: https://doi.org/10.1007/s10579-025-09825-4
- Calculadora de impacto de ML (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Plantilla de model card de Hugging Face: https://github.com/huggingface/huggingface_hub/blob/main/src/huggingface_hub/templates/modelcard_template.md?plain=1
