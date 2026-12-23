# stanfordnlp/stanza-kmr

## Resumen

Stanza-kmr es el paquete de modelos lingüísticos de Stanza para kurdo septentrional (kurmanji, código ISO 639-3 `kmr`), distribuido por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio contiene los modelos entrenados específicamente para el kurdo septentrional.

El repositorio se publica con la etiqueta `token-classification` y la librería `stanza`, e incluye los componentes necesarios para el pipeline de procesamiento lingüístico de este idioma (tokenización, etiquetado POS, lematización, análisis de dependencias y NER, según la configuración estándar de Stanza). La versión del modelo es la 1.16.0, etiquetada como `v1.16.0` en el repositorio.

Su relevancia radica en que el kurdo septentrional es un idioma con recursos NLP limitados; disponer de un pipeline completo y de código abierto (licencia Apache 2.0) facilita tareas de procesamiento lingüístico en este idioma sin necesidad de entrenar modelos desde cero. El tamaño del repositorio es de 3,8 GB, lo que refleja el conjunto de pesos de todos los componentes del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de modelos neuronales de Stanza; la model card no detalla arquitecturas por componente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kurdo septentrional (`kmr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos gestionados por la librería Stanza; el repo ocupa 3,8 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los componentes ni sobre el proceso de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO, etc.). Stanza, como framework, emplea modelos neuronales para cada etapa del pipeline lingüístico (tokenización, POS, lematización, dependencias y NER), pero la información disponible en este repositorio no especifica la arquitectura concreta de cada componente para el kurdo septentrional.

El repositorio se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la model card indica que fue actualizada el 20 de diciembre de 2026. No se dispone de más información sobre datos de entrenamiento ni innovaciones técnicas específicas.

## Capacidades

- Procesamiento lingüístico del kurdo septentrional (kurmanji) mediante el pipeline de Stanza.
- Tokenización y segmentación de texto en `kmr`.
- Etiquetado de partes de la oración (POS tagging) y análisis morfológico, según los componentes estándar de Stanza.
- Lematización y análisis de dependencias sintácticas, según la configuración del pipeline de Stanza para este idioma.
- Reconocimiento de entidades nombradas (NER), si el pipeline incluye el componente correspondiente para `kmr`.
- Integración con la librería Stanza para su uso en Python.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes.

## Casos de uso

- Análisis lingüístico de corpus en kurdo septentrional: el modelo permite tokenizar, etiquetar y analizar sintácticamente textos en `kmr`, útil para investigación lingüística y creación de corpus anotados.
- Extracción de entidades nombradas en documentos en kurdo: si el pipeline incluye NER, se puede usar para identificar personas, lugares y organizaciones en textos periodísticos o administrativos.
- Preprocesamiento para pipelines de NLP en kurdo: servir como etapa base de tokenización y POS tagging antes de tareas posteriores como clasificación de texto o búsqueda.
- Sistemas de búsqueda y recuperación de información en kurdo: el análisis morfológico y la lematización facilitan la normalización de consultas y documentos.
- Herramientas educativas y de aprendizaje de idiomas: el análisis gramatical automático puede apoyar aplicaciones de enseñanza del kurdo septentrional.
- Digitalización y estructuración de archivos en kurdo: el pipeline permite procesar documentos y extraer estructura lingüística para su indexación o análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,8 GB, pero no se especifica el desglose por componente ni los requisitos de memoria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería Stanza (Python) es la vía de uso documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia general, Stanza ofrece pipelines equivalentes para otros idiomas, pero no se incluyen datos comparativos de rendimiento en este repositorio.

| Modelo | Idiomas | Licencia | Contexto | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-kmr | kmr | Apache 2.0 | no disponible | no disponible | Hugging Face |
| Otros pipelines de Stanza | otros idiomas | Apache 2.0 | no disponible | no disponible | Hugging Face / GitHub |
| Alternativas para kurdo | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de sesgos para este modelo.
- Riesgo de alucinación: no aplica de forma directa al ser un pipeline de análisis lingüístico, pero no se documenta la precisión de los componentes.
- Limitación de idioma: el modelo está entrenado únicamente para kurdo septentrional (`kmr`); no se garantiza su funcionamiento en otros dialectos kurdos (sorani, kurmanji de otras variantes, etc.).
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- Caveat para producción: al no disponerse de benchmarks ni de detalles de arquitectura, se recomienda validar el rendimiento en el dominio concreto antes de desplegarlo en producción.
- El repositorio se genera automáticamente; la model card es escueta y no incluye información detallada sobre el entrenamiento ni la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-kmr
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
