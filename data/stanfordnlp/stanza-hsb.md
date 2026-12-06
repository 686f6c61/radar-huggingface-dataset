# stanfordnlp/stanza-hsb

## Resumen

Stanza-hsb es el paquete de modelos de procesamiento del lenguaje natural de Stanza para el alto sorabo (hsb), una lengua eslava minoritaria hablada en la región de Lusacia, en Alemania. Lo desarrolla el grupo Stanford NLP y forma parte de la colección Stanza, una suite de herramientas de análisis lingüístico que cubre más de 70 idiomas y que ofrece desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas sobre texto en bruto.

El repositorio se publica como un pipeline de `token-classification` dentro de la librería Stanza y contiene los modelos entrenados para las distintas tareas de anotación lingüística del alto sorabo: segmentación de frases y tokens, lematización, etiquetado morfosintáctico (POS/UPOS), análisis de dependencias y reconocimiento de entidades. No es un modelo generativo ni un LLM: es un conjunto de modelos supervisados de tamaño moderado, orientados a la anotación lingüística precisa y eficiente.

Su relevancia radica en que da soporte de PLN de calidad a una lengua de bajos recursos para la que existen pocos recursos anotados, y lo hace con licencia Apache 2.0, lo que permite uso comercial y redistribución. El repositorio ocupa 2,7 GB e incluye todos los pesos del pipeline para el alto sorabo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza basado en redes neuronales (BiLSTM con embeddings de palabras y caracteres para tokenizacion, POS, lematizacion y dependencias; NER con red neuronal propia) |
| Parametros totales | no disponible (repositorio de 2,7 GB con varios modelos del pipeline) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos por frases, sin ventana fija publicada) |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de Stanza/PyTorch) |
| Idiomas soportados | alto sorabo (hsb) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (`.pt`) cargados por la libreria Stanza; no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura neuronal en cascada. La tokenizacion y la segmentacion de frases se resuelven con un modelo BiLSTM sobre embeddings de caracteres; el etiquetado POS y la lematizacion usan un tagger BiLSTM con embeddings de palabra y de caracteres, y el analisis de dependencias se realiza con un parser de transiciones o de grafos neuronal. El reconocimiento de entidades nombradas se apoya en un modelo de clasificacion de tokens sobre las representaciones del pipeline. Todos los componentes se entrenan de forma supervisada sobre treebanks y corpus anotados.

Los datos de entrenamiento concretos para el alto sorabo (numero de tokens, composicion del corpus, procedencia de las anotaciones) no estan detallados en la informacion disponible. El modelo card indica que el repositorio se genera automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y que la ultima actualizacion es del 6 de diciembre de 2026. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de anotacion linguistica y no generativo.

## Capacidades

- Tokenizacion y segmentacion de frases en texto en alto sorabo.
- Etiquetado morfosintactico (POS y UPOS) y rasgos morfologicos.
- Lematizacion de tokens.
- Analisis de dependencias sintacticas (arboles de dependencias universales).
- Reconocimiento de entidades nombradas (clasificacion de tokens).
- Procesamiento por lotes de documentos y anotacion de corpus completos.
- Integracion con la API de Stanza en Python y con el formato CoNLL-U.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling.

## Casos de uso

- Anotacion linguistica de corpus en alto sorabo: el pipeline genera anotaciones CoNLL-U (token, lema, POS, dependencias, NER) listas para investigacion linguistica y corpus paralelos.
- Construccion de treebanks y recursos para lenguas minoritarias: permite ampliar el corpus anotado de alto sorabo de forma semiautomatica y revisar manualmente las salidas.
- Busqueda y extraccion de informacion en textos en alto sorabo: la lematizacion y el etiquetado POS facilitan la indexacion y la busqueda por lema en archivos y bibliotecas digitales.
- Preservacion digital y humanidades digitales: procesamiento de textos historicos y periodisticos en alto sorabo para su catalogacion y analisis.
- Extraccion de entidades para bases de datos culturales: identificacion de personas, lugares y organizaciones en documentos en alto sorabo para enlazarlos con vocabularios controlados.
- Preprocesamiento para tareas posteriores de PLN: la salida del pipeline (tokens, lemas, dependencias) sirve como entrada para clasificadores, sistemas de traduccion o modelos de analisis de sentimiento especificos del idioma.
- Docencia y aprendizaje del alto sorabo: analisis gramatical automatico de oraciones para materiales didacticos y herramientas de apoyo al aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; el repositorio de 2,7 GB incluye todos los modelos del pipeline y puede cargarse en CPU o GPU. En GPU, la huella es moderada (modelos BiLSTM de pocos millones de parametros cada uno), aunque el tamano exacto por componente no esta publicado.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para ejecutar el pipeline; tambien funciona en CPU para procesamiento por lotes.
- Cabe en GPU de consumo: si, en tarjetas como GTX 1060, RTX 2060, RTX 3060 o superiores; el cuello de botella es mas el rendimiento del pipeline que la memoria.
- Opciones de despliegue: libreria Stanza (Python), con soporte de ejecucion en CPU y GPU mediante PyTorch. No hay soporte nativo en vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-hsb | Alto sorabo (hsb) | Tokenizacion, POS, lematizacion, dependencias, NER | Apache 2.0 | Hugging Face, libreria Stanza |
| spaCy (modelos para lenguas eslavas) | Varios idiomas, sin alto sorabo especifico | Tokenizacion, POS, dependencias, NER | MIT | pip, GitHub |
| UDPipe (modelos UD) | Multiples idiomas, incluidos treebanks UD | Tokenizacion, POS, lematizacion, dependencias | MIT / UD | GitHub, web |

La comparacion directa con alternativas para el alto sorabo es limitada porque pocas herramientas ofrecen un pipeline completo especifico para esta lengua. Stanza destaca por integrar todas las tareas en un unico paquete y por su licencia permisiva; las alternativas suelen requerir modelos entrenados a medida o no cubren el alto sorabo de forma nativa.

## Limitaciones y advertencias

- Modelo no generativo: no produce texto, razonamiento ni respuestas conversacionales; su uso esta acotado a la anotacion linguistica.
- Cobertura limitada a un unico idioma (alto sorabo); no es multilingue.
- La calidad depende del corpus de entrenamiento disponible para una lengua de bajos recursos, por lo que puede haber menor precision en dominios o registros alejados de los datos de entrenamiento.
- Riesgo de errores en la tokenizacion y en la lematizacion de formas poco frecuentes, nombres propios y prestamos.
- No se documentan sesgos especificos, pero al entrenarse sobre corpus limitados puede reflejar los sesgos de las fuentes utilizadas.
- Licencia Apache 2.0: permite uso comercial y redistribucion con atribucion; conviene revisar las condiciones de los corpus de origen si se redistribuyen los pesos.
- El repositorio se actualiza automaticamente; conviene fijar una version concreta para reproducibilidad en produccion.
- No hay soporte de cuantizacion ni formatos GGUF, por lo que el despliegue esta ligado a PyTorch y a la libreria Stanza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-hsb
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos: https://github.com/stanfordnlp/huggingface-models
