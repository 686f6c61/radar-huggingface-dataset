# wq2012/ge2e-kws-en-base

## Resumen

GE2E-KWS English Base es un modelo compacto de detección de palabras clave (keyword spotting o wake-word) con capacidad zero-shot, desarrollado por wq2012. A diferencia de los detectores tradicionales, que requieren reentrenamiento para cada nueva palabra de activación, este modelo permite "enrolar" cualquier palabra o frase a partir de unas pocas muestras de audio o mediante TTS, y luego detectarla en un flujo de audio continuo.

Está implementado como un Conformer en streaming de ~1,54 millones de parámetros (1,60 MB en INT8), entrenado en JAX/Flax y exportado a ONNX y TFLite sin dependencias de JAX en inferencia. Su reducido tamaño y su coste computacional (RTF de 0,0085 en un solo hilo de CPU) lo hacen apto para dispositivos con recursos muy limitados, como microcontroladores o móviles.

Su relevancia actual radica en que resuelve el problema de personalización de wake-words sin reentrenamiento, con paridad verificada entre inferencia offline y en streaming (diferencia máxima de similitud coseno de 4,47e-08) y resultados zero-shot publicados sobre Speech Commands v2 y MSWC. Es un proyecto de código abierto con licencia Apache-2.0, aunque no es un producto oficialmente soportado por Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer en streaming (stateful) |
| Parametros totales | 1.537.153 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 1,0 s en evaluación en streaming) |
| Tipos de cuantizacion | INT8 (ONNX y TFLite) |
| Idiomas soportados | en (inglés); evaluación multilingüe adicional en 9 idiomas MSWC |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (utterance y stateful streaming) y TFLite |

## Arquitectura y entrenamiento

El modelo es un Conformer en streaming con estado, diseñado para procesar audio de forma incremental. Se entrenó en JAX/Flax y se exportó a ONNX dinámico sin JAX y a TFLite mediante la librería `ge2e-kws`. El modelo usa un esquema de enrolment GE2E: a partir de N=4 muestras de audio (o muestras sintéticas generadas con TTS como Kokoro-82M, Piper-VITS, KittenTTS o Gemini TTS) se construye un perfil de la palabra clave, que luego se compara contra el flujo de audio para detectar activaciones.

El entrenamiento se apoya en la línea de trabajos del autor sobre KWS sintético y aumentación: Synth4Kws, uso de datos TTS para KWS eficiente, entrenamiento adversarial para reducir sobreajuste a TTS (GraphemeAug, LLM-Synth4KWS). La evaluación zero-shot excluyó explícitamente las 35 palabras de Speech Commands v0.02 y las palabras de test de MSWC del conjunto de entrenamiento. No se detalla en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento.

## Capacidades

- Detección de palabras clave y wake-words en audio en streaming.
- Enrolamiento zero-shot de nuevas palabras o frases a partir de unas pocas muestras de audio (N=4 en los benchmarks).
- Enrolamiento por texto mediante TTS (Kokoro, Piper-VITS, KittenTTS, Gemini TTS con clave de API del usuario).
- Inferencia en streaming con estado, con paridad verificada frente a la inferencia offline (|Δcos| máximo de 4,47e-08).
- Evaluación multilingüe zero-shot en 9 idiomas de MSWC (en, zh-CN, es, de, fr, it, pt, ru, ar), aunque el modelo está etiquetado para inglés.
- Ejecución en CPU de un solo hilo con RTF de 0,0085.
- No dispone de generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un modelo de audio para KWS.

## Casos de uso

- Wake-word en dispositivos embebidos: integrar el modelo en un microcontrolador o altavoz inteligente para detectar una frase de activación personalizada sin reentrenar, gracias a sus 1,60 MB en INT8 y su RTF de 0,0085 en CPU.
- Asistentes de voz personalizables: permitir que cada usuario elija su propia palabra de activación mediante enrolamiento por texto con TTS, sin necesidad de grabar muestras.
- Detección de comandos en aplicaciones móviles: usar la exportación TFLite (2,04 MB INT8) para ejecutar KWS en Android o iOS con latencia mínima.
- Filtrado de audio en pipelines de transcripción: preprocesar flujos de audio para activar la transcripción solo cuando se detecta una palabra clave, reduciendo coste de ASR.
- Vigilancia de palabras clave en grabaciones largas: procesar audio en streaming con una ventana de 1,0 s para localizar eventos concretos en archivos extensos.
- Investigación en KWS zero-shot: emplear el modelo como base reproducible (Apache-2.0) para comparar métodos de enrolamiento o aumentación de datos.
- Sistemas de accesibilidad: activar funciones por voz con palabras personalizadas para usuarios con movilidad reducida, sin dependencia de la nube.

## Benchmarks y rendimiento

Evaluación zero-shot con INT8 ONNX (DET-Curve, menor es mejor; N_enroll = 4, 3 ensayos):

| Benchmark | Metrica | Valor |
|---|---|---|
| Speech Commands v2 (35 palabras no vistas) | DET-AUC / EER | 2,66 % / 7,82 % |
| Speech Commands v2 grupos confundibles | c-AUC / c-EER | 10,48 % / 16,32 % |
| GraphemeAug (negativos adversarios) | c-AUC | 7,57 % |
| LibriPhrase Easy / Hard (135k pares cada uno) | DET-AUC | 11,55 % / 32,32 % |
| MSWC inglés (palabras no vistas) | EER zero-shot | 5,28 % |
| Stream continuo (LibriSpeech + MUSAN, ventana 1,0 s) | FRR @ 1,0 FA/h | 48,40 % |

Evaluación zero-shot estricta en 9 idiomas MSWC:

| Idioma | EER zero-shot | DET-AUC |
|---|---|---|
| en | 5,28 % | 1,24 % |
| zh-CN | 12,75 % | 6,04 % |
| es | 10,12 % | 3,78 % |
| de | 4,92 % | 1,03 % |
| fr | 7,38 % | 2,29 % |
| it | 5,91 % | 1,42 % |
| pt | 4,45 % | 0,88 % |
| ru | 5,47 % | 1,41 % |
| ar | 8,18 % | 2,81 % |
| Macro media (9 idiomas) | 7,16 % | — |

No se han publicado comparativas directas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está pensado para CPU (1,60 MB en INT8 ONNX, 2,04 MB en TFLite INT8).
- GPU recomendadas: no disponibles; no se requieren GPU para inferencia.
- Cabe en cualquier dispositivo: microcontroladores, Raspberry Pi, móviles; no necesita GPU consumer.
- Opciones de despliegue: ONNX Runtime (modelo utterance o stateful streaming), TFLite, y la librería `ge2e-kws` (`pip install ge2e-kws`) con `GE2EKWSRuntime`.
- Latencia y throughput: RTF de 0,0085 en CPU de un solo hilo (12,74 ms por clip de 1,5 s).
- Paridad offline vs. streaming: diferencia máxima |Δcos| de 4,47e-08.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (por ejemplo, otros detectores zero-shot como los basados en embeddings de audio o modelos KWS clásicos) que permitan una comparativa cuantitativa rigurosa. Los únicos puntos de referencia son los benchmarks propios listados arriba.

## Limitaciones y advertencias

- El modelo está etiquetado únicamente para inglés; el rendimiento en otros idiomas es inferior (peor EER en zh-CN con 12,75 % y es con 10,12 %).
- En stream continuo con ruido (LibriSpeech + MUSAN) la tasa de falsos rechazos es alta: 48,40 % con 1,0 FA/h.
- El rendimiento degrada en pares difíciles (LibriPhrase Hard DET-AUC de 32,32 %) y en grupos de palabras confundibles (c-EER de 16,32 %).
- El enrolamiento por texto depende de backends TTS externos (Kokoro, Piper-VITS, KittenTTS, Gemini TTS con clave de API del usuario); la calidad de la síntesis afecta a la detección.
- Es un proyecto no soportado oficialmente por Google; el mantenimiento depende del autor.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones de los backends TTS y de los datasets de evaluación.
- No es un modelo de propósito general: no genera texto ni realiza tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/ge2e-kws-en-base
- Librería `ge2e-kws`: https://pypi.org/project/ge2e-kws/
- GE2E-KWS (IEEE SLT 2024): https://arxiv.org/abs/2410.16647
- Synth4Kws: https://arxiv.org/abs/2407.16840
- Utilizing TTS Synthesized Data for Efficient KWS: https://arxiv.org/abs/2407.18879
- Adversarial Training of KWS to Minimize TTS Overfitting: https://arxiv.org/abs/2408.10463
- GraphemeAug (Interspeech 2025): https://arxiv.org/abs/2505.14814
- LLM-Synth4KWS (Interspeech 2025): https://arxiv.org/abs/2505.22995
