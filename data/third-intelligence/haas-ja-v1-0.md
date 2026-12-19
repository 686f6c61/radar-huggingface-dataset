# third-intelligence/Haas-ja-v1.0

## Resumen

Haas-ja-v1.0 es un modelo de reconocimiento automatico del habla (ASR) para japones desarrollado por Third Intelligence. Se basa en la arquitectura Parakeet-TDT de NVIDIA, combinando un codificador FastConformer de 24 capas con un decodificador Token-and-Duration Transducer (TDT) en el que la red de prediccion sustituye el LSTM original por Kimi Delta Attention (KDA). El resultado es un modelo de 615,8 millones de parametros que busca un equilibrio entre velocidad y precision, situandose segun sus autores en la frontera de Pareto de ambos ejes sobre un benchmark propio construido con cinco conjuntos de datos publicos japoneses.

El modelo resuelve la transcripcion de audio japones con una precision competitiva frente a APIs comerciales de speech-to-text, pero con licencia Apache 2.0 y ejecucion local. Su interes actual radica en que ofrece una alternativa abierta y desplegable en GPU NVIDIA para un idioma con relativamente pocos modelos ASR abiertos de calidad, con soporte para vocabulario personalizado y transcripcion de audio largo.

La relevancia practica viene acompanada de una restriccion importante: la red de prediccion usa kernels de flash-linear-attention que requieren Triton y CUDA, por lo que no hay soporte para CPU ni macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (codificador) + TDT con red de prediccion Kimi Delta Attention (KDA) |
| Parametros totales | 615,8 M (codificador 608,9 M, red de prediccion 3,9 M, red conjunta 3,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como ventana fija; audio de 16 kHz con contexto completo en el codificador, 80 ms por frame tras subsampling 8x; soporte de audio largo mediante segmentacion |
| Tipos de cuantizacion | No disponible (la evaluacion y el uso recomendado son en bfloat16) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos NeMo (libreria `nemo`, repositorio de 1,2 GB); no se indica GGUF ni safetensors |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Entrada | Audio mono a 16 kHz; espectrograma log-mel de 128 bins (ventana 25 ms, hop 10 ms) |
| Codificador | FastConformer, 24 capas, hidden size 1.024, 8 cabezas de atencion, subsampling 8x |
| Red de prediccion | KDA, 2 capas, hidden size 640, 5 cabezas x 64 |
| Red conjunta | Hidden size 640; salidas de token y duracion; duraciones 0-4 frames |
| Tokenizador | SentencePiece BPE entrenado en japones, 3.072 tokens, con byte fallback |
| Decodificacion | Greedy, por lotes (batched) |
| Requisitos de software | Linux con GPU NVIDIA, Python 3.11+, NeMo 2.7, Triton y CUDA |

## Arquitectura y entrenamiento

El modelo sigue el esquema Parakeet-TDT: un codificador FastConformer que procesa el espectrograma log-mel y un decodificador TDT que extiende RNN-T prediciendo tambien la duracion de cada token, lo que permite saltar varios frames del codificador por paso en lugar de visitar cada frame. La innovacion principal respecto a Parakeet-TDT es la sustitucion del LSTM de la red de prediccion por Kimi Delta Attention (KDA), una atencion lineal que, segun la model card, mejora la precision con un coste de velocidad de inferencia casi identico.

Los datos de entrenamiento citados en la model card son los conjuntos `reazon-research/reazonspeech` y `espnet/yodas`. No se especifica el numero total de tokens de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (en un modelo ASR no son el mecanismo habitual; la model card no lo detalla). Tampoco se detalla el esquema de aumento de datos ni las horas efectivas de entrenamiento.

## Capacidades

- Reconocimiento automatico del habla en japones sobre audio mono a 16 kHz.
- Decodificacion greedy por lotes, orientada a throughput en GPU.
- Transcripcion de audio largo: la funcion `transcribe_longform` divide la grabacion en puntos de silencio detectados por volumen y transcribe los fragmentos por lotes (pensada para grabaciones de mas de 30 segundos).
- Vocabulario personalizado: permite listar nombres y terminos poco frecuentes con sus lecturas (normalmente en kana) para aumentar su reconocimiento y forzar su forma escrita. El boosting se aplica con la tecnica de GPU phrase boosting de NeMo y se combina con una decodificacion sin vocabulario para evitar cambios donde no se dijo ningun termino listado; ambas decodificaciones comparten una unica pasada del codificador.
- Carga de audio en WAV, FLAC, MP3 y OGG, con conversion automatica de estereo a mono y remuestreo a 16 kHz.
- No se mencionan capacidades de vision, audio generativo, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones y entrevistas largas: `transcribe_longform` segmenta el audio en pausas y transcribe por lotes, lo que permite procesar grabaciones de mas de 30 segundos sin cortes manuales.
- Subtitulado y actas de contenido en japones: el modelo convierte audio de podcasts, videos o clases en texto con un CER estricto del 6,12% segun la evaluacion del autor, adecuado para generar borradores que luego se revisan.
- Atencion al cliente con grabaciones telefonicas: el modelo acepta audio remuestreado a 16 kHz y puede transcribir llamadas para analitica de calidad o busqueda posterior en el texto.
- Reconocimiento de nombres propios y terminologia de dominio: mediante el objeto `Vocabulary` se pueden boostear nombres de marca, productos o terminos tecnicos con sus lecturas en kana, util en transcripcion de contenido especializado.
- Pipelines de datos para entrenamiento de modelos de lenguaje: transcripcion masiva de corpus de audio japones en GPU con decodificacion por lotes, aprovechando el rendimiento en throughput.
- Investigacion en ASR japones: el modelo, el benchmark `asr-ja-bench` y las metricas `jacer` publicados por el autor permiten reproducir y comparar resultados frente a otros sistemas.
- Integracion en aplicaciones locales con GPU NVIDIA: al ser Apache 2.0 y ejecutarse con NeMo, se puede desplegar en servidores propios sin depender de APIs de pago.

## Benchmarks y rendimiento

La model card indica que, en el momento del lanzamiento, Haas-ja-v1.0 se situa en la frontera de Pareto de velocidad y precision sobre un benchmark construido con cinco conjuntos de datos publicos japoneses, y que es el modelo abierto mas preciso de los evaluados, con un CER estricto de 6,12%. No se proporcionan en la informacion disponible las tablas detalladas con los resultados por dataset ni las cifras concretas de velocidad (RTFx) ni de los modelos comparados.

| Metrica | Valor |
|---|---|
| CER estricto (benchmark propio de 5 datasets japoneses) | 6,12% |
| Posicion en frontera de Pareto velocidad/precision | Si, segun el autor |
| Resultados por dataset | No disponibles en la informacion proporcionada |
| RTFx y latencia | No disponibles en la informacion proporcionada |

## Requisitos de hardware

- GPU NVIDIA obligatoria: la red de prediccion usa kernels de flash-linear-attention que requieren Triton y CUDA; no hay soporte para CPU ni macOS.
- El modelo se ejecuta en bfloat16 en GPU, que es la precision usada en la evaluacion publicada.
- VRAM estimada: no disponible de forma explicita; con 615,8 M de parametros en bfloat16 el peso ronda 1,2 GB, mas el overhead de NeMo y del decodificador, pero el autor no publica cifras de consumo.
- GPU recomendadas: no se indica una lista concreta (A100, H100, RTX 4090, etc.) en la informacion disponible. El requisito es una GPU NVIDIA con soporte de CUDA y Triton.
- Despliegue: mediante la libreria NeMo 2.7 y el paquete `haas-asr` del repositorio GitHub del autor (`pip install "haas-asr @ git+https://github.com/third-intelligence/Haas-ASR.git"`), o clonando el repositorio y usando `uv sync`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR NeMo).
- Latencia y throughput: no disponibles en la informacion proporcionada; la decodificacion es greedy y por lotes, y el autor afirma que KDA mantiene casi la misma velocidad de inferencia que el LSTM de Parakeet-TDT.

## Comparativa con modelos similares

No se proporcionan en la informacion disponible cifras de modelos comparables. La model card menciona que la precision es competitiva con APIs comerciales de speech-to-text y que es el modelo abierto mas preciso de los evaluados, pero no nombra los modelos concretos ni sus resultados.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Haas-ja-v1.0 | 615,8 M | Audio largo via segmentacion | CER estricto 6,12% (benchmark propio) | Apache 2.0 | Hugging Face, NeMo |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta japones; no hay capacidades multilingues declaradas.
- Requiere Linux con GPU NVIDIA, Triton y CUDA; no funciona en CPU ni macOS, lo que limita su despliegue en entornos sin GPU.
- Depende de NeMo 2.7 y de versiones concretas de dependencias probadas por el autor (instaladas via `uv`), lo que puede complicar la integracion en entornos existentes.
- El CER del 6,12% se mide sobre un benchmark propio del autor (`asr-ja-bench`); no hay resultados independientes en la informacion disponible.
- El boosting de vocabulario puede alterar texto donde no se dijo ningun termino listado; el autor mitiga esto decodificando tambien sin vocabulario, pero el caveat persiste.
- No se detallan sesgos conocidos ni tasas de alucinacion en la informacion proporcionada.
- No se publican cifras de VRAM, latencia ni throughput, por lo que la planificacion de capacidad en produccion requiere medicion propia.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero no se detallan condiciones de atribucion mas alla de la propia licencia.
- El modelo esta pensado para audio a 16 kHz mono; el pipeline de carga hace la conversion, pero audio de baja calidad o con ruido no esta evaluado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/third-intelligence/Haas-ja-v1.0
- Repositorio GitHub: https://github.com/third-intelligence/Haas-ASR
- Demo en Hugging Face Space: https://third-intelligence-haas-ja-v1-5.hf.space/longform
- Blog del lanzamiento: https://third-intelligence.com/ja/posts/haas-ja-v1-release
- Benchmark asr-ja-bench: https://huggingface.co/datasets/third-intelligence/asr-ja-bench
- Metricas jacer: https://github.com/third-intelligence/jacer
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Documentacion de word boosting de NeMo: https://docs.nvidia.com/nemo-framework/user-guide/latest/nemotoolkit/asr/asr_customization/word_boosting.html
- uv: https://docs.astral.sh/uv/
- Dataset reazonspeech: https://huggingface.co/datasets/reazon-research/reazonspeech
- Dataset yodas: https://huggingface.co/datasets/espnet/yodas
- arXiv 2305.05084: https://arxiv.org/abs/2305.05084
- arXiv 2304.06795: https://arxiv.org/abs/2304.06795
- arXiv 2510.26692: https://arxiv.org/abs/2510.26692
