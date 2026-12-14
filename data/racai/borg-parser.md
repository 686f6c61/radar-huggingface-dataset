# racai/borg-parser

## Resumen

BORG Parser es el componente de análisis sintáctico (dependency parsing) del framework BORG NLP, desarrollado por el equipo RACAI (Research Institute for Artificial Intelligence, Academia Rumana). Se trata de un adaptador entrenado sobre un modelo base compartido que cubre más de 300 treebanks de Universal Dependencies, ofreciendo tokenización, análisis morfológico, lematización y parsing de dependencias en un único pipeline multilingüe.

El modelo resuelve el problema de la fragmentación en el procesamiento morfosintáctico multilingüe: en lugar de mantener un modelo por idioma, BORG emplea entrenamiento con eficiencia de parámetros (adapters) sobre una base común, con detección automática de cambio de código y de idioma. El repositorio `racai/borg-parser` contiene únicamente los pesos del adaptador del parser (0,2 GB), que se combinan con el resto de componentes (tokenizer, mwt, tagger, lemmatizer) para formar el pipeline completo.

Es relevante por su cobertura masiva de lenguas (300+ treebanks UD) con un footprint reducido y licencia Apache 2.0, lo que facilita su integración en entornos de producción que necesitan análisis sintáctico multilingüe sin desplegar un modelo por idioma. La información pública disponible no detalla la arquitectura exacta del backbone ni el número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador (parameter-efficient training) sobre modelo base transformer; backbone no especificado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (las entradas se truncan en `max_seq_length`, valor no publicado) |
| Tipos de cuantizacion | no disponible (los checkpoints se guardan con `BorgConfig.dtype`, con soporte de BF16 y fallback a float32) |
| Idiomas soportados | 300+ treebanks de Universal Dependencies; deteccion automatica de idioma y cambio de codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de adaptadores con `borg_config.json`; tamanos de repo 0,2 GB) |

## Arquitectura y entrenamiento

BORG Parser es un componente de parsing de dependencias entrenado mediante entrenamiento con eficiencia de parámetros (adapters) sobre un modelo base compartido, según describe el paper asociado "From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training". El entrenamiento se realiza a partir de ficheros CoNLL-U de train y dev, y el CLI permite ajustar epochs, batch size, dispositivo e idioma. El modelo único se entrenó sobre los más de 300 treebanks de Universal Dependencies, con resultados detallados por treebank publicados en el repositorio GitHub.

El pipeline completo encadena tokenización y segmentación de frases, expansión de multiword tokens, etiquetado morfológico, parsing y lematización, con detección automática de idioma y de cambio de código entre lenguas. La configuración en tiempo de ejecución se carga desde los propios adaptadores (`borg_config.json`), y los checkpoints guardan el dtype como cadena que se restaura a dtype de PyTorch; si el dispositivo no soporta autocast BF16, la inferencia avisa y usa float32. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a una tarea de parsing supervisado).

## Capacidades

- Tokenización y segmentación de frases multilingüe.
- Expansión de multiword tokens (MWT).
- Etiquetado morfológico (part-of-speech tagging).
- Análisis de dependencias (dependency parsing) con salida en formato CoNLL-U.
- Lematización.
- Detección automática de idioma y de cambio de código dentro del texto.
- Cobertura de más de 300 treebanks de Universal Dependencies en un único modelo.
- Integración como pipeline de Hugging Face (`transformers.pipeline`) y como paquete Python independiente (`borg-nlp`), además de CLI.
- Procesamiento por lotes configurable (`eval_batch_size`, por defecto 32) y truncado a `max_seq_length`.
- No soporta generación de texto, tool calling ni razonamiento multi-paso: es un modelo discriminativo de análisis lingüístico.

## Casos de uso

- Análisis sintáctico multilingüe en pipelines de PLN: procesar corpus en decenas de idiomas con un único modelo y obtener árboles de dependencias en CoNLL-U para tareas posteriores como extracción de relaciones o análisis de sentimiento basado en sintaxis.
- Construcción de treebanks y anotación asistida: usar el parser para preanotar corpus y revisar manualmente, acelerando la creación de datos CoNLL-U anotados.
- Procesamiento de texto con cambio de código: en entornos bilingües o multilingües (por ejemplo, redes sociales), la detección automática de idioma y code-switching permite analizar frases que mezclan lenguas sin segmentación manual previa.
- Enriquecimiento lingüístico para motores de búsqueda o sistemas de recuperación: generar anotaciones morfosintácticas que permitan búsquedas por lema, categoría gramatical o estructura de dependencias.
- Extracción de información y minería de textos científicos o legales: el parsing de dependencias facilita identificar sujetos, objetos y modificadores en frases largas para pipelines de IE.
- Preprocesado para traducción automática o resumen: la lematización y el etiquetado morfológico reducen la variabilidad léxica antes de etapas de modelado generativo.
- Docencia e investigación en lingüística computacional: comparar el rendimiento del parser por treebank con los resultados publicados en `RESULTS.md` para estudiar diferencias entre lenguas y familias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio GitHub del proyecto referencia un fichero `RESULTS.md` con resultados detallados por treebank, pero los valores concretos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el adaptador del parser ocupa 0,2 GB y el pipeline completo requiere cargar además tokenizer, tagger y lemmatizer, por lo que el consumo total depende del backbone (no especificado).
- GPU recomendadas: no disponible. El modelo funciona en CPU (`device=-1`) y en GPU local por selección automática de hardware.
- Cabe en GPU de consumo: probablemente sí para el adaptador del parser, pero el requisito total del pipeline no se puede confirmar sin conocer el backbone.
- Opciones de despliegue: paquete `borg-nlp` (PIP), pipeline de Hugging Face con `trust_remote_code=True`, CLI `borg` y carga desde directorio local de modelos.
- Latencia y throughput: no disponibles; el procesamiento por lotes (`eval_batch_size`, por defecto 32) es ajustable para adaptarse a la memoria disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BORG Parser (racai/borg-parser) | Adapter sobre transformer, parsing UD | 300+ treebanks UD | no disponible | Apache 2.0 | Hugging Face, PIP, GitHub |
| Stanza (Stanford) | Pipeline neural por idioma | 70+ idiomas | no aplica | Apache 2.0 | GitHub, PIP |
| spaCy (modelos por idioma) | Pipeline industrial | 20+ idiomas | no aplica | MIT | PIP, GitHub |
| UDPipe 2 | Parser multilingüe UD | 100+ treebanks | no aplica | CC BY-NC-SA (según versión) | GitHub, web API |

Los datos de rendimiento comparativo entre estos sistemas no están disponibles en la información proporcionada; la comparación se limita a cobertura, licencia y forma de distribución.

## Limitaciones y advertencias

- El repositorio contiene solo el adaptador del parser; para un pipeline funcional se necesitan los demás componentes (`racai/borg-tokenizer`, `racai/borg-tagger`, etc.) o el paquete `borg-nlp`.
- El uso del pipeline de Hugging Face requiere `trust_remote_code=True`, lo que ejecuta código del repositorio remoto; conviene revisarlo antes de habilitarlo en producción.
- Las entradas se truncan a `max_seq_length`, cuyo valor no se publica; frases muy largas pueden perder información.
- Sin soporte de BF16 en el dispositivo, la inferencia cae a float32 con el consiguiente aumento de memoria y latencia.
- No es un modelo generativo: no sirve para chat, resumen ni generación de código.
- No se han publicado datos sobre sesgos específicos; al estar entrenado sobre treebanks UD, el rendimiento puede variar notablemente entre lenguas con pocos datos de anotación.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del backbone subyacente, no especificada en la información disponible.
- El identificador del repositorio (`racai/borg-parser`) no coincide con el ejemplo de la model card (`racai/borg`), lo que puede generar confusión al cargar el pipeline; hay que usar el ID correcto del componente o el paquete `borg-nlp`.

## Enlaces

- Hugging Face: https://huggingface.co/racai/borg-parser
- Repositorio GitHub: https://github.com/racai-ai/borg-nlp
- Paquete PIP: `borg-nlp`
- Paper: https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Resultados por treebank: `RESULTS.md` en el repositorio GitHub
- Universal Dependencies: https://universaldependencies.org/
