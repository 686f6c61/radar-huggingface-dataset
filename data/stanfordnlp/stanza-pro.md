# stanfordnlp/stanza-pro

## Resumen

Stanza para occitano antiguo (código ISO `pro`) es un paquete de modelos de procesamiento del lenguaje natural publicado por el equipo Stanford NLP dentro del proyecto Stanza, una colección de herramientas de análisis lingüístico para más de 70 idiomas. El repositorio contiene los pesos correspondientes a la versión 1.16.0 del pipeline, orientados a tareas de etiquetado a nivel de token (tokenización, lematización, análisis morfosintáctico y reconocimiento de entidades) sobre textos en occitano antiguo.

El modelo no es un LLM generativo ni un transformer de gran escala, sino un conjunto de modelos supervisados de tamaño reducido (el repositorio ocupa aproximadamente 0,2 GB) entrenados sobre corpus anotados de esta lengua histórica. Su relevancia radica en que cubre un idioma de bajos recursos y de interés filológico: permite procesar y anotar automáticamente corpus medievales occitanos, una tarea para la que apenas existen herramientas específicas.

La licencia Apache 2.0 facilita su integración en proyectos académicos y comerciales sin restricciones adicionales, y su empaquetado como repositorio de Hugging Face permite cargarlo directamente con la librería `stanza`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza (redes neuronales recurrentes y clasificadores por tarea; no es un LLM generativo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (procesamiento por frases/oraciones, no por ventana fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | occitano antiguo (`pro`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propios de Stanza (`.pt`), empaquetados en el repositorio de Hugging Face |
| Version del modelo | 1.16.0 (etiqueta `v1.16.0`) |
| Tamano del repositorio | 0,2 GB |
| Libreria | `stanza` |
| Pipeline declarado | `token-classification` |
| Descargas | 25 |
| Fecha de creacion | 2026-09-29 |
| Ultima actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento

Stanza es un toolkit de anotación lingüística que encadena varios modelos neuronales especializados: tokenización, segmentación de oraciones, lematización, etiquetado POS (part-of-speech), análisis de dependencias y reconocimiento de entidades nombradas. Cada componente se entrena de forma supervisada sobre treebanks y corpus anotados, y se ejecuta secuencialmente sobre el texto de entrada. No se trata, por tanto, de un transformer generativo con atención completa, sino de una arquitectura modular de tamaño contenido optimizada para precisión lingüística.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron técnicas de ajuste fino adicionales (RLHF/DPO) —lo habitual en este tipo de pipelines es el entrenamiento supervisado puro—. El modelo se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que indica que es una exportación estandarizada de los pesos oficiales del proyecto Stanza.

## Capacidades

- Tokenización y segmentación de oraciones en occitano antiguo.
- Lematización de formas medievales.
- Etiquetado morfosintáctico (POS tagging).
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto histórico con ortografía no normalizada.
- Integración programática mediante la librería `stanza` de Python.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito (no es un modelo generativo).

## Casos de uso

- Anotación de corpus medievales: procesar textos occitanos de los siglos XII-XIII para obtener lemas, categorías gramaticales y dependencias sintácticas, facilitando estudios filológicos y lingüísticos a gran escala.
- Creación de treebanks anotados: generar anotaciones automáticas que luego revisores humanos corrigen, acelerando la construcción de corpus dorados para investigación diacrónica.
- Búsqueda y recuperación en archivos históricos: indexar documentos occitanos antiguos por lema y categoría gramatical para permitir consultas lingüísticamente informadas.
- Análisis de variación ortográfica: comparar formas medievales con sus lemas normalizados para estudiar la evolución de la lengua.
- Extracción de entidades en textos históricos: identificar nombres propios de personas, lugares y organizaciones en crónicas y documentos notariales.
- Docencia e investigación universitaria: herramienta de apoyo en asignaturas de filología románica para analizar textos occitanos con anotación automática.
- Preprocesamiento para pipelines de humanidades digitales: integrar la salida en sistemas de análisis estadístico o visualización de corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy baja; el repositorio completo ocupa 0,2 GB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer (incluso con 4 GB de VRAM).
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para volúmenes moderados. Para procesamiento masivo, cualquier GPU moderna (RTX 3060 o superior) acelera notablemente la anotación.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 2-4 GB de VRAM.
- Opciones de despliegue: librería `stanza` de Python (vía `stanza.Pipeline`), con soporte de ejecución en CPU o CUDA.
- Latencia y throughput: no disponibles en la información proporcionada; en la práctica, el throughput depende del número de componentes activados y del hardware.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-pro (este) | Occitano antiguo | Tokenización, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face, librería `stanza` |
| stanfordnlp/stanza-ca | Catalán | Tokenización, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face, librería `stanza` |
| stanfordnlp/stanza-fr | Francés | Tokenización, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face, librería `stanza` |
| spaCy (modelos `xx`) | Multilingüe | Tokenización, POS, dependencias parciales | MIT | pip, spaCy |

La comparación con otros idiomas de Stanza es la más directa: comparten arquitectura, licencia y formato, y difieren únicamente en el corpus de entrenamiento y el rendimiento esperado (menor para lenguas históricas con menos datos anotados). Frente a spaCy, Stanza ofrece cobertura específica de occitano antiguo, que spaCy no incluye. No se dispone de datos cuantitativos de rendimiento para esta comparativa.

## Limitaciones y advertencias

- Cobertura limitada a occitano antiguo: no procesa occitano moderno ni otras lenguas con precisión esperada.
- Corpus de entrenamiento presumiblemente reducido (lengua histórica de bajos recursos), lo que puede degradar la precisión en textos fuera del dominio anotado.
- Riesgo de errores en formas ortográficas no vistas o muy irregulares, habituales en textos medievales.
- No es un modelo generativo: no puede responder preguntas, resumir ni generar texto; solo anota.
- Sin información publicada sobre sesgos específicos, pero al entrenarse sobre corpus históricos puede reflejar sesgos de las fuentes originales.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de incluir el aviso de licencia y la atribución correspondiente.
- No se han publicado métricas de rendimiento en la información disponible, por lo que conviene validar la calidad en el corpus concreto antes de usarlo en producción.
- Fecha de creación futura (2026-09-29) en los metadatos del repositorio; verificar la versión real antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-pro
- Sitio oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de exportación de modelos: https://github.com/stanfordnlp/huggingface-models
