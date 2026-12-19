# strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4

## Resumen

Mel-Band-RoFormer-CrispASR-GGUF-Q4 es una cuantizacion Q4_K del modelo Mel-Band RoFormer de separacion de fuentes vocales, empaquetada en formato GGUF para su uso con el ejecutable CrispASR en Apple Silicon. Lo publica el usuario strangelab sobre el modelo base cstr/mel-band-roformer-vocals-GGUF, y su proposito es reducir el peso de descarga de 457,0 MB (F16) a 133,5 MB, un ahorro del 70,8 %, manteniendo una calidad de separacion practicamente identica en mezclas de voz y musica.

El modelo resuelve dos tareas concretas: separar la voz cantada de una pista de acompanamiento y eliminar la musica de fondo de grabaciones de voz (podcasts, entrevistas, video). Con 228.208.215 parametros en los metadatos del Hub, es un modelo de audio-to-audio especializado, no un modelo de lenguaje: no genera texto ni razona, sino que produce dos pistas de audio (voz e instrumental) a partir de una mezcla.

Su relevancia actual es practica: permite ejecutar separacion de fuentes de calidad RoFormer en un Mac con Metal sin descargar cientos de megabytes y sin depender de GPUs dedicadas, con un coste medido de 12,82 segundos por clip de 20 segundos en un Apple M4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atencion rotatoria aplicada a bandas mel) |
| Parametros totales | 228.208.215 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; procesa clips, no tokens de texto) |
| Tipos de cuantizacion | Q4_K (este repositorio); el modelo base ofrece F16 y variantes Q5_K en repositorios hermanos |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma; se han probado extractos en ingles y espanol) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del archivo de pesos | 133.462.624 bytes (133,5 MB) |
| Tamano del repositorio | 0,1 GB |
| Runtime previsto | CrispASR 0.8.59 / 0.8.60 con Metal en Apple Silicon |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

El modelo subyacente es un Mel-Band RoFormer, una variante de arquitectura transformer con atencion rotatoria (RoPE) adaptada al dominio del audio: en lugar de operar sobre tokens de texto, divide el espectrograma en bandas mel y aplica atencion por bandas para estimar las mascaras de separacion de voz e instrumental. Es la familia que ha desplazado a los modelos tipo Demucs o Spleeter en tareas de separacion musical de alta fidelidad.

Esta ficha corresponde a una cuantizacion Q4_K del modelo base cstr/mel-band-roformer-vocals-GGUF, realizada por strangelab para el runtime CrispASR. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de horas de audio, la composicion del corpus ni si hubo etapas de ajuste fino o preferencia. La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado: la cuantizacion Q4_K reduce el peso un 70,8 % respecto a F16 con una perdida de calidad medida inferior a 0,3 dB de SI-SDR en la mayoria de escenarios, y el autor documenta explicitamente los casos donde la perdida supera su umbral de 0,20 dB (canciones con voz cantada).

## Capacidades

- Separacion de voz hablada y musica de fondo en grabaciones de podcast, entrevistas y video.
- Separacion de voz cantada y pista instrumental en canciones.
- Salida audio-to-audio: genera dos pistas (voz e instrumental) a partir de una mezcla.
- Ejecucion en Apple Silicon mediante Metal a traves de CrispASR.
- Procesamiento independiente del idioma del habla (se han probado extractos en ingles y espanol).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales mas alla del audio.
- No incluye modo de razonamiento ni etiquetas think: es un modelo puramente de senal de audio.

## Casos de uso

- Limpieza de podcasts: eliminar la musica de fondo y los efectos de una grabacion de voz para obtener una pista de dialogo limpia antes de transcribir o publicar. El modelo logra un SI-SDR mediano de 17,92 dB en voz sobre extractos de PodcastMix, suficiente para mejorar la relacion senal-ruido de la transcripcion.
- Aislar la voz para transcripcion automatica (ASR): en grabaciones con musica de fondo, extraer primero la pista vocal y pasarla despues a un motor de reconocimiento de voz reduce errores en entornos ruidosos. El modelo esta disenado precisamente para integrarse en el flujo de CrispASR.
- Karaoke y pistas de acompanamiento: separar la voz cantada de una cancion para generar una pista instrumental utilizable en karaoke o en remezclas. En las pruebas del autor la perdida frente a F16 en acompanamiento fue de -0,26 dB de mediana, aceptable para uso recreativo.
- Postproduccion de video en un Mac: quitar la musica de una grabacion de video antes de editar. El autor documenta que la conversion previa a WAV es necesaria: los cuatro intentos con MP4 de duracion completa fallaron, mientras que los cuatro con WAV tuvieron exito.
- Procesado por lotes en portatiles Apple Silicon: con 12,82 segundos por clip de 20 segundos en un M4, un portatil puede procesar decenas de minutos de audio en una sesion sin GPU dedicada, lo que lo hace viable para flujos de trabajo de un solo operador.
- Archivado y restauracion de material historico: separar voz de musica en grabaciones antiguas para conservar por separado dialogo y acompanamiento, con la ventaja de un archivo de pesos de solo 133,5 MB que cabe en cualquier repositorio.
- Prototipado de pipelines de audio: al ser un GGUF pequeno con licencia MIT, sirve para validar flujos de separacion de fuentes en entornos de desarrollo antes de escalar a un modelo F16 o a un servicio en la nube.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente). Comparativa F16 frente a Q4_K en seis extractos de podcast de 20 segundos con referencia, CrispASR 0.8.59 Metal:

| Metrica | F16 | Q4_K |
|---|---|---|
| Tamano de descarga | 457,0 MB | 133,5 MB (-70,8 %) |
| SI-SDR mediano en voz | 17,67 dB | 17,92 dB |
| SI-SDR mediano en musica | 9,20 dB | 9,19 dB |
| Tiempo por clip de 20 s (M4 Metal) | 12,52 s | 12,82 s |
| Cambio pareado mediano en voz | — | +0,164 dB |
| Cambio pareado mediano en musica | — | +0,049 dB |
| Peor acuerdo de forma de onda frente a F16 (12 pistas) | — | 14,116 dB SI-SDR |

Prueba en DnR v3 (cuatro extractos en ingles y cuatro en espanol, 12 s cada uno, mezclas sinteticas, CrispASR 0.8.60 Q4_K en Apple M4; solapamiento con entrenamiento desconocido):

| Metrica | Valor |
|---|---|
| Extractos de 12 s | 8 |
| SI-SDR medio de la mezcla original frente a dialogo y efectos | 8,393 dB |
| SI-SDR medio de la pista vocal frente a dialogo y efectos | -2,334 dB |
| Pistas vocales mas cercanas que la mezcla original | 0 de 8 |
| Ejecuciones MP4 de duracion completa | 0 de 4 |
| Ejecuciones WAV de duracion completa tras conversion | 4 de 4 |

Prueba en AlbumDB (tres canciones de un mismo artista, seis extractos de 12 s, promedio mono, sin prueba de escucha):

| Metrica | F16 | Q4_K | Cambio mediano | Peor cambio |
|---|---|---|---|---|
| SI-SDR voz | 15,708 dB | 15,469 dB | -0,265 dB | -0,744 dB |
| SI-SDR acompanamiento | 20,469 dB | 20,052 dB | -0,261 dB | -0,721 dB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos ocupa 133,5 MB, por lo que el consumo de memoria es bajo y dominado por los buffers de audio y el grafo de computo de CrispASR.
- GPU recomendadas: Apple Silicon con Metal (M4 es la plataforma de referencia en las pruebas del autor). No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no se han publicado pruebas en GPUs NVIDIA o AMD.
- Opciones de despliegue: CrispASR 0.8.59 o 0.8.60 (unico runtime validado por el autor). El cargador de stems.cpp rechazo este archivo en las pruebas del autor; para stems.cpp existe un GGUF Q8_0 alternativo de 246 MB. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: 12,82 segundos por clip de 20 segundos en Apple M4 con Metal (Q4_K), frente a 12,52 s con F16. El autor no hace ninguna afirmacion sobre velocidad o memoria mas alla de estos datos.
- Nota critica: la ruta estandar de CPU fallo con este archivo en el clip de prueba de ocho segundos; para CPU por defecto el autor recomienda usar F16.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamano | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Mel-Band-RoFormer-CrispASR-GGUF-Q4 (este) | 228.208.215 | GGUF, 133,5 MB | MIT | CrispASR con Metal | Pensado para Apple Silicon; requiere Metal |
| cstr/mel-band-roformer-vocals-GGUF (F16, base) | 228.208.215 | GGUF, 457,0 MB | MIT | CrispASR | Mejor fidelidad en voz cantada; funciona en CPU |
| strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0 | no disponible | GGUF, 246 MB | MIT | stems.cpp | Alternativa para el cargador de stems.cpp |
| strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q5_K (canciones) | no disponible | GGUF, 161,6 MB | MIT | CrispASR | Compromiso entre tamano y fidelidad para voz cantada |

## Limitaciones y advertencias

- La salida de audio puede diferir de la de F16: el acuerdo de forma de onda frente a F16 oscila entre 14,1 y 31,6 dB de SI-SDR. Si se necesita reproducir una mezcla anterior bit a bit, usar F16.
- En voz cantada la perdida supera el umbral de 0,20 dB fijado por el autor: -0,265 dB de mediana en voz y -0,261 dB en acompanamiento, con un peor caso de -0,744 dB. Para canciones, el autor recomienda el Q5_K de 161,6 MB.
- La ruta estandar de CPU fallo con este archivo en la prueba de ocho segundos; solo Metal esta validado. En un entorno sin Apple Silicon, este GGUF no es la opcion adecuada.
- El cargador de stems.cpp rechazo este archivo; no es intercambiable con ese runtime.
- En la prueba DnR v3 sobre mezclas sinteticas, la pista vocal obtenida fue peor que la mezcla original en los ocho extractos (SI-SDR de -2,334 dB frente a 8,393 dB de la mezcla), y las pistas vocales nunca mejoraron la mezcla. El solapamiento de esos datos con el entrenamiento es desconocido, por lo que la conclusion no es extrapolable.
- Los archivos MP4 de duracion completa fallaron en los cuatro intentos; es necesario convertir a WAV antes del procesado.
- Las pruebas del autor no midieron canto en el conjunto PodcastMix, ni preferencia de oyentes, ni precision de transcripcion. No hay evaluacion perceptual publicada.
- Riesgo de sesgo: no disponible. Al ser un modelo de separacion de fuentes y no de generacion de texto, no aplican los sesgos tipicos de los LLM, pero no se han publicado analisis de sesgo por genero, acento o tipo de musica.
- Restricciones de licencia: MIT, uso comercial permitido con atribucion y sin garantia. Verificar la licencia del modelo base cstr/mel-band-roformer-vocals-GGUF, tambien MIT segun los metadatos.
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados en el model-index.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4
- Modelo base: https://huggingface.co/cstr/mel-band-roformer-vocals-GGUF
- Alternativa para stems.cpp (Q8_0, 246 MB): https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0
- Seccion de pruebas con video: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4#removing-music-from-video
- Seccion de comparativa de canciones: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4#separate-singing-from-a-backing-track
