# SpencerSun/faster-whisper-small

## Resumen

SpencerSun/faster-whisper-small es la conversion a formato CTranslate2 de openai/whisper-small, el modelo de reconocimiento automatico del habla (ASR) de OpenAI de tamano "small" (244 millones de parametros). El repositorio no entrena un modelo nuevo: empaqueta los pesos originales en FP16 y los adapta al motor CTranslate2 para su uso con librerias derivadas como faster-whisper, que ofrecen inferencia considerablemente mas rapida y con menor consumo de memoria que la implementacion de referencia en PyTorch.

El modelo resuelve transcripcion de audio a texto multilingue: Whisper small cubre cerca de 99 idiomas, con deteccion automatica de idioma, y esta pensado para entornos donde se necesita un equilibrio entre precision y coste computacional. Al estar en formato CTranslate2, puede ejecutarse en CPU con cuantizacion INT8 o en GPU con FP16, lo que lo hace adecuado para pipelines de transcripcion a escala, subtitulado y analisis de audio en produccion.

La relevancia actual de esta ficha es practica: es una alternativa ligera y con licencia MIT para desplegar ASR sin depender de APIs externas, aunque conviene senalar que el repositorio tiene 0 descargas y 0 likes, por lo que su mantenimiento y validacion comunitaria son practicamente inexistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), convertido a CTranslate2 |
| Parametros totales | 244 millones (modelo original whisper-small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (ventana estandar de Whisper) |
| Tipos de cuantizacion | FP16 en el repo; INT8, INT8_FLOAT16, INT16 y FP32 configurables en carga via `compute_type` de CTranslate2 |
| Idiomas soportados | ~99 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (model.bin) con tokenizer.json; tamano del repo 0.5 GB |
| Libreria | ctranslate2 |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper small de OpenAI, un transformer encoder-decoder disenado para ASR y traduccion de voz. El encoder procesa espectrogramas Mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para deteccion de idioma y marcas de tiempo. Whisper fue entrenado con 680.000 horas de audio etiquetado de forma debil procedente de fuentes web, con una mezcla de datos multilingues y de traduccion (X -> ingles), y no emplea RLHF ni DPO; es un modelo puramente supervisado sobre pseudo-etiquetas.

La innovacion de este repositorio concreto no esta en el entrenamiento, sino en la conversion: los pesos se transformaron con `ct2-transformers-converter` en precision FP16, copiando el tokenizer.json, para ejecutarse en CTranslate2. Este runtime aplica optimizaciones de inferencia (fusion de operadores, gestion de memoria, cuantizacion opcional a INT8) que permiten ejecutar Whisper small en CPU a velocidades superiores a la implementacion original, manteniendo la misma arquitectura y los mismos pesos que openai/whisper-small.

## Capacidades

- Transcripcion de voz a texto en ~99 idiomas con deteccion automatica del idioma.
- Traduccion de voz a ingles desde los idiomas soportados (capacidad heredada de Whisper).
- Generacion de marcas de tiempo por segmento (start/end) en la salida.
- Procesamiento de audio de cualquier duracion mediante ventanas de 30 segundos con solapamiento gestionado por faster-whisper.
- Soporte de VAD (deteccion de actividad de voz) y filtrado de silencios cuando se usa con faster-whisper.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo ASR.
- No tiene modo de vision, audio generativo ni capacidades multimodales mas alla de entrada de audio y salida de texto.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo convierte grabaciones de audio en texto con marcas de tiempo, y su tamano pequeno permite procesar horas de audio en CPU con cuantizacion INT8, lo que reduce costes frente a APIs de terceros.
- Subtitulado automatico de videos: la salida con timestamps por segmento se puede formatear directamente a SRT o VTT, y el soporte de ~99 idiomas cubre contenido multilingue sin modelos adicionales.
- Analisis de audio en atencion al cliente: transcripcion de grabaciones de soporte para busqueda, clasificacion y cumplimiento normativo, ejecutandose on-premise para mantener la privacidad de las conversaciones.
- Pipelines de accesibilidad: generacion de transcripciones en tiempo casi real para personas con discapacidad auditiva, usando faster-whisper con streaming y VAD para segmentar el audio.
- Indexacion de archivos de audio y podcasts: conversion masiva a texto para alimentar motores de busqueda o sistemas RAG, aprovechando el bajo coste de inferencia en CPU.
- Traduccion de contenido hablado a ingles: util para resumir o analizar material en otros idiomas sin contratar servicios de traduccion, aunque con la limitacion de que la traduccion solo va hacia ingles.
- Prototipado de asistentes de voz: integracion como capa ASR en pipelines de voz a texto a LLM, donde el modelo pequeno actua como primer eslabon con baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de WER (word error rate) ni comparativas con otros modelos; solo remite a la model card de openai/whisper-small para informacion del modelo original.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 1 GB para los pesos (0,5 GB de repo en FP16) mas overhead de activaciones; en torno a 1,5-2 GB en total.
- VRAM estimada en INT8: aproximadamente 0,5-1 GB, apto para GPUs de gama baja y para ejecucion en CPU.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100); el modelo es lo suficientemente pequeno para no requerir hardware de datacenter.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna, e incluso en CPU con cuantizacion INT8.
- Opciones de despliegue: faster-whisper (recomendado), CTranslate2 directamente, y servidores compatibles con CTranslate2; no es compatible con vLLM ni llama.cpp por ser un modelo de audio y no de texto generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; faster-whisper suele reportar mejoras de varias veces frente a la implementacion original, pero no hay cifras concretas en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SpencerSun/faster-whisper-small | 244 M | 30 s por ventana | ~99 | MIT | CTranslate2 (FP16) |
| openai/whisper-small | 244 M | 30 s por ventana | ~99 | MIT | PyTorch (safetensors/bin) |
| faster-whisper-medium (conversion equivalente) | 769 M | 30 s por ventana | ~99 | MIT | CTranslate2 |
| openai/whisper-tiny | 39 M | 30 s por ventana | ~99 | MIT | PyTorch |

El modelo es funcionalmente identico a openai/whisper-small en precision, pero mas rapido y ligero en memoria gracias a CTranslate2. Frente a whisper-medium o whisper-large, sacrifica precision a cambio de menor coste computacional; frente a whisper-tiny, gana precision con un consumo aun moderado. No hay datos de benchmarks en la informacion disponible para cuantificar las diferencias de WER.

## Limitaciones y advertencias

- Repositorio sin traccion: 0 descargas y 0 likes; no hay evidencia de validacion comunitaria ni mantenimiento activo.
- Riesgo de alucinacion en ASR: Whisper puede inventar texto en segmentos con silencio, ruido o audio musical, especialmente en idiomas de bajos recursos.
- Precision limitada por el tamano "small": en audio con ruido, acentos marcados o vocabulario tecnico, el WER es notablemente peor que en modelos medium o large.
- Ventana fija de 30 segundos: audios mas largos requieren segmentacion y pueden perder contexto entre ventanas si no se gestiona el solapamiento.
- Traduccion solo hacia ingles: no traduce entre idiomas distintos del ingles.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las condiciones de los pesos originales de OpenAI (tambien MIT) y de las dependencias de CTranslate2 y faster-whisper.
- Sin soporte de GPU especifica documentado: el rendimiento real depende de la configuracion de `compute_type` y del hardware; no hay guia de ajuste en el repositorio.
- Fecha de creacion futura en los metadatos (2026-12-17): conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SpencerSun/faster-whisper-small
- Modelo original: https://huggingface.co/openai/whisper-small
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/systran/faster-whisper
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
