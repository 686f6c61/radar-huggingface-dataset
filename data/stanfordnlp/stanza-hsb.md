# stanfordnlp/stanza-hsb

## Resumen

Stanza-hsb es el paquete de modelos lingüísticos de la suite Stanza de la Universidad de Stanford para el alto sorbio (Upper Sorbian, código ISO `hsb`), una lengua eslava occidental minoritaria hablada en Sajonia (Alemania). El repositorio agrupa los modelos necesarios para el pipeline de análisis lingüístico completo de Stanza: tokenización, etiquetado POS y morfológico, lematización, análisis de dependencias y reconocimiento de entidades nombradas.

El modelo se distribuye como artefacto listo para usar con la librería `stanza` (versión 1.16.0), no como pesos de un transformer genérico. Su relevancia radica en que el alto sorbio cuenta con muy pocos recursos NLP de calidad; Stanza ofrece un pipeline entrenado específicamente para esta lengua, con licencia Apache 2.0 y uso libre tanto académico como comercial.

El repositorio ocupa aproximadamente 3,0 GB, lo que refleja que contiene múltiples componentes (varios modelos neuronales y recursos léxicos) empaquetados conjuntamente, no un único modelo de parámetros masivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenización, POS/morfología, lematización, dependencias y NER); arquitectura interna no detallada en la información disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento a nivel de oración) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Alto sorbio (`hsb`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto de Stanza (librería `stanza`); tamaño del repo 3,0 GB |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que encadena varios modelos neuronales para transformar texto crudo en análisis sintáctico y de entidades. Para el alto sorbio, el paquete `stanza-hsb` incluye los modelos correspondientes a cada etapa del pipeline (tokenización, etiquetado de categorías gramaticales y rasgos morfológicos, lematización, análisis de dependencias y reconocimiento de entidades nombradas). La información disponible no detalla la arquitectura interna concreta de cada componente (tipo de red, número de capas o dimensiones), ni los datos de entrenamiento, número de tokens, composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO.

El modelo se etiqueta como `token-classification` en Hugging Face y se consume a través de la librería `stanza`. La versión publicada es la 1.16.0 (tag `v1.16.0`), y la tarjeta indica que el repositorio se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Segmentación en tokens y en oraciones para texto en alto sorbio.
- Etiquetado de categorías gramaticales (POS) y rasgos morfológicos.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en alto sorbio (`hsb`).
- Integración con la API de Python de Stanza para construir pipelines personalizados.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Análisis lingüístico de corpus en alto sorbio: investigadores que trabajan con textos en esta lengua minoritaria pueden aplicar el pipeline completo de Stanza para obtener POS, lemas, dependencias y entidades sin entrenar modelos propios.
- Construcción de treebanks y recursos anotados: el análisis de dependencias y morfológico sirve como preanotación para revisión humana en proyectos de corpus anotados.
- Extracción de entidades en documentos en alto sorbio: el componente NER permite localizar personas, organizaciones y lugares en textos administrativos o periodísticos.
- Indexación y búsqueda léxica: la lematización y el etiquetado POS habilitan búsquedas normalizadas por lema y categoría gramatical en archivos digitales.
- Preservación y documentación lingüística: el pipeline facilita el procesamiento masivo de textos para estudios de frecuencia, morfología y sintaxis del alto sorbio.
- Integración en aplicaciones educativas: herramientas de aprendizaje de la lengua que necesiten análisis gramatical automático de frases introducidas por el usuario.
- Preprocesamiento para tareas posteriores de NLP: la salida tokenizada y lematizada puede alimentar clasificadores, sistemas de traducción o análisis estadístico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 3,0 GB en disco, pero el consumo en memoria durante la inferencia depende de los componentes cargados y no se detalla.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; por el tamaño del paquete y la naturaleza de los modelos de Stanza, es previsible que pueda ejecutarse en CPU y en GPU modestas, pero no hay datos confirmados en la información disponible.
- Opciones de despliegue: librería `stanza` (Python) como vía principal; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-hsb | Alto sorbio (`hsb`) | Pipeline lingüístico completo (tokenización, POS, lemas, dependencias, NER) | Apache 2.0 | Hugging Face / librería Stanza |
| Otros paquetes `stanza-*` de lenguas eslavas (p. ej. checo, polaco) | Otras lenguas eslavas | Pipeline lingüístico completo | Apache 2.0 | Hugging Face / librería Stanza |
| Modelos alternativos específicos para alto sorbio | Alto sorbio | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables alternativos para el alto sorbio con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Cobertura limitada a un único idioma: alto sorbio (`hsb`); no debe esperarse un rendimiento correcto en otras lenguas.
- Al ser una lengua de recursos escasos, la calidad de los modelos puede ser inferior a la de lenguas con corpus de entrenamiento masivos; no hay métricas publicadas en la información disponible que lo cuantifiquen.
- Riesgo de errores en la anotación morfológica y sintáctica en textos con ortografía no estándar, dialectalismos o dominios poco representados en el entrenamiento.
- Riesgo de alucinación en el componente NER: pueden aparecer entidades espurias o clasificaciones incorrectas; se recomienda validación humana en usos sensibles.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los recursos léxicos y corpus subyacentes que Stanza pueda incluir.
- El repositorio se actualiza automáticamente (última actualización indicada: 2026-12-20); fijar la versión (`v1.16.0`) para reproducibilidad en producción.
- No se documentan límites de longitud de contexto; el procesamiento es por oraciones y depende del pipeline de segmentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-hsb
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
