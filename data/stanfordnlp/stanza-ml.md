# stanfordnlp/stanza-ml

## Resumen

Stanza-ml es el paquete de modelos de procesamiento del lenguaje natural que el proyecto Stanza de la Universidad de Stanford publica para el malabar (malayalam, codigo ISO `ml`). No se trata de un modelo generativo ni de un LLM: es un conjunto de modelos especializados de etiquetado y analisis linguistico (tokenizacion, lematizacion, etiquetado POS, analisis de dependencias y reconocimiento de entidades nombradas) empaquetados bajo la libreria Stanza y expuestos en Hugging Face con pipeline `token-classification`.

El modelo lo desarrolla el Stanford NLP Group y se distribuye con licencia Apache 2.0. Su relevancia radica en que cubre una lengua dravidica de bajos recursos (mas de 35 millones de hablantes) con un pipeline linguistico completo y reproducible, algo poco habitual en el ecosistema de PLN. El repositorio tiene un tamano de 0.0 GB, lo que sugiere que los pesos se descargan de forma dinamica desde los servidores de Stanza en el primer uso, no que esten incluidos en el repo de Hugging Face.

Al ser un paquete de modelos de anotacion y no un modelo de lenguaje, sus especificaciones (parametros, contexto, cuantizacion) no aplican en los mismos terminos que en un transformer generativo. La ficha refleja esa naturaleza y marca como "no disponible" los datos que la model card no proporciona.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenizacion, POS, lematizacion, dependencias y NER); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oracion, no de ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | malabar (malayalam, `ml`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (gestionado por la libreria Stanza; el repo de Hugging Face figura con 0.0 GB) |

## Arquitectura y entrenamiento

Stanza es una coleccion de herramientas de analisis linguistico que encadena varios modelos neuronales sobre texto crudo: segmentacion de frases y tokens, etiquetado de partes de la oracion (POS), lematizacion, analisis de dependencias sintacticas y reconocimiento de entidades nombradas. La model card no detalla la arquitectura concreta de cada componente para el malabar, ni el volumen de tokens de entrenamiento, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (poco probables en un pipeline de anotacion). El repositorio se genera de forma automatica mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, y la ultima actualizacion registrada es del 6 de diciembre de 2026.

## Capacidades

- Tokenizacion y segmentacion de frases en malabar.
- Etiquetado de partes de la oracion (POS tagging).
- Lematizacion.
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante la libreria Stanza.
- No incluye generacion de texto, razonamiento, codigo ni matematicas.
- No soporta tool calling ni agentes.
- Capacidad multilingue limitada al malabar en este paquete.

## Casos de uso

- Analisis linguistico de corpus en malabar: permite anotar grandes colecciones de texto con POS, lemas y dependencias para estudios morfosintacticos o construccion de treebanks.
- Extraccion de entidades nombradas: util para identificar personas, organizaciones y lugares en noticias o documentos en malabar y alimentar bases de conocimiento.
- Preprocesamiento para pipelines de PLN: la tokenizacion y lematizacion sirven como etapa previa a tareas de clasificacion, busqueda o indexacion en malabar.
- Investigacion en lenguas dravidicas de bajos recursos: proporciona una linea base reproducible y con licencia permisiva para experimentos academicos.
- Enriquecimiento de motores de busqueda o recuperacion de informacion en malabar, usando lemas y entidades para mejorar la coincidencia.
- Construccion de recursos anotados (treebanks, diccionarios de lemas) para entrenar otros modelos en malabar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser modelos de anotacion de tamano moderado, cabe habitualmente en CPU para uso por lotes.
- GPU recomendadas: no disponible; no requiere GPU para funcionamiento basico.
- Cabe en GPU de consumo: previsiblemente si, aunque no hay datos oficiales.
- Opciones de despliegue: libreria Stanza (Python), con descarga dinamica de modelos; no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-ml | Pipeline de anotacion (Stanza) | Malabar | Apache 2.0 | Hugging Face / Stanza |
| Otros paquetes Stanza por idioma | Pipeline de anotacion (Stanza) | Distintos idiomas | Apache 2.0 | Hugging Face / Stanza |
| Modelos NER/POS especificos para malabar | Anotacion | Malabar | variable | variable |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni responde a instrucciones.
- La cobertura se limita al malabar; no es multilingue dentro de este paquete.
- El rendimiento en dominios muy especificos (texto informal, redes sociales) puede degradarse respecto al texto de entrenamiento estandar.
- Posibles errores de anotacion y propagacion de fallos entre etapas del pipeline (por ejemplo, una tokenizacion incorrecta afecta a POS y dependencias).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes.
- El repositorio figura con 0.0 GB, por lo que los pesos se descargan en tiempo de ejecucion; en entornos sin red o con red restringida hay que prever el aprovisionamiento de los modelos.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ml
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos: https://github.com/stanfordnlp/huggingface-models
