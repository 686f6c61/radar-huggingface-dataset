# strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0

## Resumen

Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0) del modelo Mel-Band RoFormer de Kim, preparada por el usuario strangelab para su uso con el motor de separación de fuentes de audio stems.cpp, orientado a Apple Silicon. El modelo realiza separación de fuentes musicales (voz e instrumental) a partir de audio mixto, una tarea de audio-a-audio dentro del campo del music source separation.

El modelo cuenta con aproximadamente 228,2 millones de parámetros y se distribuye en un repositorio de 0,2 GB, lo que lo hace muy ligero y apto para ejecución local en equipos de consumo. La cuantización Q8_0 reduce el peso un 46,2 % respecto a F16 manteniendo las métricas de separación prácticamente idénticas: la mayor variación absoluta de SI-SDR frente a F16 es de 0,0263 dB en voz y 0,024 dB en instrumental.

Su relevancia radica en que permite eliminar voces para generar pistas de karaoke o extraer voces offline en un Mac sin depender de servicios en la nube, con una latencia de unos 20,84 s por cada fragmento de 20 s en un Apple M4 con Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (separacion de fuentes de audio) |
| Parametros totales | 228.202.788 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta version); el modelo base ofrece F32 y F16 |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repo | 0,2 GB |
| Modelo base | thepatch/mel-band-roformer-kim-GGUF |
| Libreria | gguf |
| Pipeline | audio-to-audio |

## Arquitectura y entrenamiento

El modelo se basa en Mel-Band RoFormer, una arquitectura de separación de fuentes de audio que opera sobre bandas Mel y utiliza mecanismos de atención tipo RoFormer para modelar las componentes espectrales del audio mixto. El objetivo es separar dos pistas (voz y acompañamiento instrumental) a partir de una mezcla estéreo o mono.

No se dispone en la información proporcionada de datos sobre el número de tokens o horas de audio empleadas en el entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino o refuerzo. Esta versión concreta es una cuantización Q8_0 del modelo base `thepatch/mel-band-roformer-kim-GGUF`, generada para el motor stems.cpp y optimizada para ejecución en Apple Silicon mediante Metal. La cuantización Q8_0 reduce el tamaño del archivo a 245.975.232 bytes, frente a 456.987.072 bytes en F16 y 912.856.512 bytes en F32.

## Capacidades

- Separación de voz e instrumental a partir de una pista de audio mixta (audio-a-audio).
- Generación de pistas de karaoke mediante eliminación de la voz.
- Extracción de voces aisladas para postproducción o análisis.
- Ejecución local y offline en Apple Silicon con aceleración Metal a través de stems.cpp.
- Procesamiento de fragmentos de audio de al menos 20 s con latencia medible (20,84 s por 20 s en Apple M4).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Generación de pistas de karaoke: el modelo separa la voz del acompañamiento instrumental de una canción para producir una base reproducible sin voz, con una calidad de separación medida en SI-SDR de 17,25 dB en voz y 8,84 dB en instrumental sobre los clips de selección.
- Extracción de voces para remezclas o samples: permite aislar la pista vocal de una mezcla para reutilizarla en producción musical, ejecutándose de forma local en un Mac sin subir el audio a servicios externos.
- Postproducción de audio en podcast: el modelo puede separar voz y música de fondo en grabaciones, aunque los resultados en mezclas sintéticas de podcast muestran un SI-SDR de -2,504 dB en la pista vocal, por lo que su uso en este escenario requiere validación previa.
- Flujos de trabajo offline en Apple Silicon: al estar empaquetado en GGUF y pensado para stems.cpp con Metal, encaja en pipelines locales de procesamiento de audio por lotes en equipos Mac con chip M4.
- Prototipado de aplicaciones de separación de fuentes: el tamaño reducido (0,2 GB) y la licencia MIT facilitan integrar el modelo en herramientas propias de separación de audio sin coste de licencia.
- Investigación en separación de fuentes: sirve como punto de partida reproducible para comparar cuantizaciones (F32, F16, Q8_0) y motores de inferencia en tareas de music source separation.

## Benchmarks y rendimiento

Los resultados declarados por el autor (no verificados) se obtuvieron con stems.cpp sobre Apple M4 Metal. Un SI-SDR mayor es mejor.

### PodcastMix real with reference (9 extractos de 20 s)

| Metrica | F32 | F16 | Q8_0 |
|---|---|---|---|
| Tamano de descarga (bytes) | 912.856.512 | 456.987.072 | 245.975.232 |
| Tiempo mediano de separacion por 20 s (s) | 21,77 | 20,45 | 20,84 |
| SI-SDR mediano de voz, 6 clips de seleccion (dB) | 17,263 | 17,262 | 17,250 |
| SI-SDR mediano de voz, 3 clips de confirmacion (dB) | 19,733 | 19,733 | 19,735 |
| SI-SDR mediano de instrumental, 6 clips de seleccion (dB) | 8,841 | 8,840 | 8,839 |
| SI-SDR mediano de instrumental, 3 clips de confirmacion (dB) | 13,497 | 13,497 | 13,501 |

Reducción de peso frente a F16: 46,2 %. Mayor cambio absoluto de SI-SDR de Q8_0 frente a F16 en los nueve clips: 0,0263 dB en voz y 0,024 dB en instrumental.

### DnR v3 test (4 extractos en ingles y 4 en espanol, 12 s cada uno, Q8_0 en Apple M4, mezclas sinteticas)

| Metrica | Valor |
|---|---|
| Extractos de 12 s | 8 |
| Mezcla original frente a dialogo mas efectos, SI-SDR medio (dB) | 8,393 |
| Pista vocal frente a dialogo mas efectos, SI-SDR medio (dB) | -2,504 |
| Pistas vocales mas cercanas que la mezcla original (de 8) | 0 |

### AlbumDB (extractos de las pistas 02, 08 y 10, 6 clips de 12 s, un artista, media mono, sin prueba de escucha)

| Metrica | F16 | Q8_0 | Cambio mediano Q8_0 - F16 | Peor cambio |
|---|---|---|---|---|
| SI-SDR de voz (dB) | 15,796 | 15,803 | 0,006 | -0,004 |
| SI-SDR de acompanamiento (dB) | 20,624 | 20,627 | 0,006 | -0,003 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el archivo Q8_0 ocupa 245.975.232 bytes (unos 0,23 GB), por lo que el uso de memoria es reducido.
- GPU recomendadas: Apple Silicon con Metal (los benchmarks se realizaron en Apple M4). No se han publicado datos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, por el tamano del modelo (0,2 GB en Q8_0), aunque los datos de rendimiento solo cubren Apple M4.
- Opciones de despliegue: stems.cpp (motor para el que está empaquetado el GGUF). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,84 s de mediana por cada fragmento de 20 s en Apple M4 Metal con Q8_0 (frente a 20,45 s en F16 y 21,77 s en F32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0 | 228.202.788 | no disponible | SI-SDR voz 17,25 dB / instrumental 8,84 dB (seleccion, Q8_0) | MIT | GGUF para stems.cpp |
| thepatch/mel-band-roformer-kim-GGUF (base) | no disponible | no disponible | mismo modelo base, sin cuantizar a Q8_0 | MIT | GGUF |
| Otras variantes F32/F16 del mismo modelo | 228.202.788 | no disponible | SI-SDR voz 17,263 dB / instrumental 8,841 dB (F32) | MIT | pesos F32/F16 |

No se dispone de información sobre otros modelos comparables de separación de fuentes en la documentación proporcionada.

## Limitaciones y advertencias

- En mezclas sintéticas de podcast (DnR v3), la pista vocal obtenida tiene un SI-SDR medio de -2,504 dB frente a 8,393 dB de la mezcla original, y en 0 de 8 clips la pista vocal fue más cercana que la mezcla original: el modelo no es fiable para separar voz sobre música de fondo en ese escenario.
- Los resultados de AlbumDB proceden de un único artista y de una media mono, sin prueba de escucha, por lo que su generalización a otros estilos musicales no está demostrada.
- Los benchmarks declarados por el autor no están verificados (`verified: false` en el model-index).
- El modelo está orientado a separación voz/instrumental; no se documentan capacidades multilingües ni de otro tipo.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base `thepatch/mel-band-roformer-kim-GGUF` antes de distribuirlo en producción.
- El rendimiento medido solo cubre Apple M4 con Metal; no hay datos de latencia en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0
- Modelo base: https://huggingface.co/thepatch/mel-band-roformer-kim-GGUF
- Seccion de pruebas y limitaciones (separacion): https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0#speech-over-background-music
- Seccion de pruebas de banda sonora: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0#removing-music-from-video
- Seccion de comparacion de canciones: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0#separate-singing-from-a-backing-track
