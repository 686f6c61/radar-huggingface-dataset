# stanfordnlp/stanza-nl

## Resumen

Stanza para neerlandes (`stanfordnlp/stanza-nl`) es el paquete de modelos de analisis linguistico del proyecto Stanza del grupo NLP de la Universidad de Stanford, adaptado al neerlandes. No es un modelo generativo ni un LLM: es una coleccion de modelos de etiquetado de tokens y analisis sintactico que cubren el pipeline clasico de procesamiento del lenguaje natural (tokenizacion, etiquetado POS, lematizacion, analisis de dependencias y reconocimiento de entidades nombradas).

El repositorio se publica con la libreria `stanza` y la etiqueta `token-classification`, con licencia Apache 2.0 y soporte exclusivo para el idioma neerlandes (`nl`). La version empaquetada en este repo es la 1.16.0, con un tamano de repositorio de 18,4 GB, lo que refleja que agrupa varios modelos y recursos (diccionarios, embeddings y pesos de distintos componentes del pipeline) en lugar de un unico checkpoint.

Su relevancia practica esta en que permite obtener analisis linguistico de alta precision sobre texto neerlandes de forma reproducible y con licencia permisiva, algo util para pipelines de extraccion de informacion, indexacion semantica, construccion de corpus anotados y preprocesado de datos en neerlandes, donde la oferta de herramientas abiertas es mas limitada que en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos de etiquetado de tokens y analisis sintactico de Stanza; la model card no detalla la arquitectura interna de cada componente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Neerlandes (`nl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repo de la libreria `stanza`, tamano 18,4 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura concreta de los componentes ni sobre el corpus de entrenamiento, el numero de tokens utilizados o si se aplicaron tecnicas de ajuste como RLHF o DPO. Stanza se describe en su documentacion como una coleccion de herramientas de analisis linguistico que cubren desde texto bruto hasta analisis sintactico y reconocimiento de entidades, con modelos entrenados por idioma.

El repositorio corresponde a la version 1.16.0 del modelo, etiquetada como `v1.16.0`, y fue generado automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. La fecha de ultima actualizacion registrada en la model card es el 20 de diciembre de 2026.

## Capacidades

- Tokenizacion y segmentacion de texto en neerlandes.
- Etiquetado de partes de la oracion (POS tagging).
- Lematizacion.
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER), segun el pipeline estandar de Stanza.
- Procesamiento por lotes de documentos mediante la libreria `stanza`.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de pensamiento, al no ser un modelo generativo.
- Capacidad multilingue limitada al neerlandes en este repositorio concreto.

## Casos de uso

- Preprocesado de corpus neerlandeses para entrenamiento o evaluacion de modelos: el pipeline permite tokenizar, lematizar y etiquetar POS de forma consistente antes de alimentar datos a otros sistemas.
- Extraccion de entidades en documentos administrativos neerlandeses: el componente NER permite identificar personas, organizaciones y lugares en contratos, actas o correspondencia.
- Indexacion y busqueda semantica en neerlandes: la lematizacion y el analisis de dependencias mejoran la normalizacion de consultas y la construccion de indices.
- Analisis sintactico para investigacion linguistica: obtencion de arboles de dependencias sobre corpus academicos en neerlandes.
- Construccion de conjuntos de datos anotados: uso del modelo como etiquetador automatico para preanotar texto que luego se revisa manualmente.
- Sistemas de moderacion o clasificacion de contenido en neerlandes: el etiquetado POS y NER sirve como caracteristica de entrada para clasificadores posteriores.
- Pipelines de traduccion asistida: el analisis morfosintactico del neerlandes puede alimentar reglas de transferencia o validacion de traducciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del componente del pipeline que se cargue y del tamano de los modelos internos, no detallados en la model card.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria `stanza` (instalacion via pip) es el mecanismo previsto; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idiomas | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-nl | Neerlandes | Pipeline linguistico (token-classification) | Apache 2.0 | Hugging Face, libreria `stanza` |
| Modelos de spaCy para neerlandes (`nl_core_news_*`) | Neerlandes | Pipeline linguistico | MIT / CC BY-SA segun modelo | Repositorio de spaCy |
| Modelos de UDPipe para neerlandes | Neerlandes | Analisis morfosintactico | No disponible | Repositorio de UDPipe |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre el idioma neerlandes; no debe usarse con otros idiomas.
- No es un modelo generativo: no responde preguntas ni produce texto libre.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de contexto.
- El repositorio ocupa 18,4 GB, lo que puede suponer un coste de almacenamiento y descarga considerable en entornos con recursos limitados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los recursos incluidos (diccionarios y datos de entrenamiento) si se redistribuye el paquete.
- La fecha de actualizacion registrada (diciembre de 2026) debe verificarse en el repositorio antes de fijar una version en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-nl
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
