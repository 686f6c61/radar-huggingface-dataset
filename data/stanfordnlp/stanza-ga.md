# stanfordnlp/stanza-ga

## Resumen

Stanza-ga es el paquete de modelos lingüísticos de Stanza para el irlandés (código ISO `ga`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades, con modelos de estado del arte para más de 70 idiomas. Este repositorio concreto contiene los pesos entrenados para el procesamiento del irlandés dentro del pipeline de Stanza, versión 1.16.0.

El modelo no es un modelo generativo de lenguaje, sino una batería de clasificadores de etiquetas (token classification) que realizan tareas de anotación lingüística: segmentación de frases y palabras, etiquetado POS, análisis morfológico, lematización, dependencias sintácticas y reconocimiento de entidades nombradas. Se distribuye como un paquete de la librería `stanza` y se carga a través de su API de Python, no mediante `transformers`.

Es relevante para investigadores y desarrolladores que necesiten procesar texto en irlandés con herramientas de PLN clásico (parseo de dependencias, NER, lematización) en pipelines de corpus, proyectos de documentación lingüística o aplicaciones de procesamiento de texto gaélico. El repositorio ocupa 3,8 GB, lo que refleja el conjunto completo de modelos neuronales empaquetados para las distintas tareas del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de token classification y dependency parsing (pipeline Stanza; detalles internos no disponibles en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos por la libreria stanza) |
| Idiomas soportados | irlandes (ga) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de la libreria stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline neuronal en la que cada etapa (tokenizacion, etiquetado POS, lematizacion, parseo de dependencias y NER) se resuelve con un modelo entrenado especificamente. Los modelos de Stanza se basan en redes recurrentes y capas de atencion sobre representaciones de palabras y caracteres, entrenadas sobre treebanks y corpus anotados. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado mas alla del entrenamiento estandar de las tareas.

La version empaquetada es la 1.16.0, etiquetada como `v1.16.0` en el repositorio. El contenido se genero automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Segmentacion de texto en frases y palabras (tokenizacion) para irlandes.
- Etiquetado de partes de la oracion (POS) y rasgos morfologicos.
- Lematizacion de formas verbales y nominales.
- Analisis de dependencias sintacticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER) en texto irlandes.
- Procesamiento por lotes de documentos mediante la API de Stanza.
- No soporta generacion de texto, razonamiento, codigo ni vision.
- No dispone de tool calling ni capacidades de agentes.
- Capacidad multilingue limitada al irlandes en este repositorio.

## Casos de uso

- Analisis de corpus en irlandes: procesar colecciones de textos (prensa, literatura, documentacion oficial) para obtener anotaciones POS, lemas y arboles de dependencias que alimenten estudios linguisticos o corpus anotados.
- Construccion de pipelines de NLP para gaélico: integrar la tokenizacion, el parseo y el NER en aplicaciones de busqueda, indexacion o extraccion de informacion sobre textos irlandeses.
- Documentacion y preservacion linguistica: generar anotaciones morfosintacticas de material en irlandes para diccionarios, gramaticas o proyectos de recursos linguisticos.
- Extraccion de entidades en textos administrativos o noticias irlandesas: identificar personas, organizaciones y lugares mediante el modulo NER del pipeline.
- Preprocesamiento para tareas posteriores: usar la lematizacion y el etiquetado POS como paso previo a clasificadores, sistemas de recuperacion de informacion o analisis de sentimiento en irlandes.
- Investigacion en linguistica computacional comparada: emplear el treebank y las anotaciones de Stanza para experimentos sobre lenguas celtas o para evaluar tecnicas de parseo en idiomas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los modelos de Stanza son ligeros en comparacion con LLM, pero el repositorio completo ocupa 3,8 GB en disco.
- GPU recomendadas: no se especifican; Stanza puede ejecutarse en CPU y en GPU consumer (GTX/RTX) sin requisitos especiales documentados.
- Cabe en GPU consumer: si, al tratarse de modelos de token classification y parsing de tamano moderado.
- Opciones de despliegue: libreria `stanza` (Python); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-ga | Irlandes | Tokenizacion, POS, lematizacion, dependencias, NER | Apache 2.0 | Hugging Face / stanza |
| spaCy (modelos ga) | Irlandes | POS, dependencias, NER (segun modelo) | MIT (libreria) | spaCy |
| UDPipe (modelos ga) | Irlandes | Tokenizacion, POS, dependencias | varía | LINDAT |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en irlandes; no procesa otros idiomas.
- No es un modelo generativo: no produce texto ni responde a instrucciones.
- Riesgo de errores en textos ruidosos, dominios muy especificos o variedades dialectales no cubiertas por el corpus de entrenamiento.
- La calidad del NER y del parseo depende de la cobertura del treebank de entrenamiento, que puede ser limitada para irlandes.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento subyacentes.
- El repositorio de 3,8 GB incluye todos los modelos del pipeline; el despliegue requiere gestionar ese tamano en disco.
- No se documentan sesgos especificos ni tecnicas de mitigacion en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ga
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
