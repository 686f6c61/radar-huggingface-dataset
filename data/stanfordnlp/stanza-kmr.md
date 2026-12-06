# stanfordnlp/stanza-kmr

## Resumen

Stanza-kmr es el paquete de modelos lingüísticos de Stanza para el kurdo septentrional (kurmanji, código ISO 639-3 `kmr`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades, y este repositorio contiene los modelos entrenados específicamente para kurmanji dentro de ese ecosistema.

El modelo se publica como un pipeline de token-classification dentro de la librería Stanza y está pensado para su uso a través de la propia librería, no como un modelo de lenguaje generativo. No se trata de un LLM: no genera texto libre ni razona, sino que aplica una cadena de anotadores (segmentación de frases y palabras, lematización, etiquetado POS, análisis de dependencias y NER) sobre texto en kurdo septentrional.

Es relevante por su carácter de recurso de bajo nivel para una lengua de bajos recursos: permite incorporar kurmanji a pipelines de procesamiento lingüístico, extracción de información o construcción de corpus anotados con una licencia permisiva (Apache 2.0). El repositorio ocupa 3,3 GB y las descargas registradas son muy bajas (18), lo que refleja un uso de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos Stanza (redes neuronales para tokenizacion, POS, dependencias y NER); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en el formato propio de Stanza) |
| Idiomas soportados | kurdo septentrional (kmr) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato de modelos Stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni los datos de entrenamiento. Stanza es un toolkit de anotación lingüística que combina tokenización, etiquetado morfosintáctico, lematización, análisis de dependencias y reconocimiento de entidades mediante modelos neuronales entrenados por lengua; este repositorio corresponde al conjunto de modelos de kurmanji. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO (no procede en un modelo de este tipo).

La model card indica que el repositorio se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, con última actualización el 6 de diciembre de 2026. No se documentan innovaciones técnicas específicas para esta lengua.

## Capacidades

- Tokenización y segmentación de frases y palabras en kurdo septentrional.
- Etiquetado de partes de la oración (POS) y rasgos morfológicos.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según el pipeline de token-classification declarado.
- Integración con la librería Stanza para procesar texto en pipelines.
- No soporta generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No dispone de modo de razonamiento ni capacidades multimodales.
- Capacidad multilingüe limitada al kurdo septentrional.

## Casos de uso

- Anotación lingüística de corpus en kurmanji: aplicar el pipeline de Stanza para obtener POS, lemas y dependencias sobre textos recopilados, facilitando la creación de corpus anotados para investigación.
- Extracción de entidades en documentos en kurdo: usar el anotador NER para identificar nombres de personas, lugares y organizaciones en noticias o textos administrativos.
- Preprocesamiento para búsqueda y recuperación de información: tokenizar y lematizar texto en kurmanji antes de indexarlo, mejorando la coincidencia entre consultas y documentos.
- Análisis sintáctico para estudios lingüísticos: obtener árboles de dependencias sobre muestras de kurdo septentrional para análisis gramatical o dialectológico.
- Construcción de recursos para lenguas de bajos recursos: servir como base para entrenar o evaluar otros sistemas de PLN en kurmanji, dado que hay pocas herramientas disponibles para esta lengua.
- Normalización y limpieza de texto en pipelines de datos: segmentar frases y palabras en corpus multilingües donde el kurmanji aparece mezclado con otros idiomas.
- Enseñanza asistida de la lengua: generar anotaciones morfosintácticas que apoyen materiales didácticos o ejercicios de análisis gramatical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al no ser un LLM, los requisitos dependen del pipeline de Stanza y del tamaño del repositorio (3,3 GB), que puede cargarse en CPU.
- GPU recomendadas: no especificadas; Stanza puede ejecutarse en CPU y, opcionalmente, en GPU para acelerar el procesamiento por lotes.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: librería Stanza (Python), con descarga de modelos desde Hugging Face o desde los servidores de Stanford.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-kmr | Kurdo septentrional (kmr) | Pipeline linguistico completo (tokenizacion, POS, dependencias, NER) | Apache 2.0 | Hugging Face, libreria Stanza |
| Otros paquetes Stanza por lengua | Distintas lenguas | Mismo pipeline linguistico | Apache 2.0 | Hugging Face, libreria Stanza |
| Modelos NER multilingues genericos | Multiples lenguas | NER | Variable | Hugging Face |
| Modelos de lenguaje multilingues | Multiples lenguas | Generacion y tareas varias | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para esta lengua en la informacion disponible.

## Limitaciones y advertencias

- Cobertura limitada a una sola lengua (kurdo septentrional); no sirve para kurdo sorani ni para otras variedades sin modelos específicos.
- Al ser un modelo de anotación y no generativo, no puede producir texto, razonar ni responder preguntas.
- Riesgo de errores en la anotación sobre dominios o registros alejados del corpus de entrenamiento; la model card no documenta la composición del corpus.
- No se documentan sesgos específicos, pero al ser un recurso para una lengua de bajos recursos la cobertura léxica puede ser limitada.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base de Stanza y de los datos de entrenamiento originales.
- No se especifican requisitos de hardware ni límites de longitud de entrada; el rendimiento en textos muy largos dependerá de la implementación de Stanza.
- Repositorio de gran tamaño (3,3 GB) y muy pocas descargas, lo que puede implicar menor validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-kmr
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos: https://github.com/stanfordnlp/huggingface-models
