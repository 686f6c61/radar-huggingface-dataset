# stanfordnlp/stanza-ja

## Resumen

Stanza-ja es el paquete de modelos de procesamiento lingüístico para japonés del proyecto Stanza, desarrollado por el Stanford NLP Group. No se trata de un modelo generativo único, sino de una colección de modelos especializados que cubren la cadena completa de análisis lingüístico: tokenización (segmentación de palabras), etiquetado morfosintáctico (POS), lematización, análisis de dependencias sintácticas y reconocimiento de entidades nombradas (NER). El repositorio se distribuye bajo licencia Apache 2.0 y está integrado en la librería Python `stanza`.

El modelo resuelve el problema del análisis lingüístico automático del japonés, una lengua sin separación explícita entre palabras y con un sistema de escritura mixto (kanji, hiragana, katakana). Stanza proporciona una pipeline unificada que va del texto crudo al análisis sintáctico y la extracción de entidades, con modelos entrenados sobre corpus anotados como Universal Dependencies y OntoNotes. Es relevante para investigadores y desarrolladores que necesitan procesamiento de lenguaje natural (PLN) estructurado en japonés, no generación de texto.

El paquete ocupa 25,4 GB en el repositorio de Hugging Face, lo que refleja que contiene múltiples modelos (tokenizador, tagger, lematizador, parser y NER) con sus pesos completos. La arquitectura subyacente de cada componente es una red neuronal recurrente (BiLSTM) con capas de atención y embeddings contextuales, según la implementación estándar de Stanza. La longitud de contexto efectiva depende de la configuración de la pipeline, no de un límite fijo publicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BiLSTM con embeddings contextuales (componentes: tokenizador, POS tagger, lematizador, dependency parser, NER) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende de la pipeline; procesa oraciones completas) |
| Tipos de cuantizacion | no disponible (pesos completos en el repositorio; no se ofrecen variantes cuantizadas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos PyTorch dentro de la librería `stanza`; el repositorio de 25,4 GB contiene los artefactos del modelo) |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de red neuronal recurrente bidireccional (BiLSTM) sobre embeddings de palabras y caracteres, con capas de atención para el análisis de dependencias. Cada componente de la pipeline (tokenización, POS, lematización, parsing y NER) se entrena de forma independiente sobre corpus anotados. Para el japonés, los datos de entrenamiento provienen de Universal Dependencies (para sintaxis y POS) y de corpus de entidades como OntoNotes o Wikipedia para NER. La model card no detalla el número exacto de tokens de entrenamiento ni la composición exacta del dataset.

La innovación principal de Stanza es la unificación de todos los componentes en una pipeline coherente con una API común, y el uso de embeddings contextuales que mejoran la precisión en lenguas morfológicamente ricas. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, ya que no es un modelo generativo. El repositorio se actualiza periódicamente mediante un script automatizado (`hugging_stanza.py`), lo que indica mantenimiento continuo del paquete.

## Capacidades

- Tokenización y segmentación de palabras en japonés, incluyendo texto sin espacios.
- Etiquetado morfosintáctico (POS) con etiquetas Universal Dependencies.
- Lematización de formas verbales y adjetivales.
- Análisis de dependencias sintácticas (dependency parsing) para obtener la estructura de la oración.
- Reconocimiento de entidades nombradas (NER) en japonés.
- Procesamiento de texto crudo a análisis estructurado en una sola pipeline.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al japonés en este paquete (el proyecto Stanza cubre más de 70 idiomas con paquetes separados).

## Casos de uso

- Análisis de opiniones en japonés: extraer entidades (productos, marcas, personas) y sus relaciones sintácticas en reseñas para alimentar un sistema de análisis de sentimiento basado en reglas o en un modelo posterior. La pipeline NER y el parser permiten identificar sujetos y objetos de cada opinión.
- Indexación y búsqueda semántica en corpus japoneses: la lematización y el POS tagging permiten normalizar términos y construir índices invertidos más precisos que la tokenización por caracteres, mejorando la recuperación de información en buscadores internos.
- Extracción de información estructurada de documentos: procesar contratos, informes o artículos en japonés para extraer nombres de personas, organizaciones y lugares mediante NER, y volcar los resultados a una base de datos.
- Preprocesamiento para modelos generativos: usar la tokenización y el análisis sintáctico de Stanza como paso previo para alimentar modelos de resumen o traducción, proporcionando segmentación y estructura gramatical que mejoren la calidad de las entradas.
- Investigación lingüística computacional: analizar corpus de japonés para estudiar patrones sintácticos, frecuencias de POS o estructuras de dependencias en estudios académicos, gracias a la salida estándar en formato CoNLL-U.
- Construcción de árboles de dependencias para sistemas de pregunta-respuesta: el parser de dependencias permite identificar la estructura sujeto-predicado-objeto en preguntas y respuestas, útil en sistemas de QA extractivo sobre documentos japoneses.
- Anonimización de textos: detectar entidades nombradas (nombres de personas, organizaciones) para sustituirlas o enmascararlas en corpus que deban compartirse con fines de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio de 25,4 GB incluye todos los componentes; en memoria, cada componente se carga por separado y el consumo típico de Stanza para una pipeline completa en CPU es de varios GB de RAM, no de VRAM.
- GPU recomendadas: no se especifican. Stanza puede ejecutarse en CPU y en GPU (CUDA) sin requisitos mínimos publicados. Para procesamiento por lotes a gran escala se recomienda una GPU con al menos 8 GB de VRAM (por ejemplo, RTX 3070/4070 o superiores), aunque no hay cifras oficiales.
- ¿Cabe en consumer GPU? Sí, la pipeline completa de Stanza para un idioma cabe en GPUs de consumo medio, ya que los modelos son de tamaño moderado comparados con LLMs. No se dispone de cifras exactas de VRAM.
- Opciones de despliegue: la librería `stanza` (Python) es el método oficial. No se ofrecen integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. Se puede servir mediante una API REST propia envolviendo la librería.
- Latencia y throughput estimados: no disponibles. Dependen del hardware y del tamaño del lote; en CPU, el procesamiento es secuencial y más lento que en GPU.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stanza-ja | Pipeline PLN (tokenización, POS, parsing, NER) | Japonés | Oración completa (sin límite fijo publicado) | Apache 2.0 | Hugging Face, GitHub |
| GiNZA (spaCy + Sudachi) | Pipeline PLN para japonés | Japonés | Oración completa | MIT | GitHub, PyPI |
| MeCab + UniDic | Tokenizador y POS para japonés | Japonés | Oración completa | BSD / licencias varias | GitHub, gestores de paquetes |
| spaCy (modelos japoneses) | Pipeline PLN | Japonés (entre otros) | Oración completa | MIT | GitHub, PyPI |

No se dispone de datos de rendimiento comparativo en la información proporcionada. La comparativa se limita a características estructurales y de licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Al entrenarse sobre corpus anotados, puede heredar sesgos de los datos de origen (por ejemplo, sobrerrepresentación de ciertos dominios como noticias o Wikipedia).
- Riesgo de alucinación: no aplica en el sentido generativo, pero el NER y el parser pueden producir etiquetas incorrectas en textos ruidosos, dominios muy específicos o lenguaje coloquial no representado en el entrenamiento.
- Limitaciones de contexto o idioma: el modelo está especializado exclusivamente en japonés. No procesa otros idiomas. La longitud de contexto no está publicada; el procesamiento se realiza oración por oración, por lo que documentos largos deben segmentarse previamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, siempre que se incluya el aviso de licencia y se atribuya al Stanford NLP Group. No hay restricciones adicionales conocidas.
- Caveats para producción: el repositorio de 25,4 GB puede implicar tiempos de descarga y almacenamiento considerables. La pipeline requiere la librería `stanza` y sus dependencias (PyTorch, etc.). No se ofrecen garantías de precisión en dominios especializados (medicina, legal) sin un ajuste fino adicional. La actualización del repositorio es automática, lo que puede introducir cambios sin aviso en los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-ja
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
- Paper de Stanza (ACL 2020): https://aclanthology.org/2020.acl-demos.14/
