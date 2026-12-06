# rawmind/whisper-small-sr-distill

## Resumen

whisper-small-sr-distill es un modelo de reconocimiento automático del habla (ASR) desarrollado por el usuario rawmind, consistente en una destilación de Whisper large-v3-turbo hacia la arquitectura y el tamaño de Whisper small, especializada en serbio y croata. El objetivo es ofrecer la misma velocidad y huella de memoria que Whisper small (unos 241 millones de parámetros) pero con una tasa de error notablemente inferior en estas dos lenguas del ámbito eslavo meridional, manteniendo además un rendimiento aceptable en inglés.

El modelo parte de openai/whisper-small y se entrena mediante destilación de conocimiento desde el profesor large-v3-turbo, usando el corpus google/fleurs como datos de entrenamiento. La relevancia actual radica en que las lenguas de los Balcanes occidentales están infrarrepresentadas en los modelos ASR multilingües, y este modelo demuestra que es posible reducir el error de palabra (WER) en torno a 13 puntos porcentuales en serbio y 11 en croata respecto al small original, sin aumentar el coste computacional ni el tamaño del modelo.

Se distribuye bajo licencia MIT, con pesos en formato Transformers (fp16) y conversiones a GGML para whisper.cpp en variantes f16 (488 MB) y q8_0 (264 MB), lo que lo hace apto para despliegue en CPU y dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small), destilado de Whisper large-v3-turbo |
| Parametros totales | 241.734.912 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; contexto de texto de 448 tokens) |
| Tipos de cuantizacion | fp16 (Transformers y GGML f16), q8_0 (GGML) |
| Idiomas soportados | sr (serbio), hr (croata), en (ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (Transformers), GGML bin (whisper.cpp) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura estándar de Whisper small: un transformer encoder-decoder con atención multi-cabeza, procesamiento de audio en ventanas de 30 segundos convertidas a espectrogramas log-Mel, y decodificación autorregresiva de tokens de texto. No introduce modificaciones estructurales; la mejora proviene exclusivamente del proceso de destilación.

El entrenamiento se realizó mediante destilación desde Whisper large-v3-turbo (el profesor) hacia la arquitectura small (el estudiante), usando únicamente el corpus google/fleurs como datos de entrenamiento, según indica el autor. Los transcritos serbios se convirtieron presumiblemente a una forma normalizada (el autor menciona que los transcritos de entrenamiento serbios fueron convertidos, aunque el texto se corta). No se documentan en la información disponible detalles sobre el número de tokens de audio, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales con RLHF o DPO, algo que no aplica habitualmente en ASR. La innovación principal es, por tanto, la transferencia de conocimiento del profesor grande a un estudiante compacto para lenguas de bajos recursos, con resultados medidos de forma rigurosa con intervalos bootstrap del 95%.

## Capacidades

- Reconocimiento automático del habla (transcripción) en serbio, croata e inglés.
- Transcripción robusta en habla leída limpia (FLEURS) y en habla real de parlamento (ParlaSpeech-RS y ParlaSpeech-HR).
- Mayor tolerancia al ruido que Whisper small: con ruido rosa a 10 dB y 5 dB el modelo sigue superando al small original.
- Funcionamiento con contexto de audio reducido (audio_ctx ajustado), útil en máquinas lentas, con degradación controlada.
- Conversión a GGML para whisper.cpp, lo que permite inferencia en CPU sin GPU.
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM conversacional).
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio más allá de la transcripción.
- La detección automática de idioma es poco fiable; se recomienda fijar el idioma manualmente.

## Casos de uso

- Transcripción de audio serbio y croata en producción: el modelo puede integrarse en pipelines de subtitulado automático para contenido en estas lenguas, con un WER de 24,6 en serbio y 24,3 en croata sobre FLEURS, muy por debajo del 38,1 y 35,5 de Whisper small.
- Subtitulado de sesiones parlamentarias y actos oficiales: entrenado y evaluado sobre ParlaSpeech, transcribe habla real de múltiples hablantes con WER de 22,1 (serbio) y 29,6 (croata), adecuado para archivos audiovisuales institucionales.
- Despliegue en dispositivos de bajos recursos: la variante q8_0 de 264 MB cabe en Raspberry Pi y portátiles modestos, con una velocidad 2,6 veces superior a f16 en CPU (M4 Max, 4 hilos) y un consumo de 443–497 MB de memoria.
- Transcripción en entornos con ruido moderado: útil para grabaciones de campo, entrevistas o audio telefónico, donde el modelo mantiene ventajas frente a small incluso con ruido rosa a 5 dB (36,3 frente a 50,5 en serbio).
- Procesamiento por lotes en servidores CPU: al usar whisper.cpp con q8_0 se puede transcribir grandes volúmenes de audio sin GPU, reduciendo costes de infraestructura.
- Aplicaciones de accesibilidad para hablantes de serbio y croata: generación de transcripciones en tiempo casi real (212 ms por clip en M4 Max GPU) para subtitulado en directo de vídeos o reuniones.
- Filtrado y moderación de contenido en inglés: aunque no es su especialidad, mantiene un WER de 7,5 en inglés, suficiente para tareas de transcripción básica en ese idioma.

## Benchmarks y rendimiento

Los resultados publicados por el autor, medidos con whisper.cpp 1.9.6 y con intervalos bootstrap del 95% sobre los clips, son los siguientes (WER en %, menor es mejor):

| Prueba serbia | Clips | Este modelo | Whisper small | large-v3-turbo |
|---|---|---|---|---|
| FLEURS, habla leida limpia | 400 | 24,6 (23,2–25,9) | 38,1 (36,6–39,7) | 13,2 (12,4–14,2) |
| Parlamento, habla real | 150 | 22,1 (20,2–24,0) | 28,5 (26,2–30,7) | 10,1 (8,8–11,5) |
| FLEURS + ruido rosa, 10 dB | 100 | 29,1 (26,6–31,8) | 43,0 (40,2–45,9) | 16,9 (14,9–19,0) |
| FLEURS + ruido rosa, 5 dB | 100 | 36,3 (33,2–39,4) | 50,5 (47,5–53,7) | 19,9 (17,7–22,2) |
| FLEURS, contexto reducido | 100 | 27,9 (24,4–32,2) | 39,3 (36,3–42,5) | 22,1 (16,7–28,2) |
| Parlamento, contexto reducido | 100 | 22,4 (20,0–25,0) | 27,4 (24,7–30,2) | 15,9 (12,9–19,7) |

| Prueba croata | Clips | Este modelo | Whisper small | large-v3-turbo |
|---|---|---|---|---|
| FLEURS, habla leida limpia | 400 | 24,3 (23,0–25,7) | 35,5 (34,0–37,1) | 11,4 (10,4–12,4) |
| Parlamento, habla real | 150 | 29,6 (27,1–31,8) | 33,1 (30,4–35,6) | 13,6 (11,9–15,4) |
| FLEURS + ruido rosa, 10 dB | 100 | 37,9 (35,3–40,7) | 51,8 (48,9–54,8) | 17,7 (15,4–19,9) |
| FLEURS + ruido rosa, 5 dB | 100 | 52,6 (49,2–56,1) | 68,3 (65,0–71,6) | 29,9 (26,9–33,1) |
| FLEURS, contexto reducido | 100 | 25,8 (23,0–28,9) | 35,8 (32,8–39,0) | 16,7 (12,5–21,3) |
| Parlamento, contexto reducido | 100 | 30,0 (27,2–32,9) | 33,5 (30,4–36,8) | 17,4 (14,3–20,7) |

| Idioma (100 clips FLEURS) | Whisper small | Este modelo | large-v3-turbo |
|---|---|---|---|
| Serbio | 38,2 | 24,6 | 12,4 |
| Croata | 35,2 | 23,6 | 11,1 |
| Inglés | 7,0 | 7,5 | 5,5 |

La cuantización q8_0 mantiene el rendimiento dentro de 0,6 puntos del f16 en todas las pruebas, con un tamaño de 264 MB frente a 488 MB y una velocidad 2,6 veces mayor en CPU (M4 Max, 4 hilos sin Accelerate).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 para los pesos Transformers (241 M de parámetros); en GGML f16 unos 488 MB de fichero y 653 MB de memoria en ejecución; en q8_0 unos 264 MB de fichero y 443–497 MB de memoria.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs de gama media. En M4 Max GPU se midió 212 ms por clip, prácticamente idéntico a Whisper small (211 ms).
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.). También en CPU.
- Opciones de despliegue: Transformers (pesos fp16), whisper.cpp (f16 y q8_0), y cualquier framework compatible con GGML. No se documenta soporte para vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 212 ms por clip en M4 Max GPU; en CPU con 4 hilos y q8_0, 2,6 veces más rápido que f16. La velocidad en Intel y AMD no está probada según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | WER serbio (FLEURS) | WER croata (FLEURS) | Licencia | Tamaño q8_0 |
|---|---|---|---|---|---|---|
| whisper-small-sr-distill | 241 M | sr, hr, en | 24,6 | 24,3 | MIT | 264 MB |
| Whisper small (openai) | 241 M | multilingüe (99) | 38,1 | 35,5 | MIT | 488 MB (f16) |
| Whisper large-v3-turbo | 809 M | multilingüe (99) | 13,2 | 11,4 | MIT | 1,6 GB |
| whisper-small-sr-distill-v2 | 241 M | sr, hr, en | 17,4 | no disponible | CC BY-SA 4.0 | no disponible |

El modelo ofrece una mejora sustancial frente a Whisper small en serbio y croata con el mismo coste computacional, aunque queda lejos de large-v3-turbo, que es 1,6 GB y aproximadamente 2,3 veces más lento. La versión v2 del mismo autor reduce el WER serbio a 17,4 pero su detección de idioma es inutilizable y su licencia es más restrictiva (CC BY-SA 4.0).

## Limitaciones y advertencias

- La detección automática de idioma es poco fiable; es necesario fijar el idioma manualmente (por ejemplo, `-l sr` en whisper.cpp).
- El modelo no ha sido probado con vídeo real con música ni con múltiples hablantes simultáneos, según el autor.
- Riesgo de alucinación en audio silencioso: en cinco clips sin habla, el modelo generó texto espurio como `(Šeštaj)` o `(„eštaj)` en cuatro de ellos y una línea de caracteres mixtos sin sentido en el quinto. Se recomienda filtrar el audio silencioso antes de usar el modelo.
- Mezcla ocasional de formas serbias en croata: por ejemplo, escribe *predsednik* en lugar de *predsjednik*. En el corpus parlamentario supuso 18 de 454 palabras con *je*, frente a 11 de Whisper small y 2 de turbo.
- El rendimiento en croata sobre habla real es más modesto que en serbio; en los clips parlamentarios el intervalo de confianza se solapa con el de Whisper small, aunque la comparación clip a clip muestra una mejora de 3,5 puntos.
- Los transcritos de ParlaSpeech son registros oficiales, no siempre literales, por lo que las comparaciones entre modelos son más fiables que los totales absolutos.
- El entrenamiento se realizó únicamente con FLEURS, lo que puede limitar la generalización a dominios muy alejados (jerga, acentos regionales marcados, audio telefónico de baja calidad).
- Licencia MIT, que permite uso comercial sin restricciones, a diferencia de la versión v2 (CC BY-SA 4.0).
- La velocidad en procesadores Intel y AMD no está verificada; las mediciones de rendimiento proceden de builds Metal en Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/rawmind/whisper-small-sr-distill
- Versión v2: https://huggingface.co/rawmind/whisper-small-sr-distill-v2
- Código de entrenamiento y resultados crudos: https://github.com/rawmind/whisper-distill-sr
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Dataset ParlaSpeech-RS: https://huggingface.co/datasets/classla/ParlaSpeech-RS
- Dataset ParlaSpeech-HR: https://huggingface.co/datasets/classla/ParlaSpeech-HR
- Modelo base: https://huggingface.co/openai/whisper-small
