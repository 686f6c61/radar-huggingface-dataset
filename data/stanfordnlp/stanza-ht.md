# stanfordnlp/stanza-ht

## Resumen

Stanza-ht es el paquete de modelos lingüísticos de Stanza (Stanford NLP) para el criollo haitiano (ht). Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, con modelos entrenados específicamente para cada idioma. En este repositorio se distribuye la versión 1.16.0 del modelo para haitiano, empaquetada para su uso con la librería `stanza`.

El modelo se publica bajo la tarea de `token-classification` y está orientado a pipelines de procesamiento del lenguaje natural sobre texto en haitiano, un idioma con recursos limitados en comparación con lenguas mayoritarias. Su relevancia radica en que ofrece una cadena de análisis lingüístico completa y reproducible para un idioma de bajos recursos, con licencia Apache 2.0 y un tamaño de repositorio de 0,9 GB, lo que facilita su integración en proyectos de investigación y aplicaciones multilingües.

No se dispone de información pública en la model card sobre arquitectura interna, número de parámetros ni longitud de contexto; el repositorio se describe únicamente como un paquete Stanza para haitiano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete Stanza; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | haitiano (ht) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio Stanza de 0,9 GB; la model card no especifica el formato de los ficheros) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura concreta del modelo (transformer, red recurrente, etc.), el número de parámetros ni el volumen o composición de los datos de entrenamiento. Lo que sí se indica es que forma parte de Stanza, una colección de herramientas de análisis lingüístico que cubre desde texto bruto hasta análisis sintáctico y reconocimiento de entidades, con modelos entrenados por idioma.

El repositorio corresponde a la versión 1.16.0 del modelo, etiquetada como `v1.16.0`, y fue generado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se documentan innovaciones técnicas específicas, procesos de RLHF/DPO ni detalles del dataset de entrenamiento en la información disponible.

## Capacidades

- Análisis lingüístico de texto en haitiano (ht) dentro del ecosistema Stanza.
- Tarea declarada de `token-classification`, orientada a etiquetado a nivel de token (por ejemplo, reconocimiento de entidades nombradas según el pipeline de Stanza).
- Integración con la librería `stanza` para construir pipelines de procesamiento lingüístico (tokenización, análisis morfosintáctico y sintáctico según los componentes disponibles del paquete).
- Soporte monolingüe para haitiano; no se documentan capacidades multilingües en este repositorio.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes en la información disponible.

## Casos de uso

- Procesamiento de corpus en haitiano: el modelo permite aplicar un pipeline Stanza a colecciones de texto en criollo haitiano para obtener anotaciones lingüísticas de forma reproducible, útil en investigación sobre lenguas de bajos recursos.
- Reconocimiento de entidades nombradas en textos haitianos: al estar etiquetado como `token-classification`, puede emplearse para extraer entidades en documentos y noticias en haitiano dentro de un pipeline Stanza.
- Normalización y preparación de datos para entrenamiento: sirve como paso previo de tokenización y análisis para construir datasets anotados en haitiano antes de entrenar otros modelos.
- Análisis de contenido en medios y redes sociales en haitiano: permite segmentar y anotar texto no estructurado para estudios sociolingüísticos o de monitorización de contenidos.
- Sistemas de búsqueda y recuperación de información en haitiano: las anotaciones lingüísticas facilitan la indexación y el procesamiento de consultas en ese idioma.
- Apoyo a traducción automática y sistemas multilingües: las anotaciones morfosintácticas del haitiano pueden alimentar pipelines de preprocesamiento o postprocesamiento en sistemas de traducción que incluyan este idioma.
- Docencia y evaluación lingüística: útil para proyectos académicos que requieran análisis automático de texto en haitiano con herramientas estándar de Stanza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 0,9 GB, por lo que el modelo es manejable en hardware modesto, aunque no se especifica el desglose por componente.
- GPU recomendadas: no disponible; al tratarse de un paquete Stanza de tamaño moderado, es razonable esperar ejecución en CPU y en GPU consumer, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: no disponible de forma explícita; el tamaño del repositorio (0,9 GB) sugiere que sí, sin cifras oficiales.
- Opciones de despliegue: la librería `stanza` (instalación vía pip y carga del paquete desde Hugging Face o desde los recursos de Stanza). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-ht | Haitiano (ht) | token-classification (pipeline Stanza) | Apache 2.0 | Hugging Face (repo Stanza) |
| Otros paquetes Stanza por idioma | Distintos idiomas | token-classification / pipeline Stanza | Apache 2.0 | Hugging Face (organización stanfordnlp) |
| Modelos NER multilingües (p. ej. spaCy o XLM-R) | Multilingüe | token-classification | Variable | Hugging Face / repositorios propios |

No se dispone de datos de rendimiento ni de parámetros para establecer una comparativa cuantitativa con alternativas concretas; la comparación se limita a la categoría y la licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser un modelo entrenado para un idioma de bajos recursos, la cobertura y calidad pueden variar según el dominio del texto.
- Riesgo de alucinación: no aplica de forma directa a una tarea de etiquetado, pero sí existe riesgo de errores de anotación en textos fuera de dominio.
- Limitación de idioma: el modelo está orientado exclusivamente al haitiano (ht); no se documenta soporte para otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones completas de la licencia.
- Caveats para producción: no se especifican requisitos de hardware, latencia ni formato de pesos; el repositorio se genera automáticamente y la versión está fijada a 1.16.0, por lo que cambios de versión pueden alterar el comportamiento.
- No se documentan procesos de evaluación ni métricas oficiales en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ht
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
