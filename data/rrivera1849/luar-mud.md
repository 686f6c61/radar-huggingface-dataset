# rrivera1849/LUAR-MUD

## Resumen

LUAR-MUD es un modelo de representación de estilo de autor basado en LUAR (Learning Author Representations), desarrollado por Rafael Rivera Soto (usuario `rrivera1849`) y entrenado sobre el Reddit Million User Dataset (MUD). Su propósito no es generar texto, sino producir embeddings de 512 dimensiones que capturan la "huella estilística" de un autor a partir de un conjunto (episodio) de documentos escritos por esa persona. El modelo se usa para tareas de atribución de autoría (*authorship attribution*) y verificación de autoría (*authorship verification*), comparando la similitud coseno entre embeddings.

Arquitectura transformer con codificación jerárquica: procesa cada documento individualmente y luego agrega la información a nivel de episodio (conjunto de documentos del mismo autor) mediante mecanismos de atención. El checkpoint tiene aproximadamente 82,5 millones de parámetros y un tamaño de repositorio de 0,7 GB. Requiere código personalizado (`trust_remote_code=True`) y está fijado a una revisión concreta para reproducibilidad.

Es relevante ahora porque la atribución de autoría estilística tiene aplicaciones crecientes en detección de fraude académico, análisis forense digital, moderación de contenido y verificación de identidad textual, y este modelo ofrece una alternativa open source (Apache 2.0) entrenada a gran escala sobre datos reales de Reddit.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con codificación jerárquica a nivel de documento y episodio (LUAR) |
| Parámetros totales | 82.512.128 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens por documento (configurable en tokenización); episodio de múltiples documentos |
| Tipos de cuantización | No disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,7 GB) |

## Arquitectura y entrenamiento

LUAR es un modelo de representación de autor que opera en dos niveles jerárquicos. A nivel de documento, un encoder transformer procesa cada texto (hasta 512 tokens) y produce una representación. A nivel de episodio, un mecanismo de atención agrega las representaciones de los múltiples documentos de un mismo autor para producir un único vector de 512 dimensiones por episodio. El ejemplo de la model card muestra que, con `output_attentions=True`, se obtienen atenciones de forma `[48, 12, 32, 32]`, lo que indica 48 capas de atención y 12 cabezas en el mecanismo de agregación a nivel de episodio.

El entrenamiento se realizó sobre el Reddit Million User Dataset (MUD), un corpus de gran escala de usuarios de Reddit con múltiples publicaciones por autor. El objetivo de entrenamiento es aprender representaciones que agrupen textos del mismo autor y separen los de autores distintos. El modelo se publica con código personalizado que debe revisarse antes de habilitar `trust_remote_code`. No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO (no aplicables a un modelo de embeddings).

## Capacidades

- Generación de embeddings de estilo de autor: produce vectores de 512 dimensiones por episodio (conjunto de documentos de un autor).
- Atribución de autoría: identifica al autor más probable de un texto comparando embeddings.
- Verificación de autoría: determina si dos conjuntos de textos pertenecen al mismo autor mediante similitud coseno.
- Extracción de características (`feature-extraction`): pipeline oficial del modelo.
- Atención a nivel de episodio: expone las matrices de atención del mecanismo de agregación.
- Soporte multilingüe: no; entrenado y evaluado únicamente en inglés.
- Tool calling / function calling: no aplica (no es un modelo generativo).
- Capacidades de agente o razonamiento multi-paso: no aplica.
- Modo de pensamiento (*thinking*): no disponible.

## Casos de uso

- Detección de plagio y fraude académico: el modelo permite comparar el estilo de un ensayo sospechoso con el corpus de escritura previa de un estudiante, usando la similitud coseno entre embeddings de episodios para señalar posibles autorías no declaradas.
- Análisis forense digital: en investigaciones de amenazas o comunicaciones anónimas, se pueden agrupar mensajes de foros o correos por estilo para vincular identidades sin depender de metadatos.
- Moderación de contenido y detección de cuentas coordinadas: agrupar publicaciones de distintas cuentas que comparten un mismo estilo permite detectar granjas de bots o cuentas operadas por una misma persona.
- Verificación de autoría en periodismo y editorial: confirmar si un texto atribuido a un firmante mantiene su huella estilística habitual, útil en correcciones o auditorías editoriales.
- Análisis de corpus sociales y estudios de estilometría: investigadores pueden extraer embeddings de usuarios de Reddit o foros para estudiar variación estilística, evolución de la escritura o segmentación de comunidades.
- Sistemas de recomendación o personalización basados en estilo: usar el embedding de estilo como característica adicional para tareas de recuperación o ranking de contenido afín a un autor.
- Construcción de pipelines de atribución a escala: con el ejemplo por lotes de la model card, se pueden procesar miles de episodios en GPU para generar un índice de embeddings y realizar búsquedas por similitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (accuracy, F1, AUC) para atribución o verificación de autoría, ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,33 GB en fp32 solo para los pesos (82,5 M de parámetros); con activaciones y atención a nivel de episodio, el consumo real depende del tamaño de lote y del número de documentos por episodio. En la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090) es suficiente; también funciona en CPU para volúmenes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluidas las de gama de entrada.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere `torch`, `einops` y `transformers==4.57.6` según la model card). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un modelo de embeddings con código personalizado no son opciones estándar.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El ejemplo por lotes sugiere procesamiento en lotes de autores y múltiples documentos por autor, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LUAR-MUD | 82,5 M | 512 tokens/documento, episodios multi-documento | Embeddings de estilo de autor | Apache 2.0 | Hugging Face |
| LUAR (variantes) | No disponible | No disponible | Embeddings de estilo de autor | No disponible | Repositorio del autor |
| Modelos de atribución basados en stylometry clásica | No aplica | No aplica | Atribución de autoría | Variable | Bibliotecas de NLP |

No se dispone de datos comparativos de rendimiento ni de especificaciones detalladas de alternativas en la información proporcionada; la comparativa se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Entrenado únicamente en inglés: el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- La similitud coseno entre embeddings es una medida de similitud, no una probabilidad calibrada; no debe interpretarse como confianza directa en producción.
- Riesgo de sesgo hacia el dominio de Reddit: el modelo se entrenó sobre el Reddit Million User Dataset, por lo que su generalización a otros dominios (correos, artículos académicos, código) puede degradarse.
- Requiere `trust_remote_code=True`: es imprescindible revisar la revisión fijada (`e4f6f815a47bf32cf555229011387a3d467a4162`) antes de habilitarlo, ya que ejecuta código personalizado.
- Dependencia de versiones: la model card fija `transformers==4.57.6` y requiere `einops`; versiones distintas pueden romper la carga.
- Consistencia de episodios: el `episode_length` debe ser consistente dentro de un mismo lote, lo que limita la flexibilidad en pipelines heterogéneos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos/negativos en atribución, especialmente con textos cortos o estilos muy similares.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en producción.
- No es un modelo generativo: no debe usarse para completar texto, responder preguntas ni tareas de chat.

## Enlaces

- Hugging Face: https://huggingface.co/rrivera1849/LUAR-MUD
- Paper LUAR (EMNLP 2021): https://aclanthology.org/2021.emnlp-main.70.pdf
- Repositorio de entrenamiento y evaluación: https://github.com/llnl/luar
- Paper Reddit Million User Dataset (NAACL 2021): https://aclanthology.org/2021.naacl-main.415.pdf
- Página del autor con paper, recursos y BibTeX: https://rrivera1849.github.io/research/luar/
