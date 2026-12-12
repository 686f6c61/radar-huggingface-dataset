# YuCeong-May/Text-Cue-Guided-TS-ASR-Qwen

## Resumen

WakeCue-ASR es un framework de reconocimiento automático de habla (ASR) orientado a hablante objetivo, desarrollado por YuCeong-May, que combina un codificador acústico basado en Conformer con un modelo de lenguaje Qwen2.5-0.5B. El modelo resuelve el problema de transcribir únicamente al hablante que pronuncia una palabra de activación (wake word) proporcionada como pista textual, ignorando al resto de interlocutores en escenarios ruidosos con solapamiento de voces. Su principal innovación es que no requiere enrolamiento de voz ni un módulo de huella vocal explícito: la propia palabra de activación, dada como texto, actúa como condición para identificar al hablante objetivo.

La arquitectura integra un codificador de pistas textuales (CueEncoder) de 7,5 M de parámetros, un codificador acústico de 9 capas Conformer (27,5 M) que aplica atención cruzada a la pista en cada capa, un proyector que reduce la secuencia acústica a 12,5 tokens por segundo y un decodificador Qwen2.5-0.5B con adaptación LoRA (45 M de parámetros entrenables). El modelo genera en una única decodificación autorregresiva la transcripción del comando del hablante objetivo o un token explícito de rechazo cuando la pista no aparece en el audio o la pronuncia otro interlocutor.

El modelo está orientado exclusivamente al chino mandarín, trabaja con audio a 16 kHz y recomienda fragmentos de hasta 20 segundos. Se distribuye bajo licencia Apache 2.0 con un único archivo `model.pt` de 1,6 GB que incluye todos los pesos, incluidos los del modelo base Qwen2.5-0.5B. Su relevancia actual radica en aplicaciones de interacción humano-máquina en entornos domésticos ruidosos, donde la selección del hablante sin enrolamiento previo simplifica notablemente el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: CueEncoder (Transformer) + AcousticEncoder (Conformer) + proyector Conv1d + decodificador LLM Qwen2.5-0.5B con LoRA |
| Parametros totales | 494 M base + 45 M LoRA + 7,5 M CueEncoder + 27,5 M AcousticEncoder + 3,6 M proyector + 2,2 M CTC + 1,8 M speaker head |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio recomendado de hasta 20 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino mandarín (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.pt` (PyTorch, 1,6 GB), SHA-256 `870aef70a8a8c2b292b3eb959ea4a0907edc751848729070aea04465b449fcf5` |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de tipo speech-LLM. La entrada de audio se procesa con fbank Kaldi de 80 dimensiones (ventana de 25 ms, desplazamiento de 10 ms) y un subsampling convolucional 4x que reduce la secuencia a 25 Hz. El CueEncoder transforma la palabra de activación (vocabulario de 8406 unidades entre caracteres y subpalabras chinas) en representaciones léxicas contextuales mediante 4 capas Transformer de dimensión 256. El AcousticEncoder, compuesto por 9 capas Conformer (dimensión 256, 4 cabezas, FFN de 2048, kernel convolucional de 15), aplica atención cruzada a la representación de la pista en cada capa, de modo que la codificación acústica queda condicionada por el texto de activación. Un proyector Conv1d con compuerta y stride 2 reduce la secuencia a 12,5 tokens de audio por segundo y la proyecta al espacio de embeddings de 896 dimensiones del LLM.

El decodificador es Qwen2.5-0.5B (24 capas, hidden 896) con LoRA de rango 64 y alpha 128 aplicado a las proyecciones q/k/v/o, gate/up/down y lm_head. El entrenamiento incluye dos cabezas auxiliares que solo se usan durante el entrenamiento: una cabeza CTC sobre la pila Conformer (2,2 M) en la etapa 1 y una cabeza de clasificación de hablante (1,8 M) en la etapa 4. Los datos de entrenamiento se generan mediante un pipeline sintético: Qwen3-TTS sintetiza voz de activación y comandos preservando la identidad del hablante, Qwen3-ForcedAligner identifica los límites de la palabra de activación y del comando, y se construyen pares del mismo hablante (positivos) y de hablantes distintos (rechazo). Finalmente, se aplica una simulación en línea que mezcla el habla objetivo con hablantes interferentes, silencio y ruido de fondo en condiciones acústicas variadas. En inferencia el LLM recibe un prompt en chino con la pista textual y las características acústicas proyectadas, y decodifica de forma voraz.

## Capacidades

- Reconocimiento de habla dirigido a un hablante objetivo: transcribe únicamente al interlocutor que pronuncia la palabra de activación indicada como pista textual.
- Rechazo explícito: devuelve el token de rechazo cuando la pista no aparece en el audio o cuando la pronuncia un hablante distinto al que emite el comando.
- Funcionamiento sin enrolamiento: no necesita registro previo de la voz del usuario ni módulo de huella vocal.
- Sin delimitación manual de la palabra de activación: el modelo localiza la pista dentro del audio de forma implícita.
- Procesamiento de audio con solapamiento de voces (hasta dos hablantes simultáneos) y ruido doméstico.
- Robusto en relaciones señal-ruido de -5 a 5 dB según el conjunto de evaluación midea-test.
- Soporte de múltiples pistas sobre una misma grabación: una misma grabación puede decodificarse con distintas palabras de activación.
- Idioma: chino mandarín exclusivamente, con prompts en chino.
- No dispone de tool calling, function calling, capacidades de agente, visión ni audio más allá del ASR.

## Casos de uso

- Asistentes de voz domésticos: el modelo permite que un altavoz inteligente responda solo a la persona que pronuncia su palabra de activación, ignorando conversaciones de fondo, televisión o música. Es adecuado por su robustez en SNR de -5 a 5 dB y su capacidad de rechazo cuando la pista no está presente.
- Electrodomésticos con control por voz: en entornos con varios residentes, el modelo transcribe el comando únicamente del usuario que dice la palabra de activación del aparato, evitando activaciones cruzadas entre dispositivos.
- Transcripción selectiva de reuniones: dado un nombre o palabra clave, el sistema puede extraer solo las intervenciones del participante que la pronuncia, sin necesidad de registrar su voz previamente.
- Sistemas de atención al cliente en cabina: en entornos con ruido ambiental y otros interlocutores, el modelo aísla la voz del cliente que pronuncia la palabra de activación para transcribir su solicitud.
- Automatización de hogar para personas mayores: el usuario activa el sistema con una palabra conocida y el modelo transcribe solo su comando, descartando voces de cuidadores o familiares de fondo.
- Evaluación de calidad de micrófonos y dispositivos: el modelo sirve como referencia para medir la capacidad de un dispositivo de captar comandos de un hablante objetivo en condiciones de ruido controlado.
- Investigación en separación de hablante y ASR multi-hablante: el framework proporciona una línea base reproducible para experimentos de target-speaker ASR sin enrolamiento.

## Benchmarks y rendimiento

Resultados publicados en el conjunto midea-test (1838 enunciados con solapamiento de habla e interferencias domésticas, SNR de -5 a 5 dB, solapamiento de hablantes de 0 a 100 % y como máximo dos hablantes simultáneos). La model card solo incluye el valor de pos-CER (tasa de error de caracteres en comandos positivos) de forma truncada; no se han publicado en la información disponible el resto de métricas ni comparaciones numéricas con otros modelos.

| Metrica | Valor |
|---|---|
| pos-CER | no disponible (dato truncado en la model card) |
| Otras metricas | no disponible |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `model.pt` ocupa 1,6 GB; en FP32 se requieren aproximadamente 2-3 GB de VRAM, y en FP16 alrededor de 1,5-2 GB, incluyendo overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para despliegues de mayor throughput, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: el repositorio de GitHub proporciona el paquete `inference` y el script `infer.py` con la clase `WakeCueASR`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos numéricos de benchmarks en la información proporcionada para establecer una comparación cuantitativa con alternativas. A continuación se comparan características estructurales con modelos de la misma categoría (ASR con LLM y selección de hablante):

| Modelo | Parametros | Contexto | Enrolamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WakeCue-ASR (este modelo) | ~580 M (incl. LoRA) | audio hasta 20 s recomendado | No requiere | Apache 2.0 | Hugging Face |
| Whisper large-v3 | 1,55 B | 30 s | No aplica (ASR general, sin selección de hablante) | MIT | Abierto |
| Qwen2-Audio | 7 B | no disponible | No aplica (ASR general y audio-LLM) | Apache 2.0 (variantes) | Abierto |
| Modelos de target-speaker ASR con enrolamiento | variable | variable | Requiere registro de voz | variable | variable |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Idioma limitado: solo admite chino mandarín; el prompt de inferencia debe estar en chino y no se documenta soporte multilingüe.
- Duración de audio: se recomiendan fragmentos de hasta 20 segundos; no se especifica el comportamiento con audios más largos.
- Número de hablantes: el conjunto de evaluación contempla como máximo dos hablantes simultáneos; el rendimiento con más solapamiento no está documentado.
- Riesgo de rechazo incorrecto: si la palabra de activación se pronuncia de forma ambigua o el audio tiene ruido extremo, el modelo puede devolver rechazo aunque el hablante objetivo esté presente.
- Dependencia de la pista textual: la selección del hablante depende de que la palabra de activación se transcriba correctamente en la pista; errores en la pista pueden degradar el resultado.
- Sin datos de sesgos: no se documentan sesgos conocidos ni evaluaciones de equidad en la información disponible.
- Riesgo de alucinación: como modelo generativo, puede producir transcripciones plausibles pero incorrectas en segmentos de baja calidad acústica.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B tiene su propia licencia que conviene verificar.
- Formato de pesos propietario: `model.pt` requiere el paquete `inference` del repositorio; no hay versiones GGUF ni compatibilidad directa con runtimes estándar de LLM.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YuCeong-May/Text-Cue-Guided-TS-ASR-Qwen
- Paper: https://arxiv.org/abs/2611.19844
- Código: https://github.com/YuCeong-May/WakeCue-ASR
- Demo: https://huggingface.co/spaces/YuCeong-May/WakeCue-ASR
- Conjunto de evaluación Midea AI challenge: https://ai.midea.com/#/match-detail
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
