# racai/borg

## Resumen

BORG (Borg Cube) es un pipeline de procesamiento del lenguaje natural desarrollado por RACAI (Instituto de Investigacion para la Inteligencia Artificial, Rumania). No es un modelo generativo de lenguaje, sino un sistema completo de anotacion linguistica que cubre tokenizacion, expansion de tokens multi-palabra (MWT), etiquetado morfosintactico (POS), analisis de dependencias y lematizacion. Se distribuye como pipeline de Transformers con codigo remoto y como paquete Python independiente (`borg-nlp`).

El modelo se entrena sobre los mas de 300 treebanks de Universal Dependencies, lo que le permite operar de forma multilingue con deteccion automatica de idioma y cambio de codigo. La arquitectura subyacente emplea adaptadores de parametros eficientes sobre un modelo base transformer, con componentes especializados por tarea (tokenizer, mwt, tagger, parser, lemmatizer) que se cargan de forma modular.

Su relevancia reside en unificar en un unico pipeline tareas que tradicionalmente requieren herramientas separadas, con soporte para inferencia por lotes, CLI y publicacion de adaptadores en el Hub. El repositorio tiene un tamano de 0.0 GB porque solo contiene configuracion y codigo remoto; los pesos reales residen en repositorios de componentes separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores de parametros eficientes (PEFT); pipeline modular por componentes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (truncado configurable via `max_seq_length`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (entrenado sobre 300+ treebanks de Universal Dependencies); deteccion automatica de idioma |
| Licencia | no disponible |
| Formato de pesos | adaptadores PyTorch; configuracion y codigo remoto en el repo base |

## Arquitectura y entrenamiento

BORG se organiza como un pipeline de componentes encadenados: tokenizador, expansor de tokens multi-palabra, etiquetador POS, analizador de dependencias y lematizador. Cada componente se entrena de forma independiente sobre ficheros CoNLL-U y se empaqueta como adaptador. El entrenamiento se realiza con `borg train --component <nombre>`, guardando checkpoints en subcarpetas `best/` y `last/`. La configuracion en tiempo de ejecucion se carga desde los adaptadores, incluyendo `BorgConfig.dtype`, que se restaura como dtype de PyTorch con fallback a float32 si el dispositivo no soporta autocast BF16.

El articulo asociado compara modelos monolingues frente a multilingues usando entrenamiento con parametros eficientes, lo que sugiere que el modelo base se comparte entre idiomas y las adaptaciones se realizan mediante adaptadores de bajo rango. La inferencia procesa lotes de hasta `eval_batch_size` frases (32 por defecto) y trunca las entradas en `max_seq_length`. No se dispone de datos sobre numero de tokens de entrenamiento ni composicion exacta del dataset mas alla de los treebanks de UD.

## Capacidades

- Tokenizacion y segmentacion de frases.
- Expansion de tokens multi-palabra (MWT).
- Etiquetado morfosintactico (POS tagging).
- Analisis de dependencias sintacticas (dependency parsing).
- Lematizacion.
- Deteccion automatica de idioma y cambio de codigo.
- Uso como pipeline de Hugging Face (`transformers.pipeline`) con `trust_remote_code`.
- Uso como paquete Python independiente (`borg-nlp`) y via CLI.
- Entrenamiento y publicacion de componentes propios.
- No soporta generacion de texto, razonamiento, codigo, vision ni tool calling.

## Casos de uso

- Anotacion linguistica de corpus: procesar grandes volumenes de texto para generar arboles de dependencias y etiquetas POS en formato CoNLL-U, aprovechando el procesamiento por lotes de hasta 32 frases.
- Preprocesamiento para pipelines de NLP downstream: tokenizar y lematizar texto antes de tareas de busqueda, clasificacion o extraccion de informacion.
- Analisis sintactico multilingue: aplicar el mismo pipeline a textos en distintos idiomas sin configuracion manual, gracias a la deteccion automatica de idioma.
- Construccion de recursos linguisticos: generar datos anotados para entrenar otros modelos o para estudios de linguistica computacional.
- Integracion en aplicaciones de extraccion de conocimiento: usar el analisis de dependencias para identificar relaciones sujeto-verbo-objeto en textos.
- Procesamiento de texto con cambio de codigo: manejar documentos que mezclan idiomas, un escenario frecuente en redes sociales y foros.
- Automatizacion via CLI: incorporar la anotacion en scripts de procesamiento batch o pipelines de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un fichero `RESULTS.md` con resultados detallados por treebank, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible. Al tratarse de adaptadores sobre un modelo base transformer de tamano no especificado, el consumo depende del componente y del modelo base.
- GPU recomendadas: no disponible. El pipeline selecciona el dispositivo local por defecto; `device=-1` fuerza CPU.
- Compatibilidad con GPU consumer: no confirmada; depende del modelo base subyacente.
- Opciones de despliegue: `transformers.pipeline` con `trust_remote_code`, paquete `borg-nlp`, CLI `borg`, y carga desde directorio local via `model_path`.
- Latencia y throughput: no disponibles. El rendimiento se puede ajustar reduciendo `eval_batch_size` si la inferencia excede la memoria disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BORG (racai/borg) | Pipeline NLP (tokenizacion, POS, parsing, lematizacion) | Multilingue (300+ treebanks UD) | no disponible | no disponible | Hugging Face + pip |
| Stanza (Stanford) | Pipeline NLP | Multilingue (70+ idiomas) | no aplica | Apache 2.0 | pip, GitHub |
| spaCy | Pipeline NLP | Multilingue | no aplica | MIT | pip, GitHub |
| UDPipe | Pipeline NLP | Multilingue (UD) | no aplica | MPL 2.0 | pip, GitHub |

La comparativa se limita a la categoria funcional, ya que no se dispone de datos de rendimiento de BORG para contrastar. Stanza y UDPipe cubren parsing y etiquetado sobre UD con licencias permisivas conocidas; BORG declara cobertura de 300+ treebanks pero su licencia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no responde preguntas.
- Requiere `trust_remote_code=True` en el pipeline de Transformers, lo que ejecuta codigo del repositorio del Hub; debe revisarse antes de habilitarlo.
- La licencia no esta disponible, lo que impide confirmar si el uso comercial esta permitido.
- El repositorio base no contiene pesos (0.0 GB); los adaptadores se descargan de repositorios de componentes separados.
- El rendimiento depende de la cobertura de Universal Dependencies para cada idioma; idiomas con pocos treebanks pueden tener peor calidad.
- Riesgo de errores en textos con ortografia no normativa, jerga o dominios alejados de los corpus de entrenamiento.
- La longitud de contexto no esta documentada; las entradas se truncan en `max_seq_length`.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible validar su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/racai/borg
- Repositorio oficial: https://github.com/racai-ai/borg-nlp
- Paquete PIP: `borg-nlp`
- Universal Dependencies: https://universaldependencies.org/
- Articulo: From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training (Boroș, Tiberiu y Chivereanu), PDF en https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Resultados por treebank: RESULTS.md (referenciado en la model card, no enlazado directamente)
