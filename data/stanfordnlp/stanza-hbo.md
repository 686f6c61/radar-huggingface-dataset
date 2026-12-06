# stanfordnlp/stanza-hbo

## Resumen

Stanza-hbo es el paquete de modelos de procesamiento del lenguaje natural que el proyecto Stanza de la Universidad de Stanford ha entrenado especificamente para el hebreo antiguo (codigo ISO 639-3 `hbo`). No se trata de un modelo generativo ni de un LLM conversacional, sino de una coleccion de modelos especializados dentro del pipeline de Stanza que cubren tokenizacion, analisis morfologico, lematizacion, etiquetado POS, analisis de dependencias y reconocimiento de entidades nombradas sobre texto en hebreo biblico y otras variedades antiguas del hebreo.

El modelo se distribuye a traves de la libreria `stanza` y se publica en Hugging Face con licencia Apache 2.0. Su relevancia actual radica en que permite aplicar tecnicas modernas de NLP (redes neuronales, analisis sintactico profundo) a un corpus historico de enorme valor filologico, como el texto masoretico, inscripciones y literatura rabinica temprana, donde las herramientas comerciales no ofrecen cobertura.

El repositorio ocupa 2,4 GB, lo que refleja el conjunto completo de modelos y recursos linguisticos (diccionarios, embeddings, pesos) que Stanza empaqueta por idioma. Es un recurso de nicho, orientado a investigadores en humanidades digitales, linguistica historica y estudios biblicos, mas que a aplicaciones de produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de redes neuronales de Stanza (BiLSTM y componentes neuronales para tokenizacion, POS, lematizacion, dependencias y NER); no es un transformer generativo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oracion, no ventana de contexto fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo antiguo (`hbo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de PyTorch gestionados por la libreria `stanza` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es un toolkit de analisis linguistico que encadena varios modelos neuronales entrenados de forma supervisada sobre treebanks y corpus anotados. Para cada idioma, el paquete incluye modelos de tokenizacion y segmentacion de frases, etiquetado de partes de la oracion (POS), rasgos morfologicos (UFeats), lematizacion, analisis de dependencias y, cuando hay datos, reconocimiento de entidades. La arquitectura subyacente combina capas BiLSTM con embeddings de palabras y caracteres, siguiendo el diseno descrito en el paper de Qi et al. (2020) sobre Stanza.

En el caso del hebreo antiguo, los datos de entrenamiento proceden de treebanks anotados manualmente dentro del ecosistema Universal Dependencies y de corpus filologicos especializados. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de ajuste fino adicionales; esa informacion no esta disponible en la documentacion publicada. El repositorio se genera y actualiza de forma automatica mediante el script `hugging_stanza.py`, lo que sugiere que los pesos se regeneran periodicamente a partir de la version vigente de Stanza.

## Capacidades

- Tokenizacion y segmentacion de frases en texto en hebreo antiguo.
- Etiquetado de partes de la oracion (POS tagging) segun el esquema Universal Dependencies.
- Prediccion de rasgos morfologicos (caso, genero, numero, persona, etc.).
- Lematizacion de formas verbales, nominales y partículas.
- Analisis sintactico de dependencias (dependency parsing), incluyendo arboles de dependencias universales.
- Reconocimiento de entidades nombradas (NER), cuando el modelo del idioma lo incluye.
- Procesamiento por lotes y uso programatico a traves de la API de Python de Stanza.
- No soporta generacion de texto, razonamiento conversacional, tool calling ni agentes multi-paso.
- No incluye capacidades de vision ni audio.

## Casos de uso

- Analisis sintactico de corpus biblicos: investigadores pueden cargar el texto masoretico y obtener arboles de dependencias para estudiar estructuras oracionales, concordancia y sintaxis verbal en pasajes concretos.
- Lematizacion masiva de corpus historicos: util para construir indices lexicos y concordancias de formas verbales en hebreo biblico, facilitando busquedas por lema en lugar de por forma superficial.
- Etiquetado morfologico para estudios de linguistica historica: permite cuantificar el uso de determinadas construcciones (por ejemplo, tiempos verbales o estados constructos) en funcion del genero literario o la epoca.
- Enriquecimiento de ediciones digitales: integracion en plataformas de humanidades digitales para anotar automaticamente transcripciones de manuscritos o inscripciones y ofrecer capas de analisis linguistico al usuario final.
- Extraccion de entidades en textos antiguos: identificacion de nombres propios de personas, lugares y divinidades para construir redes prosopograficas o mapas geograficos a partir de corpus.
- Investigacion en traduccion automatica historica: como paso de preprocesamiento para pipelines que alinean el texto hebreo antiguo con traducciones modernas, aprovechando la lematizacion y el analisis de dependencias.
- Docencia y aprendizaje de hebreo biblico: generacion de glosas y analisis gramatical asistido para estudiantes, con la salvedad de que el modelo no sustituye la revision filologica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete completo ocupa 2,4 GB en disco; la inferencia es ligera comparada con LLM generativos.
- VRAM estimada: no disponible de forma oficial; en la practica el pipeline de Stanza para un solo idioma cabe en GPU consumer de gama media (8-12 GB) y funciona tambien en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA (RTX 3060 en adelante) acelera el procesamiento por lotes; para corpus grandes se recomienda A10 o superior.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 2060, RTX 3060 y superiores.
- Opciones de despliegue: libreria `stanza` de Python (unica via oficial); no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y del tamano del lote.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-hbo | Hebreo antiguo | Pipeline NLP (tokenizacion, POS, dependencias, NER) | No aplica | Apache 2.0 | Hugging Face + libreria stanza |
| Modelos de hebreo moderno en Stanza (`stanfordnlp/stanza-he`) | Hebreo moderno | Pipeline NLP equivalente | No aplica | Apache 2.0 | Hugging Face + libreria stanza |
| spaCy con modelos multilingues | Multiples, sin hebreo antiguo especifico | Pipeline NLP | No aplica | MIT (libreria) | pip / spaCy |
| Trankit / UDPipe | Multiples, cobertura variable | Pipeline NLP basado en transformers | No aplica | MIT / GPL segun version | Repositorios propios |

La comparacion directa es limitada porque no existen muchos pipelines NLP dedicados especificamente al hebreo antiguo. Stanza-hbo se distingue por su cobertura especifica y por integrarse en el ecosistema Universal Dependencies, mientras que alternativas como spaCy o UDPipe no ofrecen modelos preentrenados para `hbo`.

## Limitaciones y advertencias

- Modelo de nicho: solo cubre hebreo antiguo; no es util para hebreo moderno ni para otros idiomas.
- No es un modelo generativo: no puede responder preguntas, resumir ni generar texto; solo produce anotaciones linguisticas.
- Riesgo de error en textos no vistos: al entrenarse sobre corpus historicos limitados, puede degradarse en variedades del hebreo antiguo poco representadas (por ejemplo, hebreo de Qumran o inscripciones epigraficas).
- Sesgos de dominio: el corpus de entrenamiento probablemente esta dominado por el texto masoretico, lo que puede introducir sesgos hacia ese registro.
- Alucinacion: no aplica en el sentido generativo, pero puede producir anotaciones incorrectas con alta confianza en formas ambiguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia de los treebanks y recursos subyacentes que Stanza agrega.
- Mantenimiento automatico: el repositorio se regenera periodicamente, por lo que la version de los pesos puede cambiar sin aviso detallado en la model card.
- Documentacion escasa: la model card no detalla hiperparametros, metricas ni composicion del dataset, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hbo
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos en HF: https://github.com/stanfordnlp/huggingface-models
