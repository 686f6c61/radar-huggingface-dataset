# racai/borg-mwt-combined

## Resumen

BORG es un framework de procesamiento del lenguaje natural desarrollado por RACAI (Instituto de Investigación para la Inteligencia Artificial, Rumanía) que implementa una pipeline completa de análisis lingüístico: tokenización, expansión de multiword tokens, etiquetado morfosintáctico (POS), análisis de dependencias y lematización. El repositorio `racai/borg-mwt-combined` contiene específicamente el adaptador del componente de expansión de multiword tokens (MWT) de la variante "combined" del modelo, entrenado sobre más de 300 treebanks de Universal Dependencies.

A diferencia de un modelo generativo, este artefacto es un componente especializado dentro de una arquitectura basada en adaptadores (PEFT) sobre un modelo base, entrenado para resolver la segmentación de tokens que en superficie contienen varios tokens sintácticos (por ejemplo, contracciones como "del" en español o "du" en francés). La variante "combined" corresponde al modelo multilingüe único que cubre todos los treebanks, en contraste con los adaptadores monolingües.

El interés del artefacto es práctico: forma parte de una suite que permite construir analizadores morfosintácticos multilingües con detección automática de cambio de código, empaquetada como librería Python (`borg-nlp`) y como pipeline de Hugging Face. No obstante, la información pública disponible sobre este repositorio concreto es mínima: no se declaran parámetros, contexto, licencia ni idiomas en los metadatos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador (PEFT) sobre modelo base BORG; componente de expansión de multiword tokens |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la pipeline trunca entradas según `max_seq_length`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingüe (entrenado sobre 300+ treebanks de Universal Dependencies); lista concreta no disponible |
| Licencia | no disponible |
| Formato de pesos | adaptadores (formato de la librería `adapters`); no se especifica safetensors/GGUF |
| Tamaño del repositorio | 0.0 GB (según metadatos de Hugging Face) |
| Dependencias | `adapters`, `torch`, `protobuf`, `sentencepiece>=0.1.99` |

## Arquitectura y entrenamiento

El componente se integra en la pipeline BORG, que combina un modelo base con adaptadores entrenados de forma independiente para cada tarea: tokenizer, mwt (multiword tokens), tagger, parser y lemmatizer. El entrenamiento se realiza con ficheros CoNLL-U mediante el comando `borg train --component mwt train.conllu dev.conllu <dir>`, guardando checkpoints en `<model-directory>/mwt/{best,last}`. La configuración en tiempo de ejecución se carga desde los propios adaptadores (`borg_config.json`), incluyendo el dtype (BF16 con fallback a float32 si el dispositivo no soporta autocast).

El modelo "combined" se entrenó sobre la totalidad de los más de 300 treebanks de Universal Dependencies en una sola pasada multilingüe, según indica la model card, con resultados detallados publicados en el fichero `RESULTS.md` del repositorio GitHub. El paper asociado es "From Raw Text to Universal Dependencies Revisited: Monolingual Versus Multilingual Models Using Parameter-Efficient Training" (Boroș y Chivereanu), que compara explícitamente modelos monolingües frente a multilingües con entrenamiento eficiente en parámetros. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (poco probables en una tarea de etiquetado estructurado).

## Capacidades

- Expansión de multiword tokens: desdobla tokens ortográficos que contienen varios tokens sintácticos en formato CoNLL-U.
- Integración en pipeline completa de NLP: tokenización, segmentación de frases, POS tagging, parsing de dependencias y lematización (mediante los componentes hermanos del mismo framework).
- Detección automática de cambio de código (code-switching) y de idioma, según las características declaradas del framework.
- Procesamiento multilingüe: cobertura de más de 300 treebanks de Universal Dependencies en un único modelo combinado.
- Salida en formato CoNLL-U (predicciones estructuradas, no texto generativo).
- Uso como pipeline de Hugging Face (`transformers.pipeline` con `trust_remote_code=True`) o mediante la librería `borg-nlp`.
- Interfaz de línea de comandos (`borg train`, `borg upload`) para entrenamiento y publicación de adaptadores.
- Procesamiento por lotes configurable (`eval_batch_size`, por defecto 32 frases).

## Casos de uso

- Análisis morfosintáctico de corpus multilingües: el componente MWT permite generar anotaciones CoNLL-U correctas para corpus que mezclan idiomas, gracias a la detección automática de cambio de código del framework.
- Preprocesado para pipelines de PLN downstream: la expansión de multiword tokens es un paso previo imprescindible antes del POS tagging y el parsing en lenguas con contracciones (francés, español, italiano, catalán), lo que hace este adaptador adecuado como primera etapa de un analizador completo.
- Construcción de treebanks y datasets anotados: útil para proyectos de anotación lingüística que necesiten una capa automática de segmentación de tokens antes de la revisión humana.
- Investigación en PLN multilingüe: permite reproducir y extender los experimentos del paper comparando variantes monolingües y combinadas con entrenamiento eficiente en parámetros.
- Integración en aplicaciones de búsqueda y recuperación de información: la tokenización y segmentación precisas mejoran la calidad de índices y de la coincidencia de términos en sistemas multilingües.
- Enseñanza y herramientas lingüísticas: análisis gramatical automático de textos para plataformas educativas, con salida estructurada de dependencias y lemas.
- Despliegue en pipelines de Hugging Face: al cargarse mediante `transformers.pipeline` con `adapter_variant="combined"`, puede integrarse en servicios existentes que ya usen la API de Transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a `RESULTS.md` en el repositorio GitHub para los resultados detallados por treebank, pero dichos datos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del adaptador no se declara; el repositorio figura con 0.0 GB en los metadatos, lo que sugiere un artefacto muy ligero, pero no puede confirmarse).
- GPU recomendadas: no disponible. El framework soporta selección automática de dispositivo y permite forzar CPU con `device=-1`.
- Compatibilidad con GPU de consumo: probable dada la naturaleza de adaptadores PEFT, pero no confirmada por la información disponible.
- Opciones de despliegue: librería `borg-nlp` (PIP), pipeline de Hugging Face con `trust_remote_code=True`, CLI `borg`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de componente de etiquetado.
- Latencia y throughput: no disponibles. Se puede ajustar `eval_batch_size` (por defecto 32 frases) si la inferencia excede la memoria disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Cobertura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| racai/borg-mwt-combined | Adaptador MWT multilingüe (PEFT) | 300+ treebanks UD | no disponible | no disponible | Hugging Face |
| Stanza (Stanford) | Pipeline NLP completa | Decenas de idiomas UD | no aplica | Apache 2.0 | GitHub, PIP |
| UDPipe 2 (Charles University) | Pipeline NLP completa | 100+ treebanks UD | no aplica | no disponible en la información | GitHub, web |

No se dispone de datos de rendimiento comparativos en la información proporcionada para establecer una comparación cuantitativa con estas alternativas.

## Limitaciones y advertencias

- No se declara licencia en los metadatos ni en la model card: verificar condiciones antes de cualquier uso comercial.
- Los metadatos no especifican idiomas concretos ni tamaño de parámetros, lo que dificulta evaluar su idoneidad sin consultar el repositorio GitHub.
- El uso mediante `transformers.pipeline` requiere `trust_remote_code=True`, lo que ejecuta código del repositorio de Hugging Face; debe revisarse antes de habilitarlo en producción.
- Al ser un componente especializado en MWT, no genera texto ni responde a instrucciones: su salida es estructura lingüística en formato CoNLL-U.
- Las entradas se truncan en `max_seq_length`; textos largos pueden perder información si no se segmentan previamente.
- Posibles sesgos derivados de la distribución de los treebanks de Universal Dependencies (mayor representación de ciertas lenguas y dominios).
- No se han publicado métricas de rendimiento en la información disponible, por lo que no puede validarse su precisión sin consultar `RESULTS.md`.
- El repositorio figura con 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/racai/borg-mwt-combined
- Repositorio GitHub del framework: https://github.com/racai-ai/borg-nlp
- Paper: https://github.com/racai-ai/borg-nlp/raw/refs/heads/main/docs/consilr-paper.pdf
- Resultados por treebank: RESULTS.md (en el repositorio GitHub)
- Universal Dependencies: https://universaldependencies.org/
- Paquete PIP: `borg-nlp`
