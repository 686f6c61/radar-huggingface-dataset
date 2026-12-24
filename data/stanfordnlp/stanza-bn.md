# stanfordnlp/stanza-bn

## Resumen

Stanza para bengalí (`stanfordnlp/stanza-bn`) es el paquete de modelos lingüísticos que el proyecto Stanza, desarrollado por el Stanford NLP Group, publica para el procesamiento del bengalí (código ISO 639-1 `bn`). No es un modelo generativo, sino un conjunto de anotadores de análisis lingüístico que cubren desde la tokenización y el etiquetado morfosintáctico hasta la segmentación de frases y el reconocimiento de entidades nombradas. Se distribuye con la etiqueta `token-classification` y se consume a través de la librería Python `stanza`, que descarga los pesos automáticamente al pedir el idioma `bn`.

El repositorio corresponde a la versión de modelo 1.16.0, etiquetada como `v1.16.0`, y fue regenerado el 20 de diciembre de 2026 mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. Su tamaño es de aproximadamente 0,1 GB, lo que lo hace viable en CPU y en tarjetas gráficas de gama media para procesamiento por lotes.

Su relevancia práctica radica en que ofrece una cadena de análisis lingüístico completa para un idioma de bajos recursos como el bengalí bajo licencia Apache 2.0, lo que permite integrarlo en pipelines de NLP sin restricciones de uso comercial y con un coste de despliegue mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la model card; Stanza emplea habitualmente redes neuronales recurrentes y transformers según la tarea del pipeline |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bengalí (`bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de Stanza, gestionados y descargados por la librería `stanza` (versión reducida en el repo, ~0,1 GB) |

## Arquitectura y entrenamiento

La model card no publica detalles de arquitectura ni de datos de entrenamiento: se limita a indicar que Stanza es una colección de herramientas para el análisis lingüístico de múltiples idiomas, con soporte para tokenización, análisis sintáctico y reconocimiento de entidades desde texto en bruto. El paquete se expone como `library_name: stanza` y `pipeline: token-classification`, lo que indica que el artefacto cubre tareas de etiquetado de tokens dentro del pipeline de Stanza.

No hay en la información disponible datos sobre número de tokens de entrenamiento, composición del corpus, uso de RLHF/DPO ni innovaciones técnicas concretas. El versionado del modelo (1.16.0) y la regeneración automática mediante `hugging_stanza.py` indican que los pesos se mantienen sincronizados con las releases del proyecto principal, no que se documenten cambios arquitectónicos en esta ficha.

## Capacidades

- Análisis morfosintáctico del bengalí: etiquetado de partes de la oración (POS) y rasgos morfológicos (UFeat) a nivel de token.
- Segmentación y tokenización de texto bengalí en bruto.
- Reconocimiento de entidades nombradas (NER) dentro del pipeline `token-classification`.
- Análisis sintáctico de dependencias, como parte de la cadena de procesamiento de Stanza para el idioma.
- Anotación sobre texto no normalizado, apta para documentos reales del idioma.
- Ejecución tanto en CPU como en GPU mediante la librería `stanza`, con descarga automática de recursos.
- No dispone de generación de texto, razonamiento, tool calling, modo pensamiento ni capacidades multimodales (visión o audio).

## Casos de uso

- Extracción de entidades en prensa bengalí: se aplica NER y POS sobre artículos para construir índices de personas, organizaciones y lugares; el tamaño reducido del paquete permite procesar corpus completos en CPU.
- Normalización y tokenización de corpus para investigación: generación de anotaciones lingüísticas de referencia para estudios de lingüística computacional en bengalí.
- Enriquecimiento de índices de búsqueda: anotación de términos con lema, POS y entidades para mejorar la recuperación sobre documentos bengalíes.
- Análisis de dependencias para extracción de relaciones: la cadena de parsing permite identificar sujetos, objetos y modificadores en oraciones bengalíes.
- Procesamiento por lotes de archivística digital: tratamiento de colecciones de texto bengalí con un coste de infraestructura bajo y sin tarjetas de gama alta.
- Pipelines de anonimización: detección de nombres y organizaciones mediante NER para ofuscar datos personales en documentos.
- Investigación sobre idiomas de bajos recursos: línea base reproducible y con licencia permisiva para comparar técnicas en bengalí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repo de aproximadamente 0,1 GB: cabe ampliamente en memoria de CPU y en VRAM de cualquier GPU moderna.
- Inferencia en CPU viable para procesamiento por lotes; Stanza ofrece la opción `use_gpu` para acelerar cuando hay GPU.
- Compatible con GPUs de consumo (por ejemplo, series RTX 30xx y 40xx) y con GPUs de centro de datos como A100 o H100, aunque el paquete no las necesita para funcionar.
- Despliegue mediante la librería `stanza`, que gestiona la descarga de pesos; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lengu­aje generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-bn (este) | Bengalí (`bn`) | Análisis lingüístico y etiquetado de tokens | Apache 2.0 | Hugging Face y librería Stanza |
| Modelos de Stanza para otros idiomas (por ejemplo, `stanza-en`, `stanza-hi`) | Inglés, hindi y otros | Mismo pipeline de análisis | Apache 2.0 | Hugging Face y librería Stanza |
| Otros paquetes de NLP para bengalí (por ejemplo, pipelines de spaCy o NLTK) | Bengalí | Tokenización, POS, NER | Variable según el recurso | No disponible en la información proporcionada |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo en bengalí; el corpus de entrenamiento utilizó probablemente fuentes heterogéneas, lo que puede introducir sesgos propios del texto de origen.
- Al tratarse de un etiquetador supervisado, puede alucinar anotaciones (por ejemplo, entidades mal clasificadas) sobre dominios no representados en sus datos de entrenamiento.
- El soporte lingüístico se limita al bengalí y al conjunto de tareas que Stanza define para ese idioma; no es un modelo multilingüe.
- No se ha confirmado en la documentación disponible el número de tokens de contexto que procesa la cadena de anotación.
- Licencia Apache 2.0: permite uso comercial, redistribución y modificación con atribución y avisos, sin restricciones de uso por campo.
- Sin métricas publicadas de precisión, recall o F1: antes de llevarlo a producción conviene evaluarlo con un corpus anotado propio.
- La versión 1.16.0 fue regenerada automáticamente al actualizar Stanza; conviene fijar la versión del paquete `stanza` para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-bn
- Sitio de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos de Hugging Face: https://github.com/stanfordnlp/huggingface-models
