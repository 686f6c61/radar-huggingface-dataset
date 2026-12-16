# strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4

## Resumen

Mel-Band-RoFormer-CrispASR-GGUF-Q4 es una cuantizacion Q4_K del modelo Mel-Band RoFormer para separacion de fuentes de audio, publicada por el usuario strangelab y empaquetada en formato GGUF para su uso con el ejecutable CrispASR en Apple Silicon. El modelo base es cstr/mel-band-roformer-vocals-GGUF, orientado a separar voces de musica o a eliminar musica de fondo en grabaciones de voz. El archivo pesa 133,5 MB frente a los 457,0 MB de la version F16, lo que supone una reduccion del 70,8 % en la descarga.

Se trata de un modelo de audio-a-audio con 228.208.215 parametros y licencia MIT, distribuido como un unico archivo de pesos GGUF. Su interes practico es que permite ejecutar separacion vocal en un Mac con Metal sin necesidad de GPU dedicada, manteniendo una calidad de separacion muy cercana a la F16 (SI-SDR de voz de 17,92 dB frente a 17,67 dB; SI-SDR de musica de 9,19 dB frente a 9,20 dB en seis extractos de podcast).

La ficha es relevante para desarrolladores que necesitan un pipeline local de separacion de voz y musica en produccion de audio o video, con un consumo de almacenamiento reducido y sin dependencias de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atencion rotatoria, orientado a separacion de fuentes) |
| Parametros totales | 228.208.215 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | Q4_K (GGUF); el modelo base ofrece F16 y otras variantes |
| Idiomas soportados | no disponible (el modelo procesa audio; la evaluacion incluye extractos en ingles y espanol) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del archivo | 133.462.624 bytes (133,5 MB) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | cstr/mel-band-roformer-vocals-GGUF |
| Pipeline | audio-to-audio |
| Libreria | gguf |

## Arquitectura y entrenamiento

Mel-Band RoFormer es una arquitectura de separacion de fuentes basada en transformer con atencion rotatoria (RoPE) y representacion en bandas mel, disenada para separar pistas vocales de acompanamiento musical. El modelo original fue entrenado por el autor del modelo base (cstr) sobre datos de musica y voz; la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La variante publicada por strangelab es una cuantizacion Q4_K del modelo base en formato GGUF, optimizada para el ejecutable CrispASR en macOS arm64 con backend Metal. No se introduce ninguna innovacion arquitectonica nueva respecto al modelo base: el trabajo consiste en la conversion a GGUF y la cuantizacion a 4 bits, con verificacion de que la salida mantiene una alta fidelidad respecto a la F16 (SI-SDR minimo de 14,116 dB frente a la salida F16 en 12 pistas).

## Capacidades

- Separacion de voces y musica en grabaciones de audio (audio-to-audio).
- Eliminacion de musica de fondo en pistas de voz para produccion de video o podcast.
- Procesamiento local en Apple Silicon mediante Metal a traves de CrispASR.
- Evaluacion multilingue: el autor reporta pruebas con extractos en ingles y espanol del dataset DnR v3.
- No es un modelo de generacion de texto, razonamiento, codigo, vision ni tool calling; sus capacidades se limitan al procesamiento de audio.
- No dispone de modo de razonamiento ni de soporte de agentes.

## Casos de uso

- Limpieza de pistas de voz en podcast: el modelo separa la voz del acompanamiento musical con un SI-SDR mediano de 17,92 dB en seis extractos de podcast, lo que permite obtener una pista vocal limpia para reedicion o transcripcion.
- Eliminacion de musica de fondo en video: util para editores que necesitan conservar solo el dialogo; el autor advierte que si se quieren mantener efectos de sonido conviene usar un modelo que genere pista de efectos, ya que la mezcla original se acerca mas al dialogo con efectos (8,39 dB frente a -2,33 dB de la pista vocal).
- Preprocesado para transcripcion automatica: al aislar la voz antes de pasar el audio a un sistema ASR se reduce la interferencia musical, aunque el autor no ha medido la precision de transcripcion con este archivo.
- Produccion musical y karaoke: extraccion de la pista vocal para remezclas o generacion de versiones instrumentales en un flujo local sin subir audio a la nube.
- Procesamiento por lotes en un Mac: con 12,82 s de mediana por clip de 20 s en un Apple M4 con Metal, es viable procesar horas de audio en local con un consumo de almacenamiento de 133,5 MB.
- Integracion en pipelines de audio con FFmpeg: el autor documenta un flujo que convierte primero el audio de un MP4 a WAV estereo de 44,1 kHz y 16 bits antes de ejecutar la separacion, lo que evita el truncado observado al procesar MP4 directamente.
- Archivado y reproduccion de mezclas: para escenarios donde se necesita reproducir una mezcla anterior, el autor recomienda usar F16 en lugar de Q4_K, ya que la salida Q4_K puede diferir de la F16 (SI-SDR de 14,1 a 31,6 dB entre ambas).

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados):

| Metrica | Valor |
|---|---|
| Tamano de descarga GGUF | 133.462.624 bytes |
| Reduccion de descarga frente a F16 | 70,8 % |
| Extractos de PodcastMix evaluados | 6 (20 s cada uno) |
| SI-SDR minimo frente a la salida F16 (12 pistas) | 14,116 dB |
| SI-SDR mediano de voz | 17,921 dB |
| Cambio mediano de SI-SDR de voz frente a F16 | 0,164 dB |
| SI-SDR mediano de musica | 9,192 dB |
| Cambio mediano de SI-SDR de musica frente a F16 | 0,049 dB |
| Mediana de segundos por clip de 20 s en Apple M4 Metal | 12,82 s |

Comparativa F16 frente a Q4_K reportada por el autor:

| Pesos | Archivo | SI-SDR voz | SI-SDR musica | Tiempo por clip de 20 s |
|---|---:|---:|---:|---:|
| F16 | 457,0 MB | 17,67 dB | 9,20 dB | 12,52 s |
| Q4_K | 133,5 MB | 17,92 dB | 9,19 dB | 12,82 s |

Prueba con mezclas sinteticas DnR v3 (cuatro extractos en ingles y cuatro en espanol, 12 s cada uno, CrispASR 0.8.60 Q4_K en Apple M4):

| Metrica | Valor |
|---|---|
| Extractos de 12 s | 8 |
| SI-SDR medio de la mezcla original frente a dialogo mas efectos | 8,393 dB |
| SI-SDR medio de la pista vocal frente a dialogo mas efectos | -2,334 dB |
| Pistas vocales mas cercanas que la mezcla original | 0 de 8 |
| Ejecuciones MP4 de duracion completa | 0 de 4 (0.8.59 y 0.8.60) |
| Ejecuciones WAV de duracion completa tras conversion | 4 de 4 (0.8.59 y 0.8.60) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos ocupa 133,5 MB, por lo que el consumo de memoria es reducido.
- GPU recomendadas: Apple Silicon con backend Metal (el autor probo en Apple M4). No se reportan pruebas en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no hay datos para GPU de consumo NVIDIA o AMD.
- Opciones de despliegue: ejecutable CrispASR 0.8.59 o 0.8.60 para macOS arm64. El autor indica que el cargador de stems.cpp rechazo este archivo de 133,5 MB y recomienda en su lugar la variante de 246 MB Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0.
- Latencia y throughput: mediana de 12,82 s por clip de 20 s en Apple M4 con Metal (12,52 s con F16).
- Nota de compatibilidad: la ruta estandar de CPU fallo con este archivo en el clip de prueba de 8 s; para uso por defecto en CPU el autor recomienda F16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mel-Band-RoFormer-CrispASR-GGUF-Q4 (este) | 228.208.215 | no disponible | SI-SDR voz 17,92 dB; musica 9,19 dB (6 extractos) | MIT | GGUF, 133,5 MB |
| cstr/mel-band-roformer-vocals-GGUF (F16) | no disponible | no disponible | SI-SDR voz 17,67 dB; musica 9,20 dB | MIT | GGUF, 457,0 MB |
| strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0 | no disponible | no disponible | no disponible | MIT (segun el autor) | GGUF, 246 MB |

El modelo base F16 ofrece practicamente la misma calidad de separacion que la variante Q4_K, con un tamano 3,4 veces mayor. La variante Q8_0 para stems.cpp esta pensada para un cargador distinto y no es directamente comparable en rendimiento con los datos disponibles.

## Limitaciones y advertencias

- La salida de audio puede diferir de la F16: el SI-SDR entre ambas salidas oscila entre 14,1 y 31,6 dB, por lo que el autor recomienda F16 si se necesita reproducir una mezcla anterior.
- La ruta estandar de CPU fallo con este archivo en el clip de prueba de 8 s; el uso previsto es con Metal en Apple Silicon.
- El cargador de stems.cpp rechazo este archivo; para ese ecosistema debe usarse la variante Q8_0 de 246 MB.
- Al procesar MP4 con audio AAC, CrispASR 0.8.59 y 0.8.60 reportaron exito pero escribieron solo 4,35 s de los 12 s de entrada; es necesario convertir primero a WAV estereo de 44,1 kHz y 16 bits con FFmpeg.
- En las pruebas con mezclas sinteticas DnR v3, la pista vocal generada no fue mas cercana al dialogo mas efectos que la mezcla original en ninguno de los 8 extractos (SI-SDR de -2,33 dB frente a 8,39 dB de la mezcla original); el modelo es adecuado para extraer voces, no para conservar efectos de sonido.
- El autor no ha evaluado la preferencia de oyentes, la calidad del canto ni la precision de transcripcion con este archivo.
- Los resultados de benchmarks son declarados por el autor y no estan verificados; el solapamiento con los datos de entrenamiento del modelo base es desconocido.
- No se dispone de informacion sobre sesgos, idiomas soportados de forma oficial ni restricciones adicionales de licencia mas alla de MIT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4
- Modelo base (F16): https://huggingface.co/cstr/mel-band-roformer-vocals-GGUF
- Variante para stems.cpp: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0
- Release de CrispASR 0.8.59 para macOS arm64: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.59
- Dataset DnR v3 ingles (test): https://huggingface.co/datasets/kwatcharasupat/dnr-v3-eng/tree/626f569ba416d2264b0718a85a0fabd4dd53ee60/flac/test
- Dataset DnR v3 espanol (test): https://huggingface.co/datasets/kwatcharasupat/dnr-v3-spa/tree/e5f92a2e1f92b09db0269d28c2baba2193634529/flac/test
- Seccion de eliminacion de musica de video en la model card: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4#removing-music-from-video
