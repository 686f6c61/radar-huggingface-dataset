# stanfordnlp/stanza-pcm

## Resumen

Stanza para Naija (código de idioma `pcm`) es el paquete de modelos de análisis lingüístico que la Universidad de Stanford publica dentro del proyecto Stanza para el pidgin nigeriano. No es un modelo generativo: es un conjunto de modelos de etiquetado de tokens y análisis sintáctico (tokenización, lematización, POS tagging, dependencias y NER, según los componentes incluidos en el paquete) entrenados específicamente para este idioma de bajos recursos.

El repositorio corresponde a la versión 1.16.0 del pipeline de Stanza y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia radica en que cubre un idioma con muy poca cobertura en herramientas NLP estándar, y lo hace dentro de una librería con API uniforme para más de 70 idiomas, de modo que se puede integrar en pipelines multilingües sin cambiar de framework.

El tamaño del repositorio (2,3 GB) refleja que agrupa varios modelos y recursos del pipeline, no un único checkpoint. La información disponible no detalla la arquitectura interna de cada componente ni los datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos neuronales de Stanza; la model card no detalla la arquitectura de cada componente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (modelos de etiquetado a nivel de frase/oración) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Naija / pidgin nigeriano (`pcm`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (checkpoints `.pt` gestionados por la librería Stanza); no se distribuye en safetensors ni GGUF |
| Libreria | stanza |
| Tarea (pipeline) | token-classification |
| Version | 1.16.0 (tag `v1.16.0`) |
| Tamano del repositorio | 2,3 GB |
| Descargas / likes | 130 descargas, 1 like |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura concreta de los componentes incluidos para `pcm`. Stanza, como framework, combina tradicionalmente modelos neuronales (redes recurrentes y, en versiones recientes, transformers) para tokenización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades, entrenados sobre treebanks y corpus anotados. Para este paquete en concreto no se indica qué componentes están presentes ni qué corpus se utilizaron.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste fino con datos adicionales o técnicas de regularización específicas. El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la model card indica que fue actualizada el 2026-12-20. Cualquier afirmación sobre innovaciones técnicas (decodificación especulativa, atención lineal, etc.) no está respaldada por la información disponible.

## Capacidades

- Análisis lingüístico de texto en Naija (pidgin nigeriano) mediante el pipeline de Stanza.
- Etiquetado de tokens (token-classification), tarea declarada en los metadatos del repositorio.
- Procesamiento dentro de la API unificada de Stanza, que permite encadenar tokenización, POS tagging, lematización, dependencias y NER cuando los componentes correspondientes están incluidos en el paquete.
- Integración con el resto de idiomas de Stanza en un mismo pipeline multilingüe.
- No es un modelo generativo: no produce texto libre, no hace razonamiento, no genera código ni matemáticas.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Análisis de redes sociales en pidgin nigeriano: extracción de entidades y etiquetado gramatical de publicaciones para monitorización de opinión o detección de temas, aprovechando que Stanza ofrece una API estable para texto ruidoso y de longitud variable.
- Procesamiento de reseñas y comentarios de usuarios en plataformas nigerianas: el pipeline permite segmentar y anotar morfosintácticamente el texto antes de alimentar clasificadores de sentimiento entrenados aparte.
- Construcción de corpus anotados: uso del modelo como etiquetador automático para preanotar texto en `pcm` y acelerar la creación de datasets supervisados para otras tareas.
- Búsqueda y recuperación de información multilingüe: normalización y lematización de consultas en pidgin dentro de un sistema que ya use Stanza para otros idiomas, manteniendo un único framework.
- Investigación lingüística computacional sobre variedades del inglés criollo: obtención de anotaciones POS y sintácticas para estudios comparativos entre `pcm` y otros idiomas de la familia.
- Integración en pipelines de análisis documental en organismos o empresas que operan en Nigeria: extracción de nombres de personas, organizaciones y lugares en documentos mixtos inglés-pidgin, siempre que los componentes NER estén incluidos en el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este repositorio no incluye métricas de precisión, F1 ni comparaciones con otros sistemas para `pcm`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,3 GB en disco, pero no se desglosa el tamaño de cada componente ni su huella en memoria en tiempo de ejecución.
- GPU recomendadas: no disponibles en la documentación. Stanza puede ejecutarse en CPU y en GPU; para un pipeline de etiquetado de este tipo una GPU consumer es normalmente suficiente, pero no hay datos oficiales que lo confirmen para este paquete.
- Cabe en GPU consumer: previsiblemente sí, dado que Stanza está diseñado para inferencia ligera, aunque no se proporciona una cifra concreta.
- Opciones de despliegue: librería Stanza (Python) con backend PyTorch. No se distribuyen pesos en GGUF ni safetensors, por lo que no hay soporte directo documentado en llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stanfordnlp/stanza-pcm` | Naija (`pcm`) | Token classification / pipeline lingüístico | Apache 2.0 | Hugging Face, librería Stanza |
| `stanfordnlp/stanza-en` | Inglés (`en`) | Pipeline lingüístico | Apache 2.0 | Hugging Face, librería Stanza |
| Otros paquetes Stanza por idioma | Según idioma | Pipeline lingüístico | Apache 2.0 | Hugging Face, librería Stanza |
| Modelos NER multilingües tipo XLM-R | Multilingüe | Token classification | Variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre `stanza-pcm` y alternativas para pidgin nigeriano; la comparación se limita a idioma, tarea y licencia. No se identifican en la información proporcionada modelos directamente comparables entrenados específicamente para `pcm` con métricas publicadas.

## Limitaciones y advertencias

- Cobertura limitada de un idioma de bajos recursos: el rendimiento en pidgin nigeriano puede ser inferior al de idiomas con más datos anotados, y no hay métricas publicadas que lo cuantifiquen.
- Riesgo de errores de etiquetado en texto informal, con ortografía variable y mezcla de inglés y pidgin, habitual en este idioma.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento, código o matemáticas.
- La model card no detalla qué componentes (POS, dependencias, NER, lematización) están incluidos en el paquete; conviene verificar el pipeline real antes de asumir capacidades.
- Licencia Apache 2.0: permite uso comercial y modificación, con obligación de conservar avisos de licencia y atribución.
- Repositorio de 2,3 GB: el coste de descarga y almacenamiento es considerable para un único idioma.
- Los repositorios de Stanza se regeneran automáticamente; la versión 1.16.0 puede cambiar de contenido en actualizaciones posteriores, por lo que conviene fijar la versión en producción.
- No se documentan sesgos específicos ni evaluaciones de robustez para este paquete.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-pcm
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
