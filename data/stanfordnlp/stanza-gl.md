# stanfordnlp/stanza-gl

## Resumen

Stanza-gl es el paquete de modelos linguisticos de Stanza para el gallego (codigo ISO `gl`), desarrollado por el Stanford NLP Group. Stanza es una coleccion de herramientas de analisis linguistico que cubren desde la tokenizacion hasta el analisis sintactico y el reconocimiento de entidades nombradas, construida sobre arquitecturas neuronales y pensada para ofrecer resultados de estado del arte en decenas de idiomas.

Este repositorio concreto contiene los pesos del pipeline de gallego en formato Stanza, empaquetados para su uso con la libreria `stanza` (version 1.16.0). No es un modelo generativo ni un LLM: es un conjunto de modelos discriminativos de etiquetado de secuencias (token classification) orientados a tareas de procesamiento del lenguaje natural clasico. Su relevancia radica en que el gallego es un idioma con recursos limitados y Stanza ofrece un pipeline completo, gratuito y con licencia permisiva para integrarlo en aplicaciones de analisis textual.

El pipeline incluye segmentacion de frases, tokenizacion, lematizacion, etiquetado morfosintactico (POS), analisis de dependencias y reconocimiento de entidades. El tamano del repositorio (4,6 GB) refleja el conjunto completo de modelos neuronales empaquetados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales recurrentes (BiLSTM) con embeddings contextuales, pipeline multi-etapa de Stanza |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gallego (`gl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch empaquetados para la libreria `stanza` (`.pt`) |

## Arquitectura y entrenamiento

Stanza emplea un pipeline neural en cascada en el que cada etapa (tokenizacion, lematizacion, POS, dependencias, NER) se resuelve con un modelo BiLSTM con embeddings de palabras y de caracteres, entrenado de forma supervisada sobre treebanks y corpus anotados. La version 1.16.0 corresponde a la release actual del proyecto, que agrega y actualiza modelos por idioma de forma periodica.

Los datos de entrenamiento concretos para el gallego (numero de tokens, composicion del corpus, procedencia de las anotaciones) no se detallan en la model card. Stanza se apoya habitualmente en treebanks de Universal Dependencies y corpus de NER, pero no se dispone de cifras especificas en la informacion proporcionada. No se documenta RLHF ni ajuste por preferencias, al tratarse de modelos discriminativos supervisados.

## Capacidades

- Segmentacion de frases y tokenizacion para texto en gallego.
- Lematizacion de formas verbales y nominales.
- Etiquetado morfosintactico (POS) con rasgos gramaticales.
- Analisis de dependencias sintacticas (parseo de constituyentes y dependencias).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes de documentos de texto.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multimodales (vision, audio).

## Casos de uso

- Analisis linguistico de corpus en gallego: extraer lemas, categorias gramaticales y dependencias de grandes volumenes de texto para investigacion linguistica o lexicografia.
- Enriquecimiento de motores de busqueda: indexar documentos gallegos con lematizacion y entidades para mejorar la recuperacion.
- Extraccion de entidades en noticias o documentos administrativos: identificar personas, organizaciones y lugares en textos en gallego.
- Preprocesamiento para pipelines de NLP: usar la tokenizacion y el POS como etapa previa a clasificadores o sistemas de extraccion de relaciones.
- Analisis de opinion y mineria de texto: la anotacion morfosintactica ayuda a construir caracteristicas para clasificadores de sentimiento en gallego.
- Normalizacion y limpieza de texto: la segmentacion de frases y la tokenizacion facilitan tareas de preprocesamiento en aplicaciones de traduccion o resumen.
- Docencia y herramientas linguisticas: construir correctores o asistentes gramaticales basicos aprovechando el etiquetado POS y el parseo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 4,6 GB, pero la carga en memoria de cada etapa del pipeline es menor. Se recomienda al menos 4-8 GB de RAM/VRAM para ejecutar el pipeline completo.
- GPU recomendadas: cualquier GPU con suficiente memoria (GTX 1060 6 GB o superior, RTX 3060, RTX 4090, A100) acelera la inferencia; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas modernas con 6 GB o mas; en CPU es viable para volumenes moderados.
- Opciones de despliegue: libreria `stanza` (Python), con soporte de GPU via PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-gl | Gallego | Tokenizacion, lematizacion, POS, dependencias, NER | Apache 2.0 | Hugging Face / Stanza |
| spaCy (modelos `es`/`pt`) | Espanol / portugues | Tokenizacion, POS, dependencias, NER | MIT | spaCy |
| FreeLing | Multiples (incluye gallego) | Analisis morfosintactico y sintactico | GPL/LGPL | Proyecto FreeLing |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Modelo especifico para gallego: no debe usarse con otros idiomas sin un pipeline adecuado.
- Al ser modelos supervisados, pueden presentar errores en texto informal, redes sociales o dominios muy distintos del corpus de entrenamiento.
- No es un modelo generativo: no produce texto ni responde a instrucciones.
- Riesgo de errores en la lematizacion y el parseo de construcciones ambiguas o poco frecuentes.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento subyacentes.
- El repositorio es grande (4,6 GB); la descarga y el almacenamiento deben planificarse.
- No se documentan sesgos especificos ni evaluaciones de robustez en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-gl
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
