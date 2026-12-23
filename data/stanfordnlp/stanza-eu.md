# stanfordnlp/stanza-eu

## Resumen

Stanza para euskera (eu) es el paquete de modelos lingüísticos que el grupo Stanford NLP publica dentro del proyecto Stanza, una suite de procesamiento del lenguaje natural que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. El repositorio `stanfordnlp/stanza-eu` contiene los modelos entrenados específicamente para euskera, empaquetados con la librería `stanza` y etiquetados como `token-classification`.

El modelo resuelve el pipeline completo de análisis lingüístico para euskera: segmentación de frases y palabras, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas. Es relevante porque el euskera es una lengua de recursos limitados y con una morfología aglutinante muy compleja, y Stanza ofrece modelos entrenados sobre corpus anotados (Universal Dependencies, entre otros) con una interfaz homogénea respecto al resto de idiomas soportados.

La versión empaquetada en este repositorio es la 1.16.0 (tag `v1.16.0`), con licencia Apache 2.0 y un tamaño de repositorio de 4,6 GB, lo que refleja el conjunto de pesos de los distintos componentes del pipeline. La model card no detalla arquitectura, número de parámetros ni longitud de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de modelos neuronales de Stanza; la model card no especifica la arquitectura de cada componente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos del paquete Stanza (repositorio de 4,6 GB); la model card no detalla formatos como safetensors o GGUF |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los componentes de Stanza para euskera, ni sobre el número de tokens de entrenamiento, la composición del dataset o si se aplicaron técnicas de ajuste como RLHF o DPO. Stanza se describe en la propia card como una colección de herramientas para el análisis lingüístico, desde texto bruto hasta análisis sintáctico y reconocimiento de entidades, con modelos de última generación para cada idioma.

El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la versión corresponde a la 1.16.0 de Stanza. No se documentan innovaciones técnicas específicas para este paquete en la información disponible.

## Capacidades

- Tokenización y segmentación de frases y palabras en euskera.
- Lematización y etiquetado morfosintáctico (POS tagging).
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), coherente con la etiqueta `token-classification`.
- Procesamiento de texto en euskera exclusivamente (idioma declarado: `eu`).
- Integración con la librería `stanza` y su API de pipeline.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Análisis lingüístico de corpus en euskera: el pipeline de Stanza permite procesar textos en euskera y obtener tokenización, POS, lemas y dependencias para estudios lingüísticos o construcción de corpus anotados.
- Reconocimiento de entidades nombradas en documentos en euskera: útil para extraer nombres de personas, organizaciones y lugares en textos administrativos o periodísticos.
- Preprocesamiento para búsqueda y recuperación de información: la lematización y el etiquetado POS facilitan la normalización de consultas y documentos en euskera antes de indexarlos.
- Análisis sintáctico para sistemas de extracción de relaciones: las dependencias sintácticas permiten identificar sujetos, objetos y modificadores en frases en euskera.
- Enriquecimiento de datos para entrenamiento de otros modelos: el pipeline puede anotar automáticamente corpus en euskera para generar datos etiquetados.
- Integración en aplicaciones de procesamiento de lenguaje natural para euskera: al ser un paquete de la librería `stanza`, se puede invocar desde Python en pipelines de análisis textual.
- Análisis de opiniones o reseñas en euskera: la combinación de POS y NER ayuda a estructurar el contenido de textos breves antes de un análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 4,6 GB en disco, pero no se detalla el consumo en memoria de cada componente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería `stanza` (Python) es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stanfordnlp/stanza-eu | Euskera (eu) | Pipeline lingüístico (tokenización, POS, dependencias, NER) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y declarado exclusivamente para euskera; no debe esperarse un rendimiento adecuado en otros idiomas.
- La model card no documenta sesgos conocidos ni tasas de error; no hay información sobre riesgos de alucinación, aunque al ser un modelo de etiquetado y análisis (no generativo) el riesgo de alucinación es distinto al de un modelo de lenguaje.
- No se especifican limitaciones de longitud de contexto; el comportamiento con textos muy largos no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento subyacentes, que no se detallan en la información disponible.
- El repositorio se actualiza automáticamente; la versión 1.16.0 corresponde al tag indicado, y cambios futuros pueden alterar el comportamiento del pipeline.
- No se documentan requisitos de hardware ni latencias, por lo que el dimensionamiento en producción debe validarse empíricamente.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-eu
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
