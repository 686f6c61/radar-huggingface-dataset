# stanfordnlp/stanza-orv

## Resumen

Stanza-orv es el paquete de modelos lingüísticos de Stanza para el antiguo eslavo oriental (código ISO 639-3 `orv`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio contiene los modelos entrenados específicamente para el antiguo eslavo oriental.

El modelo se distribuye como un pipeline de etiquetado de tokens (`token-classification`) dentro de la librería Stanza, en su versión 1.16.0. No es un modelo generativo ni un LLM: se trata de un conjunto de modelos supervisados (tokenización, lematización, etiquetado POS, análisis de dependencias y NER, según el pipeline estándar de Stanza) orientados al procesamiento de textos históricos en antiguo eslavo oriental.

Su relevancia radica en que el antiguo eslavo oriental es una lengua histórica con recursos escasos, y Stanza ofrece una vía estandarizada y reproducible (licencia Apache 2.0) para digitalizar, anotar y analizar corpus medievales eslavos dentro de un ecosistema ampliamente usado en humanidades digitales y lingüística computacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos Stanza (tokenización, etiquetado y análisis sintáctico; arquitectura neuronal no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por frase/oración, típico de Stanza) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Antiguo eslavo oriental (`orv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (repositorio de 4,4 GB; formato específico de la librería Stanza) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni los datos de entrenamiento. Stanza emplea en su pipeline estándar modelos neuronales (redes recurrentes/BiLSTM con embeddings contextuales en versiones recientes) para tokenización, lematización, etiquetado de partes de la oración, análisis de dependencias y reconocimiento de entidades nombradas. Este repositorio corresponde a la versión 1.16.0 del paquete para `orv` y fue generado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus, el uso de técnicas de ajuste (RLHF/DPO no aplican a este tipo de modelo) ni innovaciones técnicas específicas para esta lengua. El tamaño del repositorio (4,4 GB) sugiere la inclusión de múltiples componentes del pipeline y sus vocabularios/embeddings.

## Capacidades

- Tokenización de texto en antiguo eslavo oriental.
- Análisis morfológico y etiquetado de partes de la oración (POS tagging).
- Lematización.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER), según el pipeline estándar de Stanza.
- Procesamiento por oraciones dentro de un pipeline configurable de Stanza.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de tool calling, modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Anotación de corpus medievales eslavos: el pipeline permite procesar transcripciones de manuscritos en antiguo eslavo oriental y obtener automáticamente tokenización, POS, lemas y dependencias para construir corpus anotados reutilizables en investigación filológica.
- Humanidades digitales y edición crítica: integrado en flujos de trabajo de edición digital, permite enriquecer textos medievales con anotación lingüística estructurada para búsquedas y análisis posteriores.
- Lingüística histórica cuantitativa: los resultados de POS y dependencias permiten estudiar cambios morfosintácticos en el antiguo eslavo oriental a lo largo del tiempo mediante consultas sobre corpus anotados.
- Extracción de entidades en textos históricos: el componente NER facilita identificar nombres de personas, lugares y organizaciones en documentos medievales para indexación y bases de datos prosopográficas.
- Enseñanza e investigación universitaria: sirve como herramienta de apoyo en cursos de eslavística para analizar textos antiguos con anotación automática reproducible.
- Construcción de datasets para entrenar otros modelos: las anotaciones generadas pueden usarse como datos de partida o de evaluación para modelos de procesamiento de lenguas históricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 4,4 GB en disco, pero el consumo en memoria depende de los componentes cargados del pipeline.
- GPU recomendadas: no disponible; Stanza puede ejecutarse tanto en CPU como en GPU.
- Cabe en GPU de consumo: previsiblemente sí en GPUs de consumo actuales, aunque no hay datos oficiales de consumo de VRAM para este paquete concreto.
- Opciones de despliegue: librería Stanza (Python), con ejecución en CPU o GPU; no está pensado para servidores de inferencia tipo vLLM, TGI o llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-orv | Antiguo eslavo oriental (`orv`) | Pipeline lingüístico (token-classification) | Apache 2.0 | Hugging Face / Stanza |
| Otros paquetes Stanza para lenguas eslavas históricas o modernas | Distintas lenguas eslavas | Pipeline lingüístico Stanza | Apache 2.0 | Hugging Face / Stanza |
| Modelos específicos de filología eslava (p. ej., herramientas de corpus como TOROT) | Antiguo eslavo oriental | Anotación de corpus | Variable | No disponible como modelo descargable comparable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Lengua de cobertura muy restringida: solo antiguo eslavo oriental (`orv`); no debe usarse con eslavo moderno ni con otras lenguas sin el paquete correspondiente.
- Al tratarse de un modelo entrenado sobre corpus históricos, previsiblemente presenta sesgos derivados de la selección de textos y de la variación ortográfica de los manuscritos.
- Riesgo de errores de anotación en textos con ortografía no estandarizada, abreviaturas o grafías arcaicas.
- No es un modelo generativo: no debe emplearse para generación de texto, resumen ni tareas conversacionales.
- La model card no documenta el corpus de entrenamiento ni métricas de evaluación, lo que dificulta estimar su fiabilidad en producción.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero conviene revisar las condiciones del corpus subyacente si se redistribuyen datos derivados.
- El repositorio se actualiza automáticamente (última actualización 2026-12-20), por lo que la versión de los modelos puede cambiar entre descargas.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-orv
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
