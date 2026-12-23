# TranThanhDuy2007/fastkaramaker-models

## Resumen

FastKaraMaker Models es una conversión a formato GGML (whisper.cpp) del modelo Whisper large-v2 ajustado para transcripción de letras de canciones en vietnamita, desarrollado originalmente por Kevin Soh, Bernard Cheng Zheng Zhuan y Nguyen Quoc Anh. El modelo base, `kelvinbksoh/whisper-large-v2-vietnamese-lyrics-transcription`, fue fine-tuneado sobre canciones recopiladas de zingmp3.vn, un portal vietnamita de música.

Este repositorio, publicado por TranThanhDuy2007, aplica una conversión a whisper.cpp ggml y una cuantización q5_0, con el objetivo de reducir el peso del modelo (1,1 GB en el repositorio) y permitir su ejecución en entornos con recursos limitados. Está pensado como motor de transcripción para la aplicación FastKaraMaker, una herramienta de karaoke que genera letras sincronizadas a partir de audio.

El modelo se distribuye bajo licencia Apache 2.0 y está orientado exclusivamente al idioma vietnamita. Su relevancia radica en combinar el ajuste específico al dominio musical (letras cantadas, no habla) con un formato optimizado para inferencia local mediante whisper.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v2 (encoder-decoder transformer) |
| Parametros totales | 1550 millones (arquitectura Whisper large-v2; el repo no detalla el conteo tras la cuantizacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | q5_0 (GGML); el resto de cuantizaciones de whisper.cpp no se indica |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGML (whisper.cpp) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper large-v2: un encoder-decoder transformer con aproximadamente 1550 millones de parámetros, diseñado para transcripción automática de voz (ASR). El ajuste fino se realizó sobre un corpus de canciones recopiladas de zingmp3.vn, lo que adapta el modelo al registro cantado y a las particularidades acústicas y lingüísticas de la música vietnamita.

La contribución de este repositorio concreto es la conversión a formato GGML para whisper.cpp y su cuantización a q5_0. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. El paper asociado (arXiv:2510.22295) es la referencia técnica del modelo base, pero su contenido no está incluido en la información proporcionada.

## Capacidades

- Transcripción automática de audio a texto en vietnamita, optimizada para letras de canciones.
- Generación de transcripciones con marcas de tiempo (timestamps) propias de Whisper, útiles para sincronización de karaoke.
- Ejecución local mediante whisper.cpp en CPU y GPU con requisitos reducidos gracias a la cuantización q5_0.
- Soporte de entrada de audio de hasta 30 segundos por ventana, con segmentación automática para audios más largos.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modos de razonamiento extendido.

## Casos de uso

- Generación de letras sincronizadas para karaoke: el modelo transcribe la pista vocal y produce timestamps que FastKaraMaker usa para alinear la letra con el audio, aprovechando el ajuste específico a canciones vietnamitas.
- Transcripción de catálogos musicales vietnamitas: permite convertir automáticamente grandes colecciones de canciones en texto indexable para búsqueda o archivo.
- Subtitulado de vídeos musicales: genera subtítulos en vietnamita con marcas temporales a partir de la pista de audio.
- Investigación en procesamiento de música y letras: sirve como modelo base para estudios de ASR cantado y evaluación de modelos ajustados al dominio musical.
- Aplicaciones de aprendizaje de idiomas: transcripción de canciones vietnamitas para generar material de estudio con texto alineado.
- Integración en pipelines locales de bajo coste: al estar en formato GGML q5_0, puede desplegarse en equipos sin GPU dedicada mediante whisper.cpp para tareas de transcripción por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,1 GB en formato GGML q5_0, por lo que la inferencia requiere aproximadamente 1-2 GB de memoria, dependiendo del backend y del tamaño de los buffers de audio.
- GPU recomendadas: no se especifican; al ser whisper.cpp, funciona en GPUs consumer modestas (por ejemplo, GTX 1060 o superiores) y en Apple Silicon mediante Metal.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 2 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: whisper.cpp (formato nativo GGML), con bindings disponibles para Python, Node.js y otras plataformas. No se indica compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Formato |
|---|---|---|---|---|---|
| FastKaraMaker Models (este) | ~1550 M (Whisper large-v2) | 30 s de audio | vietnamita | Apache 2.0 | GGML q5_0 |
| Whisper large-v2 original (OpenAI) | ~1550 M | 30 s de audio | multilingüe | MIT | safetensors, GGML |
| kelvinbksoh/whisper-large-v2-vietnamese-lyrics-transcription | ~1550 M | 30 s de audio | vietnamita | no disponible en la información | safetensors (modelo base) |

El modelo se distingue del Whisper large-v2 original por su ajuste al dominio de letras cantadas en vietnamita y por la cuantización q5_0 para whisper.cpp. Frente a su modelo base, la diferencia principal es el formato de despliegue (GGML frente a safetensors) y la cuantización, que reduce el tamaño a costa de una posible pérdida menor de precisión. No hay datos de benchmarks que permitan comparar el rendimiento numérico entre ellos.

## Limitaciones y advertencias

- El modelo está entrenado y ajustado exclusivamente para vietnamita; no se garantiza un rendimiento correcto en otros idiomas.
- Al estar especializado en canciones, puede tener un rendimiento inferior en habla conversacional o en audio con ruido no musical.
- La cuantización q5_0 introduce una pérdida de precisión respecto al modelo en punto flotante; no se han publicado métricas que cuantifiquen esa degradación.
- Riesgo de alucinación en pasajes instrumentales, coros superpuestos o audio de baja calidad, comportamiento habitual en modelos Whisper.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen (zingmp3.vn) pueden tener condiciones adicionales no documentadas en esta ficha.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se documenta validación externa de la conversión ni de la cuantización.
- No se dispone de información sobre sesgos específicos, latencia en producción ni soporte de herramientas de evaluación estándar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TranThanhDuy2007/fastkaramaker-models
- Modelo base: https://huggingface.co/kelvinbksoh/whisper-large-v2-vietnamese-lyrics-transcription
- Paper: https://arxiv.org/abs/2510.22295
- Proyecto FastKaraMaker: https://github.com/TranThanhDuy1401/FastKaraMaker
