# stanfordnlp/stanza-el

## Resumen

Stanza-el es el paquete de modelos lingüísticos de Stanza para el griego (código ISO `el`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas para el análisis lingüístico de texto crudo, desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio contiene los pesos concretos para el pipeline de griego. No se trata de un modelo generativo de lenguaje, sino de un conjunto de modelos discriminativos de etiquetado (token classification) que cubren tareas como segmentación de frases, tokenización, lematización, etiquetado POS, dependencias y NER.

El repositorio se publicó en marzo de 2022 y se ha actualizado hasta la versión 1.16.0 (diciembre de 2026). Su tamaño de 6,1 GB refleja que agrupa varios modelos neuronales (no un único transformer generativo). Es relevante para pipelines de procesamiento del griego en producción: análisis morfosintáctico, extracción de entidades y preprocesado lingüístico para sistemas posteriores de búsqueda, traducción o análisis de datos.

La licencia Apache 2.0 permite uso comercial sin restricciones significativas. La interfaz de uso es la librería Stanza (Python), no transformers estándar, y el pipeline declarado en Hugging Face es `token-classification`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos neuronales de etiquetado (token classification) del pipeline Stanza; arquitectura interna concreta no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oración, no ventana fija documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Griego (el) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de Stanza (repo de 6,1 GB); no se indica safetensors ni GGUF |
| Version del modelo | 1.16.0 (tag v1.16.0) |
| Libreria | stanza |
| Pipeline HF | token-classification |
| Descargas | 191 |
| Likes | 1 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni los datos de entrenamiento de este paquete concreto. Stanza, como framework, emplea modelos neuronales para cada etapa del pipeline lingüístico (tokenización, lematización, POS, dependencias y NER), entrenados por separado sobre corpus anotados del idioma correspondiente. En el caso del griego, el repositorio agrupa los pesos de todas esas etapas en un único paquete versionado.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo ajuste por RLHF/DPO (poco probable en un modelo discriminativo de etiquetado). Tampoco se documentan innovaciones técnicas específicas más allá del propio diseño del pipeline Stanza.

## Capacidades

- Tokenización y segmentación de frases en griego.
- Lematización de tokens griegos.
- Etiquetado morfosintáctico (POS tagging).
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante la librería Stanza.
- No es un modelo generativo: no produce texto libre ni razonamiento.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a este paquete: solo griego.
- No incluye visión, audio ni modo thinking.

## Casos de uso

- Preprocesado lingüístico para buscadores en griego: lematización y POS tagging permiten normalizar consultas y documentos antes de indexar, mejorando la recuperación frente a variantes morfológicas del griego.
- Extracción de entidades en noticias y documentos: el componente NER identifica personas, organizaciones y lugares en corpus griegos para alimentar bases de conocimiento o sistemas de vigilancia informativa.
- Análisis sintáctico para investigación lingüística: el pipeline de dependencias permite construir treebanks anotados automáticamente y estudiar estructuras gramaticales del griego a escala.
- Enriquecimiento de datasets para entrenamiento de LLMs: generar anotaciones morfosintácticas y de dependencias sobre texto griego para tareas posteriores de ajuste o evaluación.
- Moderación y análisis de contenido: la tokenización y el etiquetado POS ayudan a detectar patrones lingüísticos y a clasificar texto griego en pipelines de filtrado.
- Digitalización de archivos y bibliotecas: procesar documentos históricos o administrativos en griego para extraer estructura gramatical y entidades, facilitando su catalogación.
- Traducción asistida: usar el análisis de dependencias y lemas como paso previo a sistemas de traducción o como señal de calidad en la evaluación de traducciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el paquete ocupa 6,1 GB en disco, pero el consumo en memoria al cargar solo las etapas necesarias es menor.
- GPU recomendadas: no especificadas en la model card; al ser modelos de etiquetado, pueden ejecutarse en GPU modestas o incluso en CPU.
- Cabe en GPU de consumo: probablemente sí (los modelos de etiquetado de Stanza suelen ser ligeros), aunque no se confirma con datos del repositorio.
- Opciones de despliegue: librería Stanza (Python); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Parametros | Contexto | Licencia |
|---|---|---|---|---|---|
| stanfordnlp/stanza-el | Griego | Pipeline lingüístico (POS, dependencias, NER) | no disponible | no disponible | Apache 2.0 |
| spaCy el_core_news (modelos griegos) | Griego | Pipeline lingüístico | no disponible | no disponible | MIT (spaCy) |
| UDPipe (modelos griegos) | Griego | Tokenización, POS, dependencias | no disponible | no disponible | varía por modelo |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre griego; no es utilizable para otros idiomas.
- No es un modelo generativo: no responde preguntas ni genera texto.
- Riesgo de errores en texto ruidoso, dominios muy específicos o griego antiguo no representado en los datos de entrenamiento (no documentado).
- La model card no detalla sesgos ni evaluación de robustez; se desconoce el comportamiento en variedades dialectales.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias de la librería Stanza.
- El repositorio es grande (6,1 GB); la carga completa puede requerir recursos de disco y memoria considerables.
- No hay información sobre latencia ni throughput para planificación de producción.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-el
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de modelos HF de Stanza: https://github.com/stanfordnlp/huggingface-models
