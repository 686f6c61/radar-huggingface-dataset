# stanfordnlp/stanza-th

## Resumen

Stanza-th es el paquete de modelos de análisis lingüístico de Stanza para el idioma tailandés (código `th`), desarrollado por el grupo Stanford NLP. Stanza es un conjunto de herramientas de procesamiento del lenguaje natural que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, distribuyendo modelos de última generación para múltiples idiomas.

Este repositorio concreto contiene los modelos entrenados para tailandés, etiquetados en Hugging Face como `token-classification` y con la librería `stanza`. El paquete incluye los componentes necesarios para la segmentación de palabras (especialmente relevante en tailandés, idioma sin espacios entre palabras), el etiquetado morfosintáctico (POS), el análisis de dependencias y el reconocimiento de entidades nombradas.

Es relevante porque el tailandés es un idioma con desafíos específicos de segmentación y recursos limitados en comparación con lenguas europeas. Stanza ofrece una solución integrada y mantenida activamente (versión 1.16.0 en este repositorio), con licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de modelos neuronales de Stanza; típicamente BiLSTM/transformer por componente) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandés (th) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de Stanza (PT); tamano del repo 6.1 GB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los componentes ni los datos de entrenamiento utilizados. Stanza, como framework, emplea redes neuronales (históricamente BiLSTM con embeddings de palabras y caracteres, y en versiones recientes componentes basados en transformers) para cada tarea lingüística: tokenización, POS tagging, lematización, análisis de dependencias y NER.

El repositorio corresponde a la versión 1.16.0 del modelo, etiquetada como `v1.16.0`, y fue preparado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se proporcionan detalles sobre el corpus de entrenamiento, el número de tokens ni si se aplicaron técnicas de ajuste fino específicas como RLHF o DPO, que no son habituales en este tipo de modelos de análisis lingüístico.

## Capacidades

- Tokenización y segmentación de palabras en tailandés (idioma sin delimitadores de palabra).
- Etiquetado morfosintáctico (POS tagging).
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER).
- Lematización (según los componentes incluidos en el paquete Stanza para tailandés).
- Procesamiento por lotes mediante la librería Stanza.
- Integración con el pipeline de Stanza para análisis lingüístico completo.
- No se documentan capacidades de generación de texto, tool calling ni agentes.

## Casos de uso

- Segmentación de texto tailandés en producción: el modelo resuelve la ausencia de espacios entre palabras en tailandés, paso previo imprescindible para cualquier tarea de búsqueda, indexación o análisis posterior.
- Análisis de opiniones y redes sociales: permite extraer entidades y estructura sintáctica de publicaciones en tailandés para sistemas de monitorización de marca o análisis de sentimiento a nivel de aspecto.
- Indexación y búsqueda semántica en corpus tailandeses: la tokenización y el POS tagging facilitan la construcción de índices y la normalización de consultas en motores de búsqueda.
- Extracción de información estructurada: el NER permite identificar personas, organizaciones y lugares en documentos tailandeses para pipelines de extracción de datos.
- Procesamiento de documentos legales o administrativos en tailandés: el análisis de dependencias ayuda a identificar relaciones entre entidades en contratos o expedientes.
- Investigación lingüística computacional: corpus anotados automáticamente con POS y dependencias para estudios sobre el tailandés.
- Preprocesamiento para modelos generativos: la segmentación y el etiquetado sirven como etapa previa para entrenar o evaluar modelos de lenguaje en tailandés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 6.1 GB, por lo que el almacenamiento necesario en disco es de al menos ese tamaño.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de los componentes cargados (tokenizador, POS, dependencias, NER) y del tamaño de lote.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU, aunque el procesamiento por lotes se acelera con GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; al ser modelos de análisis lingüístico de tamaño moderado por componente, es plausible su ejecución en GPU de consumo, pero no hay datos oficiales.
- Opciones de despliegue: librería Stanza (Python), con soporte para CPU y GPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-th (este modelo) | Tailandés | Tokenización, POS, dependencias, NER | Apache 2.0 | Hugging Face / Stanza |
| PyThaiNLP | Tailandés | Tokenización, POS, NER (varias herramientas) | Apache 2.0 / otras | GitHub / PyPI |
| Thai NLP (modelos específicos de terceros) | Tailandés | Variable | Variable | No disponible |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse con corpus tailandeses, puede reflejar sesgos de las fuentes utilizadas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el etiquetado y la segmentación pueden producir errores en texto ruidoso, dialectos o dominios especializados.
- Limitaciones de contexto o idioma: el modelo está especializado exclusivamente en tailandés; no cubre otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías.
- Caveats para producción: el paquete tiene 6.1 GB, lo que implica requisitos de almacenamiento y tiempo de carga; la versión del modelo (1.16.0) debe coincidir con la versión de la librería Stanza para evitar incompatibilidades; no se documentan métricas de precisión en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-th
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
