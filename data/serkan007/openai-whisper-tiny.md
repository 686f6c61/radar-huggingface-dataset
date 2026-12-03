# Serkan007/openai-whisper-tiny

## Resumen

Whisper tiny es la variante más pequeña de la familia Whisper, un conjunto de modelos de reconocimiento automático del habla (ASR) y traducción de voz desarrollados por OpenAI y publicados en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Este repositorio concreto, alojado por el usuario Serkan007, es una réplica del checkpoint oficial `openai/whisper-tiny` en su versión multilingüe, con 37,76 millones de parámetros reales según los pesos en safetensors.

El modelo resuelve dos tareas principales: transcripción de audio a texto en el mismo idioma y traducción de voz a texto en inglés. Su principal valor reside en que generaliza a dominios y datasets para los que no fue ajustado, gracias a un entrenamiento con 680.000 horas de audio etiquetado mediante supervisión débil a gran escala. Es relevante ahora por su tamaño reducido, que permite desplegarlo en entornos con recursos muy limitados, incluso en CPU, y por su licencia Apache 2.0, que facilita el uso comercial.

La arquitectura es un transformer encoder-decoder (sequence-to-sequence) con una ventana de contexto de 30 segundos de audio. Al ser la variante tiny, prioriza velocidad y huella mínima sobre precisión, lo que la hace adecuada para prototipado, transcripción en tiempo real de baja latencia y aplicaciones embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (sequence-to-sequence) |
| Parametros totales | 37.760.640 (37,76 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en fp32/fp16; admite cuantización a int8 mediante herramientas externas como llama.cpp/whisper.cpp, no documentada en la model card) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow y JAX |

## Arquitectura y entrenamiento

Whisper tiny es un transformer encoder-decoder. El encoder procesa espectrogramas log-Mel del audio de entrada y el decoder genera tokens de texto de forma autorregresiva. El modelo se controla mediante tokens de contexto que se anteponen a la decodificación: un token de inicio de transcripción, un token de idioma, un token de tarea (transcribir o traducir) y, opcionalmente, un token para desactivar las marcas de tiempo. La ventana de audio es de 30 segundos, y el modelo predice marcas de tiempo a nivel de segmento cuando se le solicita.

El entrenamiento se realizó sobre 680.000 horas de audio etiquetado mediante supervisión débil a gran escala, combinando datos de múltiples fuentes y dominios. Los modelos multilingües, como este, se entrenaron tanto en reconocimiento del habla como en traducción de voz. La model card no detalla el número exacto de tokens de texto, la composición pormenorizada del dataset ni si se aplicaron fases de RLHF o DPO; esta información no está disponible en la documentación proporcionada. La innovación principal del trabajo original es la demostración de que un entrenamiento masivo con supervisión débil produce una generalización robusta sin necesidad de ajuste fino por dominio.

## Capacidades

- Reconocimiento automático del habla (ASR) en el mismo idioma del audio, con 99 idiomas soportados.
- Traducción de voz a texto en inglés desde cualquiera de los idiomas soportados.
- Predicción de marcas de tiempo a nivel de segmento para alinear la transcripción con el audio.
- Detección y uso de tokens de contexto para seleccionar idioma, tarea y formato de salida.
- Procesamiento de audio de hasta 30 segundos por ventana; audios más largos requieren segmentación previa.
- Funciona sin ajuste fino en dominios nuevos gracias a la generalización del entrenamiento débil.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un modelo puramente de voz.
- No tiene capacidades de visión, audio generativo ni generación de texto libre.

## Casos de uso

- Transcripción de notas de voz en aplicaciones móviles: el modelo cabe en dispositivos con recursos limitados y permite convertir grabaciones cortas en texto con baja latencia, sin depender de la nube.
- Subtitulado automático de vídeos cortos: con la predicción de marcas de tiempo, se pueden generar subtítulos alineados temporalmente para clips de hasta 30 segundos, segmentando previamente el vídeo.
- Prototipado rápido de pipelines ASR: sirve como línea base para validar una arquitectura de reconocimiento de voz antes de invertir en modelos mayores como small o medium.
- Transcripción multilingüe en atención al cliente: permite procesar mensajes de voz en cualquiera de los 99 idiomas soportados y derivar el texto a un sistema de tickets o clasificación.
- Traducción de voz a inglés en entornos educativos: útil para generar transcripciones en inglés de grabaciones en otros idiomas, por ejemplo en cursos o conferencias internacionales.
- Indexación y búsqueda de archivos de audio: transcribir grandes volúmenes de audio en lote con un coste computacional mínimo y almacenar el texto para búsqueda posterior.
- Sistemas embebidos y edge computing: su tamaño de 37,76 M de parámetros permite ejecutarlo en Raspberry Pi o dispositivos similares mediante whisper.cpp, sin GPU dedicada.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (no verificados) son los siguientes:

| Dataset | Idioma | Metrica | Valor |
|---|---|---|---|
| LibriSpeech (clean), test | en | WER | 7,54 |
| LibriSpeech (other), test | en | WER | 17,15 |
| Common Voice 11.0, test | hi | WER | 141 |

El WER de 141 en hindi refleja un rendimiento muy bajo en ese idioma para la variante tiny, lo que evidencia la degradación de precisión en idiomas distintos del inglés. No se han publicado en la información disponible resultados comparativos adicionales con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp16; aproximadamente 150-200 MB en cuantización int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060 o superior ofrece margen de sobra. Para lotes grandes, una A100 o H100 no aporta ventaja significativa por el tamaño del modelo.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 2060, RTX 4090, e incluso en CPU.
- Opciones de despliegue: Transformers (PyTorch, TensorFlow, JAX), whisper.cpp, faster-whisper, vLLM (soporte limitado para ASR), Ollama (a través de integraciones de whisper.cpp) y TGI no está orientado a ASR.
- Latencia y throughput estimados: no disponibles en la información proporcionada; en la práctica, la variante tiny procesa audio en tiempo real o más rápido en CPU moderna, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER LibriSpeech clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper tiny (este) | 37,76 M | 30 s de audio | 7,54 | Apache 2.0 | Hugging Face |
| Whisper base | 74 M | 30 s de audio | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Whisper small | 244 M | 30 s de audio | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Whisper medium | 769 M | 30 s de audio | No disponible en la informacion | Apache 2.0 | Hugging Face |

Los datos de WER de las variantes base, small y medium no se han proporcionado en la información disponible; la model card solo incluye la tabla de tamaños y parámetros, no sus resultados de benchmarks. La comparativa se limita por tanto a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Precisión limitada: al ser la variante más pequeña, su WER es notablemente superior al de las variantes medium y large, especialmente en audio con ruido o acentos marcados.
- Rendimiento muy pobre en idiomas distintos del inglés: el WER de 141 en hindi en Common Voice 11.0 es un indicativo claro de que la variante tiny no es fiable para producción multilingüe.
- Ventana de contexto de solo 30 segundos: audios más largos deben segmentarse, lo que puede introducir errores en las fronteras entre segmentos.
- Riesgo de alucinación: como todo modelo generativo, puede producir transcripciones plausibles pero incorrectas en pasajes de audio ambiguo o silencioso.
- Sesgos: el entrenamiento con datos de fuentes diversas puede heredar sesgos de representación lingüística y demográfica; la model card no documenta análisis de sesgo específicos.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor del repositorio no ofrece garantías sobre los pesos replicados.
- Este repositorio es una réplica de terceros (Serkan007), no el repositorio oficial de OpenAI; para producción se recomienda usar `openai/whisper-tiny` como referencia.
- No soporta tool calling ni razonamiento; no debe emplearse para tareas distintas del ASR y la traducción de voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serkan007/openai-whisper-tiny
- Repositorio oficial del modelo: https://huggingface.co/openai/whisper-tiny
- Artículo original: https://arxiv.org/abs/2212.04356
- Código original de OpenAI: https://github.com/openai/whisper
- Listado de checkpoints Whisper en Hugging Face: https://huggingface.co/models?search=openai/whisper
- Documentación de WhisperProcessor: https://huggingface.co/docs/transformers/model_doc/whisper#transformers.WhisperProcessor
