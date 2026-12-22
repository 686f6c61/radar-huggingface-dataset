# theoracleguy/Voice-Isolator-audio.cpp-GGUF-F16

## Resumen

Voice-Isolator-audio.cpp-GGUF-F16 es una cuantización en FP16 del modelo Voice Isolator de Inworld, empaquetada en formato GGUF para su uso con la librería audio.cpp. El modelo resuelve una tarea de audio-a-audio: eliminar ruido de fondo de grabaciones de voz para obtener una señal limpia, procesando localmente en CPU sin necesidad de GPU. El repositorio lo publica el usuario theoracleguy como derivado cuantizado de inworld/voice-isolator.

El paquete pesa 129 MB (128.994.944 bytes), aproximadamente un 49,67 % menos que el archivo F32 estándar de audio.cpp (256 MB), manteniendo una calidad prácticamente idéntica: la diferencia máxima en SI-SDR entre F16 y F32 es de 0,00141 dB sobre 48 clips de VoiceBank-DEMAND. El modelo tiene 64.047.112 parámetros y está orientado a la limpieza de diálogo grabado offline, escribiendo un WAV mono a 48 kHz.

Su relevancia radica en que permite desplegar reducción de ruido de calidad de referencia en entornos sin GPU (por ejemplo, CPU Apple M4), con un tamaño de descarga reducido a la mitad y sin pérdida medible de calidad frente a la versión F32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio-a-audio para separación/denoising de voz) |
| Parametros totales | 64.047.112 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | F16 (FP16); el modelo base dispone de variantes F32 y Q4_K en otros repositorios |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Libreria | audio.cpp |
| Pipeline | audio-to-audio |
| Modelo base | inworld/voice-isolator |
| Tamano del paquete | 128.994.944 bytes (~129 MB) |
| Salida | WAV mono a 48 kHz |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base inworld/voice-isolator en la documentación proporcionada. Se trata de un modelo de audio-a-audio orientado a la mejora de voz (speech enhancement / denoising), con 64.047.112 parámetros. La model card indica que esta variante es una cuantización F16 del modelo original, empaquetada en GGUF para audio.cpp, y que consume un buffer de pesos de 278 MB en CPU durante la inferencia.

No se han publicado en la información disponible datos sobre el conjunto de entrenamiento, número de tokens o horas de audio, composición del dataset, ni sobre técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas más allá de la propia cuantización a FP16 y su integración en audio.cpp. La model card menciona que existe un checkpoint separado en streaming para uso con micrófono en directo, distinto de este paquete offline.

## Capacidades

- Eliminación de ruido de fondo en grabaciones de voz (speech denoising / noise reduction).
- Aislamiento de voz (voice isolation) en audio-a-audio.
- Procesamiento offline en CPU, sin requerir GPU.
- Salida de un WAV mono a 48 kHz por clip procesado.
- Mejora medible de inteligibilidad y fidelidad: sobre 48 clips de VoiceBank-DEMAND, mejora el SI-SDR en 48 de 48 clips y el STOI en 44 de 48.
- No se documentan capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes, por tratarse de un modelo de audio.
- No se documenta soporte multilingüe ni modo de razonamiento (etiquetas think).

## Casos de uso

- Limpieza de diálogo en postproducción de audio: el modelo procesa grabaciones con ruido de fondo y devuelve un WAV mono a 48 kHz con la voz aislada, adecuado para podcasts, entrevistas o material de archivo.
- Transcripción previa a ASR: aplicar el denoising antes de pasar el audio a un sistema de reconocimiento de voz mejora la inteligibilidad (STOI de 0,9349 a 0,9677 en la evaluación), lo que reduce errores de transcripción en entornos ruidosos.
- Procesamiento en equipos sin GPU: al ejecutarse en CPU con audio.cpp (evaluado en Apple M4), es adecuado para portátiles, estaciones de trabajo sin acelerador o entornos de borde donde no hay GPU disponible.
- Reducción de huella de descarga en despliegues: el paquete F16 ocupa 129 MB frente a 256 MB del F32, lo que facilita su distribución en aplicaciones de escritorio o contenedores con límites de tamaño.
- Limpieza por lotes de grabaciones de campo: con un tiempo mediano de 3,62 s por clip en CPU M4, se pueden procesar lotes de entrevistas o grabaciones ambientales de forma desatendida.
- Integración en pipelines de audio con audio.cpp: el formato GGUF y la familia voice_isolator permiten invocar el modelo mediante la CLI de audio.cpp (tarea s2s) dentro de flujos automatizados de preprocesado de audio.
- Alternativa en CrispASR: la model card documenta su uso en CrispASR con la opción --no-gpu y --separate, aunque advierte de que en la configuración probada con GPU produjo pistas de voz silenciosas en 47 de 48 ejecuciones.

## Benchmarks y rendimiento

Datos declarados por el autor sobre VoiceBank-DEMAND (48 mezclas de prueba de dos hablantes, remuestreadas de 16 a 48 kHz, ejecutadas en CPU Apple M4 con audio.cpp). Valores más altos de SI-SDR y STOI son mejores.

| Metrica | Valor |
|---|---|
| Tamano del paquete F16 (bytes) | 128.994.944 |
| Tamano del F32 offline estandar (bytes) | 256.289.664 |
| Ahorro de descarga frente a F32 (%) | 49,67 |
| Pares ruidoso/limpio evaluados | 48 |
| SI-SDR mediano de entrada (dB) | 8,366379 |
| SI-SDR mediano F32 estandar (dB) | 20,348977 |
| SI-SDR mediano F16 (dB) | 20,34894 |
| Mayor cambio absoluto F16 vs F32 en SI-SDR (dB) | 0,0014085 |
| STOI mediano de entrada | 0,93492 |
| STOI mediano F32 estandar | 0,967773 |
| STOI mediano F16 | 0,967716 |
| Acuerdo F16 vs F32, SI-SDR mediano (dB) | 77,7792 |
| Acuerdo F16 vs F32, SI-SDR minimo (dB) | 75,6761 |
| Pares de confirmacion adicionales | 24 |
| SI-SDR mediano F32 en confirmacion (dB) | 20,22467 |
| SI-SDR mediano F16 en confirmacion (dB) | 20,22465 |
| Tiempo mediano CLI F32 (s por clip) | 3,620017 |
| Tiempo mediano CLI F16 (s por clip) | 3,617647 |

Tabla resumen de la model card:

| VoiceBank-DEMAND, 48 clips | Descarga | SI-SDR mediano | STOI mediano | Tiempo mediano por clip |
|---|---:|---:|---:|---:|
| Entrada ruidosa | — | 8,37 dB | 0,9349 | — |
| F32 offline estandar | 256 MB | 20,35 dB | 0,9678 | 3,62 s |
| F16 offline (este) | 129 MB | 20,35 dB | 0,9677 | 3,62 s |

Conjunto de confirmacion de 24 clips:

| Metodo | Descarga | SI-SDR mediano frente a voz limpia |
|---|---:|---:|
| audio.cpp F32 en CPU | 256 MB | 20,225 dB |
| audio.cpp F16 en CPU | 129 MB | 20,225 dB |
| CrispASR F16 en CPU | 129 MB | 20,226 dB |
| CrispASR Q4_K en CPU | 90 MB | 20,237 dB |

## Requisitos de hardware

- Inferencia en CPU: el modelo está diseñado para ejecutarse en CPU mediante audio.cpp; la evaluación se realizó en un Apple M4.
- Memoria: buffer de pesos de 278 MB en CPU (el mismo que la versión F32); el paquete de descarga ocupa 129 MB y el archivo de aplicación suma otros 46 MB si se necesita.
- VRAM: no aplica para el flujo offline documentado, que corre en CPU.
- GPU recomendadas: no se documentan; no se requiere GPU para el uso offline.
- Cabida en GPU de consumo: no disponible; el caso de uso documentado es CPU.
- Despliegue: audio.cpp (CLI con --task s2s --family voice_isolator), con binarios macOS arm64 Metal en la release v0.9.8-mr3-acemusic; también se documenta uso en CrispASR v0.8.60 con --no-gpu y --separate.
- Latencia y throughput: tiempo mediano de 3,62 s por clip en CPU M4 (F16: 3,617647 s; F32: 3,620017 s), medido bajo carga variable.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | SI-SDR mediano (VoiceBank-DEMAND) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voice-Isolator-audio.cpp-GGUF-F16 (este) | 64.047.112 | GGUF F16 | 129 MB | 20,35 dB | Apache 2.0 | Hugging Face (audio.cpp) |
| Voice-Isolator F32 offline estandar | 64.047.112 | GGUF F32 | 256 MB | 20,35 dB | Apache 2.0 | audio.cpp (referencia de la model card) |
| CrispASR Q4_K | no disponible | GGUF Q4_K | 90 MB | 20,237 dB (confirmacion, 24 clips) | Apache 2.0 | CrispASR |
| CrispASR F16 | no disponible | GGUF F16 | 129 MB | 20,226 dB (confirmacion, 24 clips) | Apache 2.0 | CrispASR |

No se dispone de datos de otros modelos de denoising comparables en la información proporcionada.

## Limitaciones y advertencias

- Las metricas SI-SDR y STOI no indican necesariamente qué grabación suena mejor; la model card recomienda escuchar antes de sustituir el archivo original.
- El modelo está orientado a audio offline; para uso con micrófono en directo existe un checkpoint de streaming separado.
- En CrispASR v0.8.60 sobre Apple M4, el comando por defecto produjo pistas de voz silenciosas en 47 de 48 ejecuciones; con --no-gpu ambos archivos devolvieron audio en los 24 clips de confirmacion. Los resultados aplican a la configuración probada.
- Los archivos de CrispASR no cargaron en audio.cpp; cada archivo debe usarse en su aplicación prevista.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de voz hablada.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan condiciones adicionales del modelo base inworld/voice-isolator más allá de la licencia declarada.
- No se documentan resultados de benchmarks fuera de VoiceBank-DEMAND ni verificacion independiente de las metricas (marcadas como no verificadas en el model-index).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/theoracleguy/Voice-Isolator-audio.cpp-GGUF-F16
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Repositorio de referencia audio.cpp (Etherll/voice-isolator-GGUF): https://huggingface.co/Etherll/voice-isolator-GGUF/tree/76a44d3262a3f248f02d34142857af0cec9c91ce
- Checkpoint de streaming: https://huggingface.co/Etherll/voice-isolator-GGUF/blob/76a44d3262a3f248f02d34142857af0cec9c91ce/voice-isolator-realtime-f32.gguf
- Repositorio CrispASR (cstr/inworld-voice-isolator-GGUF): https://huggingface.co/cstr/inworld-voice-isolator-GGUF/tree/c39fed591701e6b2ed4bbf4973b308d66c15d382
- Release de audio.cpp v0.9.8-mr3-acemusic: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Ejemplo de audio de Inworld: https://raw.githubusercontent.com/inworld-ai/voice-isolator/c73b3fab81a870410cbac50d2f05f25edc4d10aa/demo/examples/sample_1.wav
- CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
- Dataset de evaluacion: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
