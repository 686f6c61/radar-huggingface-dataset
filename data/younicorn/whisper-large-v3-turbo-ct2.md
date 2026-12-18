# Younicorn/whisper-large-v3-turbo-CT2

## Resumen

whisper-large-v3-turbo-CT2 es una conversión a CTranslate2 del modelo openai/whisper-large-v3-turbo, publicada por el usuario Younicorn. Se trata de un modelo de reconocimiento automático del habla (ASR) derivado de la familia Whisper de OpenAI, redistribuido en formato CTranslate2 con dos variantes de precisión almacenadas (float16 e int8_float16) para su uso en inferencia optimizada sobre CPU y GPU.

El modelo resuelve la transcripción de audio a texto en más de 90 idiomas, con especial énfasis en el rendimiento en inglés y francés, según las métricas de WER reportadas por el autor. Su relevancia práctica radica en que CTranslate2 permite despliegues ligeros (la variante int8 ocupa 820 MB) con velocidades de hasta 46,9 veces el tiempo real en una GPU de consumo, lo que facilita la integración en pipelines de transcripción en producción.

La arquitectura subyacente es la del transformer encoder-decoder de Whisper large-v3-turbo, con el número de capas del decoder reducido respecto a large-v3 para acelerar la inferencia. La licencia es MIT y el repositorio ocupa 2,4 GB en total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible (el repo ocupa 2,4 GB; el modelo base es large-v3-turbo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento, propia de Whisper) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (solo CPU Intel) |
| Idiomas soportados | más de 90 (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (dos carpetas: float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo es una conversión directa de openai/whisper-large-v3-turbo a CTranslate2. Whisper emplea una arquitectura transformer encoder-decoder diseñada para ASR y traducción de voz: el encoder procesa espectrogramas log-Mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva. La variante "turbo" reduce el número de capas del decoder (4 en lugar de 32 en large-v3), lo que acelera notablemente la inferencia a costa de una pequeña pérdida de precisión.

No se dispone de información sobre el entrenamiento específico de esta conversión: el autor no documenta datos adicionales de entrenamiento, fine-tuning ni ajustes de RLHF/DPO. Las innovaciones técnicas destacables son las propias de CTranslate2: cuantización int8, selección del tipo de cómputo en tiempo de carga y optimizaciones para CPU (incluido int16 en Intel) y GPU con CUDA. El autor indica que cada carpeta almacena un modelo y que el tipo de cómputo se elige al cargar.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en más de 90 idiomas.
- Traducción de voz a texto entre idiomas (capacidad heredada de Whisper).
- Detección de idioma y transcripción con marcas de tiempo a nivel de segmento.
- Manejo de audio de hasta 30 segundos por ventana, con procesamiento por segmentos para audios largos.
- Ejecución en CPU y GPU mediante CTranslate2, con selección de precisión en tiempo de carga.
- No se documentan capacidades de tool calling, agentes, visión ni razonamiento multi-paso (es un modelo ASR puro).
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas: el modelo puede procesar audio dividido en segmentos de 30 s y generar transcripciones con marcas de tiempo, adecuado para actas automáticas gracias a su velocidad (hasta 46,9x tiempo real en GPU).
- Subtitulado automático de vídeo: la salida con timestamps y el soporte de más de 90 idiomas permiten generar subtítulos en múltiples idiomas en pipelines de postproducción.
- Atención al cliente con voz: integrado en un sistema de telefonía o chat de voz, transcribe las intervenciones del usuario en tiempo real para alimentar un sistema de respuesta.
- Indexación y búsqueda de archivos de audio: transcripción masiva de grabaciones (podcasts, entrevistas, archivos históricos) para construir índices de búsqueda textual.
- Accesibilidad: generación de transcripciones en directo para personas con discapacidad auditiva en eventos o aulas, con baja latencia gracias a la variante int8 en GPU de consumo.
- Análisis de contenido multimedia: extracción de texto de vídeos para moderación, resumen automático o análisis de sentimiento en plataformas de contenido.
- Dictado y notas por voz: aplicación de escritorio o móvil que transcribe dictados en varios idiomas usando la variante int8 (820 MB) en CPU o GPU modesta.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera:

| Carpeta | Tamano | Calidad (WER) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| float16/ | 1.624 MB | fleurs-en: 6,89 % · fleurs-fr: 4,95 % · long-fr: 9,78 % | 46,9x tiempo real | 2.397 MB |
| int8_float16/ | 820 MB | fleurs-en: 7,24 % · fleurs-fr: 4,83 % · long-fr: 9,98 % | 44,4x tiempo real | 1.405 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; al ser un modelo ASR, las métricas relevantes son las de WER anteriores.

## Requisitos de hardware

- VRAM estimada: 2.397 MB para float16 y 1.405 MB para int8_float16 en carga ligera (según el autor); lotes mayores incrementan el consumo.
- GPU recomendadas: cualquier GPU CUDA con al menos 2,5 GB de VRAM libre; el autor midió en una RTX 4070 Ti (12 GB). Funciona también en CPU.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, RTX 3050, RTX 4060, GTX 1660) usando la variante int8_float16.
- Opciones de despliegue: CTranslate2 (librería nativa), con integración habitual en servidores de inferencia compatibles con CTranslate2; soporte CUDA y CPU, incluido int16 en CPU Intel.
- Latencia y throughput estimados: 46,9x tiempo real (float16) y 44,4x tiempo real (int8_float16) en RTX 4070 Ti; el autor no reporta cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-CT2 | no disponible (base large-v3-turbo) | no disponible (ventana 30 s) | WER fleurs-en 6,89 % (float16) | MIT | Hugging Face, CTranslate2 |
| openai/whisper-large-v3-turbo | ~809 M (según el modelo base de OpenAI) | ventana 30 s | WER similar al base | MIT | Hugging Face, transformers |
| openai/whisper-large-v3 | ~1.550 M | ventana 30 s | mayor precisión, menor velocidad | MIT | Hugging Face, transformers |
| whisper-large-v3-turbo (otras conversiones CTranslate2) | ~809 M | ventana 30 s | comparable | MIT | Hugging Face |

No se dispone de datos comparativos adicionales en la información proporcionada; las cifras de parámetros del modelo base son las publicadas por OpenAI para whisper-large-v3-turbo.

## Limitaciones y advertencias

- Riesgo de alucinación en segmentos de audio con ruido, silencio o música, comportamiento conocido de la familia Whisper.
- Ventana de audio limitada a 30 segundos por segmento; audios largos requieren segmentación y pueden perder coherencia entre segmentos.
- El rendimiento en idiomas distintos del inglés y el francés no está documentado en esta ficha; el autor solo reporta WER para fleurs-en, fleurs-fr y long-fr.
- No se documenta el proceso de entrenamiento ni posibles sesgos del modelo base; se heredan los sesgos de Whisper large-v3-turbo.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero conviene verificar las condiciones del modelo base de OpenAI.
- La conversión a CTranslate2 puede introducir pequeñas diferencias de precisión respecto al modelo original en transformers; el autor reporta WER ligeramente distinto entre float16 e int8.
- El repositorio tiene 63 descargas y 0 likes, lo que indica poca validación comunitaria; se recomienda evaluar en el dominio objetivo antes de producción.
- No hay garantía de soporte ni mantenimiento del repositorio por parte del autor.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/whisper-large-v3-turbo-CT2
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio CTranslate2: https://github.com/OpenNMT/CTranslate2
