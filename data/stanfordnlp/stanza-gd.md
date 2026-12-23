# stanfordnlp/stanza-gd

## Resumen

Stanza-gd es el paquete de modelos de análisis lingüístico de Stanza para gaélico escocés (código ISO 639-1 `gd`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de procesamiento del lenguaje natural que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, con modelos entrenados específicamente para cada idioma. En este caso, el repositorio contiene el conjunto de modelos neuronales necesarios para procesar texto en gaélico escocés.

El repositorio se publica bajo la etiqueta `token-classification` en el pipeline de Hugging Face, pero en la práctica agrupa los componentes de la pipeline completa de Stanza para `gd`: tokenización, etiquetado de partes de la oración, lematización, análisis de dependencias y reconocimiento de entidades. La versión etiquetada es la 1.16.0 y el repositorio ocupa 3,2 GB, lo que refleja el conjunto completo de pesos y recursos lingüísticos empaquetados.

Es relevante para desarrolladores e investigadores que necesitan procesar gaélico escocés, un idioma de bajos recursos con pocas alternativas de código abierto con licencia permisiva (Apache 2.0). Stanza ofrece una pipeline unificada y mantenida activamente (última actualización en diciembre de 2026) que evita tener que ensamblar herramientas dispares para un idioma minoritario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de Stanza (tokenización, etiquetado y parsing basados en modelos neuronales; detalles concretos de capas no disponibles en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Gaélico escocés (`gd`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (repositorio de 3,2 GB; formatos concretos de fichero no disponibles) |

## Arquitectura y entrenamiento

Stanza emplea modelos neuronales para cada etapa de la pipeline lingüística: tokenización, etiquetado morfosintáctico (POS), lematización, análisis de dependencias y reconocimiento de entidades nombradas. La información proporcionada no detalla la arquitectura interna concreta (tipo de red, número de capas, dimensiones de embeddings) ni los datos de entrenamiento (corpus, número de tokens, composición del dataset) para el modelo de gaélico escocés.

El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la versión del modelo corresponde a la etiqueta v1.16.0. No se documenta en la información disponible si hubo ajuste fino con RLHF, DPO u otras técnicas de alineación, ni innovaciones técnicas específicas para este idioma.

## Capacidades

- Tokenización de texto en gaélico escocés.
- Etiquetado de partes de la oración (POS tagging) y rasgos morfológicos.
- Lematización.
- Análisis sintáctico de dependencias (dependency parsing).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en un único idioma: gaélico escocés (`gd`).
- Integración con la librería Stanza y su pipeline estándar.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes, ya que se trata de un modelo de análisis lingüístico y no de un modelo generativo.

## Casos de uso

- Análisis morfosintáctico de corpus en gaélico escocés: investigadores pueden procesar colecciones de textos históricos o contemporáneos para obtener etiquetas POS y lemas, facilitando estudios lingüísticos y lexicográficos.
- Construcción de diccionarios y recursos léxicos: la lematización y el etiquetado permiten extraer formas base y categorías gramaticales de manera automatizada a partir de textos digitalizados.
- Extracción de entidades en documentos gaélicos: el componente NER permite identificar nombres propios, organizaciones y lugares en textos administrativos, literarios o periodísticos.
- Preprocesamiento para pipelines de NLP en idiomas minoritarios: sirve como primera etapa para tareas posteriores (clasificación de texto, búsqueda semántica) sobre corpus en gaélico escocés.
- Análisis sintáctico para estudios de sintaxis comparativa: el parsing de dependencias permite obtener árboles sintácticos que se pueden comparar con los de otros idiomas celtas.
- Digitalización y catalogación de archivos: instituciones culturales pueden usar la pipeline para anotar automáticamente documentos en gaélico escocés y hacerlos más accesibles mediante búsqueda estructurada.
- Investigación en lingüística de bajos recursos: el modelo sirve como referencia y línea base para experimentos de transferencia entre idiomas celtas o de evaluación de técnicas de NLP en idiomas con pocos datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio completo ocupa 3,2 GB, por lo que el espacio en disco necesario es de al menos ese tamaño.
- GPU recomendadas: no disponible. Al tratarse de modelos neuronales de análisis lingüístico de tamaño moderado, es probable que funcionen en GPU de consumo, pero no se especifica en la información disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: librería Stanza (Python). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelos de análisis.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-gd | Gaélico escocés (`gd`) | Pipeline lingüística completa (tokenización, POS, lematización, parsing, NER) | Apache 2.0 | Hugging Face (stanza) |
| Otros modelos de Stanza para idiomas celtas (p. ej. `stanza-ga`, `stanza-cy`) | Irlandés, galés | Pipeline lingüística completa | Apache 2.0 | Hugging Face (stanza) |
| Modelos de spaCy para idiomas minoritarios | Variable | Pipeline lingüística parcial | MIT (código) / variable (pesos) | GitHub / Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La principal diferencia de Stanza frente a alternativas es la cobertura de la pipeline completa en un solo paquete y su licencia Apache 2.0 permisiva.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse sobre corpus limitados de gaélico escocés, es probable que refleje los sesgos de dichas fuentes.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero el etiquetado y el parsing pueden producir errores en textos con ortografía no estándar, dialectos o vocabulario fuera de dominio.
- Limitaciones de contexto o idioma: el modelo solo cubre gaélico escocés (`gd`); no procesa otros idiomas ni variantes dialectales no representadas en el entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: el repositorio pesa 3,2 GB, lo que implica requisitos de almacenamiento y tiempo de carga considerables; la información sobre latencia y throughput no está disponible, por lo que conviene medirla en el entorno de despliegue concreto.
- La model card indica que el repositorio se genera automáticamente; la documentación específica del modelo para `gd` es mínima.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-gd
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
