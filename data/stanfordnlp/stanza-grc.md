# stanfordnlp/stanza-grc

## Resumen

Stanza-grc es el paquete de modelos de procesamiento del lenguaje natural que el proyecto Stanza (Stanford NLP) publica para el griego antiguo (codigo ISO 639-3 `grc`). No se trata de un modelo generativo unico, sino de una coleccion de modelos de etiquetado linguistico (tokenizacion, lematizacion, POS tagging, analisis de dependencias y reconocimiento de entidades) empaquetados bajo la libreria Stanza y distribuidos en una unica tarjeta de Hugging Face. El autor es el grupo Stanford NLP, que mantiene Stanza como una de las suites de analisis linguistico multilingue mas utilizadas en humanidades digitales y linguistica computacional.

El modelo resuelve el problema del analisis morfosintactico automatico de textos en griego antiguo, una lengua con escasez de recursos anotados y gran variabilidad dialectal y cronologica (desde Homero hasta el griego tardio). Su relevancia actual reside en que permite procesar corpus clasicos a escala (por ejemplo, el corpus del Perseus Digital Library o ediciones de la Patristica) sin necesidad de anotacion manual, facilitando tareas de filologia computacional, busqueda lematizada y construccion de treebanks.

La arquitectura subyacente es la de los modelos neuronales de Stanza (redes BiLSTM con embeddings contextuales), entrenada especificamente para `grc`. El repositorio ocupa 5,4 GB, lo que refleja el conjunto de pesos y recursos empaquetados. La version de modelo es la 1.16.0 y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos neuronales de Stanza (tokenizacion, POS, lematizacion, dependencias y NER basados en BiLSTM) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oracion, no ventana fija publicada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Griego antiguo (`grc`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propietarios de Stanza (cargados via la libreria `stanza`; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza emplea una pipeline neuronal en cascada: tokenizacion, etiquetado de POS y rasgos morfologicos, lematizacion y analisis de dependencias sintacticas, ademas de un componente de reconocimiento de entidades nombradas. Los componentes se basan en redes BiLSTM con embeddings de palabras y caracteres, y en versiones recientes incorporan embeddings contextuales. Cada idioma dispone de modelos entrenados sobre treebanks y corpus anotados especificos; en el caso del griego antiguo, el entrenamiento se apoya en los recursos anotados disponibles en el ecosistema Universal Dependencies y en corpus clasicos anotados por la comunidad.

No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables, por otra parte, a una tarea de etiquetado supervisado). La model card indica que la tarjeta y el repositorio se generaron automaticamente con el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y que la version empaquetada es la 1.16.0.

## Capacidades

- Tokenizacion de texto en griego antiguo.
- Etiquetado de partes de la oracion (POS) y rasgos morfologicos.
- Lematizacion de formas griegas.
- Analisis de dependencias sintacticas (parseo).
- Reconocimiento de entidades nombradas (segun los componentes incluidos en el paquete).
- Procesamiento por lotes de corpus mediante la API de Stanza.
- No es un modelo generativo: no produce texto, no razona y no responde a instrucciones.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas a `grc`; para otros idiomas deben usarse los paquetes correspondientes de Stanza.

## Casos de uso

- Filologia computacional sobre corpus clasicos: procesar ediciones digitales de Homero, Herodoto o los evangelios para obtener lemas, POS y dependencias, permitiendo busquedas lematizadas y estudios de frecuencia.
- Construccion y enriquecimiento de treebanks: generar anotaciones automaticas que luego se revisan manualmente para ampliar recursos anotados de griego antiguo.
- Busqueda lematizada en bibliotecas digitales: integrar el modelo en el backend de repositorios como Perseus para que una busqueda por lema recupere todas las formas flexionadas.
- Analisis estilistico y de autoria: extraer patrones sintacticos y de POS para comparar registros (epica, historiografia, prosa atica) o estudiar la evolucion del griego.
- Docencia y aprendizaje de griego: generar analisis morfosintacticos automaticos que sirvan de apoyo a estudiantes en plataformas de lectura asistida.
- Extraccion de entidades en textos historicos: identificar nombres de personas, lugares y divinidades en corpus patristicos o historicos para construir indices y grafos de conocimiento.
- Preprocesado para pipelines de NLP historico: usar las anotaciones como entrada para tareas posteriores (resolucion de correferencia, alineamiento de traducciones, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio de 5,4 GB incluye todos los recursos empaquetados, pero el consumo en ejecucion depende de los componentes cargados y del tamano de lote.
- GPU recomendadas: una GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente para procesar corpus a velocidad razonable; para lotes grandes se recomienda A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de configuraciones, dado que los modelos de Stanza son de tamano moderado comparados con LLM generativos.
- Opciones de despliegue: libreria `stanza` (Python) como via principal; no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stanfordnlp/stanza-grc | Griego antiguo | Pipeline linguistico (tokenizacion, POS, lemas, dependencias, NER) | no disponible | no aplica | Apache 2.0 | Hugging Face, libreria Stanza |
| spaCy (modelos para lenguas modernas) | Multiples lenguas modernas | Pipeline linguistico | no disponible | no aplica | MIT | GitHub, pip |
| UDPipe (modelos Universal Dependencies) | Multiples, incluido griego antiguo en UD | Tokenizacion, POS, lemas, dependencias | no disponible | no aplica | varía por modelo | GitHub, web |

La comparacion con alternativas de la misma categoria es limitada porque los paquetes de Stanza estan especializados por idioma y su rendimiento depende del treebank de entrenamiento. No se dispone de datos comparativos de precision en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en una unica lengua (`grc`); no debe usarse para griego moderno ni otras lenguas.
- No es un modelo generativo: no responde a prompts ni produce texto libre.
- Riesgo de errores en formas ambiguas, hapax y variantes dialectales poco representadas en el corpus de entrenamiento.
- El rendimiento puede degradarse en textos muy alejados del registro del treebank de entrenamiento (por ejemplo, griego tardio o bizantino).
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus subyacentes utilizados en el entrenamiento.
- El repositorio es grande (5,4 GB) y la carga inicial puede ser lenta en entornos con recursos limitados.
- La tarjeta se genera automaticamente; la documentacion detallada de cada componente debe consultarse en la web y el repositorio de Stanza.
- No se han publicado metricas de rendimiento en la informacion disponible, por lo que la evaluacion en produccion requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-grc
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
