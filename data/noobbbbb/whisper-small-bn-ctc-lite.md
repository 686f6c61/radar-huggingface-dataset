# Noobbbbb/whisper-small-bn-ctc-lite

## Resumen

`whisper-small-bn-ctc-lite` (v2) es un modelo de reconocimiento automático del habla (ASR) en bengalí (`bn`) derivado de Whisper Small y convertido a una arquitectura encoder + CTC de una sola pasada, sin decodificador autorregresivo ni modelo de lenguaje externo. Lo publica el usuario Noobbbbb bajo licencia Apache 2.0, con pesos en ONNX int8 y PyTorch fp16, y con 46,5 millones de parámetros totales.

El objetivo declarado es el reconocimiento de voz en bengalí en CPU y dispositivos móviles: la variante int8 ONNX ocupa 56 MB y alcanza un RTF de 0,019 en CPU con 4 hilos (unas 51 veces más rápido que tiempo real), frente a RTF de 0,07 a 0,16 de modelos Conformer o FastConformer bengalíes de 115-121 millones de parámetros. Además, es de los pocos modelos comparados que inserta puntuación (`।`, `,`, `?`) en la transcripción.

El interés actual reside en la combinación de tamaño mínimo, latencia muy baja y salida puntuada, con una penalización de precisión de entre 7 y 10 puntos de WER frente a los Conformer más grandes. El modelo se entrenó sobre el conjunto `Sanjidh090/Lipi-Ghor-bn-882-SSTT` y se publica en dos revisiones (v1 y v2), con la v2 como versión principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer + cabeza CTC (derivada de Whisper Small, sin decodificador autorregresivo) |
| Parametros totales | 46,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la inferencia admite audio de cualquier duración según la model card) |
| Tipos de cuantizacion | int8 ONNX y fp16 PyTorch (también se reporta una evaluación en fp32 de la versión base) |
| Idiomas soportados | Bengalí (`bn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (int8), PyTorch/safetensors (fp16) |
| Tamaño del repositorio | 0,4 GB |
| Pipeline | automatic-speech-recognition |
| Modelo base | Noobbbbb/whisper-small-bn-ctc |
| Dataset de entrenamiento | Sanjidh090/Lipi-Ghor-bn-882-SSTT |
| Métricas evaluadas | WER, CER |

## Arquitectura y entrenamiento

El modelo parte de Whisper Small y sustituye la decodificación secuencial del decodificador por una cabeza CTC sobre las representaciones del encoder. La inferencia es, por tanto, una única pasada sobre el audio, sin búsqueda en haz ni modelo de lenguaje externo, lo que explica el RTF tan bajo (0,019 en int8 sobre CPU con 4 hilos y 0,028 en fp16). El modelo declara 46,5 M de parámetros, muy por debajo de los 74 M de la v1 y de los 115-121 M de los Conformer bengalíes con los que se compara.

El entrenamiento se realizó sobre el corpus `Sanjidh090/Lipi-Ghor-bn-882-SSTT`. La model card no detalla el número de tokens, horas de audio, composición del dataset ni si se aplicaron etapas de RLHF, DPO o ajuste fino supervisado adicional; esa información no está disponible. Sí se documenta una innovación práctica: el modelo emite puntuación nativa (`।`, `,`, `?`) en la transcripción, algo que ninguno de los modelos comparados hace, con F1 declarado de 0,83 en `।` y 0,29 en `,` sobre FLEURS (fp16 y int8), y 0,66 en `।` y 0,39 en `?` sobre 15 grabaciones de Lipi-Ghor retenidas fuera del entrenamiento.

## Capacidades

- Reconocimiento automático del habla en bengalí con transcripción de audio de longitud arbitraria.
- Segmentación temporal a nivel de palabra mediante el método `transcribe_words`, que devuelve inicio y fin de cada palabra.
- Inserción de puntuación bengalí: punto de pleno derecho (`।`), coma (`,`) y signo de interrogación (`?`).
- Inferencia en una sola pasada sin modelo de lenguaje, lo que reduce latencia y requisitos de memoria.
- Ejecución en CPU y dispositivos móviles mediante ONNX Runtime int8.
- Ejecución en GPU o CPU con PyTorch fp16.
- No soporta: tool calling, capacidades de agente, razonamiento multi-paso, visión, audio aparte del ASR ni multimodalidad.
- No es multilingüe: únicamente bengalí.

## Casos de uso

- Subtitulado en tiempo real en dispositivos de baja potencia: con RTF de 0,019 en int8 sobre CPU de 4 hilos, el modelo puede transcribir audio en directo en un portátil o un móvil sin GPU, manteniendo un margen amplio frente al tiempo real.
- Transcripción de llamadas de atención al cliente en bengalí: la salida puntuada (`।`, `,`, `?`) reduce el postprocesado necesario para generar actas o resúmenes legibles de conversaciones telefónicas.
- Aplicaciones móviles de dictado o notas de voz sin conexión: el archivo int8 de 56 MB cabe en el paquete de una aplicación Android o iOS y no requiere conexión a un servicio en la nube.
- Indexación y búsqueda de contenido en audio bengalí: el método de marcas temporales por palabra permite alinear transcripciones con la pista de audio para construir índices navegables o resaltar fragmentos concretos.
- Asistentes de voz embebidos en hardware de bajo coste (Raspberry Pi, mini-PC, televisores): el consumo de 922 MB de RAM pico en int8 lo hace viable en equipos sin GPU.
- Procesado por lotes de archivos de audio en servidores CPU: el bajo RTF permite transcribir horas de grabación en minutos en infraestructura convencional, útil para archivos periodísticos, educativos o de salud.
- Evaluación y prototipado de ASR bengalí en investigación: el modelo sirve como línea base ligera frente a Conformer de 115-121 M de parámetros, con una diferencia conocida de 7 a 10 puntos de WER.
- Transcripción de vídeo de YouTube en bengalí (validado por el autor en un vídeo de 2 min 17 s con WER 0,328 en int8 y 2,7 s de cómputo).

## Benchmarks y rendimiento

Comparativa publicada por el autor sobre 200 clips de FLEURS `bn_in` (44 minutos) y 200 clips de Common Voice 19 (22 minutos), en CPU Kaggle con 4 hilos, sin modelo de lenguaje. El autor advierte que los números de Common Voice están sesgados al alza porque 212 frases de ese conjunto aparecen en los clips de entrenamiento, frente a 0 de FLEURS; recomienda confiar en FLEURS.

| Modelo | Params (M) | Archivo (MB) | RTF (FLEURS) | RAM pico (MB) | WER FLEURS | CER FLEURS | WER CV | CER CV | Puntuación |
|---|---|---|---|---|---|---|---|---|---|
| Este modelo v2 int8 | 46,5 | 56 | 0,019 | 922 | 0,269 | 0,083 | 0,208 | 0,047 | sí |
| Este modelo v2 fp16 | 46,5 | 93 | 0,028 | 1000 | 0,256 | 0,079 | 0,195 | 0,045 | sí |
| hishab/titu_stt_bn_fastconformer | 115,6 | 463 | 0,070 | 2197 | 0,322 | 0,109 | 0,320 | 0,122 | no |
| Sanjidh090/moonshine-base-bn (greedy) | 61,2 | 245 | 0,071 | 1245 | 0,348 | 0,142 | 0,480 | 0,230 | no |
| kazalbrur/Bangla-asr-fastconformer-116m-dialects | 115,6 | 463 | 0,073 | 2173 | 0,247 | 0,082 | 0,259 | 0,080 | no |
| Sanjidh090/moonshine-base-bn (5 beams) | 61,2 | 245 | 0,141 | 1438 | 0,344 | 0,137 | 0,463 | 0,223 | no |
| Este modelo v1 int8 | 74,0 | 78 | 0,143 | 1243 | 0,385 | 0,114 | 0,361 | 0,096 | no |
| hishab/titu_stt_bn_conformer_large | 121,5 | 487 | 0,149 | 2519 | 0,179 | 0,055 | 0,108 | 0,020 | no |
| kazalbrur/bangla-asr-conformer-120m-dialects | 121,5 | 487 | 0,155 | 2383 | 0,185 | 0,055 | 0,110 | 0,024 | no |
| Este modelo v1 fp16 | 74,0 | 148 | 0,164 | 1374 | 0,350 | 0,105 | 0,306 | 0,076 | no |

Prueba adicional sobre un vídeo de YouTube de 2 min 17 s publicado el 22/12/2026 (fuera de cualquier conjunto de entrenamiento), dividido en 12 fragmentos iguales:

| Modelo | WER | CER | Segundos | RTF | F1 `।` | F1 `,` | F1 `?` |
|---|---|---|---|---|---|---|---|
| Este modelo v2 int8 | 0,328 | 0,112 | 2,7 | 0,020 | 0,76 | 0,42 | 0,75 |
| Este modelo v2 fp16 | 0,287 | 0,102 | 3,7 | 0,027 | 0,76 | 0,54 | 0,75 |
| kazalbrur Conformer | 0,189 | 0,064 | 19,8 | 0,145 | 0 | 0 | 0 |
| kazalbrur FastConformer | 0,247 | 0,093 | 10,2 | 0,074 | 0 | 0 | 0 |
| hishab Conformer | 0,294 | 0,102 | 20,2 | 0,148 | 0 | 0 | 0 |
| hishab FastConformer | 0,294 | 0,171 | 9,4 | 0,069 | 0 | 0 | 0 |
| Moonshine-Base-BN greedy | 0,372 | 0,173 | 24,7 | 0,180 | 0 | 0 | 0 |
| Moonshine-Base-BN 5 beams | 0,409 | 0,210 | 26,5 | 0,194 | 0 | 0 | 0 |
| Este modelo v1 int8 | 0,534 | 0,199 | 23,1 | 0,169 | 0 | 0 | 0 |
| Este modelo v1 fp16 | 0,470 | 0,172 | 25,5 | 0,186 | 0 | 0 | 0 |

Puntuación (F1 con la marca en la misma posición tras la misma palabra que la referencia):

| Test | `।` | `,` | `?` |
|---|---|---|---|
| FLEURS fp16 / int8 | 0,83 / 0,83 | 0,29 / 0,28 | solo 1 caso en el test |
| Common Voice fp16 / int8 | 0,96 / 0,95 | 0,41 / 0,37 | ninguno en el test |
| Lipi-Ghor, 15 grabaciones fuera de entrenamiento, fp32 | 0,66 | muy pocos casos | 0,39 |

WER sobre esas 15 grabaciones de Lipi-Ghor (habla natural y larga): 0,438. El autor advierte de que con 200 clips por conjunto, diferencias de 2 a 3 puntos son ruido, y de que un solo vídeo es un ejemplo y no un benchmark.

## Requisitos de hardware

- VRAM/RAM para inferencia: 922 MB de RAM pico con int8 ONNX y 1000 MB con fp16 PyTorch (medido en CPU).
- Tamaño en disco: 56 MB (int8 ONNX) y 93 MB (fp16 PyTorch); el repositorio completo ocupa 0,4 GB.
- GPU recomendadas: no se especifican en la model card. La variante fp16 PyTorch admite CPU o GPU; la int8 ONNX está pensada para CPU.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), aunque el caso de uso principal es CPU y móvil.
- Despliegue: ONNX Runtime (variante int8, sin necesidad de PyTorch), PyTorch + Transformers + safetensors (variante fp16). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo CTC de este tipo.
- Latencia y throughput: RTF de 0,019 en int8 y 0,028 en fp16 sobre CPU con 4 hilos, es decir, aproximadamente 51x y 36x más rápido que tiempo real. En el vídeo de prueba de 2 min 17 s, 2,7 s (int8) y 3,7 s (fp16) de cómputo total.
- Requisitos de software: `onnxruntime`, `numpy`, `transformers`, `librosa`, `huggingface_hub` para la ruta ONNX; `torch`, `transformers`, `safetensors`, `librosa`, `huggingface_hub` para la ruta PyTorch.

## Comparativa con modelos similares

| Modelo | Params (M) | Tamaño | RTF (FLEURS) | WER FLEURS | WER CV | Puntuación | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| whisper-small-bn-ctc-lite v2 int8 | 46,5 | 56 MB | 0,019 | 0,269 | 0,208 | Sí | Apache 2.0 | Hugging Face |
| hishab/titu_stt_bn_conformer_large | 121,5 | 487 MB | 0,149 | 0,179 | 0,108 | No | No disponible | Hugging Face |
| kazalbrur/Bangla-asr-fastconformer-116m-dialects | 115,6 | 463 MB | 0,073 | 0,247 | 0,259 | No | No disponible | Hugging Face |
| Sanjidh090/moonshine-base-bn | 61,2 | 245 MB | 0,071–0,141 | 0,344–0,348 | 0,463–0,480 | No | No disponible | Hugging Face |

Resumen de la comparación según el propio autor: los dos Conformer bengalíes cometen entre 7 y 10 puntos de WER menos que la v2 en FLEURS y Common Voice, por lo que son la mejor opción cuando el tamaño y la velocidad no son críticos. Frente a la v1 int8 del mismo autor, la v2 int8 es 7 veces más rápida y reduce el WER entre 12 y 15 puntos. Frente al FastConformer de kazalbrur, la v2 fp16 queda 1 punto por detrás en FLEURS; frente al FastConformer de hishab, 7 puntos por delante; y frente a Moonshine-Base-BN, 9 puntos por delante. La licencia de los modelos comparados no figura en la información disponible.

## Limitaciones y advertencias

- Precisión inferior a los Conformer bengalíes grandes: entre 7 y 10 puntos de WER por encima en FLEURS y Common Voice; en el vídeo de YouTube de prueba, 0,328 de WER (int8) frente a 0,189 del Conformer de kazalbrur.
- Sesgo de evaluación en Common Voice: 212 frases de ese conjunto aparecen en los clips de entrenamiento (5 como la misma grabación), por lo que sus métricas están infladas; el autor recomienda usar FLEURS como referencia.
- Rendimiento en habla natural y larga: WER de 0,438 sobre 15 grabaciones retenidas de Lipi-Ghor, notablemente peor que en FLEURS.
- Puntuación de coma poco fiable: F1 de 0,29 en `,` sobre FLEURS y 0,42-0,54 en el vídeo de prueba; el signo `?` apenas está representado en los conjuntos de evaluación.
- Monolingüe: solo bengalí (`bn`); no hay soporte para otros idiomas ni para mezcla de idiomas.
- Sin modelo de lenguaje: no hay corrección contextual ni de nombres propios más allá de lo que aprenda la cabeza CTC, lo que puede aumentar errores en dominios especializados.
- Sesgos conocidos: la model card no documenta análisis de sesgos por dialecto, género o acento; el entrenamiento con un único dataset (Lipi-Ghor) puede limitar la generalización a otras variedades del bengalí.
- Riesgo de alucinación: no se documenta; en ASR CTC sin LM el riesgo típico es de omisiones o repeticiones más que de contenido inventado, pero no hay datos publicados.
- Muy pocas descargas y likes en el momento de la ficha (0 descargas, 0 likes), por lo que no hay validación independiente de la comunidad.
- Evaluaciones con muestras pequeñas (200 clips por conjunto, 15 grabaciones, un vídeo): el autor advierte de que diferencias de 2 a 3 puntos de WER son ruido.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento (Lipi-Ghor) y de los datasets usados en la evaluación (FLEURS, Common Voice), cuyas licencias no se detallan en la información disponible.
- Requiere descargar los scripts de inferencia (`onnx_inference.py`, `ctc_inference.py`) desde el propio repositorio, ya que no se distribuyen como paquete instalable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc-lite
- Modelo base: https://huggingface.co/Noobbbbb/whisper-small-bn-ctc
- Dataset de entrenamiento: https://huggingface.co/datasets/Sanjidh090/Lipi-Ghor-bn-882-SSTT
- Modelo comparable hishab/titu_stt_bn_fastconformer: https://huggingface.co/hishab/titu_stt_bn_fastconformer
- Modelo comparable hishab/titu_stt_bn_conformer_large: https://huggingface.co/hishab/titu_stt_bn_conformer_large
- Modelo comparable kazalbrur/Bangla-asr-fastconformer-116m-dialects: https://huggingface.co/kazalbrur/Bangla-asr-fastconformer-116m-dialects
- Modelo comparable kazalbrur/bangla-asr-conformer-120m-dialects: https://huggingface.co/kazalbrur/bangla-asr-conformer-120m-dialects
- Modelo comparable Sanjidh090/moonshine-base-bn: https://huggingface.co/Sanjidh090/moonshine-base-bn
- Vídeo de prueba en YouTube: https://www.youtube.com/watch?v=2-cYwU2DdeE
- Referencias arXiv citadas en los tags (sin título disponible): arxiv:2602.23070, arxiv:2305.09688, arxiv:2212.04356, arxiv:2205.12446
