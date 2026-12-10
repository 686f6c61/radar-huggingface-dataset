# stanfordnlp/stanza-frm

## Resumen

Stanza-frm es el paquete de modelos lingüísticos de Stanza para frances medio (Middle French, código ISO `frm`), la variedad histórica del francés empleada aproximadamente entre los siglos XIV y XVII. Lo desarrolla el grupo Stanford NLP y forma parte de la colección de pipelines lingüísticos de Stanza, una biblioteca que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades sobre texto en crudo.

El repositorio no contiene un modelo generativo ni un LLM, sino un conjunto de modelos supervisados de etiquetado de secuencias (token classification) que realizan segmentación de frases, tokenización, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades. La información disponible no detalla la arquitectura interna de cada componente ni el volumen de parámetros; la model card se limita a declarar la versión (1.16.0) y el idioma.

Su relevancia es acotada pero específica: cubre un idioma histórico con pocos recursos, lo que lo hace útil para proyectos de humanidades digitales, filología y corpus diacrónicos. La licencia Apache 2.0 facilita su integración en herramientas de investigación y en productos comerciales sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline Stanza de etiquetado de secuencias; componentes neuronales no detallados en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | frances medio (`frm`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos distribuidos dentro del paquete Stanza; el repositorio ocupa 0,2 GB) |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que encadena varios modelos neuronales: un segmentador de frases, un tokenizador, un lematizador, un etiquetador POS y morfológico, un parser de dependencias y un reconocedor de entidades. Cada componente se entrena de forma supervisada sobre treebanks anotados; para el francés medio, la fuente habitual son los corpus históricos anotados del proyecto Universal Dependencies, aunque la model card no especifica qué treebank concreto se ha utilizado ni el número de tokens de entrenamiento.

La model card no documenta detalles sobre la arquitectura interna (tipo de red, dimensiones, capas), la composición del dataset, ni si se aplicaron técnicas de ajuste fino adicionales. Tampoco menciona innovaciones técnicas como decodificación especulativa o atención lineal, que no resultan aplicables a este tipo de pipeline. La versión publicada es la 1.16.0, etiquetada como `v1.16.0` en el repositorio, y el paquete se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Segmentación de frases y tokenización de texto en francés medio.
- Lematización de formas históricas hacia sus lemas correspondientes.
- Etiquetado morfosintáctico (POS) y de rasgos morfológicos.
- Análisis de dependencias sintácticas (árboles de dependencias).
- Reconocimiento de entidades nombradas, si el pipeline incluye el componente NER para este idioma.
- Procesamiento por lotes de corpus textuales mediante la librería Stanza.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión ni tool calling: es exclusivamente un analizador lingüístico.
- No soporta modo de razonamiento extendido ni capacidades multimodales.

## Casos de uso

- Filología y edición crítica: analizar sintácticamente textos franceses de los siglos XIV a XVII para construir aparatos críticos y estudios de variación morfológica, aprovechando el etiquetado POS y la lematización específicos de la variedad histórica.
- Humanidades digitales: procesar corpus diacrónicos completos y extraer estadísticas de uso léxico y gramatical a lo largo del tiempo mediante el pipeline de Stanza.
- Búsqueda y recuperación en archivos históricos: normalizar formas ortográficas variables mediante la lematización para permitir búsquedas que agrupen variantes de una misma palabra.
- Extracción de entidades en documentos históricos: identificar nombres de personas, lugares y organizaciones en transcripciones de manuscritos o impresos antiguos.
- Construcción de treebanks y anotación asistida: preanotar corpus de francés medio para revisión humana, reduciendo el esfuerzo manual en proyectos de anotación lingüística.
- Enseñanza e investigación universitaria: disponer de un analizador listo para usar en asignaturas de historia de la lengua francesa y en proyectos de estudiantes sin necesidad de entrenar modelos propios.
- Integración en pipelines de NLP multilingües: incorporar el francés medio a un sistema que ya procesa otras lenguas con Stanza, reutilizando la misma API y el mismo formato de salida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall ni F1 para ninguno de los componentes del pipeline, ni comparaciones con otros analizadores para francés medio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio completo ocupa 0,2 GB, por lo que el modelo cabe holgadamente en cualquier GPU de consumo actual, e incluso puede ejecutarse en CPU para volúmenes moderados.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos GB de memoria libre es suficiente. Una RTX 3060 o superior permite procesar corpus grandes con comodidad.
- Cabe en GPU de consumo: sí, con margen amplio, dado el reducido tamaño del paquete.
- Opciones de despliegue: la librería Stanza (PyTorch) es la vía oficial; no se documentan exportaciones a GGUF, vLLM, TGI ni Ollama, que no son formatos habituales para este tipo de pipeline.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-frm | Francés medio | Pipeline lingüístico (token classification) | no disponible | Apache 2.0 | Hugging Face, librería Stanza |
| Otros paquetes Stanza por idioma (p. ej. francés moderno) | Lenguas modernas | Pipeline lingüístico | no disponible | Apache 2.0 | Hugging Face, librería Stanza |
| Analizadores específicos de francés histórico (p. ej. herramientas de la comunidad de humanidades digitales) | Francés medio | Pipeline lingüístico | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada, por lo que la comparación se limita a aspectos de licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas, redactar texto ni ejecutar instrucciones; solo produce anotaciones lingüísticas.
- El rendimiento sobre textos históricos depende de la calidad y cobertura del treebank de entrenamiento, que no se documenta; es probable que la precisión sea inferior a la de los pipelines para francés moderno.
- Riesgo de errores en formas ortográficas muy variables o poco representadas en el corpus de entrenamiento, lo que puede afectar a la tokenización y la lematización.
- Cobertura limitada a un único idioma (`frm`); no procesa francés moderno ni otras lenguas.
- La model card no detalla sesgos conocidos ni evaluación de robustez; conviene validar las salidas sobre el corpus concreto antes de usarlas en producción.
- Licencia Apache 2.0: permite uso comercial y modificación, pero exige conservar el aviso de licencia y no ofrece garantías.
- El repositorio se generó automáticamente; la documentación es mínima y no incluye guías de uso específicas más allá de la documentación general de Stanza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-frm
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
