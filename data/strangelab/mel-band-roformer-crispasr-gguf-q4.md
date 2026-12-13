# strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4

## Resumen

Mel-Band-RoFormer-CrispASR-GGUF-Q4 es una cuantizacion Q4_K del modelo Mel-Band RoFormer de Kimberley Jensen, empaquetada en formato GGUF por el usuario strangelab para su uso con el ejecutable CrispASR en macOS sobre Apple Silicon. No es un modelo de lenguaje: es un modelo de separacion de fuentes de audio (source separation) especializado en extraer la pista vocal de una mezcla musical o de eliminar la musica de fondo de una grabacion de voz. Su pipeline es audio-to-audio y su funcion es producir dos ficheros WAV a partir de una mezcla: uno con la voz y otro con el resto del audio.

El modelo resuelve un problema concreto de ingenieria: el fichero F16 original de CrispASR ocupa 457 MB, mientras que esta version Q4_K ocupa 133,5 MB (una reduccion del 70,8 % en descarga), manteniendo una calidad de separacion practicamente identica en las pruebas declaradas por el autor (SI-SDR mediana de 17,92 dB en voz frente a 17,67 dB del F16; 9,19 dB en musica frente a 9,20 dB). Esta pensado para desarrolladores que quieran integrar separacion vocal en herramientas locales de macOS sin renunciar a un tamano de descarga manejable.

La relevancia actual es limitada pero clara: el ecosistema GGUF y CrispASR permite ejecutar separacion de fuentes en un Mac domestico con Metal, sin depender de servicios en la nube. El modelo base Mel-Band RoFormer tiene licencia MIT, y esta cuantizacion conserva esa licencia. No hay datos de idiomas porque no aplica: procesa audio, no texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atencion por bandas mel, orientado a separacion de fuentes de audio) |
| Parametros totales | 228.208.215 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio, procesa ventanas de audio, no tokens de texto) |
| Tipos de cuantizacion | Q4_K (esta version); el modelo base ofrece F16 |
| Idiomas soportados | no disponible (no aplica; procesa audio independientemente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del fichero | 133.462.624 bytes (133,5 MB) |
| Modelo base | cstr/mel-band-roformer-vocals-GGUF (F16, 457,0 MB) |
| Repositorio | 0,1 GB |
| SHA-256 del fichero | d2a127126d2b06a14c427c33d379c8d0aa058575f2b0ec269ab0d80bb15a9eca |

## Arquitectura y entrenamiento

El modelo base es el Mel-Band RoFormer de Kimberley Jensen, un transformer disenado para separacion de fuentes musicales que opera sobre bandas mel en lugar de sobre el espectrograma completo, lo que reduce el coste computacional y mejora la selectividad frecuencial. Esta cuantizacion no introduce entrenamiento adicional: es una conversion del F16 de CrispASR mediante la herramienta `crispasr-quantize` con el tipo `q4_k`, segun indica el autor en la model card.

La innovacion tecnica relevante no esta en el entrenamiento sino en el empaquetado: se ha conseguido un fichero de 133,5 MB que, en las pruebas del autor sobre seis extractos de PodcastMix (dos en espanol, dos en italiano y dos en portugues), mantiene la calidad de separacion del F16 con una diferencia maxima absoluta de 0,853 dB en las 12 puntuaciones de tallo. El autor advierte explicitamente que la muestra es pequena y no permite establecer equivalencia general. La conversion usa el cuantizador incluido en la release de CrispASR 0.8.59.

## Capacidades

- Separacion de voz y acompanamiento a partir de una mezcla de audio, generando dos ficheros WAV (`_vocals.wav` y `_other.wav`).
- Eliminacion de musica de fondo en grabaciones de voz (podcast, entrevistas, locucion).
- Extraccion de la pista vocal para remezcla, karaoke o postproduccion.
- Procesamiento por lotes mediante la CLI de CrispASR con numero de hilos configurable (`-t 4` en los ejemplos).
- Ejecucion en Apple Silicon con Metal; existe un modo CPU alternativo mediante las variables `CRISPASR_MELBAND_GGML=1` y `CRISPASR_MELBAND_FUSED=1` junto con `--no-gpu`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de audio.

## Casos de uso

- Limpieza de podcast: separar la voz del locutor de la musica de fondo o de la sintonía antes de editar o transcribir, usando la CLI de CrispASR con el fichero GGUF y cuatro hilos.
- Preparacion de material para transcripcion automatica: eliminar la musica de fondo de una grabacion para mejorar la relacion senal-ruido antes de pasarla por un ASR, ya que el modelo produce una pista vocal aislada.
- Karaoke y remezcla: obtener la pista vocal y la instrumental por separado para generar versiones sin voz o para reequilibrar niveles en postproduccion musical.
- Archivo y restauracion de grabaciones: recuperar la voz de una mezcla antigua cuando se conserva el original y se necesita una version limpia para reedicion.
- Herramientas de escritorio para Mac: integrar la separacion vocal en una aplicacion local de edicion de audio que distribuya un fichero de 133,5 MB en lugar de 457 MB.
- Procesamiento por lotes en un Mac de sobremesa: separar varios extractos de 20 segundos en serie con Metal, con un tiempo mediano declarado de 12,82 s por extracto en un M4.
- Docencia e investigacion en procesamiento de audio: usar el modelo como referencia reproducible de separacion vocal con un fichero pequeno y licencia MIT.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre PodcastMix real with reference, seis extractos de 20 segundos (2, 5, 7, 12, 15 y 19), dos en espanol, dos en italiano y dos en portugues, con CrispASR 0.8.59 y Metal en un Apple M4 con cuatro hilos. Los valores de SI-SDR estan en dB y no estan verificados de forma independiente.

| Metrica | F16 | Q4_K |
|---|---|---|
| Tamano del fichero | 457,0 MB | 133,5 MB |
| Reduccion de descarga | — | 70,8 % |
| SI-SDR mediana en voz | 17,67 dB | 17,92 dB |
| SI-SDR mediana en musica | 9,20 dB | 9,19 dB |
| Cambio mediano pareado en voz | — | +0,164 dB |
| Cambio mediano pareado en musica | — | +0,049 dB |
| Tiempo mediano por extracto de 20 s | 12,52 s | 12,82 s |
| Peor acuerdo de forma de onda frente a F16 | — | 14,116 dB SI-SDR |

Desglose por extracto (dB):

| Extracto | Voz F16 | Voz Q4_K | Musica F16 | Musica Q4_K |
|---|---|---|---|---|
| 2 | 4,618 | 5,315 | 6,283 | 6,720 |
| 5 | 22,746 | 22,420 | 9,094 | 8,703 |
| 7 | 26,481 | 25,950 | 16,200 | 15,651 |
| 12 | 12,366 | 13,020 | 3,154 | 3,582 |
| 15 | 17,079 | 17,932 | 9,306 | 9,974 |
| 19 | 18,252 | 17,910 | 10,012 | 9,681 |

El autor no evaluo preferencia de oyentes, calidad de canto ni precision de transcripcion con este fichero.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el fichero pesa 133,5 MB y el modelo completo en F16 ocupa 457 MB, por lo que cabe en cualquier GPU integrada o discreta moderna.
- GPU recomendadas: Apple Silicon (M1 o superior) con Metal es la ruta probada. El autor no aporta datos para NVIDIA, AMD ni otras plataformas.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y presumiblemente en GPUs de consumo con suficiente memoria, aunque el autor no lo ha verificado.
- Despliegue: CrispASR 0.8.59 para macOS arm64 (binario `crispasr` en el PATH). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 12,82 s de mediana por extracto de 20 s en un Apple M4 con Metal y cuatro hilos, incluyendo carga y E/S. En modo CPU con las variables de compatibilidad, un extracto de ocho segundos tardo 14,5 s, frente a 6,8 s del F16 en CPU estandar.
- Advertencia del autor: la ruta CPU estandar fallo con este fichero en el clip de prueba de ocho segundos; para uso CPU por defecto recomienda F16.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | SI-SDR voz (mediana) | Licencia | Plataforma probada |
|---|---|---|---|---|---|---|
| Mel-Band-RoFormer-CrispASR-GGUF-Q4 (este) | 228,2 M | GGUF Q4_K | 133,5 MB | 17,92 dB | MIT | Apple Silicon Metal |
| cstr/mel-band-roformer-vocals-GGUF (F16) | 228,2 M | GGUF F16 | 457,0 MB | 17,67 dB | MIT | Apple Silicon Metal y CPU |
| KimberleyJSN/melbandroformer (original) | no disponible | safetensors | no disponible | no disponible | MIT | no disponible |

La comparativa se limita al mismo modelo en dos precisiones porque la informacion proporcionada no incluye otros separadores vocales (Demucs, Spleeter, MDX-Net) con los que contrastar. No disponible para el resto.

## Limitaciones y advertencias

- La ruta CPU estandar fallo con este fichero en el clip de prueba de ocho segundos; el autor recomienda F16 para uso CPU por defecto.
- La salida de audio puede diferir de la del F16: el acuerdo de forma de onda frente al F16 oscila entre 14,1 y 31,6 dB de SI-SDR. Si se necesita reproducir una mezcla anterior, hay que usar F16.
- El canto puede acabar en la pista vocal junto con el habla; el autor advierte de que se revisen ambos ficheros antes de usarlos.
- La muestra de evaluacion es de seis extractos de 20 segundos en tres idiomas; el propio autor senala que no permite establecer equivalencia general con el F16.
- No se evaluo preferencia de oyentes, calidad de canto ni precision de transcripcion.
- Solo se ha probado en Apple Silicon con CrispASR 0.8.59; otras plataformas y runtimes no estan verificados.
- Riesgo de alucinacion y sesgos: no aplica en el sentido de un modelo de lenguaje, pero si existe riesgo de artefactos o de separacion imperfecta en mezclas complejas.
- Licencia MIT: permite uso comercial, pero conviene conservar el aviso de copyright y verificar la licencia del modelo base original.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4
- Modelo base (F16): https://huggingface.co/cstr/mel-band-roformer-vocals-GGUF
- Revision concreta del modelo base usada: https://huggingface.co/cstr/mel-band-roformer-vocals-GGUF/tree/d6909215e1d7a3bc4ea1a569b930e38470d43000
- Modelo original de Kimberley Jensen: https://huggingface.co/KimberleyJSN/melbandroformer/tree/ac9b0614ab3cd7f77219e18ba494dfd93956c348
- Repositorio original Mel-Band-Roformer: https://github.com/KimberleyJensen/Mel-Band-Roformer-Vocal-Model
- Comentario sobre la licencia MIT del original: https://github.com/KimberleyJensen/Mel-Band-Roformer-Vocal-Model/issues/18#issuecomment-4296256618
- Release de CrispASR 0.8.59 para macOS arm64: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.59
- Dataset PodcastMix real with reference: https://zenodo.org/records/5597047
