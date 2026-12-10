# stanfordnlp/stanza-ro

## Resumen

Stanza-ro es el paquete de modelos lingüísticos de Stanza para el rumano, desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas para el análisis lingüístico de texto en crudo que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. Este repositorio concreto contiene los modelos entrenados para el procesamiento del rumano dentro del ecosistema Stanza, empaquetados para su uso con la librería `stanza` (versión del modelo 1.16.0).

El modelo se publica bajo licencia Apache 2.0 y está pensado para pipelines de NLP clásico: segmentación de frases, tokenización, lematización, etiquetado morfosintáctico (POS/UPOS), análisis de dependencias y reconocimiento de entidades nombradas. No es un modelo generativo ni un LLM, sino un conjunto de modelos de clasificación de tokens y parsing entrenados específicamente para el rumano.

Su relevancia radica en que ofrece un procesamiento lingüístico de calidad para una lengua de recursos medios como el rumano, con una API unificada y modelos preentrenados listos para usar sin necesidad de entrenamiento adicional. El tamaño del repositorio (5,8 GB) refleja que empaqueta varios modelos (tokenizador, lematizador, tagger, parser y NER) junto con sus embeddings y vocabularios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (BiLSTM/CNN para tokenización, POS y NER; parser de dependencias neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos por frases) |
| Tipos de cuantizacion | no disponible (pesos PyTorch estándar) |
| Idiomas soportados | rumano (ro) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (`.pt`) empaquetados para la librería Stanza |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura en pipeline donde cada tarea lingüística se resuelve con un modelo neuronal independiente: tokenización y segmentación de frases, lematización (basada en edit tree / diccionarios y modelos neuronales), etiquetado POS/UPOS con redes BiLSTM sobre embeddings de palabras y caracteres, análisis de dependencias con un parser neuronal (transición o graph-based según configuración) y reconocimiento de entidades con un tagger BiLSTM-CRF. Los modelos se entrenan sobre treebanks y corpus anotados, en el caso del rumano sobre los datos disponibles en Universal Dependencies y corpus NER asociados.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La información disponible se limita a la versión del modelo (1.16.0) y a la naturaleza del pipeline. Los modelos se generan automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que indica un proceso de empaquetado reproducible pero sin documentación técnica adicional en esta ficha.

## Capacidades

- Tokenización y segmentación de frases en rumano.
- Lematización de palabras rumanas.
- Etiquetado morfosintáctico (POS y UPOS) con rasgos morfológicos.
- Análisis de dependencias sintácticas (parse trees).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes de documentos mediante la API de Stanza.
- Integración con el ecosistema Stanza (Pipeline multi-idioma).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (visión, audio).

## Casos de uso

- Análisis lingüístico de corpus rumanos: extracción de lemas, POS y dependencias para investigación en lingüística computacional o estudios de corpus.
- Preprocesamiento para pipelines de NLP downstream: normalización y anotación lingüística antes de tareas como traducción automática, resumen o búsqueda semántica en rumano.
- Extracción de entidades nombradas en documentos rumanos: identificación de personas, organizaciones y lugares en noticias, informes o textos legales.
- Construcción de índices de búsqueda lingüísticos: uso de lemas y POS para mejorar la recuperación de información en rumano.
- Análisis de sentimiento o clasificación de textos: la anotación POS y de dependencias sirve como features para modelos supervisados.
- Enriquecimiento de bases de datos textuales: anotación automática de grandes volúmenes de texto rumano con información morfosintáctica y de entidades.
- Investigación en sintaxis del rumano: generación de treebanks anotados automáticamente para estudios comparativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al tratarse de modelos neuronales pequeños (BiLSTM/CNN), la inferencia cabe holgadamente en GPUs consumer con 4-8 GB de VRAM, e incluso puede ejecutarse en CPU para volúmenes moderados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); para producción a gran escala se recomienda A100 o H100 por throughput.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas.
- Opciones de despliegue: librería `stanza` (PyTorch), con soporte de CPU y GPU; no está pensado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles; dependen del hardware y del tamaño del documento.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-ro | Rumano | Tokenización, lematización, POS, dependencias, NER | Apache 2.0 | Hugging Face, librería Stanza |
| spaCy (modelo rumano) | Rumano | Tokenización, POS, dependencias, NER | MIT (librería); modelos con licencias variables | spaCy, Hugging Face |
| UDPipe (modelo rumano) | Rumano | Tokenización, lematización, POS, dependencias | Modelos UD con licencias variables | LINDAT, GitHub |
| Trankit (modelo rumano) | Rumano | Pipeline similar a Stanza | Apache 2.0 | GitHub, Hugging Face |

La comparación detallada de rendimiento entre estas alternativas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico para rumano: no funciona con otros idiomas.
- No es un modelo generativo: no produce texto libre ni responde a instrucciones.
- Riesgo de errores en textos con ortografía no estándar, jerga o dominios muy especializados.
- El rendimiento puede degradarse en textos históricos, dialectales o con abundante código mezclado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los corpus subyacentes (UD, NER) si se redistribuyen los datos.
- El repositorio es de gran tamaño (5,8 GB) por empaquetar múltiples modelos; la descarga y el almacenamiento requieren planificación.
- No hay información publicada sobre sesgos específicos del modelo rumano en esta ficha.
- La model card se genera automáticamente y no documenta detalles de entrenamiento ni evaluación.

## Enlaces

- [Hugging Face: stanfordnlp/stanza-ro](https://huggingface.co/stanfordnlp/stanza-ro)
- [Sitio web de Stanza](https://stanfordnlp.github.io/stanza)
- [Repositorio GitHub de Stanza](https://github.com/stanfordnlp/stanza)
- [Repositorio de modelos de Hugging Face para Stanza](https://github.com/stanfordnlp/huggingface-models)
