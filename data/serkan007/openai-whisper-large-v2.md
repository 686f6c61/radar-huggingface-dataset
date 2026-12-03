# Serkan007/openai-whisper-large-v2

## Resumen

Whisper large-v2 es un modelo de reconocimiento automático del habla (ASR) y traducción de voz desarrollado por OpenAI, publicado originalmente en el artículo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Se trata de la segunda iteración del checkpoint grande de la familia Whisper, entrenada durante 2,5 veces más épocas que la versión large original e incorporando regularización adicional, lo que se traduce en una mejora medible en la robustez frente a dominios y acentos no vistos durante el entrenamiento.

Arquitectura transformer encoder-decoder de tipo secuencia a secuencia, con aproximadamente 1.543 millones de parámetros y entrenada sobre 680.000 horas de audio etiquetado mediante supervisión débil a gran escala. El modelo es multilingüe (99 idiomas declarados) y no requiere ajuste fino para obtener resultados competitivos en la mayoría de datasets, lo que lo convierte en una referencia habitual para transcripción y traducción de voz en producción.

Este repositorio concreto (`Serkan007/openai-whisper-large-v2`) es un espejo comunitario del checkpoint oficial de OpenAI, con pesos en safetensors y compatibilidad con PyTorch, TensorFlow y JAX a través de Transformers. Es relevante ahora porque sigue siendo una base sólida y ligera para pipelines de ASR clásicos, frente a alternativas más recientes basadas en LLMs de audio, y porque su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (secuencia a secuencia) |
| Parametros totales | 1.543.304.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (contexto de decoder limitado a 448 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (los pesos se distribuyen en safetensors en fp32/fp16; existen conversiones comunitarias a GGUF y otros formatos fuera de este repo) |
| Idiomas soportados | 99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien compatible con PyTorch, TensorFlow y JAX) |

## Arquitectura y entrenamiento

Whisper large-v2 sigue la arquitectura transformer encoder-decoder descrita en el paper original. El encoder procesa espectrogramas log-Mel de 80 canales calculados sobre ventanas de 30 segundos de audio, y el decoder genera la transcripcion o traduccion token a token, guiado por tokens de contexto especiales que indican idioma, tarea (transcribir o traducir) y modo de timestamps. El modelo se entreno sobre 680.000 horas de audio etiquetado obtenido de fuentes web mediante supervision debil, sin un corpus curado manualmente, lo que le confiere una notable capacidad de generalizacion a dominios y acentos no vistos.

La diferencia clave respecto a large-v1 es el regimen de entrenamiento: large-v2 se entreno durante 2,5 veces mas epocas e incorporo regularizacion adicional, lo que reduce el sobreajuste a las fuentes de datos y mejora el rendimiento en evaluaciones fuera de dominio. No se documento en la informacion disponible el uso de RLHF o DPO; el entrenamiento es puramente supervisado sobre pares audio-transcripcion. La innovacion principal del modelo no reside en un mecanismo arquitectonico novedoso, sino en la escala y diversidad del corpus de entrenamiento y en el diseno de los tokens de tarea que permiten un mismo modelo realizar transcripcion y traduccion sin cabeceras adicionales.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en el mismo idioma del audio, con soporte para 99 idiomas.
- Traduccion de voz a texto: transcribe audio en un idioma y genera la salida en otro (principalmente hacia ingles, segun el diseno original de Whisper).
- Prediccion de timestamps a nivel de segmento, util para subtitulado y alineacion.
- Deteccion automatica del idioma de entrada cuando no se fuerzan los tokens de contexto.
- Robustez a ruido de fondo, acentos y dominios no vistos gracias al entrenamiento con supervision debil a gran escala.
- Capacidad de funcionar sin ajuste fino en la mayoria de datasets (zero-shot).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente de audio a texto.
- No dispone de modo thinking ni capacidades de vision o audio generativo.

## Casos de uso

- Subtitulado automatico de video: el modelo transcribe audio de hasta 30 segundos por segmento y puede generar timestamps por segmento, lo que permite construir pipelines de subtitulado para plataformas de video con deteccion automatica de idioma.
- Transcripcion de reuniones y actas: con un pipeline de segmentacion previa (VAD o chunking), se puede transcribir audio multi-hablante en castellano y otros idiomas europeos con calidad suficiente para generar actas y resumenes posteriores.
- Traduccion de voz a texto en soporte multilingue: un mismo modelo puede transcribir audio en castellano y traducirlo a ingles, simplificando arquitecturas que antes requerían dos modelos separados.
- Indexacion y busqueda de archivos de audio: transcripcion masiva de podcasts, llamadas o archivos de archivo para permitir busqueda por texto sobre el contenido hablado.
- Atencion al cliente y analitica de llamadas: transcripcion de grabaciones de call center para analisis de calidad, deteccion de temas y cumplimiento normativo, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Accesibilidad: generacion de transcripciones en vivo o diferidas para personas con discapacidad auditiva en eventos, clases y contenido audiovisual.
- Investigacion en linguistica y corpus orales: transcripcion de grabaciones de campo en idiomas con pocos recursos (el modelo cubre lenguas como el hawaiano, el maori o el yoruba), aunque con calidad variable segun el idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio no incluye tablas de WER (word error rate) ni comparaciones numericas con otros modelos; unicamente remite al paper original para los detalles de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3-4 GB para los pesos del modelo (1.543 M parametros), mas overhead de activaciones y buffers de audio; en la practica se recomienda al menos 6-8 GB para trabajar con comodidad.
- En fp32, los pesos ocupan unos 6,2 GB, por lo que se recomienda al menos 8 GB de VRAM.
- GPU recomendadas: A100, H100, L4, A10G para despliegues de produccion con alto throughput; RTX 4090, RTX 3090, RTX 4080 para desarrollo y despliegues de baja latencia.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.). En GPUs con 4-6 GB puede requerir cuantizacion o ejecucion en CPU.
- Opciones de despliegue: Transformers con `WhisperForConditionalGeneration` y `WhisperProcessor`, vLLM (soporte de audio), TGI, faster-whisper (implementacion CTranslate2), whisper.cpp, y servidores propios con ONNX Runtime.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia cualitativa, es un modelo de 1,5 B de parametros, por lo que la latencia por segmento de 30 segundos es del orden de cientos de milisegundos en GPU modernas, pero no se aportan cifras verificadas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper large-v2 (este repo) | 1.543 M | 30 s por segmento | 99 | Apache 2.0 | Hugging Face |
| Whisper large-v3 | 1.543 M | 30 s por segmento | 99 | Apache 2.0 | Hugging Face (openai/whisper-large-v3) |
| Whisper medium | 769 M | 30 s por segmento | 99 (multilingue) | Apache 2.0 | Hugging Face |
| Whisper small | 244 M | 30 s por segmento | 99 (multilingue) | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia Whisper porque no se dispone de datos de benchmarks en la informacion proporcionada para contrastar con alternativas de otros autores (por ejemplo, modelos ASR basados en Conformer o LLMs de audio). large-v2 se situa entre large-v1 y large-v3 en la evolucion de la familia; large-v3 incorpora mejoras en el preprocesado de audio y en el rendimiento multilingue, mientras que medium y small ofrecen menor huella de memoria a costa de precision.

## Limitaciones y advertencias

- Riesgo de alucinacion: Whisper puede generar texto que no corresponde al audio, especialmente en silencios, musica o segmentos con ruido, un fenomeno documentado en la literatura sobre el modelo.
- Sesgos: el entrenamiento con supervision debil sobre datos web puede introducir sesgos de dominio, acento y genero; el rendimiento es notablemente peor en idiomas con pocos recursos que en ingles.
- Limitacion de contexto: el modelo procesa ventanas de 30 segundos; audios mas largos requieren segmentacion externa, lo que puede introducir errores en las fronteras entre segmentos.
- La traduccion de voz solo esta disenada de forma nativa hacia ingles; la traduccion entre otros pares de idiomas no esta soportada de forma fiable.
- No es un modelo de lenguaje general: no soporta tool calling, agentes ni razonamiento multi-paso, por lo que no debe usarse para tareas fuera del audio a texto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero se recomienda revisar las condiciones de los datos de entrenamiento originales si se redistribuye el modelo.
- En produccion, conviene validar el WER en el dominio concreto (jerga, acentos, calidad de audio) antes de desplegar, y considerar un modelo de deteccion de voz (VAD) para evitar alucinaciones en silencios.
- Este repositorio es un espejo comunitario con 37 descargas y 0 likes; para produccion se recomienda usar el checkpoint oficial `openai/whisper-large-v2` o verificar la integridad de los pesos.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/Serkan007/openai-whisper-large-v2
- Checkpoint oficial: https://huggingface.co/openai/whisper-large-v2
- Paper: https://arxiv.org/abs/2212.04356
- Repositorio de codigo original: https://github.com/openai/whisper
- Documentacion de Whisper en Transformers: https://huggingface.co/docs/transformers/model_doc/whisper
- Listado de checkpoints Whisper en Hugging Face: https://huggingface.co/models?search=openai/whisper
