# nokkela-ai/whisper-large-v3

## Resumen

Whisper large-v3 es un modelo de reconocimiento automatico del habla (ASR) y traduccion de voz desarrollado originalmente por OpenAI, presentado en el articulo "Robust Speech Recognition via Large-Scale Weak Supervision". Esta ficha corresponde a una copia independiente (fork) publicada por nokkela-ai bajo el identificador `nokkela-ai/whisper-large-v3`, que reproduce los pesos del checkpoint original `openai/whisper-large-v3` sin modificaciones documentadas en la model card.

El modelo resuelve dos tareas principales: transcripcion de audio a texto en el mismo idioma de origen y traduccion de voz a texto en ingles. Su relevancia radica en su capacidad de generalizacion zero-shot a dominios y conjuntos de datos no vistos, gracias a un entrenamiento con mas de 5 millones de horas de audio etiquetado de forma debil o pseudoetiquetado.

Arquitectura transformer encoder-decoder con aproximadamente 1.543 millones de parametros. La version large-v3 introduce dos cambios respecto a large-v2: entrada de espectrograma con 128 bins Mel (frente a 80) y un nuevo token de idioma para cantonés. Soporta mas de 90 idiomas y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq) para audio |
| Parametros totales | 1.543.490.560 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (ventana fija de entrada) |
| Tipos de cuantizacion | no disponible (pesos en fp32/fp16; el repo incluye safetensors) |
| Idiomas soportados | Mas de 90, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tambien compatible con PyTorch y JAX) |

## Arquitectura y entrenamiento

Whisper large-v3 mantiene la arquitectura encoder-decoder de las versiones large y large-v2. El encoder procesa espectrogramas Mel de 128 bins (frente a 80 en versiones anteriores) sobre ventanas de 30 segundos, y el decoder genera texto autoregresivamente con tokens especiales para tarea, idioma y timestamps. La diferencia estructural respecto a large-v2 se limita al cambio en la entrada Mel y a la incorporacion de un token de idioma para cantonés.

El entrenamiento utilizo 1 millon de horas de audio debilmente etiquetado y 4 millones de horas de audio pseudoetiquetado generado con Whisper large-v2, con 2.0 epocas sobre esta mezcla. No se documenta en la model card el uso de RLHF ni DPO; el modelo se entrena con supervision estandar de secuencias (prediccion de tokens de transcripcion). La model card reporta una reduccion de errores del 10 % al 20 % frente a large-v2 en una amplia variedad de idiomas. El modelo admite estrategias de decodificacion como temperature fallback, condition on previous tokens y umbrales de compresion y log-probabilidad.

## Capacidades

- Transcripcion automatica de voz a texto en el idioma de origen, con deteccion automatica del idioma.
- Traduccion de voz a texto en ingles (tarea `translate`).
- Prediccion de timestamps a nivel de frase y a nivel de palabra mediante `return_timestamps`.
- Manejo de audio de longitud arbitraria mediante segmentacion en ventanas de 30 segundos.
- Procesamiento por lotes de multiples archivos de audio (`batch_size`).
- Estrategias de decodificacion configurables: beam search, temperature fallback, umbrales de compresion y de no-habla.
- Cobertura multilingue amplia (mas de 90 idiomas) con un unico checkpoint.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente ASR/seq2seq de audio.

## Casos de uso

- Transcripcion de reuniones y videoconferencias: el modelo segmenta audio de duracion arbitraria en ventanas de 30 segundos y devuelve texto con timestamps, lo que permite generar actas alineadas temporalmente con el audio original.
- Subtitulado automatico de video: con `return_timestamps` a nivel de palabra se pueden generar subtitulos SRT/VTT sincronizados, util para plataformas de contenido multilingue.
- Traduccion de contenido audiovisual al ingles: la tarea `translate` convierte directamente audio en cualquier idioma soportado a texto en ingles, sin pipeline intermedio de traduccion.
- Atencion al cliente por voz: transcripcion de llamadas grabadas para analisis de calidad, busqueda en historico de conversaciones y generacion de resumentes posteriores.
- Documentacion clinica dictada: transcripcion de notas de voz de profesionales sanitarios en multiples idiomas, con la ventaja de que el modelo funciona zero-shot sin ajuste especifico de dominio.
- Investigacion en linguistica y corpus: generacion de transcripciones a gran escala sobre grabaciones de campo en idiomas de bajos recursos, aprovechando la cobertura de mas de 90 idiomas y la licencia Apache 2.0.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en tiempo casi real mediante despliegue con Transformers o faster-whisper.

## Benchmarks y rendimiento

La model card no incluye tablas numericas de benchmarks (WER por dataset, MMLU, etc.). Solo se indica cualitativamente una reduccion de errores del 10 % al 20 % frente a Whisper large-v2 en una amplia variedad de idiomas.

No se han publicado resultados de benchmarks detallados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3-4 GB para los pesos del modelo (1.543 M de parametros), mas memoria para activaciones y buffers de audio; en la practica se recomienda al menos 6-8 GB para lotes pequenos.
- En fp32: aproximadamente 6-7 GB solo para pesos.
- GPU recomendadas: A100, H100, L40S para produccion de alto throughput; RTX 4090, RTX 3090, RTX A6000 para servidores de un solo nodo.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 y superiores; tambien en GPUs con 8 GB usando fp16 y lotes pequenos.
- Opciones de despliegue: Hugging Face Transformers (`pipeline` de `automatic-speech-recognition`), faster-whisper (CTranslate2), whisper.cpp, vLLM (soporte ASR limitado), TGI con soporte de audio segun version, y el runtime original de OpenAI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nokkela-ai/whisper-large-v3 (esta ficha) | 1.543 M | Ventana de 30 s por segmento | Mas de 90 | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | 1.543 M | Ventana de 30 s por segmento | Mas de 90 | Apache 2.0 | Hugging Face |
| openai/whisper-large-v2 | 1.550 M | Ventana de 30 s por segmento | Mas de 90 | Apache 2.0 | Hugging Face |
| distil-whisper/distil-large-v3 | Aproximadamente 756 M | Ventana de 30 s por segmento | Principalmente ingles | MIT | Hugging Face |

La diferencia principal entre esta copia y el checkpoint original de OpenAI es el mantenedor del repositorio; los pesos y la licencia son los mismos. Frente a large-v2, la mejora documentada es del 10 % al 20 % en reduccion de errores. Distil-large-v3 reduce el tamano a la mitad y acelera la inferencia, a costa de menor cobertura multilingue y menor precision en idiomas distintos del ingles.

## Limitaciones y advertencias

- Riesgo de alucinacion: en segmentos con silencio, ruido o habla no inteligible el modelo puede generar texto inventado; se recomienda usar `no_speech_threshold` y `logprob_threshold` para filtrar.
- Sesgos: el entrenamiento con datos debilmente etiquetados de internet puede infrarrepresentar acentos, dialectos y variedades regionales; el rendimiento es desigual entre idiomas.
- Limitacion de contexto: la ventana de entrada es de 30 segundos; audios mas largos requieren segmentacion externa, lo que puede introducir errores en las fronteras.
- Limitacion de idioma: aunque soporta mas de 90 idiomas, la calidad varia considerablemente; los idiomas con menos datos de entrenamiento presentan tasas de error mas altas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y se indique si se han realizado cambios.
- Caveat de produccion: esta copia (fork) no documenta cambios respecto al original; para produccion conviene verificar la integridad de los pesos y considerar el checkpoint oficial `openai/whisper-large-v3` como referencia.
- El modelo no realiza diarizacion de hablantes ni clasificacion de emociones; requiere componentes adicionales para esas funciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nokkela-ai/whisper-large-v3
- Modelo original: https://huggingface.co/openai/whisper-large-v3
- Articulo: https://huggingface.co/papers/2212.04356 (Robust Speech Recognition via Large-Scale Weak Supervision)
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
- Documentacion de Transformers para ASR: https://huggingface.co/docs/transformers/main_classes/pipelines#transformers.AutomaticSpeechRecognitionPipeline
- faster-whisper (CTranslate2): https://github.com/SYSTRAN/faster-whisper
- whisper.cpp: https://github.com/ggerganov/whisper.cpp
