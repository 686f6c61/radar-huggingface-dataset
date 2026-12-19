# sixmonth-ai/sixmonth-redact

## Resumen

sixmonth-redact es un modelo de etiquetado de tokens (token classification) de 5,8 millones de parámetros desarrollado por sixmonth-ai para eliminar identificadores de pacientes (PHI, Protected Health Information) de notas clínicas y dentales. Su objetivo es doble: cumplir con los identificadores del estándar HIPAA Safe Harbor y preservar el contenido clínico útil, de modo que las notas puedan compartirse o procesarse sin exponer datos personales. Es relevante porque demuestra que una tarea de privacidad sensible puede resolverse con un modelo muy pequeño que corre en CPU, sin GPU y sin conexión a internet, con un coste de unos 0,2 segundos por nota.

El modelo se distribuye como un release beta bajo licencia GPL-3.0, con pesos en safetensors y soporte para transformers mediante código remoto. Está entrenado para inglés, francés y árabe libanés escrito en caracteres latinos (arabizi), e incluye cobertura específica de notas dentales. La versión 1.1 corrige la debilidad principal de la 1.0: nombres escritos en formatos poco habituales (iniciales, mayúsculas, minúsculas, orden apellido-nombre).

La propuesta encaja en el creciente interés por modelos pequeños, desplegables localmente y orientados a tareas concretas, frente a la tendencia de usar modelos generalistas de cientos de millones de parámetros para tareas de extracción o anonimización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de token classification basado en transformers, con código personalizado) |
| Parámetros totales | 5.825.034 (5,8 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el modelo está pensado para ejecutarse en CPU en precisión estándar) |
| Idiomas soportados | Inglés, francés y árabe libanés en caracteres latinos (arabizi) |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification (feature-extraction en los tags) |
| Librería | transformers |
| Tamaño del repositorio | 0,0 GB (según metadatos del Hub) |
| Descargas | 1.166 |
| Likes | 1 |
| Fecha de creación | 2026-11-11 |
| Última actualización | 2026-12-18 |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna (tipo de transformer, número de capas, dimensión oculta, mecanismo de atención) ni sobre el proceso de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La model card únicamente indica que se trata de un modelo de token classification de 5,8 M de parámetros, que se carga con `AutoModel.from_pretrained` y `trust_remote_code=True`, y que expone métodos propios como `redact`, `spans` y opciones `typed` y `keep_dates`.

La innovación destacable no es arquitectónica sino de producto: el modelo está diseñado para ejecutarse exclusivamente en CPU, con un tiempo de inferencia de aproximadamente 0,2 segundos por nota, y funciona sin conexión. La versión 1.1 se centró en mejorar la detección de nombres en formatos poco frecuentes, y la model card documenta mejoras sustanciales en categorías como "Surname, initial" (del 15,4 % al 97,4 % en Nemotron-PII) o "Lower case with initial" (del 4,8 % al 100 %). También se documenta el rendimiento con erratas de teclado, texto en minúsculas y acentos ausentes.

## Capacidades

- Eliminación de identificadores PHI según HIPAA Safe Harbor en seis etiquetas: NAME, DATE, CONTACT, ID, LOCATION y AGE.
- Preservación del contenido clínico: nombres de fármacos, dosis, números de diente, valores de laboratorio, códigos y epónimos no se redactan.
- Reglas específicas por etiqueta: se eliminan fechas excepto años aislados, edades mayores de 89 años, lugares más pequeños que un estado, y números de registro, plan, cuenta, licencia, matrícula y serie.
- Modo `typed=True` para sustituir por etiquetas de tipo (`[NAME]`, `[DATE]`, etc.) en lugar de `[REDACTED]`, con la advertencia de que el tipo es aproximado.
- Modo `keep_dates=True` para conservar fechas (no conforme con Safe Harbor).
- Método `spans(text)` que devuelve tuplas `(start, end, label)` para integración en pipelines propios.
- Interfaz de línea de comandos (`scrub.py`) con opciones `--typed`, `--keep-dates`, `--spans` y entrada por stdin.
- Soporte multilingüe: inglés, francés y árabe libanés en caracteres latinos (arabizi).
- Cobertura específica de notas clínicas y dentales.
- Ejecución en CPU sin GPU y sin conexión a internet.
- No se documenta soporte de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Anonimización previa al almacenamiento de notas clínicas: el modelo se integra en el pipeline de ingesta para redactar identificadores antes de guardar o enviar notas a sistemas secundarios, con la ventaja de que corre en CPU y no requiere enviar datos a servicios externos.
- Cumplimiento HIPAA en investigación: para compartir conjuntos de notas clínicas o dentales con terceros o con fines de investigación, el modelo aplica las reglas de Safe Harbor y permite conservar el contenido clínico necesario para el análisis.
- Procesamiento de notas dentales: la cobertura explícita de notas dentales y la preservación de números de diente, dosis y códigos lo hacen adecuado para consultas odontológicas donde la redacción genérica destruiría información clínica.
- Despliegue en entornos con requisitos de privacidad estrictos: al funcionar offline y en CPU, puede ejecutarse en equipos de consulta o servidores sin GPU y sin conexión, reduciendo la superficie de exposición de datos.
- Preprocesado para modelos de lenguaje clínicos: se usa como paso previo de redacción antes de pasar notas a un LLM o a un sistema de resumen, de modo que el modelo posterior nunca vea identificadores directos.
- Integración en pipelines de datos con spans: el método `spans` permite obtener las posiciones exactas de cada identificador para auditoría, registro o redacción selectiva según la etiqueta.
- Procesamiento multilingüe en contextos francófonos y libaneses: cubre notas en francés y arabizi, útil en entornos sanitarios con población multilingüe.
- Herramienta de línea de comandos para revisión manual: `scrub.py` permite redactar texto pegado o por stdin en flujos de trabajo de revisión rápida.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test Nemotron-PII (752 documentos sanitarios, 4.595 identificadores) y sobre 300 notas clínicas sintéticas en inglés, francés y libanés (1.498 identificadores):

| Modelo | Parámetros | Nemotron-PII: identificadores ocultos | Texto limpio enmascarado | Notas clínicas: identificadores ocultos | Texto limpio enmascarado |
|---|---|---|---|---|---|
| Perplexity PII-Tracer | 596 M | 99,4 % | 0,52 % | 95,1 % | 15,25 % |
| sixmonth-redact v1.1 | 5,8 M | 99,0 % | 0,32 % | 96,1 % | 3,33 % |
| sixmonth-redact v1.0 | 5,8 M | 98,3 % | 0,34 % | 95,0 % | 3,33 % |
| OBI deid RoBERTa i2b2 | 354 M | 95,3 % | 1,16 % | 79,0 % | 4,66 % |
| GLiNER PII small | 82 M | 92,7 % | 1,01 % | 91,8 % | 10,14 % |
| GLiNER large v2.1 | 445 M | 92,1 % | 2,87 % | 84,7 % | 10,18 % |
| GLiNER2 PII | 307 M | 91,6 % | 0,69 % | 83,6 % | 3,32 % |
| Presidio + spaCy lg | 106 M | 83,3 % | 1,42 % | 64,4 % | 12,00 % |
| Conway PII 30M | 29 M | 72,6 % | 0,52 % | 74,8 % | 19,96 % |

Con erratas de teclado, texto en minúsculas y acentos ausentes, sixmonth-redact v1.1 detecta el 95,0 % en Nemotron-PII y el 84,0 % en notas clínicas, frente al 98,7 % y 93,1 % de PII-Tracer, enmascarando un 4,16 % de texto clínico limpio frente al 18,42 % de PII-Tracer.

Rendimiento en nombres escritos en formatos poco habituales (porcentaje de nombres totalmente ocultos, documentos no vistos durante el desarrollo):

| Formato | Ejemplo | Nemotron v1.0 | Nemotron v1.1 | Clínico v1.0 | Clínico v1.1 |
|---|---|---|---|---|---|
| Tal cual | Sarah Thompson | 99,2 % | 99,6 % | 93,5 % | 93,5 % |
| Apellido, nombre | Thompson, Sarah | 94,0 % | 94,0 % | 100 % | 100 % |
| Inicial y apellido | S. Thompson | 72,8 % | 96,7 % | 86,2 % | 96,6 % |
| Inicial sin punto | S Thompson | 84,4 % | 100 % | 91,7 % | 91,7 % |
| Apellido, inicial | Thompson, S. | 15,4 % | 97,4 % | 0 % | 92,3 % |
| Minúsculas con inicial | s. thompson | 4,8 % | 100 % | 0 % | 75,0 % |
| Mayúsculas con inicial | S. THOMPSON | 10,4 % | 95,8 % | 75,0 % | 93,8 % |
| Todo mayúsculas | SARAH THOMPSON | 85,0 % | 93,6 % | 84,0 % | 91,2 % |
| Todo minúsculas | sarah thompson | 91,2 % | 94,3 % | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,8 M de parámetros, el modelo ocupa del orden de decenas de megabytes en memoria, por lo que cabe en cualquier equipo.
- GPU recomendadas: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo e incluso en CPU sin aceleración.
- Opciones de despliegue: transformers con `trust_remote_code=True`, script de línea de comandos `scrub.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: aproximadamente 0,2 segundos por nota en CPU, según el autor. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Nemotron-PII (identificadores ocultos) | Notas clínicas (identificadores ocultos) | Texto limpio enmascarado (notas clínicas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sixmonth-redact v1.1 | 5,8 M | 99,0 % | 96,1 % | 3,33 % | GPL-3.0 | Hugging Face |
| Perplexity PII-Tracer | 596 M | 99,4 % | 95,1 % | 15,25 % | No disponible | No disponible |
| OBI deid RoBERTa i2b2 | 354 M | 95,3 % | 79,0 % | 4,66 % | No disponible | No disponible |
| GLiNER PII small | 82 M | 92,7 % | 91,8 % | 10,14 % | No disponible | No disponible |
| GLiNER2 PII | 307 M | 91,6 % | 83,6 % | 3,32 % | No disponible | No disponible |
| Presidio + spaCy lg | 106 M | 83,3 % | 64,4 % | 12,00 % | No disponible | No disponible |

La comparativa se basa en los resultados declarados por el autor de sixmonth-redact; no se dispone de datos independientes de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Release beta: el propio autor advierte de que pueden producirse fallos de detección y solicita que se reporten.
- Licencia GPL-3.0: impone obligaciones de copyleft; debe revisarse su compatibilidad con el uso comercial previsto antes de integrarlo en productos propietarios.
- Riesgo de fuga de identificadores: aunque el recall declarado es alto, ningún sistema de redacción es infalible; con erratas el recall baja al 84,0 % en notas clínicas, por lo que se recomienda revisión humana en contextos regulados.
- Riesgo de sobrerredacción: el 0,32 % de texto limpio enmascarado en Nemotron-PII y el 3,33 % en notas clínicas implica que se pierde algo de contenido clínico no identificador.
- Cobertura lingüística limitada a inglés, francés y árabe libanés en caracteres latinos; no se documenta soporte para otros idiomas ni para árabe en escritura árabe.
- El modo `typed=True` produce etiquetas de tipo aproximadas, no garantizadas.
- El modo `keep_dates=True` no cumple con HIPAA Safe Harbor.
- No se documentan sesgos específicos, pero al ser un modelo entrenado para un dominio concreto (notas clínicas y dentales) su rendimiento fuera de ese dominio no está garantizado.
- No se publican detalles de arquitectura, datos de entrenamiento ni longitud de contexto, lo que dificulta evaluar su comportamiento en entradas muy largas.
- El modelo no está verificado por un tercero: los resultados de benchmarks son declarados por el autor (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sixmonth-ai/sixmonth-redact
- Contacto de reporte de fallos indicado en la model card: joe@sixmonth.ai
- Dataset de evaluación citado: nvidia/Nemotron-PII (referenciado en la model card; no se proporciona URL directa en la información disponible)
