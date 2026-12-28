# strangelab/Voice-Isolator-audio.cpp-GGUF-F16

## Resumen

Voice-Isolator-audio.cpp-GGUF-F16 es una conversión al formato GGUF en precisión F16 del modelo de aislamiento de voz de Inworld (inworld/voice-isolator), empaquetada por el usuario strangelab para su uso con la librería audio.cpp. El modelo resuelve un problema concreto de procesamiento de audio: eliminar el ruido de fondo de grabaciones de voz en local, sin depender de servicios en la nube y ejecutándose sobre CPU.

La versión original en F32 ocupa 256 MB y esta variante F16 reduce la descarga un 49,7 % hasta 129 MB, manteniendo métricas de calidad prácticamente idénticas (SI-SDR mediano de 20,35 dB frente a 20,35 dB del original, y STOI de 0,9677 frente a 0,9678). Los pesos declarados suman 64.047.112 parámetros. El pipeline es audio-to-audio: recibe un WAV ruidoso y devuelve un WAV mono a 48 kHz con la voz aislada.

Su relevancia ahora radica en que permite desplegar un denoiser de calidad de referencia en hardware modesto, incluidos portátiles Apple silicon, con un paquete ligero y licencia Apache 2.0, lo que facilita su integración en pipelines de producción y en aplicaciones de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de audio-to-audio de Inworld; arquitectura interna no especificada en la información) |
| Parametros totales | 64.047.112 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa clips de audio, no texto) |
| Tipos de cuantizacion | F16 (esta variante); el autor menciona también F32 de referencia y Q4_K en el ecosistema CrispASR |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (audio.cpp) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna del modelo base inworld/voice-isolator en la información disponible. Se trata de un modelo de audio-to-audio especializado en separación de voz y reducción de ruido, que produce una salida mono a 48 kHz a partir de una mezcla ruidosa. Los metadatos del Hub indican 64.047.112 parámetros y una relación "quantized" respecto al modelo base, lo que confirma que esta ficha es una conversión de precisión (F32 a F16) y no un reentrenamiento.

Tampoco hay datos sobre el corpus de entrenamiento, el número de tokens o muestras, ni sobre si se emplearon técnicas de ajuste como RLHF o DPO. La model card documenta únicamente la evaluación y el proceso de empaquetado, no el entrenamiento.

## Capacidades

- Eliminación de ruido de fondo en grabaciones de voz (speech denoising / speech enhancement).
- Aislamiento de voz (voice isolation) en audio-to-audio.
- Procesamiento offline en CPU, sin llamadas a servicios externos.
- Salida en WAV mono a 48 kHz.
- Mejora de métricas objetivas de calidad: en el conjunto de prueba, mejoró SI-SDR en 48 de 48 clips y STOI en 44 de 48.
- No ofrece generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un modelo de audio.

## Casos de uso

- Limpieza de entrevistas y podcasts: el modelo permite procesar grabaciones con ruido ambiente (teclado, ventilador, tráfico) y obtener una pista de voz aislada a 48 kHz, ejecutándose en CPU local sin enviar audio a la nube.
- Preprocesado para pipelines de ASR: aplicar el denoiser antes de un sistema de reconocimiento de voz reduce ruido y puede mejorar las tasas de transcripción; el paquete ligero (129 MB) encaja en contenedores de inferencia con memoria limitada.
- Edición de vídeo y doblaje: limpiar diálogos grabados en localizaciones ruidosas antes de la mezcla final, con salida WAV compatible con herramientas de edición.
- Aplicaciones de escritorio y utilidades locales: integrar el GGUF en una herramienta nativa para limpiar notas de voz o grabaciones domésticas en portátiles Apple silicon, donde se validó el rendimiento.
- Atención al cliente con grabaciones de llamadas: mejorar la inteligibilidad de audio telefónico ruidoso antes de su análisis o archivo, dado el incremento de STOI observado.
- Pipelines de investigación audiovisual: generar datasets de voz limpiados para entrenar o evaluar otros modelos de audio, aprovechando la licencia Apache 2.0 para uso comercial.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (dataset JacobLinCool/VoiceBank-DEMAND-16k, 48 mezclas de prueba de dos hablantes, remuestreadas de 16 a 48 kHz, ejecución en CPU Apple M4 con audio.cpp; valores más altos de SI-SDR y STOI son mejores). No están verificados.

| Metrica | Valor |
|---|---|
| Tamano del paquete F16 (bytes) | 128.994.944 |
| Tamano de referencia offline F32 (bytes) | 256.289.664 |
| Ahorro de descarga frente a F32 (%) | 49,67 |
| Pares ruidoso/limpio (recuento) | 48 |
| SI-SDR mediano de entrada (dB) | 8,366379 |
| SI-SDR mediano F32 (dB) | 20,348977 |
| SI-SDR mediano F16 (dB) | 20,348940 |
| Mayor cambio absoluto F16 vs F32 en SI-SDR (dB) | 0,0014085 |
| STOI mediano de entrada | 0,93492 |
| STOI mediano F32 | 0,967773 |
| STOI mediano F16 | 0,967716 |
| SI-SDR mediano de salida F16 vs F32 (dB) | 77,7792 |
| SI-SDR minimo de salida F16 vs F32 (dB) | 75,6761 |
| Pares de confirmación (recuento) | 24 |
| SI-SDR mediano de confirmacion F32 (dB) | 20,22467 |
| SI-SDR mediano de confirmacion F16 (dB) | 20,22465 |
| Tiempo CLI mediano por clip F32 (s) | 3,620017 |
| Tiempo CLI mediano por clip F16 (s) | 3,617647 |

En el conjunto de confirmación de 24 clips también se reportan CrispASR F16 en CPU (129 MB, SI-SDR mediano 20,226 dB) y CrispASR Q4_K en CPU (90 MB, 20,237 dB). No se publican comparativas con benchmarks estándar tipo MMLU o HumanEval, ya que el modelo no es de texto.

## Requisitos de hardware

- VRAM/RAM: el autor indica que ambos ficheros offline (F32 y F16) usan el mismo búfer de pesos de 278 MB en CPU en su Mac; el paquete F16 descarga 129 MB y se recomienda reservar unos 46 MB adicionales para el archivo de la aplicación si se necesita.
- GPU: no se especifican GPU recomendadas; la evaluación se realizó en CPU Apple M4 (Apple silicon).
- Cabe en hardware consumer: sí, es un modelo de ~64 M de parámetros y 129 MB en F16, apto para CPU y portátiles.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli`, versión v0.9.8-mr3-acemusic), con backend CPU; el ecosistema CrispASR ofrece también variantes F16 y Q4_K (con caveats, ver más abajo).
- Latencia/throughput: unos 3,62 segundos por clip en CPU M4 (mediana del CLI, bajo carga variable), sin diferencia apreciable entre F32 y F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/especificidad | Rendimiento (SI-SDR mediano VoiceBank-DEMAND) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voice-Isolator-audio.cpp-GGUF-F16 (este) | 64.047.112 | Audio-to-audio, salida 48 kHz | 20,35 dB (F16), 20,35 dB (F32) | Apache 2.0 | GGUF para audio.cpp |
| Inworld Voice Isolator F32 (audio.cpp estándar) | 64.047.112 | Mismo modelo base | 20,35 dB | Apache 2.0 | 256 MB, audio.cpp |
| CrispASR F16 (inworld-voice-isolator-GGUF) | 64.047.112 | Mismo modelo base | 20,226 dB (conjunto de confirmación) | Apache 2.0 | 129 MB, CrispASR |
| CrispASR Q4_K (inworld-voice-isolator-GGUF) | 64.047.112 | Mismo modelo base | 20,237 dB (conjunto de confirmación) | Apache 2.0 | 90 MB, CrispASR |

Alternativas de otros fabricantes no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Las métricas objetivas (SI-SDR, STOI) no indican qué grabación suena mejor; el autor recomienda escuchar antes de sustituir el modelo original.
- La model card indica que en CrispASR v0.8.60 en M4 el comando por defecto produjo pistas de voz silenciosas en 47 de 48 ejecuciones; con `--no-gpu` funcionó en todos los clips. Es una advertencia de integración, no un fallo del modelo en audio.cpp.
- Los ficheros CrispASR no cargan en audio.cpp; cada fichero está pensado para su aplicación.
- Para uso en micrófono en directo se recomienda un checkpoint de streaming separado (voice-isolator-realtime-f32.gguf), no este fichero offline.
- Procesa clips completos en modo offline; no está pensado para streaming en tiempo real.
- No se especifican idiomas soportados, sesgos ni tasas de alucinación; al ser un modelo de audio, no aplica el riesgo de alucinación de texto, pero sí posibles artefactos de audio.
- Los resultados declarados no están verificados y proceden de un solo entorno de pruebas (Apple M4, CPU).
- Licencia Apache 2.0: permite uso comercial; conviene conservar el aviso de atribución y el aviso de licencia del modelo base inworld/voice-isolator.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Voice-Isolator-audio.cpp-GGUF-F16
- Modelo base: https://huggingface.co/inworld/voice-isolator
- audio.cpp (repositorio y releases): https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Voice Isolator de Inworld (demo y ejemplos): https://raw.githubusercontent.com/inworld-ai/voice-isolator/c73b3fab81a870410cbac50d2f05f25edc4d10aa/demo/examples/sample_1.wav
- GGUF estándar de referencia (Etherll): https://huggingface.co/Etherll/voice-isolator-GGUF/tree/76a44d3262a3f248f02d34142857af0cec9c91ce
- Variante CrispASR: https://huggingface.co/cstr/inworld-voice-isolator-GGUF/tree/c39fed591701e6b2ed4bbf4973b308d66c15d382
- Dataset de evaluación: JacobLinCool/VoiceBank-DEMAND-16k (en Hugging Face)
