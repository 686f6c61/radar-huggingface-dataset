# stanfordnlp/stanza-egy

## Resumen

Stanza para egipcio (código ISO `egy`) es el paquete de modelos lingüísticos que el proyecto Stanza de la Universidad de Stanford publica para el análisis automático de textos en egipcio antiguo. Stanza es una suite de procesamiento del lenguaje natural que encadena tokenización, análisis morfológico, etiquetado de partes de la oración, análisis de dependencias y reconocimiento de entidades sobre texto crudo, y este repositorio contiene los modelos entrenados específicamente para la variedad `egy`.

El repositorio se distribuye bajo la etiqueta `token-classification` de Hugging Face, pero su uso real es dentro del pipeline de Stanza, que se instala como librería Python y descarga este paquete de pesos automáticamente. La versión publicada es la 1.16.0, con un tamaño de repositorio de 0,5 GB y licencia Apache 2.0, lo que permite uso comercial y redistribución con atribución.

Su relevancia radica en que el egipcio antiguo es un idioma con recursos digitales escasos y este paquete ofrece un pipeline preentrenado y listo para usar en corpus históricos, proyectos de humanidades digitales y tareas de anotación lingüística, sin necesidad de entrenar modelos desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de Stanza (tokenización, POS, lematización, dependencias y NER), basado en redes neuronales; la arquitectura exacta no está detallada en la información disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos distribuidos como paquete de Stanza) |
| Idiomas soportados | Egipcio (`egy`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de Stanza (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

El repositorio corresponde a un modelo de la colección Stanza, una librería de análisis lingüístico que combina modelos neuronales para distintas capas del procesamiento: segmentación de frases y tokens, etiquetado morfosintáctico, lematización, análisis de dependencias y reconocimiento de entidades nombradas. La model card indica que el paquete se generó automáticamente con el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y que la versión es la 1.16.0 (tag `v1.16.0`).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del corpus, el uso de técnicas de ajuste como RLHF o DPO, ni innovaciones técnicas concretas del modelo para egipcio. El tamaño del repositorio (0,5 GB) sugiere un paquete de pesos de tamaño moderado, coherente con los modelos neuronales que Stanza distribuye por idioma.

## Capacidades

- Tokenización y segmentación de texto en egipcio antiguo.
- Etiquetado de partes de la oración (POS tagging) y análisis morfológico.
- Lematización de formas verbales y nominales.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según el pipeline estándar de Stanza.
- Procesamiento por lotes de corpus de texto crudo mediante la API de Python de Stanza.
- Integración con el ecosistema Stanza para encadenar varios anotadores sobre el mismo texto.
- No se documentan en la información disponible capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Anotación de corpus de egipcio antiguo: el paquete permite procesar textos históricos y obtener automáticamente tokens, POS, lemas y dependencias, lo que acelera la preparación de corpus para investigación filológica.
- Humanidades digitales: investigadores pueden aplicar el pipeline a colecciones de inscripciones o papiros digitalizados para construir índices léxicos y estudios de frecuencia sin anotación manual completa.
- Búsqueda y recuperación sobre textos históricos: la lematización y el etiquetado morfológico permiten normalizar formas y mejorar consultas sobre corpus egipcios.
- Análisis sintáctico comparado: las dependencias generadas sirven para estudios de estructura oracional y comparación diacrónica entre variedades del egipcio.
- Extracción de entidades en textos históricos: el componente NER puede localizar nombres propios, topónimos y entidades relevantes en documentos antiguos para bases de datos prosopográficas.
- Enseñanza y docencia de lenguas antiguas: el pipeline puede usarse como herramienta de apoyo para analizar pasajes y verificar segmentaciones y lematizaciones en entornos educativos.
- Integración en pipelines de investigación reproducibles: al ser una librería Python con licencia Apache 2.0, se puede incorporar en flujos automatizados de anotación y validación de corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 0,5 GB, por lo que el paquete de pesos cabe en memoria de GPU de consumo, aunque no se detalla el consumo exacto.
- GPU recomendadas: no se especifican; por el tamaño del paquete, es plausible ejecutarlo en GPU de gama media o incluso en CPU, pero no hay datos oficiales en la información disponible.
- Cabe en GPU de consumo: no confirmado explícitamente; el tamaño del repositorio (0,5 GB) es compatible con GPUs de consumo, pero no se aporta confirmación.
- Opciones de despliegue: librería Stanza para Python (instalación vía pip y descarga automática del paquete); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza egy (este modelo) | Egipcio (`egy`) | Pipeline lingüístico Stanza | Apache 2.0 | Hugging Face, librería Stanza |
| Stanza para otros idiomas (p. ej., `cop`, `grc`) | Otros idiomas históricos | Pipeline lingüístico Stanza | Apache 2.0 | Hugging Face, librería Stanza |
| Modelos NER/POS específicos para lenguas antiguas | Variable | Token classification | Variable | Variable |

No se dispone en la información proporcionada de benchmarks ni de comparativas cuantitativas con alternativas concretas para egipcio. La comparación más directa es con otros paquetes de la propia colección Stanza para lenguas históricas, que comparten arquitectura, licencia y método de distribución.

## Limitaciones y advertencias

- El modelo está entrenado específicamente para egipcio (`egy`) y no debe esperarse un rendimiento adecuado en otros idiomas o variedades.
- No se documentan sesgos conocidos ni evaluación de sesgos en la información disponible.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de errores de etiquetado y lematización en formas poco representadas en el corpus de entrenamiento.
- Limitaciones de contexto: no se especifica longitud máxima de entrada; el rendimiento puede degradarse en textos muy largos o con convenciones ortográficas atípicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y redistribución con atribución; no se identifican restricciones adicionales en la información disponible.
- Caveat para producción: el paquete se genera automáticamente y depende de la versión de Stanza (1.16.0); conviene fijar la versión para garantizar reproducibilidad.
- La información disponible no detalla el corpus de entrenamiento ni métricas de calidad, por lo que se recomienda validar el rendimiento en el dominio concreto antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-egy
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
