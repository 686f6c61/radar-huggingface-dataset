# stanfordnlp/stanza-cy

## Resumen

Stanza-cy es el paquete de modelos lingüísticos de Stanza para el galés (código ISO `cy`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas para el análisis lingüístico de texto en crudo que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, ofreciendo modelos de última generación para las lenguas que el usuario elija. Este repositorio concreto contiene los pesos y configuraciones necesarios para procesar galés dentro del ecosistema Stanza.

El modelo se publica bajo la etiqueta de pipeline `token-classification` y la librería `stanza`, aunque internamente agrupa varios componentes (tokenización, lematización, etiquetado POS, análisis de dependencias y NER) que Stanza carga de forma conjunta. La versión etiquetada en este repositorio es la v1.16.0. El tamaño del repositorio es de 4,4 GB, lo que refleja el conjunto completo de pesos y recursos lingüísticos para el galés.

Su relevancia es doble: por un lado, el galés es una lengua de recursos limitados y contar con un pipeline de análisis lingüístico completo y gratuito facilita tareas de investigación y conservación lingüística; por otro, la licencia Apache 2.0 permite su uso comercial sin restricciones adicionales. No se dispone de información sobre la arquitectura interna concreta ni sobre el número de parámetros en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline Stanza basado en redes neuronales; detalles no especificados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | galés (cy) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de la librería Stanza; tamaño del repo 4,4 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los componentes de Stanza para galés. Stanza es un pipeline que encadena varios modelos neuronales especializados: tokenización y segmentación de frases, lematización, etiquetado de partes de la oración, análisis de dependencias y reconocimiento de entidades nombradas. Cada uno de estos componentes se entrena de forma independiente sobre corpus anotados de la lengua correspondiente.

No se proporciona información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas en esta model card, que es una ficha generada automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. La versión del modelo es la 1.16.0.

## Capacidades

- Análisis lingüístico completo de texto en galés: tokenización, segmentación de frases y lematización.
- Etiquetado de partes de la oración (POS tagging) para galés.
- Análisis de dependencias sintácticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER) en galés.
- Integración con la librería Stanza para su uso programático en pipelines de NLP.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo thinking.
- Capacidad multilingüe limitada al galés en este repositorio concreto (Stanza ofrece modelos separados por lengua).

## Casos de uso

- Investigación lingüística sobre el galés: el pipeline permite anotar corpus en galés con POS, dependencias y lemas para estudios morfosintácticos y de variación.
- Construcción de treebanks y corpus anotados: los resultados del análisis de dependencias y POS pueden exportarse a formatos CoNLL para su uso en investigación y entrenamiento de otros modelos.
- Preprocesamiento para sistemas de NLP en galés: la tokenización y lematización sirven como paso previo para motores de búsqueda, sistemas de recuperación de información o clasificadores de texto en esta lengua.
- Extracción de entidades nombradas en documentos galeses: útil para sistemas de archivado, indexación de noticias o análisis de documentos administrativos en galés.
- Herramientas educativas y de aprendizaje de lengua: el etiquetado gramatical y el análisis sintáctico pueden alimentar aplicaciones de enseñanza del galés que muestren la estructura de las frases.
- Digitalización y conservación del patrimonio lingüístico: el pipeline facilita el procesamiento automático de textos históricos o literarios en galés para su análisis y catalogación.
- Integración en plataformas de análisis de texto multilingüe: al ser un componente de Stanza, puede combinarse con modelos de otras lenguas dentro de un mismo framework para proyectos que requieran procesar galés junto a otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (4,4 GB) incluye todos los componentes del pipeline, pero no se especifica la huella en memoria de cada uno.
- GPU recomendadas: no disponible. Al tratarse de modelos neuronales de tamaño moderado (pipeline de análisis lingüístico, no un LLM), es probable que funcione en GPU de gama media, pero no se confirma en la información disponible.
- ¿Cabe en GPU de consumo? No confirmado en la información proporcionada.
- Opciones de despliegue: la librería Stanza (Python) es la vía oficial de uso; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI para este repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo de pipeline | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| stanza-cy (este modelo) | Galés (cy) | token-classification / pipeline Stanza | Apache 2.0 | no disponible | Hugging Face (stanfordnlp) |
| spaCy modelos para galés | Galés | pipeline NLP | MIT (spaCy) | no disponible | No se confirma disponibilidad de modelo galés en spaCy |
| Stanza modelos para otras lenguas celtas (p. ej. ga, gd) | Irlandés, gaélico escocés | pipeline Stanza | Apache 2.0 | no disponible | Hugging Face (stanfordnlp) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparativa se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en galés; no procesa otros idiomas.
- No se documentan sesgos conocidos, pero al entrenarse sobre corpus anotados concretos puede heredar los sesgos de dichas fuentes (no especificadas).
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir anotaciones erróneas en textos fuera de dominio o con ortografía no estándar.
- No se especifican limitaciones de longitud de contexto ni de dominio; la model card no aporta detalles sobre el rendimiento en textos largos o dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las licencias de los corpus de entrenamiento subyacentes, que no se detallan.
- La model card es generada automáticamente y no incluye información sobre evaluación, limitaciones o caveats de producción.
- El repositorio tiene 4,4 GB, lo que puede suponer un coste de almacenamiento y descarga considerable para su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-cy
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
