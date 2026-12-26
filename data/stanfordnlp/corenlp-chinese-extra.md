# stanfordnlp/corenlp-chinese-extra

## Resumen
`stanfordnlp/corenlp-chinese-extra` es un paquete de modelos del proyecto CoreNLP de Stanford NLP Group, con identificador de idioma chino (`zh`) y la etiqueta `chinese-extra`. CoreNLP es un conjunto de herramientas de procesamiento del lenguaje natural escrito en Java para anotar texto: segmentación de tokens y frases, etiquetado de partes de la oración, reconocimiento de entidades nombradas, valores numéricos y temporales, análisis de dependencias y constituyentes, correferencia, sentimiento, atribución de citas y relaciones.

El repositorio tiene un tamaño de 1.2 GB, licencia GPL-2.0 y el único idioma declarado es `zh`. Fue creado el 27 de septiembre de 2026 y actualizado el 26 de diciembre de 2026. Las tarjetas y repositorios de esta colección se preparan automáticamente con `hugging_corenlp.py` desde el repositorio `stanfordnlp/huggingface-models`, por lo que la información disponible sobre entrenamiento, arquitectura interna y rendimiento es escasa.

Su relevancia práctica no está en ser un modelo generativo, sino en ofrecer anotaciones linguísticas clásicas y deterministas para textos en chino dentro del ecosistema CoreNLP. Resulta útil para pipelines de extracción de información, análisis sintáctico o procesamiento de documentos en Java, siempre que se asuma la licencia GPL-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (`zh`) |
| Licencia | GPL-2.0 |
| Formato de pesos | no disponible (repo de modelo CoreNLP; no se especifican pesos en safetensors ni GGUF) |

## Arquitectura y entrenamiento
No se dispone de información sobre la arquitectura interna del modelo, el número de parámetros, los datos de entrenamiento ni si se empleó RLHF, DPO u otra técnica de ajuste. La ficha del autor describe únicamente el marco funcional de CoreNLP: anotaciones linguísticas en Java, incluyendo límites de tokens y frases, partes de la oración, entidades nombradas, valores numéricos y temporales, análisis de dependencias y constituyentes, correferencia, sentimiento, atribución de citas y relaciones.

El repositorio contiene 1.2 GB de datos asociados a `chinese-extra`, pero no se detalla cómo se dividen los componentes, qué modelos concretos incluye ni su procedencia. La documentación remite a la web y al repositorio de CoreNLP para obtener más detalle técnico, que no se encuentra en la información proporcionada.

## Capacidades
- Anotación linguística en chino mediante CoreNLP.
- Segmentación de tokens y límites de frase.
- Etiquetado de partes de la oración.
- Reconocimiento de entidades nombradas.
- Detección de valores numéricos y temporales.
- Análisis sintáctico de dependencias y constituyentes.
- Resolución de correferencia.
- Análisis de sentimiento y atribución de citas.
- Extracción de relaciones.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o modo de pensamiento.

## Casos de uso
- Extracción de entidades y relaciones en documentos en chino: CoreNLP permite obtener entidades nombradas, relaciones y citas de forma conjunta, lo que simplifica la construcción de pipelines de información estructurada en Java.
- Análisis sintáctico de corpus en chino: el paquete can provide dependencias y constituyentes junto con pos tags, útil para tareas de investigación linguística o corpus annotation.
- Segmentación y limpieza de texto chino: el modelo proporciona tokenización y límites de frase para preprocesar textos antes de otras etapas de un pipeline.
- Procesamiento de contratos o textos legales: la detección de valores numéricos, temporales y relaciones ayuda a localizar fechas, cantidades y partes implicadas en documentos largos.
- Análisis de sentimiento en reseñas o comentarios en chino: CoreNLP incorpora anotaciones de sentimiento, aplicables a la clasificación aproximada de polaridad en textos.
- Resolución de correferencia en artículos y noticias: la capacidad de correferencia permite enlazar menciones a una misma entidad en un documento.
- Integración en aplicaciones Java existentes: al ser parte del ecosistema CoreNLP, se puede invocar desde Java o mediante los servicios de CoreNLP; la información disponible no detalla la API concreta ni requisitos de ejecución.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio pertenece a CoreNLP, por lo que el despliegue esperado es mediante el marco CoreNLP, pero no se detallan opciones como vLLM, llama.cpp, Ollama o TGI y no hay indicación de que sean aplicables.
- Latencia y throughput: no disponibles.
- El tamaño del repositorio es de 1.2 GB, dato relevante para almacenamiento, pero no permite estimar memoria de inferencia.

## Comparativa con modelos similares
No se dispone de información suficiente en la documentación proporcionada para comparar este paquete con alternativas concretas en parámetros, contexto, rendimiento, licencia y disponibilidad. Por tanto, la comparativa queda como no disponible.

## Limitaciones y advertencias
- La documentación es mínima y generada automáticamente; no hay papeles, número de parámetros, contexto ni benchmarks.
- El único idioma declarado es chino (`zh`), por lo que no se garantiza soporte para otros idiomas.
- Licencia GPL-2.0: el uso comercial o la redistribución requiere cumplir las obligaciones copyleft de la GPL, lo que puede afectar a productos derivados.
- Al tratarse de un paquete de anotación linguística, puede haber errores en segmentación, entidades, correferencia o sentimiento; no es un modelo generativo y no debe esperarse razonamiento general.
- No se especifica el formato de pesos ni los requisitos de ejecución; la integración vendrá condicionada por CoreNLP.
- No se ha verificado disponibilidad de descargas ni uso por terceros: la cifra de descargas es 0 y likes 0 à la hora de consulta.

## Enlaces
- Hugging Face: https://huggingface.co/stanfordnlp/corenlp-chinese-extra
- Web de CoreNLP: https://stanfordnlp.github.io/CoreNLP
- Repositorio GitHub de CoreNLP: https://github.com/stanfordnlp/CoreNLP
- Repositorio de preparación de modelos: `stanfordnlp/huggingface-models` (citado en la model card, sin URL directa en la información proporcionada).
