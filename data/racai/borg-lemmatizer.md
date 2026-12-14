# racai/borg-lemmatizer

## Resumen

Borg lemmatizer es un componente del framework BORG NLP desarrollado por RACAI (Research Institute for Artificial Intelligence "Mihai Draganescu", Rumania). Se trata de un adaptador especializado en lematizacion dentro de una arquitectura modular que descompone el procesamiento linguistico en cinco componentes independientes: tokenizador, expansor de tokens multi-palabra (MWT), etiquetador morfologico (tagger), analizador de dependencias (parser) y lematizador. Este repositorio contiene unicamente el adaptador del lematizador, que debe combinarse con el resto de componentes para funcionar como pipeline completo.

El modelo se enmarca en el paper "From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training", que aborda el entrenamiento con tecnicas de eficiencia de parametros (adapters) sobre los mas de 300 treebanks de Universal Dependencies. La propuesta central es un unico modelo multilingue capaz de procesar mas de 300 conjuntos de datos de dependencias universales, con deteccion automatica de cambio de codigo y de idioma.

La relevancia de este componente reside en su enfoque de eficiencia: en lugar de un modelo monolitico, se publican adaptadores ligeros por componente que pueden cargarse mediante la libreria `borg-nlp` o como pipeline de Transformers con `trust_remote_code`. El repositorio ocupa 0,2 GB, lo que sugiere un adaptador de bajo rango acoplado a una base compartida, aunque la model card no detalla el tamano de la base ni el numero de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adapters de eficiencia de parametros (PEFT); componente de lematizacion dentro del pipeline BORG |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona truncado por `max_seq_length` sin especificar valor) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue; entrenado sobre los mas de 300 treebanks de Universal Dependencies con deteccion automatica de idioma y cambio de codigo |
| Licencia | no disponible |
| Formato de pesos | adapters (compatible con la libreria `adapters`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El componente sigue la filosofia del framework BORG: un modelo base compartido con adaptadores especificos por tarea. El lematizador se entrena de forma independiente mediante el comando `borg train --component lemmatizer`, que consume ficheros CoNLL-U de entrenamiento y desarrollo y guarda checkpoints en `<model-directory>/lemmatizer/{best,last}`. El entrenamiento emplea tecnicas de eficiencia de parametros (PEFT), tal como indica el titulo del paper asociado, lo que permite cubrir un inventario linguistico muy amplio (mas de 300 treebanks) sin multiplicar el coste de almacenamiento.

La configuracion en tiempo de ejecucion se carga desde los propios adaptadores mediante `BorgConfig`, que incluye el tipo de dato (`dtype`) para autocast. Si el dispositivo no soporta BF16, la inferencia emite un aviso y recurre a float32. El pipeline procesa las entradas en lotes de hasta `eval_batch_size` frases (32 por defecto) y trunca las secuencias a `max_seq_length`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Lematizacion morfologica: devuelve la forma canonica (lema) de cada token a partir de su analisis morfologico.
- Procesamiento multilingue: cubre los mas de 300 treebanks de Universal Dependencies en un unico modelo.
- Deteccion automatica de idioma y de cambio de codigo dentro de una misma frase.
- Integracion en pipeline completo: tokenizacion, expansion de tokens multi-palabra, etiquetado POS, parsing de dependencias y lematizacion.
- API programatica mediante `borg.nlp` (libreria Python) y CLI (`borg train`, `borg upload`).
- Carga como pipeline de Hugging Face Transformers con `trust_remote_code=True` y seleccion de variante mediante `adapter_variant`.
- Soporte de ejecucion en CPU (`device=-1`) o GPU segun hardware local.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso; es un modelo exclusivamente de analisis linguistico.

## Casos de uso

- Anotacion linguistica de corpus: procesar grandes volumenes de texto en varios idiomas para generar capas de lematizacion en formato CoNLL-U, aprovechando el entrenamiento sobre los mas de 300 treebanks de UD.
- Preprocesamiento para recuperacion de informacion: normalizar terminos a su lema antes de indexar en motores de busqueda o sistemas de matching, lo que mejora la cobertura ante variaciones morfologicas.
- Analisis de sentimiento y topic modeling: reducir la dispersion lexica agrupando formas flexionadas bajo su lema, con deteccion automatica de idioma para corpus multilingues.
- Construccion de recursos lexicos: generar listas de lemas y paradigmas a partir de corpus reales para diccionarios, ontologias o bases terminologicas.
- Ensenanza de lenguas y linguistica computacional: obtener analisis morfologico y lema por token para herramientas didacticas o investigacion en sintaxis y morfologia.
- Pipelines de traduccion automatica y posedicion: usar la lematizacion como paso intermedio de normalizacion o para evaluacion de calidad a nivel de lema.
- Procesamiento de texto con cambio de codigo: escenarios bilingues donde el detector integrado identifica el idioma de cada segmento antes de lematizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a un fichero `RESULTS.md` del repositorio de GitHub con resultados detallados por treebank, pero no se incluyen cifras en el material proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio ocupa 0,2 GB, lo que sugiere un adaptador ligero que puede cargarse junto con una base compartida de mayor tamano no especificada.
- GPU recomendadas: no disponible. Al ser un componente PEFT, la huella depende del modelo base sobre el que se apliquen los adaptadores.
- Cabe en GPU de consumo: probablemente si, dado el tamano reducido del repositorio, aunque no se confirma en la documentacion.
- Opciones de despliegue: libreria `borg-nlp` (PIP), CLI `borg`, pipeline de Transformers con `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se procesa en lotes de hasta 32 frases por defecto (`eval_batch_size`), ajustable a la memoria disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| racai/borg-lemmatizer | no disponible | no disponible | Lematizacion multilingue via adapters sobre 300+ treebanks UD | no disponible | Hugging Face (adaptador) |
| Stanza (Stanford NLP) | no disponible | no disponible | Pipeline UD multilingue con modelos por idioma | Apache 2.0 | PIP / GitHub |
| spaCy (modelos linguisticos) | variable por idioma | no disponible | Lematizacion y pipeline por idioma | MIT (libreria); modelos con licencias propias | PIP / GitHub |
| UDPipe (Charles University) | no disponible | no disponible | Pipeline UD entrenado por treebank | Mozilla Public License 2.0 | PIP / GitHub |

La comparativa es orientativa: no se dispone de cifras de rendimiento del modelo BORG en la informacion proporcionada para contrastar con estas alternativas.

## Limitaciones y advertencias

- Es un componente aislado: no funciona como pipeline autonomo sin el resto de adaptadores (tokenizador, MWT, tagger, parser).
- No se especifica la licencia, lo que impide confirmar si el uso comercial esta permitido; es un riesgo relevante para produccion.
- La model card no documenta sesgos conocidos ni tasas de error por idioma; el rendimiento puede variar notablemente entre treebanks.
- Riesgo de alucinacion bajo en tareas de etiquetado, pero posible degradacion en idiomas con pocos datos o en texto fuera de dominio.
- Requiere `trust_remote_code=True` para la carga como pipeline de Transformers, lo que implica ejecutar codigo del repositorio del autor; conviene revisarlo antes de habilitarlo.
- La longitud de contexto (`max_seq_length`) no se especifica, por lo que entradas largas pueden truncarse sin aviso claro.
- Dependencias estrictas: `adapters`, `torch`, `protobuf` y `sentencepiece>=0.1.99`.
- El repositorio muestra 0 descargas y 0 likes, lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/racai/borg-lemmatizer
- Repositorio GitHub del framework: https://github.com/racai-ai/borg-nlp
- Paper asociado: https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Universal Dependencies: https://universaldependencies.org/
- Referencia arXiv: arxiv:2612.10975
