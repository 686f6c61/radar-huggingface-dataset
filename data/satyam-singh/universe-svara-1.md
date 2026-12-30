# Satyam-Singh/UniVerse-Svara-1

## Resumen

UniVerse Svara-1 es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por Satyam-Singh, orientado a la transcripción totalmente en dispositivo (on-device) sobre CPU y sin necesidad de GPU ni servidor. Se trata de un modelo transducer con arquitectura Zipformer de 65 millones de parámetros, derivado del modelo base SpeedAudio/SpeedASR-v1-65M y distribuido en formato ONNX a través de la librería sherpa-onnx.

El modelo se publica en dos variantes cuantizadas: una de 4 bits con un tamaño de descarga de 46 MB y otra de 8 bits de 71 MB. Según los datos declarados por el autor, la variante de 8 bits obtiene un WER medio del 6,49 % (93,5 % de precisión) y la de 4 bits un WER medio del 6,83 % (93,2 % de precisión) sobre los siete conjuntos públicos en inglés del Open ASR Leaderboard.

Su relevancia actual radica en la combinación de tamaño reducido, privacidad por diseño (el audio se decodifica localmente) y velocidad de inferencia: el autor declara procesar 10 segundos de audio en aproximadamente 0,2 segundos en una CPU de escritorio. Además, genera texto con puntuación, mayúsculas y dígitos formateados directamente, sin una pasada posterior de limpieza.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer transducer (ONNX) |
| Parámetros totales | 65 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 4 bits (46 MB) y 8 bits (71 MB) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (compatible con sherpa-onnx) |

## Arquitectura y entrenamiento

UniVerse Svara-1 emplea una arquitectura transducer con codificador Zipformer, empaquetada como grafo ONNX y ejecutable mediante la librería sherpa-onnx. El modelo parte del modelo base SpeedAudio/SpeedASR-v1-65M, del que hereda la arquitectura de 65 millones de parámetros, y se distribuye en dos builds cuantizados de 4 y 8 bits con tamaños de descarga de 46 MB y 71 MB respectivamente.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineamiento como RLHF o DPO. El autor indica que el modelo produce de forma nativa texto con puntuación, mayúsculas verdaderas y dígitos formateados, y que la decodificación se realiza con haz (beam) de tamaño 4 en las mediciones de velocidad publicadas. Tampoco se especifica si se empleó decodificación especulativa u otras optimizaciones de inferencia.

## Capacidades

- Transcripción de voz a texto en inglés con salida puntuada, con mayúsculas y con dígitos formateados.
- Ejecución completamente local sobre CPU mediante ONNX y sherpa-onnx, sin GPU ni servidor.
- Despliegue en navegador mediante compilación WASM, en Python, en C++ y en móviles a través de sherpa-onnx.
- Reconocimiento de comandos de voz en entornos ruidosos: el autor declara un 81,9 % de precisión con la variante de 46 MB.
- Soporte de palabras personalizadas (custom words) para vocabulario específico del dominio.
- Dos variantes de cuantización para ajustar el equilibrio entre tamaño y precisión (4 bits frente a 8 bits).
- No dispone de capacidades de razonamiento, generación de código, visión, audio generativo, tool calling ni agentes; es exclusivamente un modelo ASR.

## Casos de uso

- Dictado en navegador: la variante de 46 MB puede ejecutarse como build WASM sin backend, funcionando sin conexión tras la primera carga, lo que permite integrar dictado en aplicaciones web con privacidad total.
- Notas de reuniones y clases: la transcripción se realiza localmente en el portátil, de modo que el audio no sale del dispositivo, adecuado para escenarios con confidencialidad estricta.
- Comandos de voz: con un 81,9 % de precisión declarada en comandos ruidosos y soporte de palabras personalizadas, es viable para control por voz en aplicaciones de escritorio o embebidas.
- Accesibilidad y subtítulos en directo: la velocidad declarada (10 s de audio en ~0,2 s en CPU de escritorio) permite subtitulado casi en tiempo real sobre hardware convencional sin GPU.
- Dispositivos edge y embebidos: el consumo de memoria declarado (191 MB con la variante de 46 MB y 199 MB con la de 71 MB) y el formato ONNX permiten desplegarlo en dispositivos con recursos limitados.
- Aplicaciones sensibles en salud, legal y finanzas: al no requerir un procesador de terceros ni subida a la nube, encaja en flujos donde el audio no puede abandonar la infraestructura propia.
- Transcripción por lotes en CPU: la velocidad declarada hace que el procesamiento de grandes volúmenes de audio en CPU resulte práctico sin coste de GPU.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados) sobre la media de los siete conjuntos públicos en inglés del Open ASR Leaderboard (VoxPopuli-AA-Cleaned, SPGISpeech, Voice Arena Monsoon, Earnings22-Cleaned-AA, GigaSpeech-Cleaned, AMI-Cleaned y URGENT 2024):

| Modelo | Tamaño | Precisión | WER | 10 s audio, 1 hilo | 3 hilos | Memoria |
|---|---|---|---|---|---|---|
| Svara-1 46 MB (4 bits) | 46 MB | 93,2 % | 6,83 % | 0,40 s | 0,22 s | 191 MB |
| Svara-1 71 MB (8 bits) | 71 MB | 93,5 % | 6,49 % | 0,25 s | 0,19 s | 199 MB |
| Whisper large-v3 | ~3,1 GB | 92,2 % | 7,8 % | No disponible | No disponible | No disponible |

Resultados adicionales declarados por el autor:

- WER por conjunto con la variante de 71 MB: VoxPopuli-AA-Cleaned 3,55 % y SPGISpeech 3,56 %.
- Precisión en comandos de voz ruidosos con la variante de 46 MB: 81,9 %.
- Condiciones de medición de velocidad: AMD Ryzen 5 7600X, sherpa-onnx 2.0.4, beam 4.

## Requisitos de hardware

- Inferencia exclusivamente en CPU; el modelo no requiere GPU según el autor.
- Memoria declarada: 191 MB con la variante de 46 MB y 199 MB con la de 71 MB.
- Velocidad declarada en AMD Ryzen 5 7600X (10 s de audio): 0,40 s con 1 hilo y 0,22 s con 3 hilos para la variante de 46 MB; 0,25 s con 1 hilo y 0,19 s con 3 hilos para la de 71 MB.
- Cabe en cualquier equipo de consumo, incluidos portátiles y dispositivos móviles, al ser un modelo de 46-71 MB ejecutable en CPU.
- Opciones de despliegue: sherpa-onnx (Python, C++, móvil y navegador vía WASM). No se mencionan otros runtimes como vLLM, llama.cpp o TGI, que no son aplicables a un modelo ASR ONNX.
- No se dispone de datos de latencia o throughput para GPUs ni para hardware distinto del indicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Tamaño descargado | Contexto | WER (Open ASR LB, 7 sets, inglés) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UniVerse Svara-1 (71 MB) | 65 M | 71 MB | No disponible | 6,49 % (autor) | Apache 2.0 | Hugging Face, sherpa-onnx, demo en Space |
| UniVerse Svara-1 (46 MB) | 65 M | 46 MB | No disponible | 6,83 % (autor) | Apache 2.0 | Hugging Face, sherpa-onnx, demo en Space |
| Whisper large-v3 | No disponible | ~3,1 GB | No disponible | 7,8 % (autor) | No disponible en la información | No disponible en la información |
| SpeedAudio/SpeedASR-v1-65M | 65 M (modelo base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

La comparación con Whisper large-v3 procede de la tabla del propio autor y no ha sido verificada de forma independiente. No se han encontrado en la información disponible otros modelos comparables de ASR transducer en inglés de tamaño equivalente.

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Los resultados de benchmarks (WER de 6,49 % y 6,83 %, precisión del 81,9 % en comandos ruidosos) están marcados como no verificados en el model-index y proceden del propio autor.
- La precisión en comandos de voz ruidosos (81,9 %) es notablemente inferior a la media general, por lo que conviene validar el rendimiento en el dominio concreto antes de producción.
- No se detallan los datos de entrenamiento, la composición del dataset ni técnicas de alineamiento, lo que dificulta evaluar sesgos conocidos; no hay información sobre sesgos en la documentación disponible.
- Como todo modelo ASR, existe riesgo de errores de transcripción, especialmente con acentos, ruido de fondo, jerga o nombres propios; el soporte de palabras personalizadas mitiga parcialmente este último caso.
- La licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, siempre que se respeten las condiciones de atribución de la licencia.
- La longitud de contexto no está documentada, por lo que no se puede garantizar el comportamiento en audios muy largos sin segmentación previa.
- El modelo no genera texto libre ni razona: es exclusivamente un sistema ASR, por lo que no debe emplearse para tareas de comprensión o generación.
- Las mediciones de velocidad se han realizado en un único procesador (AMD Ryzen 5 7600X) con sherpa-onnx 2.0.4 y beam 4; el rendimiento en otros entornos puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Satyam-Singh/UniVerse-Svara-1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/Satyam-Singh/UniVerse-Svara-1
- Script de ejemplo: https://huggingface.co/Satyam-Singh/UniVerse-Svara-1/blob/main/universe_svara.py
- Modelo base: https://huggingface.co/SpeedAudio/SpeedASR-v1-65M
- Open ASR Leaderboard: https://huggingface.co/datasets/hf-audio/open-asr-leaderboard
