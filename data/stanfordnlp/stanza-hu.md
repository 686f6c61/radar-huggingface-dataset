# stanfordnlp/stanza-hu

## Resumen

Stanza-hu es el paquete de modelos de análisis lingüístico para húngaro del proyecto Stanza, desarrollado por el Stanford NLP Group. No es un modelo generativo, sino una colección de modelos de etiquetado de tokens y análisis sintáctico (tokenización, lematización, POS tagging, dependencias y reconocimiento de entidades) entrenados específicamente para el húngaro. La librería Stanza expone estos modelos a través de una pipeline de procesamiento de lenguaje natural que va del texto bruto al análisis sintáctico y de entidades.

La relevancia de este repositorio radica en que ofrece una pipeline completa y mantenida para una lengua de morfología aglutinante y rica en flexión como el húngaro, un idioma con relativamente pocos recursos NLP de calidad. El repositorio ocupa 6,2 GB, lo que refleja que contiene los pesos de varios componentes del pipeline (tokenizador, tagger, lematizador, parser y NER) más que un único modelo. La versión empaquetada es la 1.16.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos neuronales de etiquetado de tokens y análisis sintáctico; la model card no detalla arquitecturas por componente) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Húngaro (hu) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propietarios de Stanza (cargados mediante la librería `stanza`; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los componentes ni sobre el corpus de entrenamiento, el número de tokens utilizados o si hubo etapas de ajuste fino con RLHF o DPO. Stanza, como proyecto, emplea modelos neuronales (redes recurrentes y transformers según el componente y la versión) para las tareas de tokenización, etiquetado morfosintáctico, lematización, análisis de dependencias y reconocimiento de entidades nombradas. El repositorio está etiquetado como `token-classification` y se distribuye a través de la librería `stanza`, con versión 1.16.0 etiquetada como `v1.16.0`.

El paquete se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la model card indica que fue actualizada el 20 de diciembre de 2026. No se documentan innovaciones técnicas específicas para la variante húngara en la información disponible.

## Capacidades

- Tokenización de texto en húngaro.
- Etiquetado de partes de la oración (POS tagging) y rasgos morfológicos.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto bruto a análisis lingüístico estructurado mediante la pipeline de Stanza.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Análisis lingüístico de corpus húngaros: procesar textos académicos o periodísticos en húngaro para obtener POS tags, lemas y árboles de dependencias, útil en investigación lingüística y estudios de morfología aglutinante.
- Extracción de entidades en documentos húngaros: aplicar el componente NER sobre contratos, noticias o informes para identificar personas, organizaciones y lugares.
- Preprocesamiento para pipelines de búsqueda y recuperación: lematizar y etiquetar documentos húngaros antes de indexarlos, mejorando la coincidencia entre consultas y documentos.
- Construcción de datasets anotados: generar anotaciones automáticas de dependencias y POS sobre grandes volúmenes de texto húngaro para entrenar o evaluar otros modelos.
- Análisis de opiniones y redes sociales en húngaro: segmentar y analizar sintácticamente publicaciones para estudios de sentimiento o discurso a nivel de cláusula.
- Normalización y limpieza de texto para TTS o ASR: usar la tokenización y lematización como paso previo en sistemas de voz en húngaro.
- Enseñanza y herramientas educativas de húngaro: mostrar análisis gramatical automático de frases para estudiantes y profesores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio completo ocupa 6,2 GB, por lo que el almacenamiento en disco debe contemplar ese tamaño más el espacio de la caché de Stanza.
- VRAM estimada para inferencia: no disponible en la información proporcionada; depende de qué componentes del pipeline se carguen y del lote de procesamiento.
- GPU recomendadas: no disponible. Los modelos de Stanza suelen ejecutarse en CPU para volúmenes moderados y en GPU para procesamiento por lotes, pero no hay datos específicos para esta variante.
- Opciones de despliegue: mediante la librería `stanza` (Python). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo en formato GGUF o safetensors estándar.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-hu (este modelo) | Húngaro | Pipeline lingüística completa (tokenización, POS, lemas, dependencias, NER) | Apache 2.0 | Hugging Face, librería `stanza` |
| spaCy `hu_core_news_*` | Húngaro | Pipeline lingüística (tokenización, POS, lemas, dependencias, NER) | MIT (modelos) | Repositorio de spaCy |
| UDPipe (modelos húngaros) | Húngaro | Tokenización, POS, lemas, dependencias | Según modelo (habitualmente CC BY-SA o similar) | Repositorio de UDPipe |
| HuBERT / XLM-R ajustados | Húngaro | Representaciones y tareas específicas (clasificación, NER) | Según checkpoint | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer diferencias cuantitativas entre estas alternativas.

## Limitaciones y advertencias

- Modelo específico para húngaro: no debe esperarse buen rendimiento en otros idiomas.
- No es un modelo generativo ni conversacional; no sirve para generación de texto, resumen ni diálogo.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible, aunque al ser un modelo de etiquetado, los errores se manifiestan como anotaciones incorrectas más que como contenido inventado.
- La model card no detalla la composición del corpus de entrenamiento ni su cobertura de dominios (formal, coloquial, técnico), por lo que el rendimiento fuera de dominio es incierto.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- El repositorio es grande (6,2 GB) y se actualiza automáticamente; conviene fijar la versión (`v1.16.0`) para reproducibilidad en producción.
- No se documentan límites de longitud de contexto; el procesamiento se realiza por frases o documentos segmentados por la propia pipeline.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hu
- Web del proyecto Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generación de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
