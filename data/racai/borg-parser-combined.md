# racai/borg-parser-combined

## Resumen

BORG Parser Combined es un componente del framework BORG (Bucharest Open Resources for General-purpose NLP), desarrollado por el equipo racai del Instituto de Investigación en Inteligencia Artificial de Rumanía. Se trata de un modelo de dependency parsing (análisis de dependencias sintácticas) entrenado sobre los más de 300 treebanks de Universal Dependencies, con detección automática de cambio de código y de idioma. No es un modelo generativo de lenguaje, sino un componente especializado dentro de un pipeline NLP modular que también incluye tokenización, expansión de multiword tokens, etiquetado morfológico y lematización.

Este repositorio concreto (`racai/borg-parser-combined`) contiene únicamente los pesos del componente parser en su variante "combined", que según la documentación del autor se entrena sobre todos los treebanks UD de forma conjunta. El pipeline completo se distribuye como paquete PIP (`borg-nlp`) y como pipeline de Hugging Face bajo el ID base `racai/borg`. La variante "combined" se selecciona mediante el parámetro `adapter_variant="combined"`.

La relevancia del modelo reside en su enfoque de parameter-efficient training aplicado a un único modelo multilingüe que cubre más de 300 treebanks, frente a la alternativa de modelos monolingües por idioma. El paper asociado compara explícitamente ambas estrategias. El tamaño del repositorio es de 0,2 GB, lo que sugiere un modelo compacto basado en adaptadores sobre un backbone compartido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (componente de dependency parsing dentro del framework BORG; se infiere uso de adaptadores sobre backbone transformer, sin confirmar) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (configurable vía `max_seq_length`, valor por defecto no indicado) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingüe: entrenado sobre los más de 300 treebanks de Universal Dependencies; detección automática de idioma y cambio de código |
| Licencia | No disponible |
| Formato de pesos | No disponible (repositorio de 0,2 GB; el pipeline carga adaptadores y checkpoints `best/` y `last/`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del componente parser. El framework BORG se describe como un pipeline NLP modular con componentes separados (tokenizer, mwt, tagger, parser, lemmatizer) que se entrenan de forma independiente mediante la CLI `borg train`, usando ficheros CoNLL-U de entrenamiento y desarrollo. El parser se entrena con el comando `borg train --component parser train.conllu dev.conllu <directorio>`, lo que confirma que el formato de datos es CoNLL-U estándar de Universal Dependencies.

El paper asociado, "From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training" (Boroș y Chivereanu), indica que el entrenamiento emplea técnicas de parameter-efficient training y compara modelos monolingües frente a multilingües. La variante "combined" corresponde al modelo entrenado conjuntamente sobre todos los treebanks. No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo etapas de RLHF o DPO (poco probable en una tarea de parsing supervisado). El runtime soporta autocast BF16 y cae a float32 si el dispositivo no lo soporta.

## Capacidades

- Análisis de dependencias sintácticas (dependency parsing) en formato CoNLL-U sobre más de 300 treebanks de Universal Dependencies.
- Detección automática de idioma y de cambio de código (code switching) dentro del pipeline.
- Integración como componente del pipeline completo BORG: tokenización, expansión de multiword tokens, etiquetado POS, parsing y lematización.
- Procesamiento por lotes de hasta `eval_batch_size` frases (por defecto 32), con truncado a `max_seq_length`.
- Uso mediante API Python (`borg.nlp`), CLI (`borg train`, `borg upload`) y pipeline de Transformers con `trust_remote_code=True`.
- Descarga automática de adaptadores desde Hugging Face Hub con caché local.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes; es un componente discriminativo de análisis sintáctico.

## Casos de uso

- Análisis sintáctico en pipelines de PLN: integrar el parser en un flujo de procesamiento lingüístico para obtener árboles de dependencias a partir de texto tokenizado y etiquetado, usando la salida CoNLL-U estándar.
- Construcción de treebanks y anotación lingüística: preanotar corpus con dependencias sintácticas para revisión humana posterior, aprovechando la cobertura de más de 300 treebanks UD.
- Procesamiento multilingüe con cambio de código: analizar textos que mezclan idiomas (por ejemplo, conversaciones bilingües) gracias a la detección automática de idioma y code switching del pipeline.
- Extracción de relaciones y información: usar las dependencias sintácticas como base para tareas posteriores de extracción de sujetos, objetos y modificadores en pipelines de IE.
- Investigación en lingüística computacional: comparar el rendimiento de un modelo multilingüe combinado frente a modelos monolingües, replicando el experimento del paper asociado con la CLI de entrenamiento.
- Enseñanza y análisis gramatical automatizado: generar análisis sintácticos de frases para herramientas educativas o de revisión gramatical, dado el formato estructurado de salida.
- Preprocesamiento para sistemas downstream: alimentar modelos de traducción, resumen o búsqueda con estructuras sintácticas que mejoren el rendimiento en lenguas con poca representación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un fichero `RESULTS.md` con los resultados detallados por treebank, pero su contenido no se incluye en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio de 0,2 GB sugiere un modelo compacto que probablemente cabe en GPU de consumo, pero no se confirma.
- GPU recomendadas: no disponibles. El runtime selecciona el dispositivo local por defecto y permite forzar CPU con `device=-1`.
- GPU de consumo: probablemente viable dado el tamaño del repositorio, sin confirmación oficial.
- Opciones de despliegue: paquete PIP `borg-nlp`, API `borg.nlp`, pipeline de Transformers con `trust_remote_code=True`, CLI `borg`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El procesamiento es por lotes (por defecto 32 frases) y el truncado se controla con `max_seq_length`; se recomienda reducir el lote si se agota la memoria.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| racai/borg-parser-combined | Parser de dependencias multilingüe (variante combined) | Más de 300 treebanks UD | No disponible | No disponible | Hugging Face, PIP |
| Stanza (Stanford) | Parser de dependencias multilingüe | Decenas de idiomas UD | No aplica | Apache 2.0 | PIP, código abierto |
| spaCy (modelos por idioma) | Parser de dependencias monolingüe | Por idioma | No aplica | MIT | PIP, código abierto |
| UDPipe | Parser de dependencias multilingüe | Cobertura UD amplia | No aplica | MIT (versiones recientes) | Código abierto, API |

La comparación es orientativa: no se dispone de datos de rendimiento del modelo BORG en la información proporcionada para establecer una comparación cuantitativa con las alternativas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, razonamiento, código ni respuestas conversacionales; su única función es el análisis sintáctico dentro del pipeline.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar el repositorio o contactar con el autor.
- Idiomas: aunque cubre más de 300 treebanks, el rendimiento por idioma depende de la disponibilidad y calidad del treebank correspondiente; no se aportan métricas.
- Riesgo de errores en dominios fuera de Universal Dependencies: el modelo se entrena sobre datos UD y puede degradarse en texto no estándar, informal o de dominios especializados.
- `trust_remote_code=True` ejecuta código del repositorio de Hugging Face; debe revisarse antes de habilitarlo en producción.
- El pipeline trunca las entradas a `max_seq_length`, lo que puede perder información en textos largos si no se segmenta previamente.
- El componente depende de los demás módulos del pipeline (tokenizer, tagger); usarlo de forma aislada requiere entradas ya tokenizadas y etiquetadas en el formato esperado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema pequeño y poca validación comunitaria independiente.
- No se documentan sesgos específicos, pero al ser un modelo entrenado sobre treebanks UD puede heredar los sesgos de anotación de dichos corpus.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/racai/borg-parser-combined
- Repositorio oficial del framework: https://github.com/racai-ai/borg-nlp
- Paquete PIP: `borg-nlp`
- Paper: "From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training" — https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Universal Dependencies: https://universaldependencies.org/
- Resultados por treebank: `RESULTS.md` en el repositorio del modelo (no incluido en la información disponible)
