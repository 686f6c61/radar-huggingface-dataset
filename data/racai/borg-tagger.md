# racai/borg-tagger

## Resumen

Borg tagger es el componente de etiquetado morfosintactico (part-of-speech tagging) del framework BORG (Bucharest Open Resources for General-purpose NLP), desarrollado por el grupo de investigacion RACAI de la Universidad Politecnica de Bucarest. Forma parte de una suite de componentes (tokenizador, expansor de multiword tokens, tagger, parser de dependencias y lematizador) que en conjunto implementan un pipeline completo de analisis linguistico segun el estandar Universal Dependencies. Este repositorio concreto contiene unicamente el adaptador del tagger, no el modelo completo.

El modelo se apoya en la libreria `adapters` sobre un transformer base y se distribuye como un adaptador de parametros eficientes (PEFT), lo que reduce drasticamente el peso respecto a un ajuste fino completo. Segun la model card, el sistema se ha entrenado sobre los mas de 300 treebanks de Universal Dependencies, lo que le permite operar de forma multilingue con deteccion automatica de idioma y cambio de codigo. El repositorio ocupa 1,1 GB.

Es relevante para equipos que necesitan un analizador morfosintactico multilingue unificado, con licencia Apache 2.0 y empaquetado como libreria Python (`borg-nlp`) y como pipeline de Transformers. No es un modelo generativo: es un modelo discriminativo de etiquetado secuencial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores PEFT (libreria `adapters`), componente tagger del framework BORG |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; la inferencia trunca las entradas a `max_seq_length` |
| Tipos de cuantizacion | no disponible (se menciona soporte de BF16 autocast y fallback a float32) |
| Idiomas soportados | mas de 300 treebanks de Universal Dependencies; deteccion automatica de idioma y cambio de codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | adaptadores PEFT (compatible con la libreria `adapters`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El tagger es un componente de etiquetado morfosintactico construido sobre un transformer base al que se le aplican adaptadores de parametros eficientes mediante la libreria `adapters`. El framework BORG entrena cada componente de forma independiente sobre ficheros CoNLL-U de entrenamiento y desarrollo, y en este caso el entrenamiento cubre los mas de 300 treebanks de Universal Dependencies, lo que da lugar a un unico modelo multilingue con deteccion automatica de idioma y gestion de cambio de codigo.

La model card referencia un paper titulado "From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training", que compara modelos monolingues frente a multilingues con entrenamiento eficiente en parametros. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (poco probables en una tarea discriminativa de etiquetado). El entrenamiento se realiza con el comando `borg train --component tagger`, que guarda checkpoints en `<model-directory>/tagger/{best,last}`.

## Capacidades

- Etiquetado morfosintactico (POS tagging) segun el esquema de Universal Dependencies.
- Analisis morfologico multilingue sobre mas de 300 treebanks.
- Deteccion automatica de idioma y gestion de cambio de codigo dentro del texto.
- Integracion en un pipeline completo junto con tokenizador, expansor de multiword tokens, parser de dependencias y lematizador.
- Uso como pipeline de Hugging Face Transformers con `trust_remote_code=True`, o mediante la API nativa `borg.nlp`.
- Soporte de procesamiento por lotes (hasta `eval_batch_size` frases, por defecto 32).
- Soporte de CPU y GPU (seleccion automatica de dispositivo; `device=-1` fuerza CPU).
- Entrenamiento y publicacion de adaptadores propios mediante CLI (`borg train`, `borg upload`).

## Casos de uso

- Preprocesado linguistico para pipelines de NLP: el tagger etiqueta cada token con su categoria gramatical, sirviendo como paso previo a parsing, extraccion de entidades o analisis de sentimiento en corpus multilingues.
- Analisis de corpus de investigacion: al cubrir mas de 300 treebanks de Universal Dependencies, permite anotar corpus heterogeneos con un unico modelo y esquema consistente, facilitando estudios comparativos entre lenguas.
- Construccion de treebanks y anotacion asistida: equipos de linguistica computacional pueden usar el tagger para preanotar textos y corregir manualmente, reduciendo el coste de anotacion.
- Procesamiento de texto con cambio de codigo: en entornos donde los usuarios mezclan idiomas (por ejemplo, redes sociales o atencion al cliente multilingue), la deteccion automatica de idioma permite etiquetar sin segmentar previamente por lengua.
- Integracion en aplicaciones Python de analisis textual: mediante `pip install borg-nlp` y la API `borg.nlp`, se puede incorporar el etiquetado en herramientas de busqueda, indexacion o mineria de texto.
- Extraccion de caracteristicas linguisticas para modelos downstream: las etiquetas POS y la informacion morfologica pueden alimentar clasificadores o sistemas de reglas en tareas como correccion gramatical o traduccion asistida.
- Ensenanza de lenguas asistida por ordenador: el etiquetado morfosintactico permite generar ejercicios o resaltar categorias gramaticales en textos de estudiantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un fichero `RESULTS.md` del repositorio de GitHub con resultados detallados por treebank, pero dichos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio de adaptadores ocupa 1,1 GB, por lo que el modelo base asociado condiciona el consumo real.
- GPU recomendadas: no especificadas. Al tratarse de un componente de etiquetado con adaptadores, es probable que quepa en GPUs de consumo, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; el soporte de CPU (`device=-1`) y el fallback a float32 sugieren que puede ejecutarse sin GPU.
- Opciones de despliegue: pipeline de Hugging Face Transformers con `trust_remote_code=True`, API nativa `borg.nlp`, instalacion via PIP (`borg-nlp`) o desde GitHub, y CLI `borg`.
- Latencia y throughput: no disponibles. Se procesan lotes de hasta 32 frases por defecto (`eval_batch_size`), ajustable si se excede la memoria.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de etiquetado morfosintactico multilingue.

## Limitaciones y advertencias

- Este repositorio contiene solo el adaptador del tagger; requiere el modelo base y el resto de componentes del framework BORG para un pipeline completo.
- El uso via Transformers `pipeline()` exige `trust_remote_code=True`, lo que ejecuta codigo del repositorio del Hub; debe revisarse antes de habilitarlo en produccion.
- Las entradas se truncan a `max_seq_length`; textos mas largos pierden informacion sin aviso explicito.
- Si el dispositivo no soporta autocast BF16, la inferencia emite una advertencia y usa float32, con mayor consumo de memoria.
- No es un modelo generativo: no produce texto, razonamiento ni codigo; su alcance se limita al etiquetado morfosintactico y tareas linguisticas relacionadas.
- No se especifican sesgos conocidos ni tasas de error por idioma en la informacion disponible; el rendimiento puede variar notablemente entre treebanks.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base subyacente, no indicada en la informacion.
- El repositorio registra 0 descargas y 0 likes, lo que sugiere poca validacion por parte de la comunidad hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/racai/borg-tagger
- Repositorio GitHub del framework: https://github.com/racai-ai/borg-nlp
- Paper citado: https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Universal Dependencies: https://universaldependencies.org/
- arXiv referenciado en tags: arxiv:2612.10975 (no verificado en la informacion disponible)
