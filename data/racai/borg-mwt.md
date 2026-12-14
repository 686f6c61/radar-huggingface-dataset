# racai/borg-mwt

## Resumen

BORG MWT es un componente del framework BORG NLP, desarrollado por el equipo RACAI (Research Institute for Artificial Intelligence "Mihai Draganescu", Rumania). Se trata especificamente del modulo de expansion de multiword tokens (MWT), una de las cinco piezas del pipeline BORG junto con tokenizador, etiquetador morfologico, parser de dependencias y lematizador. Su funcion es resolver la correspondencia entre tokens ortograficos y tokens sintacticos en lenguas que contraen preposiciones y articulos, o que fusionan pronombres con verbos.

El modelo se distribuye como un adaptador (adapter) sobre un modelo base y se ha entrenado sobre los mas de 300 treebanks de Universal Dependencies, lo que le confiere cobertura multilingue y capacidad de cambio de codigo automatico. No es un modelo generativo de proposito general: es un componente especializado de analisis linguistico que devuelve estructuras CoNLL-U.

Su relevancia actual radica en que unifica en un unico modelo el procesamiento morfosintactico multilingue con entrenamiento parametro-eficiente, reduciendo el coste de mantener pipelines separados por idioma. El repositorio tiene un tamano de 0.0 GB, lo que sugiere que los pesos del adaptador no estan publicados en este repo o son de muy reducido tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores de parametro-eficiente (PEFT) sobre modelo base; pipeline de componentes especializados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (configurable via `max_seq_length`; truncado de entradas) |
| Tipos de cuantizacion | no disponible; soporta BF16 autocast y fallback a float32 |
| Idiomas soportados | mas de 300 treebanks de Universal Dependencies; deteccion automatica de idioma y cambio de codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptadores PyTorch (checkpoints `best`/`last`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

BORG MWT forma parte de un diseno modular en el que cada tarea del pipeline (tokenizacion, expansion de MWT, etiquetado, parsing y lematizacion) se entrena como un componente independiente mediante adaptadores de parametro-eficiente sobre un modelo base compartido. El entrenamiento se realiza con ficheros CoNLL-U de entrenamiento y desarrollo mediante el comando `borg train --component mwt`, y los checkpoints se guardan en `<model-directory>/mwt/{best,last}`. La configuracion en tiempo de ejecucion se carga desde los adaptadores, incluyendo `BorgConfig.dtype`, que se guarda como cadena y se restaura como dtype de PyTorch.

El paper asociado, "From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training", compara modelos monolingues frente a multilingues bajo entrenamiento parametro-eficiente. El modelo unico entrenado sobre todos los treebanks de UD busca generalizar entre lenguas y manejar cambio de codigo sin necesidad de seleccionar manualmente el idioma. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset mas alla de los treebanks UD.

## Capacidades

- Expansion de multiword tokens: convierte tokens ortograficos en tokens sintacticos segun las convenciones de Universal Dependencies.
- Tokenizacion y segmentacion de frases.
- Analisis morfologico: etiquetado POS y lematizacion.
- Parsing de dependencias.
- Deteccion automatica de idioma y gestion de cambio de codigo.
- Integracion como pipeline de Hugging Face mediante `trust_remote_code=True`.
- API Python nativa (`borg.nlp`) y CLI (`borg`).
- Entrenamiento y publicacion de componentes propios mediante CLI.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo thinking.

## Casos de uso

- Anotacion linguistica de corpus multilingues: el modelo procesa texto en cualquiera de las lenguas cubiertas por UD y devuelve estructuras con tokens expandidos, lemas y dependencias, adecuado para construir treebanks o validar anotaciones existentes.
- Preprocesamiento para pipelines de PLN: la expansion de MWT es un paso previo necesario antes de analisis sintactico en lenguas como el castellano (por ejemplo, "del" a "de" + "el"), lo que mejora la calidad de posteriores tareas de extraccion de informacion.
- Normalizacion de texto para motores de busqueda y recuperacion: la tokenizacion y lematizacion permiten indexar formas canonicas y mejorar la recall en consultas con variantes morfologicas.
- Analisis de documentos con cambio de codigo: en entornos donde se mezclan idiomas (por ejemplo, textos tecnicos con terminos en ingles), la deteccion automatica de idioma evita tener que segmentar manualmente por lengua.
- Investigacion en parsing universal: al cubrir mas de 300 treebanks con un unico modelo, sirve como linea base multilingue para experimentos de comparacion con modelos monolingues.
- Integracion en entornos de produccion con requisitos de licencia permisiva: la licencia Apache 2.0 permite uso comercial y modificacion, y el despliegue puede hacerse via `borg-nlp` sin depender de `trust_remote_code`.
- Formacion y evaluacion de modelos: el CLI permite reentrenar componentes sobre datos propios en formato CoNLL-U, util para adaptar el pipeline a dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un fichero `RESULTS.md` con resultados detallados por treebank, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de adaptadores sobre un modelo base, el consumo depende del modelo base y del lote (`eval_batch_size`, por defecto 32).
- GPU recomendadas: no disponible. El pipeline selecciona el dispositivo local por defecto y permite forzar CPU con `device=-1`.
- Compatibilidad con GPU de consumo: no confirmada; al no publicarse el tamano del modelo base ni de los adaptadores, no puede determinarse.
- Opciones de despliegue: paquete `borg-nlp` via pip, API `borg.nlp`, pipeline de Transformers con `trust_remote_code=True`, y CLI `borg` para entrenamiento y publicacion.
- Latencia y throughput: no disponibles. Se recomienda reducir `eval_batch_size` si la inferencia excede la memoria disponible y desactivar barras de progreso con `show_progress=False` en produccion.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura linguistica | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BORG MWT (racai/borg-mwt) | Adaptador PEFT para expansion de MWT | 300+ treebanks UD | no disponible | Apache 2.0 | Hugging Face, pip |
| Stanza (Stanford) | Pipeline neuronal multi-tarea | 70+ idiomas | no aplica | Apache 2.0 | pip, GitHub |
| spaCy (modelos entrenados) | Pipeline industrial | 20+ idiomas | no aplica | MIT | pip, GitHub |
| UDPipe | Pipeline UD | 50+ idiomas | no aplica | MPL 2.0 | GitHub, web |

La comparacion es orientativa: BORG MWT es un componente especializado dentro de un framework mayor, mientras que las alternativas son pipelines completos. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en analisis linguistico: no genera texto ni responde preguntas; no debe evaluarse como un LLM.
- El repositorio tiene 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que el repo solo contiene configuracion.
- La carga via Transformers requiere `trust_remote_code=True`, lo que ejecuta codigo del repositorio remoto; debe revisarse antes de habilitarlo en produccion.
- El rendimiento depende de la cobertura de Universal Dependencies: lenguas con pocos treebanks o dominios muy alejados del corpus UD pueden degradar la precision.
- Las entradas se truncan en `max_seq_length`; textos largos requieren segmentacion previa.
- No se detallan sesgos conocidos ni tasas de error por idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los treebanks UD subyacentes si se redistribuyen datos derivados.
- El fallback a float32 cuando el dispositivo no soporta BF16 autocast puede aumentar el consumo de memoria y reducir el throughput.

## Enlaces

- Hugging Face: https://huggingface.co/racai/borg-mwt
- Repositorio GitHub: https://github.com/racai-ai/borg-nlp
- Paper (PDF): https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Universal Dependencies: https://universaldependencies.org/
- Resultados por treebank: RESULTS.md (referenciado en la model card, no enlazado directamente)
