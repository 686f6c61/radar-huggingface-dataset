# RheinIndustries/cohere-transcribe-2.0-MLX-Q8

## Resumen

Cohere Transcribe 2.0 MLX Q8 es una cuantización de 8 bits del modelo de reconocimiento automático del habla Cohere Transcribe 2.0 (2B), publicada por RheinIndustries y optimizada para ejecución en Apple Silicon mediante la librería MLX. No se trata de un lanzamiento oficial de Cohere: es una copia derivada del modelo base CohereLabs/cohere-transcribe-2.0, con pesos convertidos a 8 bits para reducir el consumo de memoria y acelerar la inferencia en equipos con chips de la serie M.

El modelo resuelve el problema de la transcripción de voz multilingüe en local, sin depender de servicios en la nube. Con 2.147.302.279 parámetros y un peso de repositorio de 2,5 GB, está pensado para dictado y transcripción en tiempo real o por lotes sobre hardware de consumo. La cuantización a 8 bits reduce el peso de los pesos de 4,29 GB (bfloat16) a 2,54 GB, con un impacto en la tasa de error de palabras (WER) inferior a 0,05 puntos porcentuales en los conjuntos evaluados.

Es relevante ahora porque permite desplegar un sistema de ASR multilingüe de calidad cercana al estado del arte en portátiles y equipos de sobremesa con Apple Silicon, sin GPU dedicada ni conexión a internet. La licencia Apache 2.0 del modelo base facilita su uso comercial y su integración en productos de dictado, subtitulado o análisis de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Cohere Transcribe 2.0, ASR) |
| Parametros totales | 2.147.302.279 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX Q8); el modelo base en bfloat16 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Cohere Transcribe 2.0. Se sabe que es un modelo de reconocimiento automático del habla con 2.147.302.279 parámetros, distribuido originalmente en bfloat16 y adaptado aquí a MLX con cuantización de 8 bits. No se especifican en la documentación proporcionada el tipo de encoder/decoder, el número de capas ni la composición del dataset de entrenamiento del modelo original.

La model card de esta copia cuantizada se centra en la validación de la cuantización: compara el rendimiento del modelo Q8 con el original bf16 sobre 8.652 enunciados (20,7 horas) de LibriSpeech y FLEURS, con decodificación idéntica y verificación de determinismo en tres pasadas. No se documentan aquí detalles de RLHF, DPO ni innovaciones de atención del modelo base; para ello remite a la model card original de CohereLabs.

## Capacidades

- Transcripción automática del habla (ASR) en 14 idiomas: árabe, alemán, griego, inglés, español, francés, italiano, japonés, coreano, neerlandés, polaco, portugués, vietnamita y chino.
- Dictado y transcripción por lotes sobre audio de distintas duraciones.
- Ejecución local en Apple Silicon mediante MLX, sin dependencia de servicios en la nube.
- Cuantización de 8 bits que mantiene la precisión del original con un peso de 2,54 GB.
- Determinismo verificado: tres pasadas por modelo producen transcripciones idénticas.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado en local para desarrolladores y profesionales: el modelo transcribe voz a texto en un portátil con Apple Silicon con un peso de 2,54 GB y un pico de memoria de 3,23 GB, lo que permite tenerlo cargado junto a otras aplicaciones sin agotar la memoria unificada.
- Subtitulado y transcripción de reuniones: con un factor de tiempo real (RTFx) de 43-45× en un M4 Max a tamaño de lote 1, una hora de audio se procesa en torno a 80-84 segundos, adecuado para generar actas o subtítulos poco después de la grabación.
- Transcripción multilingüe de contenido: cubre 14 idiomas, incluidos español, francés, alemán, japonés y chino, lo que sirve para digitalizar entrevistas o material audiovisual en distintos mercados.
- Procesamiento por lotes de archivos de audio: el modelo transcribió 8.652 enunciados (20,7 horas) sin errores de ejecución, lo que respalda su uso en pipelines de conversión masiva de audio a texto.
- Aplicaciones de accesibilidad: integración en herramientas de voz a texto para personas con movilidad reducida, ejecutándose en el propio dispositivo y sin enviar audio a terceros.
- Análisis de llamadas y atención al cliente: transcripción local de grabaciones para extraer texto y alimentar sistemas de análisis, con la ventaja de que el audio no sale del equipo.
- Prototipado de asistentes de voz: al ser un modelo de 2B en 8 bits con licencia Apache 2.0, se puede integrar en prototipos de asistentes que necesiten ASR en local antes de escalar a infraestructura mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor de la cuantización, comparando Q8 con el original bf16 en las mismas condiciones de motor y decodificación (WER %, 8.652 enunciados):

| Conjunto de evaluacion | Enunciados | bf16 WER | Q8 WER | Diferencia (pts) | IC 95% |
|---|---:|---:|---:|---:|---:|
| LibriSpeech test-clean | 2.620 | 1,39% | 1,39% | -0,00 | [-0,01, +0,01] |
| LibriSpeech test-other | 2.939 | 2,57% | 2,55% | -0,01 | [-0,02, +0,00] |
| FLEURS en_us | 647 | 3,37% | 3,32% | -0,04 | [-0,11, +0,01] |
| FLEURS de_de | 862 | 3,39% | 3,40% | +0,02 | [+0,00, +0,04] |
| FLEURS fr_fr | 676 | 3,73% | 3,73% | +0,01 | [-0,02, +0,04] |
| FLEURS es_419 | 908 | 3,01% | 3,04% | +0,03 | [-0,05, +0,15] |
| Media macro LibriSpeech | - | 1,98% | 1,97% | -0,01 | [-0,02, +0,00] |
| Media macro FLEURS | - | 3,37% | 3,38% | +0,00 | [-0,03, +0,04] |

Métricas de memoria y velocidad en Apple M4 Max:

| Medicion | bf16 | Q8 |
|---|---:|---:|
| Peso de los pesos | 4,29 GB | 2,54 GB |
| Memoria MLX tras carga | 4,29 GB | 2,55 GB |
| Pico MLX durante transcripcion | 5,11 GB | 3,23 GB |
| Pico de memoria del proceso | 6,4 GB | 4,5 GB |
| Carga del modelo (cache caliente) | 0,7-0,8 s | 0,1-0,6 s |
| Factor de tiempo real (RTFx), lote 1 | no disponible | 43-45× |

El autor indica que estas cifras no son directamente comparables con las de la model card original de Cohere, que reporta WER de FLEURS más bajos (2,98% en inglés, 2,45% en alemán, 2,73% en francés y 2,06% en español) usando su propia normalización de texto y detección automática de idioma.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 2,55 GB para cargar los pesos en MLX; pico de 3,23 GB durante la transcripción y 4,5 GB de pico del proceso completo.
- GPU recomendadas: chips de Apple Silicon con memoria unificada suficiente; las mediciones del autor se hicieron en un Apple M4 Max.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX.
- Opciones de despliegue: librería MLX; no se documentan en la información disponible integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: factor de tiempo real de 43-45× con tamaño de lote 1 en M4 Max; carga del modelo entre 0,1 y 0,6 segundos con caché de archivos caliente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Cohere Transcribe 2.0 MLX Q8 (esta copia) | 2,15B | no disponible | 1,39% | apache-2.0 | Hugging Face, MLX |
| Cohere Transcribe 2.0 (bf16, original) | 2,15B | no disponible | 1,39% (misma evaluacion del autor) | apache-2.0 | Hugging Face |
| Whisper large-v3 | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

La información proporcionada no incluye datos de rendimiento de modelos alternativos comparables, por lo que la comparativa se limita al modelo base y a la referencia genérica a Whisper sin cifras verificables. No se dispone de datos de otros modelos ASR de tamaño similar en la documentación consultada.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Cohere; es una cuantización de terceros (RheinIndustries) y debe validarse antes de usarla en producción.
- Los benchmarks del autor usan un motor y una configuración de decodificación propios; no son directamente comparables con las cifras de la model card original de Cohere.
- La cuantización a 8 bits introduce diferencias de transcripción en 139 de 8.652 enunciados (60 tras normalización de texto), aunque el WER agregado se mantiene dentro de 0,05 puntos.
- Solo se ha validado en Apple Silicon con MLX; no hay datos de funcionamiento en otras plataformas o backends.
- No se documentan en la información disponible sesgos conocidos, riesgo de alucinación específico ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero al ser una copia derivada conviene revisar también las condiciones del modelo base CohereLabs/cohere-transcribe-2.0.
- El rendimiento en idiomas distintos de los evaluados (solo se midieron inglés, alemán, francés y español) no está cuantificado en la documentación disponible.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/RheinIndustries/cohere-transcribe-2.0-MLX-Q8
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Dataset LibriSpeech: https://huggingface.co/datasets/openslr/librispeech_asr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
