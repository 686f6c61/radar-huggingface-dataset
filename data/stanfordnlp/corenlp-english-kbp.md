# stanfordnlp/corenlp-english-kbp

## Resumen

`stanfordnlp/corenlp-english-kbp` es el paquete de modelos de CoreNLP para la tarea de *knowledge base population* (KBP) en inglés, publicado por el Stanford NLP Group dentro de su proyecto CoreNLP. No se trata de un modelo generativo, sino de un conjunto de anotadores estadísticos y basados en reglas que CoreNLP utiliza para extraer relaciones, resolver correferencias y enlazar entidades, todo ello en el pipeline de anotación lingüística en Java.

El repositorio sirve como espejo de los modelos distribuidos con CoreNLP, empaquetados en formato propio de la librería (no safetensors ni GGUF). Su relevancia actual es limitada: es un artefacto de infraestructura para usuarios que ya ejecutan CoreNLP en producción, no un modelo de propósito general comparable a los LLM actuales. La información pública disponible es muy escasa: no se documentan arquitectura interna, número de parámetros ni resultados de benchmarks en la model card.

El repositorio ocupa 0,5 GB y tiene un uso muy bajo en Hugging Face (0 descargas, 2 likes en el momento de la consulta), lo que refleja que la mayor parte de la comunidad descarga CoreNLP desde la web oficial o Maven en lugar de desde este espejo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de anotadores CoreNLP en Java; no se especifica el tipo de modelo subyacente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato nativo de CoreNLP, sin cuantizacion documentada) |
| Idiomas soportados | inglés (en) |
| Licencia | GPL-2.0 |
| Formato de pesos | formato propio de CoreNLP (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo. CoreNLP es un framework de procesamiento del lenguaje natural en Java que agrupa múltiples anotadores (segmentación de tokens y oraciones, etiquetado POS, reconocimiento de entidades nombradas, valores numéricos y temporales, análisis de dependencias y constituyentes, correferencia, sentimiento, atribución de citas y relaciones). El paquete `english-kbp` corresponde específicamente a los modelos empleados en la tarea de *knowledge base population*, que en el ecosistema CoreNLP se asocia a la extracción de relaciones y al enlazado de entidades.

La model card tampoco detalla el corpus de entrenamiento, el número de tokens, ni si hubo ajuste con RLHF o DPO. El repositorio se genera automáticamente mediante el script `hugging_corenlp.py` del proyecto `stanfordnlp/huggingface-models`, lo que indica que es un espejo automatizado de los artefactos oficiales de CoreNLP y no un entrenamiento nuevo publicado en Hugging Face.

## Capacidades

- Anotación lingüística en inglés: límites de tokens y oraciones, POS, entidades nombradas, valores numéricos y temporales, análisis de dependencias y constituyentes, correferencia, sentimiento, atribución de citas y relaciones.
- Extracción de relaciones y enlazado de entidades en el contexto de *knowledge base population*.
- Procesamiento por lotes sobre texto en inglés mediante el pipeline de CoreNLP en Java.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de *tool calling*, agentes ni razonamiento multi-paso.
- Capacidades multilingües: no; el paquete está etiquetado únicamente para inglés.
- No hay modo *thinking* ni capacidades de visión o audio.

## Casos de uso

- Construcción de grafos de conocimiento: extraer relaciones entre entidades de un corpus en inglés y poblar una base de conocimiento estructurada con las anotaciones KBP de CoreNLP.
- Enlazado de entidades en pipelines de análisis documental: normalizar menciones de entidades a identificadores de una base de conocimiento dentro de un flujo de procesamiento en Java.
- Análisis de noticias y documentos legales: combinar extracción de relaciones, correferencia y atribución de citas para construir resúmenes estructurados de eventos.
- Procesamiento de informes corporativos: extraer relaciones entre personas, organizaciones y ubicaciones para alimentar sistemas de búsqueda semántica internos.
- Investigación en PNL: reproducir resultados sobre tareas de extracción de relaciones y KBP con un pipeline de referencia ampliamente citado.
- Integración en aplicaciones Java existentes: añadir anotación KBP a un backend que ya use CoreNLP sin introducir dependencias de Python ni modelos generativos.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas automáticas de relaciones y correferencia sobre grandes volúmenes de texto en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete ocupa 0,5 GB en disco y se ejecuta sobre CPU en la JVM de Java; no requiere GPU.
- GPU recomendadas: no aplica; CoreNLP funciona en CPU.
- Cabe en consumer GPU: sí, aunque no es necesario usar GPU.
- Opciones de despliegue: el servidor propio de CoreNLP (incluido en la distribución), integración como librería Java en aplicaciones propias, o uso a través de la API de CoreNLP. No es compatible con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de formato estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Categoría | Idiomas | Licencia | Disponibilidad | Contexto / parámetros |
|---|---|---|---|---|---|
| stanfordnlp/corenlp-english-kbp | Pipeline KBP de CoreNLP (Java) | Inglés | GPL-2.0 | Hugging Face, GitHub, web oficial | no disponible |
| spaCy (`en_core_web_trf` o similar) | Pipeline NER y dependencias | Inglés | MIT (código) / licencias por modelo | Python, Hugging Face | no disponible |
| Stanza (Stanford) | Pipeline de anotación en Python | Multilingüe | GPL-3.0 / Apache-2.0 según componente | GitHub, PyPI | no disponible |

La comparación es aproximada: se trata de frameworks de anotación completos y no de modelos individuales equivalentes. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: no se debe esperar un funcionamiento fiable en otros idiomas.
- Es un artefacto de infraestructura para CoreNLP, no un modelo independiente: requiere la librería Java y su pipeline para ejecutarse.
- No es un modelo generativo ni conversacional; no admite *prompt* libre ni herramientas.
- La licencia GPL-2.0 impone obligaciones copyleft: si se distribuye software que enlaza con este paquete, debe cumplirse la GPL, lo que puede afectar a productos propietarios.
- Riesgo de errores en la extracción de relaciones y correferencia, especialmente en dominios alejados de los corpus de entrenamiento.
- La información pública es muy limitada: no se documentan arquitectura, parámetros, contexto ni benchmarks, por lo que la evaluación debe hacerse empíricamente.
- El repositorio se actualiza automáticamente y puede cambiar sin notas de versión visibles en la model card.

## Enlaces

- [Hugging Face: stanfordnlp/corenlp-english-kbp](https://huggingface.co/stanfordnlp/corenlp-english-kbp)
- [Web oficial de CoreNLP](https://stanfordnlp.github.io/CoreNLP)
- [Repositorio GitHub de CoreNLP](https://github.com/stanfordnlp/CoreNLP)
- [Repositorio de generación de modelos para Hugging Face](https://github.com/stanfordnlp/huggingface-models)
