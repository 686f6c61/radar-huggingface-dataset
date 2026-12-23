# stanfordnlp/stanza-got

## Resumen

Stanza-got es el paquete de modelos de procesamiento del lenguaje natural que la Universidad de Stanford (grupo stanfordnlp) publica para el gótico, una lengua germánica oriental extinta documentada principalmente en la Biblia de Wulfila (siglo IV). Forma parte de la suite Stanza, una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades, y que se distribuye mediante la librería Python homónima.

El repositorio corresponde a la versión 1.16.0 del paquete y se etiqueta en Hugging Face como `token-classification`, con el identificador de idioma `got` y licencia Apache 2.0. No es un modelo generativo de propósito general, sino un conjunto de modelos especializados (tokenizador, etiquetador morfosintáctico, lematizador, parser de dependencias y NER) entrenados específicamente para el gótico. Su relevancia radica en que ofrece análisis lingüístico de alta precisión para una lengua histórica con recursos escasos, algo poco común en el ecosistema NLP.

El tamaño del repositorio es de 2,6 GB, lo que refleja el conjunto completo de pesos y recursos del pipeline. La información pública disponible no detalla la arquitectura interna de cada componente ni los datos de entrenamiento empleados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline Stanza con componentes de tokenización, etiquetado y parsing; detalles internos no publicados) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Gótico (`got`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de Stanza (no se especifica safetensors ni GGUF); tamaño del repo 2,6 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los componentes. Stanza, como framework, combina tradicionalmente modelos neuronales basados en redes recurrentes y transformers para las distintas tareas del pipeline (tokenización, POS tagging, lematización, parsing de dependencias y NER), pero la información proporcionada no confirma qué arquitectura concreta emplea este paquete para el gótico ni el número de parámetros de cada componente.

Tampoco se detallan el volumen de tokens de entrenamiento, la composición del corpus (presumiblemente textos del gótico, como la Biblia de Wulfila, aunque no se confirma en la información disponible) ni si se aplicaron técnicas de ajuste como RLHF o DPO. El paquete se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que indica que es una exportación estandarizada de los modelos de Stanza para su distribución en Hugging Face.

## Capacidades

- Análisis lingüístico completo de texto en gótico: tokenización, segmentación de frases y palabras.
- Etiquetado morfosintáctico (POS tagging) y análisis morfológico.
- Lematización de formas góticas.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER), según el pipeline `token-classification` declarado.
- Integración con la librería Python Stanza para su uso programático.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Procesamiento de corpus históricos en gótico: investigadores pueden aplicar el pipeline completo de Stanza sobre transcripciones de la Biblia de Wulfila u otros textos góticos para obtener análisis morfológico y sintáctico automatizado, acelerando la anotación lingüística.
- Filología y lingüística histórica: uso del etiquetado POS y la lematización para estudiar la evolución morfológica del gótico y compararla con otras lenguas germánicas.
- Construcción de treebanks y corpus anotados: el parser de dependencias permite generar anotaciones sintácticas iniciales que después se revisan manualmente, reduciendo el coste de creación de recursos para una lengua de bajos recursos.
- Búsqueda y recuperación de información en textos góticos: la tokenización y el lematizado facilitan la indexación y búsqueda de formas léxicas en corpus digitalizados.
- Docencia universitaria de lenguas germánicas antiguas: los estudiantes pueden analizar pasajes góticos con asistencia automática de segmentación y etiquetado.
- Integración en pipelines de humanidades digitales: el paquete puede encadenarse con otras herramientas de Stanza o scripts propios para procesar lotes de documentos góticos de forma reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (2,6 GB) sugiere que el conjunto completo de pesos ocupa varios gigabytes en disco, pero no se detalla el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; al tratarse de modelos de análisis lingüístico de tamaño moderado, es plausible que se ejecuten en CPU, aunque no se especifica.
- Opciones de despliegue: la librería Stanza (Python) es la vía oficial; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de pipeline.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-got | Gótico | Pipeline lingüístico (tokenización, POS, lematización, parsing, NER) | Apache 2.0 | Hugging Face / Stanza |
| stanfordnlp/stanza-* (otros idiomas) | Diversas lenguas | Mismo pipeline Stanza | Apache 2.0 | Hugging Face / Stanza |
| Modelos UDPipe para lenguas históricas | Diversas lenguas | Tokenización, POS, parsing | Varía | GitHub / UFAL |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. La principal diferencia de stanza-got frente a otros paquetes Stanza es el idioma objetivo (gótico), una lengua con muy pocos recursos NLP disponibles.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en gótico; no debe esperarse un rendimiento válido en otras lenguas.
- Al tratarse de una lengua extinta con corpus limitado, la cobertura léxica y la calidad de las anotaciones pueden degradarse ante vocabulario o construcciones poco representadas en los datos de entrenamiento.
- No se han publicado métricas de evaluación en la información disponible, por lo que no es posible cuantificar la precisión esperada.
- Riesgo de errores en la segmentación y el etiquetado de textos con ortografía no normalizada o ediciones críticas divergentes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para aplicaciones comerciales de NLP general; su uso es principalmente académico y filológico.
- El repositorio se actualiza automáticamente (última actualización 2026-12-20) y el paquete corresponde a la versión 1.16.0; conviene fijar la versión en producción para garantizar reproducibilidad.
- No se especifican sesgos conocidos ni limitaciones de contexto en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-got
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de exportación a Hugging Face: https://github.com/stanfordnlp/huggingface-models
