# raymondchins/rumble-2-flash-coreml-ane

## Resumen

Rumble 2 Flash Core ML ANE es una conversión del modelo de reconocimiento automático del habla (ASR) Rumble 2 Flash de Reson8 a formato Core ML, optimizada para ejecutarse en el Apple Neural Engine (ANE) de los Mac con Apple Silicon. La conversión corre a cargo de raymondchins y está pensada para su uso dentro de Speakey, una aplicación de dictado para macOS que descarga el paquete cuando el usuario selecciona este modelo. El modelo original está construido sobre Qwen3-ASR 0.6B, de Alibaba Cloud (equipo Qwen), y los pesos no han sido reentrenados durante la conversión.

El modelo resuelve transcripción de voz en local, sin envío de audio a servidores externos, cubriendo 45 idiomas, entre ellos español, catalán, euskera e inglés. La relevancia práctica está en el despliegue on-device en macOS 15 o superior con una huella de 801 MB y una arquitectura de decodificador dividida en piezas que encajan en el ANE. Los datos publicados muestran una tasa de error de palabras (WER) en FLEURS del 5,50 % en indonesio y del 5,24 % en inglés sobre un M5 Max, comparable o mejor que Qwen3-ASR 0.6B en esos dos idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + decoder transformer de 14 capas (dos bloques de 7 capas) con KV cache como estado Core ML; base Qwen3-ASR 0.6B |
| Parametros totales | 0.6B en el modelo base (no disponible el desglose exacto del paquete Core ML) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | Ventana de audio de 8 segundos por llamada al encoder; longitud de contexto de texto no disponible |
| Tipos de cuantizacion | Encoder fp16; decoder y embeddings int8 (embeddings con una escala por fila); LM head dividida en tres partes |
| Idiomas soportados | 45: af, ar, bn, bs, ca, ceb, cs, da, de, el, en, es, eu, fa, fi, fil, fr, hi, hr, hu, id, is, it, ja, ko, lt, lv, mk, ms, mt, nb, nl, pl, pt, ro, ru, sq, sr, sv, th, tr, uk, vi, yue, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`encoder.mlmodelc`, `decoder-ane-a.mlmodelc`, `decoder-ane-b.mlmodelc`) + `embeddings.i8` y `embeddings.scale` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-ASR 0.6B: un encoder de audio seguido de un decoder de texto de 14 capas con vocabulario de 99.630 tokens y dimensión de embedding de 1024. En la conversión a Core ML, el encoder se exporta en fp16 y procesa una ventana de 8 segundos de audio por invocación. El decoder se divide en dos ficheros de 7 capas cada uno (`decoder-ane-a` con las capas 0-6 y `decoder-ane-b` con las capas 7-13 más la LM head dividida en tres partes), ambos con pesos int8, KV cache gestionada como estado de Core ML y embeddings de tokens en int8 con una escala por fila.

No se ha realizado ningún reentrenamiento durante la conversión: los pesos son los del modelo original Reson8/Rumble-2-Flash, según indica la model card. No se dispone en la información proporcionada de detalles sobre los datos de entrenamiento, el número de tokens vistos, la composición del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en 45 idiomas, incluyendo español, catalán, euskera, inglés, indonesio, chino mandarín y cantonés.
- Transcripción on-device completamente local en macOS 15 o superior, sin conexión a servicios externos.
- Procesamiento por ventanas de 8 segundos en el encoder, con decodificación incremental mediante KV cache.
- Integración con la aplicación Speakey para dictado en Mac.
- Soporte de prompts y tokens de idioma mediante `speakey.json` (ids de prompt y de idioma).
- No se documentan capacidades de visión, tool calling, agentes, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Dictado de voz en macOS: la aplicación Speakey carga los ficheros `encoder.mlmodelc`, `decoder-ane-a`, `decoder-ane-b` y los embeddings para transcribir dictado en tiempo real sobre el ANE, sin conexión y con una ventana de 8 segundos por fragmento de audio.
- Transcripción de reuniones y notas de voz en local: el modelo puede procesar grabaciones en español, catalán o inglés sin enviar el audio a la nube, lo que resulta adecuado para entornos con requisitos de privacidad o sin conectividad.
- Subtitulado de contenido de vídeo en Mac: al soportar 45 idiomas con la misma licencia Apache 2.0, se puede integrar en un pipeline de generación de subtítulos por lotes ejecutado en Apple Silicon, usando la ventana de 8 segundos para segmentar el audio.
- Atención al cliente con transcripción local: en aplicaciones de call center o soporte que deban operar con datos sensibles, el modelo permite transcribir llamadas en el propio dispositivo antes de pasar el texto a un sistema posterior.
- Aplicaciones de accesibilidad: un Mac puede transcribir voz a texto en tiempo real para personas con dificultades de escritura, aprovechando la aceleración en el Neural Engine y la ausencia de dependencias de red.
- Automatización de flujos de captura de voz en macOS: mediante el layout documentado en el repositorio de referencia `raymondchins/qwen3-asr-0.6b-coreml-ane`, se puede invocar el modelo desde código Swift o Python con Core ML para pilotos de transcripción en herramientas internas.
- Investigación en ASR multilingüe on-device: el paquete permite medir WER en FLEURS sobre hardware Apple Silicon con un modelo de 0.6B cuantizado en int8, como punto de partida para comparativas reproducibles.

## Benchmarks y rendimiento

| Idioma | Clips (FLEURS) | Rumble 2 Flash | Qwen3-ASR 0.6B |
|---|---|---|---|
| Indonesio | 157 | 5.50 % WER | 8.50 % WER |
| Inglés | 150 | 5.24 % WER | 5.02 % WER |

Los datos proceden de la model card del autor y se midieron con el motor de Speakey sobre un M5 Max. No se han publicado resultados de benchmarks para el resto de idiomas en la información disponible. Los propios autores advierten de que el modelo comete más errores cuando una misma frase mezcla idiomas.

## Requisitos de hardware

- Tamaño de descarga del paquete: 801 MB (`encoder.mlmodelc` 373 MB, `decoder-ane-a` 111 MB, `decoder-ane-b` 213 MB, embeddings 102 MB, vocabulario y auxiliares 2 MB). No se proporciona una cifra de VRAM o memoria unificada durante la inferencia.
- Hardware objetivo: Mac con Apple Silicon (M1 o superior según la arquitectura del ANE); el autor indica explícitamente que no se ha probado en un M1 y que Speakey no lo ofrece en esos chips porque un decoder Qwen3-ASR con el mismo layout no carga en ellos. La medición de referencia se hizo en un M5 Max.
- Sistema operativo: macOS 15 o superior.
- Aceleración: Apple Neural Engine (Core ML); no se documentan rutas de despliegue para GPU NVIDIA ni CUDA, ni opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput: no se han publicado cifras concretas de latencia o throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (FLEURS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble 2 Flash Core ML ANE | 0.6B (base Qwen3-ASR 0.6B) | Ventana de audio de 8 s | 5.50 % indonesio / 5.24 % inglés | Apache 2.0 | Hugging Face, Core ML para ANE |
| Qwen3-ASR 0.6B | 0.6B | Ventana de audio de 8 s (layout similar) | 8.50 % indonesio / 5.02 % inglés | Apache 2.0 | Referencia `raymondchins/qwen3-asr-0.6b-coreml-ane` |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo comete más errores cuando una misma frase mezcla idiomas, según advierte la model card.
- No se ha probado en chips M1; Speakey no ofrece el modelo en esos equipos porque un decoder Qwen3-ASR con el mismo layout no carga, lo que sugiere una compatibilidad restringida a generaciones más recientes de Apple Silicon.
- Requiere macOS 15 o superior y está empaquetado exclusivamente para Core ML y el Apple Neural Engine; no es utilizable en Windows, Linux o GPU NVIDIA sin una conversión adicional no documentada.
- El decoder y los embeddings están cuantizados a int8 (con escalas por fila en los embeddings), lo que puede introducir pérdida de precisión frente a la versión fp16 o de mayor precisión del modelo original.
- El modelo base lleva copyright de Reson8 y se basa en Qwen3-ASR 0.6B de Alibaba Cloud; la licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de `LICENSE` y `NOTICE`.
- No hay datos publicados sobre sesgos por idioma, alucinación de transcripciones o rendimiento en contextos ruidosos; la única evaluación disponible es la WER en FLEURS para indonesio e inglés.
- Los ficheros del paquete incluyen `encoder.mlmodelc` con ventana fija de 8 segundos por llamada, por lo que audios más largos requieren segmentación externa y pueden producir cortes de palabras en los bordes.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/raymondchins/rumble-2-flash-coreml-ane
- Modelo base: https://huggingface.co/Reson8/Rumble-2-Flash
- Referencia de layout y ejecución: https://huggingface.co/raymondchins/qwen3-asr-0.6b-coreml-ane
- Aplicación Speakey: https://speakey.dev
