# shimonkolodny/whisper-torah

## Resumen

whisper-torah es una familia de modelos de reconocimiento automatico del habla (ASR) derivados de Whisper, desarrollada por el usuario shimonkolodny y publicada en Hugging Face bajo licencia Apache 2.0. Su proposito es transcribir shiurim (clases) de Torah en ingles yeshivi, un registro del ingles que mezcla de forma natural terminos en hebreo, arameo y yiddish (gemara, halacha, parsha, mussar). La particularidad del modelo es que esas palabras no hebreas se escriben en transliteracion con letras latinas, lo que lo aleja de un Whisper generico que tenderia a escribirlas en alfabeto hebreo o a corromperlas.

El repositorio incluye cuatro variantes organizadas en dos familias: Legacy (basada en Whisper Large, con pesos CTranslate2 int8 de 1,5 GB y un adaptador LoRA de 230 MB) y Lightweight (basada en Whisper Small, con pesos bf16 de 1,5 GB). Cada familia ofrece una version "plain" (transcripcion con puntuacion) y una version "cc" (segmentos cortos con marcas de tiempo, pensados como subtitulos automaticos). El tamano total del repositorio es de 6,7 GB.

El modelo es relevante para un nicho muy concreto: productores de contenido de estudio de Torah que necesitan transcripciones o subtitulos de clases largas con vocabulario tecnico-judio. No es un modelo de proposito general; es un ajuste fino especializado cuyo valor esta en la gestion del lexico transliterado y en el rendimiento medido sobre audio real de shiur.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), con adaptador LoRA en la variante Legacy |
| Parametros totales | No disponible (Legacy deriva de Whisper Large; Lightweight de Whisper Small) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la variante Lightweight procesa clips de hasta unos 30 segundos |
| Tipos de cuantizacion | Legacy: CTranslate2 int8 (y adaptador LoRA); Lightweight: bf16 |
| Idiomas soportados | Ingles (registro yeshivi con terminos en hebreo, arameo y yiddish transliterados) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 int8, adaptador LoRA y safetensors (bf16) |

## Arquitectura y entrenamiento

La familia se construye sobre la arquitectura Whisper, un transformer encoder-decoder para ASR. La variante Legacy parte de un modelo Whisper Large y se distribuye en dos piezas: pesos convertidos a CTranslate2 en int8 para inferencia con faster-whisper y un adaptador LoRA de 230 MB, lo que sugiere un ajuste fino mediante LoRA sobre el modelo base. La variante Lightweight parte de Whisper Small y se distribuye como pesos bf16 completos de 1,5 GB, acompanados de un pequeno script auxiliar (`transcribe.py`) para su uso.

No se han publicado en la informacion disponible detalles sobre el volumen de datos de entrenamiento, la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas mas alla del ajuste fino. La evaluacion se realizo sobre 550 clips de audio de shiur a 16 kHz de hablantes no vistos, con normalizacion de texto (se ignoran mayusculas y puntuacion). El autor advierte que las transcripciones de referencia no fueron revisadas completamente por humanos y que parte del error contabilizado corresponde a variacion ortografica en la transliteracion del hebreo y el arameo.

## Capacidades

- Transcripcion de voz a texto en ingles yeshivi con terminologia de hebreo, arameo y yiddish transliterada.
- Generacion de transcripcion con puntuacion (variantes "plain").
- Generacion de subtitulos con marcas de tiempo por segmento (variantes "cc"), aptas para visualizacion en pantalla.
- Deteccion de actividad de voz (VAD) en el flujo de inferencia con faster-whisper.
- Procesamiento por lotes mediante corte de audio largo en fragmentos (necesario en la variante Lightweight, limitada a clips de unos 30 segundos).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio de entrada distinto de voz ni modo de razonamiento.

## Casos de uso

- Transcripcion de shiurim completos: dividir la clase en fragmentos mediante VAD y transcribir cada uno con la variante Legacy para obtener un texto punteado listo para revision editorial.
- Generacion de subtitulos para videos de clases de Torah: usar la variante "cc" con `without_timestamps=False` para obtener segmentos con inicio y fin que encajen en pantalla.
- Archivo y busqueda de contenido docente: transcribir un catalogo de clases para indexar y permitir busqueda por texto sobre terminos como gemara o parsha.
- Produccion de material de estudio: convertir clases en notas escritas que respeten la transliteracion habitual del publico objetivo.
- Despliegue en equipos modestos: la variante Legacy en CTranslate2 int8 funciona con una GPU NVIDIA de 6 GB o mas, y la Lightweight con 4 GB o mas, lo que permite ejecutarla en estaciones de trabajo no dedicadas.
- Procesamiento en CPU: la variante Legacy tambien se ejecuta en CPU (mucho mas lenta que tiempo real), util para transcripciones por lotes sin GPU.
- Accesibilidad: generar subtitulos para personas con dificultades auditivas en contenido de estudio religioso con vocabulario especializado.

## Benchmarks y rendimiento

Tasa de error por palabra (WER, menor es mejor) sobre 550 clips de audio de shiur a 16 kHz de hablantes no vistos, con normalizacion de texto.

| Modelo | WER |
|---|---|
| Legacy / whisper-torah-eng (plain) | 15,1 % |
| Lightweight / whisper-torah-eng (plain) | 19,2 % |
| Legacy / whisper-torah-eng-cc (con marcas de tiempo) | 18,9 % |
| Lightweight / whisper-torah-eng-cc (con marcas de tiempo) | 20,0 % |

WER por hablante en transcripcion plain (en %):

| Hablante | Legacy | Lightweight |
|---|---|---|
| Friedman | 8,9 | 10,9 |
| Glatstein | 8,1 | 11,3 |
| Hofstedter | 17,5 | 21,6 |
| Mansour | 10,4 | 15,6 |
| Reisman | 26,1 | 32,8 |
| Stefansky | 18,5 | 22,4 |
| Otros hablantes (450 clips) | 14,1 | 18,3 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a un modelo ASR.

## Requisitos de hardware

- Legacy (`ct2-int8`): GPU NVIDIA con 6 GB o mas de memoria, CUDA 12 y cuDNN 9. Tambien se ejecuta en CPU, mucho mas lenta que tiempo real.
- Lightweight: aproximadamente 1,5 GB de pesos; GPU NVIDIA con 4 GB o mas de memoria.
- Cabe en GPUs de consumo: la Legacy en int8 requiere al menos 6 GB (por ejemplo, RTX 3060 de 12 GB o superiores); la Lightweight con 4 GB o mas.
- Opciones de despliegue: faster-whisper con CTranslate2 para la variante Legacy; script `transcribe.py` incluido en el repositorio para la variante Lightweight. No se documentan vLLM, TGI, llama.cpp ni Ollama (no aplican a ASR de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada; solo se indica que en CPU la Legacy es mucho mas lenta que tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER en dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-torah (Legacy) | No disponible (Whisper Large + LoRA) | Clips de audio de shiur | 15,1 % (plain) | Apache 2.0 | Hugging Face |
| whisper-torah (Lightweight) | No disponible (Whisper Small) | Clips de hasta ~30 s | 19,2 % (plain) | Apache 2.0 | Hugging Face |
| Whisper Large (original) | ~1.550 M | 30 s por ventana | No disponible para este dominio | MIT | OpenAI / Hugging Face |
| Whisper Small (original) | ~244 M | 30 s por ventana | No disponible para este dominio | MIT | OpenAI / Hugging Face |

No se dispone de datos de WER de los modelos Whisper originales sobre el corpus de shiur utilizado por el autor, por lo que la comparacion cuantitativa directa no esta disponible.

## Limitaciones y advertencias

- Solo ingles, y afinado especificamente para el registro yeshivi; no probado con audio muy ruidoso, musica, grabaciones telefonicas ni clases impartidas mayoritariamente en hebreo, yiddish u otro idioma.
- La ortografia de los terminos transliterados sigue una convencion concreta y puede diferir de la que use el usuario.
- Como otros modelos de voz, puede repetir o inventar texto en silencios largos o con musica.
- Las transcripciones deben revisarse antes de publicarse como texto autoritativo de un shiur.
- Las transcripciones de referencia de la evaluacion no fueron revisadas completamente por humanos, por lo que las tasas de error frente a una referencia humana diferiran.
- Parte del error medido corresponde a variacion ortografica en la transliteracion, no a errores de reconocimiento propiamente dichos.
- La variante Lightweight esta limitada a clips de unos 30 segundos, lo que obliga a segmentar el audio.
- No se documentan sesgos especificos mas alla del dominio y el idioma.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; conviene revisar las condiciones de la licencia del modelo base Whisper utilizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shimonkolodny/whisper-torah
- Repositorio referenciado en el codigo de ejemplo: https://huggingface.co/skmadd/whisper-torah
- faster-whisper (libreria de inferencia): https://github.com/SYSTRAN/faster-whisper
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Whisper (modelo base de OpenAI): https://github.com/openai/whisper
