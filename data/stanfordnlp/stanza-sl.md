# stanfordnlp/stanza-sl

## Resumen

Stanza-sl es el paquete de modelos de procesamiento linguistico para esloveno (codigo de idioma `sl`) desarrollado por el grupo Stanford NLP dentro del proyecto Stanza, una coleccion de herramientas de analisis linguistico para multiples idiomas. El modelo cubre tareas de tokenizacion, etiquetado morfosintactico (POS), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas, entre otras, y se distribuye como un pipeline de `token-classification` integrado en la libreria Stanza.

El modelo resuelve el problema del analisis linguistico completo de texto en esloveno, desde texto crudo hasta analisis sintactico y reconocimiento de entidades, con modelos de ultima generacion (state-of-the-art) para este idioma. Su relevancia practica radica en que permite procesar corpus y flujos de texto en esloveno con una sola dependencia (Stanza) y una licencia permisiva Apache 2.0, lo que facilita su integracion en pipelines de investigacion y produccion.

El repositorio ocupa 10,8 GB, lo que refleja que contiene los pesos de multiples componentes del pipeline (tokenizador, tagger, lematizador, parser, NER), no un unico modelo. La version documentada es la 1.16.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos neuronales de Stanza para tokenizacion, POS, lematizacion, dependencias y NER) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Esloveno (`sl`) |
| Licencia | Apache 2.0 (con datos externos bajo CC BY-SA 4.0, ver limitaciones) |
| Formato de pesos | Pesos de Stanza (libreria `stanza`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Stanza es un conjunto de herramientas de analisis linguistico que encadena varios modelos neuronales para procesar texto crudo: tokenizacion, etiquetado de partes de la oracion (POS), lematizacion, analisis de dependencias sintacticas y reconocimiento de entidades nombradas (NER). El paquete `stanza-sl` agrupa los modelos especificos para esloveno. No se proporcionan en la informacion disponible detalles sobre la arquitectura interna concreta (tipo de transformer o red neuronal), el numero de parametros, el volumen de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Un aspecto tecnico destacable es que el lematizador de esloveno incorpora entradas derivadas del Lexico Morfologico del Esloveno Sloleks 3.1 (Čibej, Gantar, Dobrovoljc, Krek, Holozan, Erjavec, Romih, Arhar Holdt, Krsnik y Robnik-Šikonja, 2026, repositorio CLARIN.SI). La descripcion de las modificaciones aplicadas a ese lexico se documenta en la pagina de modelos combinados de Stanza. El modelo fue actualizado por ultima vez el 20 de diciembre de 2026 y la version es la 1.16.0.

## Capacidades

- Tokenizacion de texto en esloveno.
- Etiquetado morfosintactico (POS tagging) y analisis morfologico.
- Lematizacion, con apoyo de un lexico derivado de Sloleks 3.1.
- Analisis de dependencias sintacticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante el pipeline de Stanza.
- Integracion como pipeline de `token-classification` en la libreria Stanza.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de razonamiento (thinking).

## Casos de uso

- Analisis morfosintactico de corpus en esloveno: el pipeline permite etiquetar POS y lemas sobre grandes volumenes de texto para investigacion linguistica, con la ventaja de cubrir varias tareas en una sola dependencia.
- Construccion de corpus anotados: tokenizacion, POS, lematizacion y dependencias sintacticas se generan de forma automatica para alimentar estudios de linguistica computacional en esloveno.
- Extraccion de entidades nombradas en documentos: el componente NER permite detectar personas, organizaciones y lugares en textos eslovenos, util para indexacion o analisis de informacion.
- Preprocesamiento para busqueda y recuperacion: la lematizacion y el etiquetado POS mejoran la normalizacion de consultas y documentos en esloveno antes de indexar.
- Analisis sintactico para sistemas de traduccion o generacion: las dependencias sintacticas sirven como caracteristicas en pipelines de traduccion automatica o resumen en esloveno.
- Investigacion en linguistica de corpus: el modelo facilita estudios cuantitativos sobre estructuras gramaticales y vocabulario en esloveno con anotacion automatica reproducible.
- Integracion en aplicaciones de procesamiento de lenguaje natural para esloveno: al distribuirse como libreria Stanza con licencia Apache 2.0, puede incorporarse en productos que necesiten analisis linguistico de este idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 10,8 GB en disco, pero no se indica el consumo de memoria en inferencia ni el desglose por componente.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si el pipeline cabe en tarjetas como RTX 4090 u otras.
- Opciones de despliegue: mediante la libreria Stanza (Python); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones comparables en la informacion proporcionada. Como referencia de categoria, Stanza compite con otras herramientas de analisis linguistico multilingue (por ejemplo, spaCy o UDPipe), pero no se aportan cifras que permitan una comparativa rigurosa de parametros, contexto, rendimiento o licencia.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanza-sl | No disponible | No disponible | No disponible | Apache 2.0 (datos externos CC BY-SA 4.0) | Hugging Face / GitHub Stanza |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en esloveno (`sl`); no cubre otros idiomas.
- La licencia del paquete es Apache 2.0, pero el lematizador incorpora entradas derivadas de Sloleks 3.1 bajo licencia Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0). Esto puede imponer obligaciones de atribucion y compartir-igual en usos que involucren esos datos; conviene revisar la descripcion de modificaciones en la documentacion de Stanza.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluacion de errores en dominios especificos.
- No se documentan limites de longitud de contexto ni comportamiento con textos muy largos.
- El tamano del repositorio (10,8 GB) implica requisitos de almacenamiento y descarga considerables, aunque no se detalla el consumo en memoria.
- No se proporcionan benchmarks publicados en la informacion disponible, por lo que no es posible verificar el rendimiento frente a alternativas.
- El modelo se actualiza periodicamente (ultima actualizacion 2026-12-20, version 1.16.0); fijar la version es recomendable para reproducibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-sl
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Descripcion de modelos combinados (Sloleks): https://stanfordnlp.github.io/stanza/combined_models.html#sloleks
- Lexico Sloleks 3.1 (CLARIN.SI): http://hdl.handle.net/11356/2080
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
