# qorica/khowar-asr-ctc-300m

## Resumen

Khowar ASR CTC 300M es un modelo de reconocimiento automatico del habla (ASR) especializado en khowar (ISO 639-3 `khw`), lengua hablada en Chitral (Pakistan), que transcribe voz en khowar a texto en alfabeto arabe. Lo desarrolla Muhammad Umar, hablante nativo de khowar, mediante ajuste fino del modelo Omnilingual ASR CTC 300M v2 de Meta, al que se accede en formato Hugging Face a traves de la conversion de aadel4 (ahmedadelattia).

El modelo parte de una arquitectura wav2vec2 con cabeza CTC de unos 326 millones de parametros y se ha ajustado sobre 5,43 horas de audio de Mozilla Common Voice Scripted Speech 28.0 en khowar (2.755 clips de entrenamiento, 1.607 de desarrollo y 1.535 de test). El resultado es una reduccion notable del error frente al modelo base: el WER de test baja de 63,63 % a 30,66 % y el CER de 18,05 % a 7,63 %.

Es relevante porque el khowar es una lengua de bajos recursos con muy pocos sistemas ASR publicos, y esta ficha pone a disposicion de la comunidad un checkpoint abierto (Apache 2.0) con metricas reproducibles y un pipeline de uso directo con `transformers` y `Wav2Vec2ForCTC`. Sus limitaciones son explicitas: solo voz leida, sin puntuacion, entrenado con datos muy reducidos y con posible solapamiento de hablantes entre entrenamiento y test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 para CTC (encoder convolucional congelado + capas transformer + cabeza CTC) |
| Parametros totales | 325.983.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como ventana de tokens; el autor recomienda clips de menos de 20 segundos (los clips de entrenamiento eran todos mas cortos) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16; el autor no documenta cuantizaciones GGUF ni int8) |
| Idiomas soportados | khowar (`khw`), transcrito en alfabeto arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,3 GB, libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo es un `Wav2Vec2ForCTC` derivado de Omnilingual ASR CTC 300M v2 de Meta. La parte convolucional de extraccion de caracteristicas quedo congelada durante el ajuste fino y se actualizaron las capas transformer y la cabeza CTC. El entrenamiento se realizo en fp16 sobre una unica GPU T4 de Google Colab, con learning rate de 3e-5, 300 pasos de warm-up, batch efectivo de 16 (batch 8 con acumulacion de gradiente 2) y masking temporal de 0,05. El checkpoint publicado corresponde al paso 3000.

Los datos proceden de Common Voice Scripted Speech 28.0 en khowar: 2.755 clips de entrenamiento (5,43 horas de voz), 1.607 de desarrollo y 1.535 de test. Se anadieron clips validados fuera de los splits oficiales al conjunto de entrenamiento. Sobre el conjunto de desarrollo, el WER evoluciono de 42,69 en el paso 500 a 33,23 en el paso 3000; el paso 3500 era ligeramente mejor (32,86) pero sus pesos se perdieron al desconectarse Colab. No se documenta RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Transcripcion de voz a texto en khowar (alfabeto arabe) sobre clips de hasta aproximadamente 20 segundos.
- Salida por CTC con decodificacion greedy usando el procesador de `transformers` (`AutoProcessor` + `Wav2Vec2ForCTC`).
- Solo voz leida: el entrenamiento procede de frases leidas en Common Voice.
- Sin puntuacion: el texto de entrenamiento no incluia signos de puntuacion y el modelo no los genera.
- Sin soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio generativo.
- Sin modo de razonamiento ni etiquetas think: no aplica a este tipo de modelo.
- Capacidad multilingue limitada a un unico idioma (`khw`); no se documenta transferencia a otras lenguas.

## Casos de uso

- Transcripcion de corpus de linguistica de bajos recursos: volcar grabaciones de hablantes de khowar a texto en alfabeto arabe para construir diccionarios, concordancias o datasets etiquetados, aprovechando que el modelo cubre una lengua practicamente sin ASR publico.
- Archivado de material oral de Chitral: digitalizar entrevistas, cuentos o grabaciones culturales en voz leida y clara, con revision posterior por un hablante nativo antes de publicar.
- Prototipado de interfaz de dictado en khowar: integrar el modelo en una aplicacion de dictado o formulario por voz para hablantes de khowar, limitando la entrada a frases cortas y claras y mostrando la salida como borrador editable.
- Investigacion comparativa en ASR de bajos recursos: usar el checkpoint como linea base reproducible (WER 30,66 %, CER 7,63 % en Common Voice 28.0 khowar) frente a la que medir tecnicas de adaptacion, aumento de datos o modelos mas grandes.
- Generacion de subtitulos preliminares para videos educativos o institucionales en khowar, con clips segmentados por debajo de 20 segundos y post-edicion obligatoria por un hablante.
- Evaluacion de calidad de datos de Common Voice en khowar: transcribir clips nuevos y comparar con transcripciones humanas para detectar errores de etiquetado o audios problematicos antes de incorporarlos a un corpus.
- Base para ajuste adicional (fine-tuning) en variedades o dominios cercanos: al estar bajo Apache 2.0 y en formato `transformers`, se puede reentrenar con vocabulario o datos propios manteniendo la licencia y el aviso.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados por un tercero). Ambos resultados se calculan sobre los mismos 1.535 clips de test de Common Voice Scripted Speech 28.0 en khowar, con puntuacion eliminada y normalizacion Unicode NFC.

| Modelo | WER (%) | CER (%) | Dataset |
|---|---|---|---|
| Modelo base antes del ajuste fino (`aadel4/omniASR-CTC-300M-v2`) | 63,63 | 18,05 | Common Voice 28.0 khw, test |
| Khowar ASR CTC 300M (este modelo) | 30,66 | 7,63 | Common Voice 28.0 khw, test |

Evolucion en desarrollo durante el entrenamiento:

| Paso | WER (%) | CER (%) |
|---|---|---|
| 500 | 42,69 | 12,06 |
| 1000 | 38,53 | 10,69 |
| 1500 | 36,35 | 10,08 |
| 2000 | 35,15 | 9,68 |
| 2500 | 34,05 | 9,36 |
| 3000 (publicado) | 33,23 | 9,10 |
| 3500 | 32,86 | 8,95 |

No se han publicado resultados de benchmarks adicionales (por ejemplo comparativas con modelos de terceros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1,3 GB en fp16 por el tamano del repo (325,98 M de parametros), mas el overhead de activaciones para clips cortos; en la practica cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: T4 (fue la GPU usada para el ajuste fino), RTX 3060/4060 o superiores para inferencia; A100/H100 no son necesarias y estarian sobredimensionadas para un modelo de este tamano.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 4 GB de VRAM en fp16, y en CPU para uso por lotes de clips cortos.
- Opciones de despliegue: `transformers` con `AutoProcessor` y `Wav2Vec2ForCTC` (flujo documentado por el autor); el modelo es compatible con endpoints de Hugging Face (`endpoints_compatible`). No se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible. El autor no publica mediciones de latencia ni de velocidad de transcripcion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | WER en khowar (test CV 28.0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Khowar ASR CTC 300M (`qorica/khowar-asr-ctc-300m`) | 325,98 M | clips < 20 s | 30,66 % (CER 7,63 %) | Apache 2.0 | Hugging Face |
| Omnilingual ASR CTC 300M v2 (`aadel4/omniASR-CTC-300M-v2`, base) | ~300 M (325,98 M) | clips < 20 s | 63,63 % (CER 18,05 %) en khowar segun el autor | la copia HF no declara licencia; se invoca la Apache 2.0 de Meta | Hugging Face |
| Modelo original de Meta (Omnilingual ASR, familia CTC 300M) | ~300 M | clips cortos | no disponible para khowar en la informacion proporcionada | Apache 2.0 | codigo en GitHub de Meta |
| Otros ASR especificos de khowar | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La letra ݮ: aparece 8 veces en el texto de entrenamiento frente a 748 apariciones de ݰ; el modelo no genero ݮ en las pruebas del autor. Hay que revisar toda palabra que deberia contenerla.
- Solo voz leida: Common Voice son personas leyendo frases. Se esperan mas errores en conversacion, ruido y grabaciones antiguas; no se ha medido la tasa de error en habla natural.
- Sin puntuacion: el texto de entrenamiento no incluia signos de puntuacion y el modelo no los produce.
- Datos muy reducidos: 5,43 horas de voz de entrenamiento, lo que limita la cobertura de vocabulario, acentos y dominios.
- Solapamiento de hablantes: no se comprobo el solapamiento entre hablantes de test y de entrenamiento; se anadieron clips validados fuera de los splits oficiales al entrenamiento, por lo que un hablante de test puede estar tambien en entrenamiento. El rendimiento en hablantes nuevos puede empeorar.
- Salida no definitiva: un hablante de khowar debe revisar la transcripcion antes de citarla o publicarla.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion siempre que se conserve la licencia y el aviso (`NOTICE`). La copia en formato Hugging Face usada como punto de partida no declara licencia propia; esta publicacion se apoya en la Apache 2.0 de los pesos originales de Meta y acredita a ambos.
- Datos de Common Voice: los audios y transcripciones no se incluyen en el repo; Common Voice khowar es CC0-1.0 y no debe intentarse identificar a los hablantes.
- Riesgo de alucinacion: no se documenta una medicion especifica; como cualquier modelo CTC, puede producir transcripciones plausibles pero incorrectas en audio ruidoso o fuera de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/qorica/khowar-asr-ctc-300m
- Modelo base en formato Hugging Face: https://huggingface.co/aadel4/omniASR-CTC-300M-v2
- Codigo del autor: https://github.com/Yhola/khowar-asr
- Conversion a formato Hugging Face: https://github.com/ahmedadelattia/omnilingual_to_hf
- Codigo de Omnilingual ASR (Meta): https://github.com/facebookresearch/omnilingual-asr
- Paper de Omnilingual ASR: https://arxiv.org/abs/2511.09690
- Mozilla Data Collective (Common Voice): https://datacollective.mozillafoundation.org
