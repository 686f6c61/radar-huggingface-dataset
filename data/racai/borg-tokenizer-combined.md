# racai/borg-tokenizer-combined

## Resumen

Borg Tokenizer Combined es un componente del framework BORG NLP desarrollado por el equipo RACAI (Research Institute for Artificial Intelligence, Rumania). Se trata concretamente del adaptador de tokenización y segmentación de frases entrenado sobre los más de 300 treebanks de Universal Dependencies, distribuido como un repositorio de adaptadores compatible con la librería `borg-nlp` y con la API `pipeline()` de Transformers. No es un modelo generativo de lenguaje, sino un componente discriminativo de procesamiento lingüístico.

El modelo resuelve el problema del preprocesado lingüístico multilingüe: tokenización, segmentación de frases, expansión de multiword tokens (MWT), etiquetado morfológico, análisis de dependencias y lematización, todo con detección automática de cambio de código y de idioma. Su relevancia radica en que un único conjunto de adaptadores cubre más de 300 treebanks, lo que simplifica despliegues multilingües que de otro modo requerirían un modelo por idioma.

El repositorio ocupa aproximadamente 0,1 GB y se distribuye como adaptadores (no como pesos completos), pensados para cargarse sobre una base compartida o mediante la API `borg.nlp`. La información pública disponible no detalla arquitectura base, número de parámetros ni composición exacta del dataset de entrenamiento más allá de los treebanks de UD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores (parameter-efficient) sobre modelo base; arquitectura base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (los inputs se truncan en `max_seq_length`) |
| Tipos de cuantizacion | no disponible (se menciona soporte de BF16 y fallback a float32) |
| Idiomas soportados | más de 300 treebanks de Universal Dependencies; lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | adaptadores (checkpoints `best/` y `last/`); no se especifica safetensors ni GGUF |

## Arquitectura y entrenamiento

El componente se distribuye como adaptadores de entrenamiento eficiente en parámetros (parameter-efficient training), según el paper asociado "From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training". El entrenamiento se realiza sobre ficheros CoNLL-U de train y dev mediante el comando `borg train --component tokenizer`, que guarda checkpoints en `<model-directory>/<component>/{best,last}`. La configuración en tiempo de ejecución se carga desde los propios adaptadores (`borg_config.json`), y el dtype se guarda como cadena y se restaura como dtype de PyTorch; si el dispositivo no soporta autocast BF16, la inferencia avisa y usa float32.

La innovación principal es el enfoque multilingüe unificado: un solo modelo entrenado sobre todos los treebanks de UD, con detección automática de idioma y de cambio de código, frente a la alternativa de un modelo monolingüe por idioma. El pipeline procesa por lotes de hasta `eval_batch_size` frases (32 por defecto) y trunca las entradas en `max_seq_length`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF/DPO (no aplicable a una tarea de etiquetado).

## Capacidades

- Tokenización y segmentación de frases multilingüe.
- Expansión de multiword tokens (MWT).
- Etiquetado morfológico (part-of-speech tagging) y análisis morfológico.
- Análisis de dependencias (dependency parsing).
- Lematización.
- Detección automática de idioma y de cambio de código (code switching).
- Integración como pipeline de Hugging Face (`pipeline(model="racai/borg", trust_remote_code=True)`).
- Uso mediante librería Python (`borg-nlp`) e interfaz de línea de comandos (CLI).
- Carga desde directorio local o desde el Hub, con caché local de adaptadores.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling.

## Casos de uso

- Preprocesado de corpus multilingües para entrenamiento de modelos: el componente tokeniza y segmenta frases sobre más de 300 treebanks, lo que permite normalizar corpus heterogéneos antes de alimentar pipelines de entrenamiento.
- Análisis sintáctico y morfológico en investigación lingüística: genera árboles de dependencias y etiquetas morfológicas en formato CoNLL-U, útiles para estudios comparativos entre idiomas.
- Construcción de pipelines de PLN en producción: al integrarse como `pipeline()` de Transformers o vía `borg-nlp`, se puede encadenar con etapas posteriores (NER, extracción de relaciones) en flujos de procesamiento de documentos.
- Procesamiento de texto con cambio de código: la detección automática de idioma permite tratar documentos que mezclan lenguas sin segmentar manualmente por idioma.
- Lematización para motores de búsqueda o indexación: reduce formas flexivas a lemas para mejorar la recuperación léxica en corpus multilingües.
- Anotación asistida de corpus: el CLI `borg train` y la API permiten generar anotaciones preliminares (tokenización, POS, dependencias) que luego se revisan manualmente, acelerando la creación de treebanks.
- Despliegue en entornos con recursos limitados: al ser adaptadores de ~0,1 GB y soportar CPU (`device=-1`), puede ejecutarse en máquinas sin GPU para tareas de preprocesado por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un fichero `RESULTS.md` con resultados detallados por treebank, pero su contenido no se incluye en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de adaptadores ocupa ~0,1 GB, pero el consumo depende del modelo base sobre el que se carguen.
- GPU recomendadas: no disponible. El código selecciona el dispositivo local por defecto y permite forzar CPU con `device=-1`.
- Cabe en GPU de consumo: probablemente sí para el componente de tokenización, dado el tamaño reducido de los adaptadores, aunque no se confirma en la información disponible.
- Opciones de despliegue: `borg-nlp` (PIP), API `pipeline()` de Transformers con `trust_remote_code=True`, CLI `borg`, y carga desde directorio local.
- Latencia y throughput: no disponible. Se procesa por lotes de hasta `eval_batch_size` frases (32 por defecto), ajustable si se excede la memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| racai/borg-tokenizer-combined | Adaptador de tokenización/PLN sobre UD | 300+ treebanks UD | no disponible | no disponible | Hugging Face |
| Stanza (Stanford) | Pipeline de PLN neural | ~70 idiomas | no aplica | Apache 2.0 | GitHub/PyPI |
| spaCy | Pipeline de PLN industrial | ~20 idiomas | no aplica | MIT | PyPI |
| UDPipe | Pipeline de PLN sobre UD | 50+ idiomas | no aplica | MPL 2.0 | GitHub |

La comparación cuantitativa de parámetros, contexto y rendimiento no está disponible para este modelo. La principal diferencia cualitativa es la cobertura de más de 300 treebanks de UD en un único conjunto de adaptadores y su integración con la API de Transformers, frente a alternativas como Stanza o spaCy que requieren pipelines separados por idioma.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, razonamiento, código ni respuestas conversacionales; solo realiza tareas de etiquetado y análisis lingüístico.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar el repositorio oficial.
- Requiere `trust_remote_code=True` al usar la API de Transformers, lo que ejecuta código del Hub; debe revisarse antes de habilitarlo.
- Los inputs se truncan en `max_seq_length`, por lo que textos largos pueden perder información.
- El rendimiento depende del treebank y del idioma; la model card remite a `RESULTS.md` para resultados detallados, no incluidos aquí.
- Riesgo de errores en idiomas o dominios poco representados en los treebanks de UD.
- La información sobre arquitectura base, número de parámetros y cuantización no está disponible, lo que limita la planificación de recursos.
- Dependencias específicas: `adapters`, `torch`, `protobuf` y `sentencepiece>=0.1.99`.

## Enlaces

- Hugging Face: https://huggingface.co/racai/borg-tokenizer-combined
- Repositorio oficial: https://github.com/racai-ai/borg-nlp
- Paper: https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Universal Dependencies: https://universaldependencies.org/
- Resultados por treebank: RESULTS.md (referenciado en la model card)
