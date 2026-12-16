# stanfordnlp/stanza-hbo

## Resumen

Stanza-hbo es el paquete de modelos de análisis lingüístico de Stanza para hebreo antiguo (código ISO `hbo`), distribuido por el Stanford NLP Group. Stanza es una colección de herramientas de procesamiento del lenguaje natural que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades, y este repositorio contiene los modelos entrenados específicamente para el hebreo antiguo en su versión 1.16.0.

El repositorio se publica con la etiqueta `token-classification` y la librería `stanza`, con un tamaño de 2,4 GB, lo que refleja el conjunto completo de pesos neuronales necesarios para la pipeline de análisis (tokenización, etiquetado morfosintáctico, lematización y parsing de dependencias). La licencia es Apache 2.0, lo que permite uso comercial y redistribución con atribución.

Su relevancia radica en que el hebreo antiguo es un idioma de bajos recursos con una tradición textual muy extensa (texto bíblico, inscripciones, manuscritos), y disponer de una pipeline neural reproducible y de código abierto facilita la investigación filológica y la construcción de corpus anotados a gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neural de Stanza (tokenización, POS/morfológico, lematización y dependency parsing; basada en redes neuronales recurrentes/transformer según el componente) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo antiguo (`hbo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de Stanza (checkpoints de la librería `stanza`, distribuidos en el repositorio de 2,4 GB) |

## Arquitectura y entrenamiento

El modelo forma parte de la suite Stanza, que implementa una pipeline de análisis lingüístico en cascada: segmentación de frases y tokens, etiquetado de partes de la oración y rasgos morfológicos, lematización y análisis sintáctico de dependencias. Cada componente se entrena de forma supervisada sobre corpus anotados del idioma correspondiente; en el caso del hebreo antiguo, los datos provienen de los corpus lingüísticos que el proyecto Stanza mantiene para lenguas clásicas y de bajos recursos.

La versión publicada es la 1.16.0, etiquetada como `v1.16.0` en el repositorio, y la model card indica que el repositorio se genera automáticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (en un modelo de etiquetado supervisado estas técnicas no son habituales).

## Capacidades

- Tokenización y segmentación de texto en hebreo antiguo.
- Etiquetado de partes de la oración (POS) y rasgos morfológicos.
- Lematización.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (la model card menciona la capacidad general de Stanza para entity recognition, aunque no se detalla si este paquete concreto incluye un modelo NER entrenado para `hbo`).
- Procesamiento por lotes mediante la librería `stanza` y su API de Python.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades multimodales.

## Casos de uso

- Análisis filológico de corpus bíblicos: procesar textos del hebreo bíblico para obtener tokenización, lematización y estructura sintáctica, facilitando búsquedas por lema y estudios de concordancia.
- Construcción de corpus anotados: generar anotaciones morfosintácticas y de dependencias de forma automática sobre manuscritos o inscripciones, que luego se revisan manualmente para crear datasets de referencia.
- Investigación en lingüística histórica: comparar estructuras sintácticas entre pasajes o periodos del hebreo antiguo mediante las dependencias producidas por el parser.
- Enriquecimiento de bibliotecas digitales: añadir capas de análisis lingüístico a colecciones de textos clásicos digitalizados para mejorar la navegación y la búsqueda.
- Sistemas de búsqueda académica: indexar textos por lema y categoría gramatical para permitir consultas morfológicas y sintácticas en repositorios de humanidades digitales.
- Docencia y aprendizaje de hebreo antiguo: usar las salidas de POS y lematización como apoyo en herramientas educativas de análisis textual.
- Integración en pipelines de NLP multilingüe: incorporar el hebreo antiguo a estudios comparativos dentro de la suite Stanza junto a otros idiomas clásicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 2,4 GB, lo que implica espacio en disco considerable para los checkpoints de todos los componentes.
- VRAM estimada para inferencia: no disponible en la información proporcionada; los modelos de la pipeline Stanza son de tamaño moderado y suelen ejecutarse en CPU, aunque no se especifica el consumo de memoria.
- GPU recomendadas: no disponible; el proyecto Stanza no detalla GPU específicas para este paquete.
- Ejecución en GPU de consumo: no disponible; por el tipo de tarea (etiquetado y parsing) es habitual que funcione en CPU, pero no hay datos confirmados.
- Opciones de despliegue: librería `stanza` (Python), con soporte de ejecución en CPU y GPU según la configuración de PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stanza-hbo | hebreo antiguo (`hbo`) | Pipeline lingüística (tokenización, POS, lematización, parsing) | no disponible | no disponible | Apache 2.0 | Hugging Face (stanfordnlp) |
| Otros paquetes Stanza para lenguas clásicas (p. ej. latín, griego antiguo) | latín, griego antiguo | Pipeline lingüística | no disponible | no disponible | Apache 2.0 | Hugging Face (stanfordnlp) |
| Modelos NER/POS específicos de hebreo moderno | hebreo moderno (`heb`) | Token classification | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idioma restringido exclusivamente al hebreo antiguo (`hbo`); no debe esperarse buen rendimiento en hebreo moderno ni en otros idiomas.
- Al tratarse de un modelo de etiquetado y parsing, no genera texto ni mantiene conversaciones; no es apto para tareas generativas.
- Posibles errores de etiquetado y parsing en textos con ortografía inusual, variantes dialécticas o fragmentos dañados, propios de corpus antiguos.
- La calidad depende de la similitud entre el texto de entrada y los corpus de entrenamiento; textos muy alejados del dominio pueden degradar la precisión.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar las condiciones de los corpus subyacentes utilizados en el entrenamiento si se redistribuyen datos derivados.
- El repositorio se actualiza automáticamente; la versión 1.16.0 debe fijarse explícitamente para garantizar reproducibilidad en producción.
- No se documentan sesgos específicos ni métricas de evaluación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hbo
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
