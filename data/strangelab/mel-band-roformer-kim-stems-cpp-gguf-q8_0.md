# strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0

## Resumen

Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0 es una cuantización en formato GGUF (Q8_0) del modelo Mel-Band RoFormer Kim, especializado en separación de fuentes de audio (vocal/instrumental). Lo publica el usuario strangelab como derivado cuantizado del modelo base `thepatch/mel-band-roformer-kim-GGUF`, y está empaquetado específicamente para su uso con el motor de inferencia `stems.cpp` en Apple Silicon (Metal). El modelo resuelve la tarea de separar voces de música en pistas de audio, útil para karaoke, extracción de voces o separación de diálogo respecto a música de fondo.

La arquitectura subyacente es Mel-Band RoFormer, un transformer con atención rotatoria (RoPE) aplicada en bandas Mel, orientado a separación de fuentes musicales. El checkpoint cuenta con aproximadamente 228,2 millones de parámetros en pesos completos. Esta variante Q8_0 reduce el tamaño de descarga un 46,2 % frente al archivo F16 nativo (246,0 MB frente a 457,0 MB), manteniendo una diferencia máxima de SI-SDR de 0,0263 dB en voces y 0,024 dB en instrumental respecto a F16, según los datos declarados por el autor.

Su relevancia actual radica en que permite ejecutar separación de fuentes de calidad casi idéntica a F16 en hardware Apple Silicon con un archivo de 246 MB, sin necesidad de GPU dedicada ni de conexión a servicios en la nube. La licencia MIT facilita su integración en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band RoFormer (transformer con atención rotatoria en bandas Mel) |
| Parametros totales | 228.202.788 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa fragmentos de audio; pruebas con clips de 12 y 20 s) |
| Tipos de cuantizacion | Q8_0 (esta variante); el modelo base ofrece F32, F16 y Q8_0 |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con stems.cpp) |

## Arquitectura y entrenamiento

Mel-Band RoFormer es un modelo de separación de fuentes basado en transformer con atención rotatoria (RoPE) aplicada sobre representaciones en bandas Mel. El modelo original (Kim) se entrenó para separar voces e instrumental de mezclas musicales. Esta ficha corresponde a una cuantización Q8_0 del checkpoint `thepatch/mel-band-roformer-kim-GGUF`, no a un entrenamiento nuevo: el autor de la cuantización no aporta datos sobre el dataset de entrenamiento original, el número de tokens de audio ni si hubo ajuste fino posterior.

La innovación práctica de esta variante es la cuantización Q8_0 orientada a `stems.cpp`, un motor de inferencia para Apple Silicon con backend Metal. El autor declara que la cuantización preserva la calidad de separación con diferencias máximas de 0,0263 dB en SI-SDR de voces y 0,024 dB en instrumental respecto a F16 sobre nueve clips de prueba, mientras reduce el peso del archivo un 46,2 %. No se dispone de información sobre técnicas de entrenamiento como RLHF, DPO o decodificación especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Separación de audio en dos pistas: voz y instrumental, a partir de una mezcla musical.
- Extracción de voces para karaoke o producción de pistas de acompañamiento.
- Separación de voz respecto a música de fondo en contenido hablado (podcast, vídeo).
- Procesamiento offline en Apple Silicon mediante `stems.cpp` con backend Metal.
- Entrada de audio en WAV estéreo a 44,1 kHz; el build probado de `stems.cpp` rechazó entrada MP4, por lo que se requiere conversión previa con FFmpeg.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje: es un modelo de audio-a-audio.

## Casos de uso

- Generación de pistas de karaoke: el modelo separa la voz del acompañamiento instrumental en una canción, produciendo una pista de acompañamiento utilizable directamente para cantar encima. Es adecuado porque su SI-SDR de instrumental en clips de confirmación alcanza 13,501 dB en Q8_0.
- Extracción de voces para remezclas o muestreo: permite aislar la voz principal de una mezcla para reutilizarla en producción musical, con la ventaja de ejecutarse localmente en un Mac sin subir audio a servicios externos.
- Limpieza de diálogo en podcast y vídeo: separa la voz hablada de la música de fondo en grabaciones de entrevistas o piezas audiovisuales. El autor advierte que, si se necesitan conservar efectos de sonido, conviene usar un modelo con pista de efectos, ya que en sus pruebas la mezcla original se acercó más al diálogo más efectos que la pista vocal aislada.
- Procesamiento por lotes en pipelines de audio: al ser un único archivo GGUF de 246 MB ejecutable con `stems.cpp`, se puede integrar en scripts de automatización para procesar carpetas de canciones o episodios sin dependencias de red.
- Herramientas de edición de audio para desarrolladores: integración en aplicaciones de escritorio para macOS que necesiten una función de separación de fuentes sin embeber un modelo de cientos de megabytes adicionales frente a F16.
- Evaluación e investigación en separación de fuentes: sirve como referencia cuantizada para comparar el impacto de Q8_0 frente a F16 y F32 en métricas SI-SDR sobre conjuntos como PodcastMix o DnR v3.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | F32 | F16 | Q8_0 |
|---|---:|---:|---:|
| Tamano de descarga (bytes) | 912.856.512 | 456.987.072 | 245.975.232 |
| Tiempo mediano de separacion por 20 s (s, Metal, seleccion) | 21,77 | 20,45 | 20,84 |
| SI-SDR voz, seleccion (6 clips, dB) | 17,263 | 17,262 | 17,250 |
| SI-SDR voz, confirmacion (3 clips, dB) | 19,733 | 19,733 | 19,735 |
| SI-SDR instrumental, seleccion (6 clips, dB) | 8,841 | 8,840 | 8,839 |
| SI-SDR instrumental, confirmacion (3 clips, dB) | 13,497 | 13,497 | 13,501 |
| Cambio maximo absoluto en voz vs F16 (dB) | no disponible | referencia | 0,0263 |
| Cambio maximo absoluto en instrumental vs F16 (dB) | no disponible | referencia | 0,024 |

Conjunto de prueba: PodcastMix real with reference, nueve extractos de 20 s, ejecutado con `stems.cpp` sobre Apple M4 con Metal. Mayor SI-SDR es mejor.

Prueba adicional sobre DnR v3 (cuatro extractos en inglés y cuatro en español, 12 s, mezclas sintéticas, Q8_0 en Apple M4):

| Metrica | Valor |
|---|---:|
| Extractos de 12 s | 8 |
| SI-SDR medio de la mezcla original frente a dialogo mas efectos (dB) | 8,393 |
| SI-SDR medio de la pista vocal frente a dialogo mas efectos (dB) | -2,504 |
| Extractos en los que la pista vocal supera a la mezcla original (de 8) | 0 |

## Requisitos de hardware

- VRAM/almacenamiento: el archivo Q8_0 ocupa 246,0 MB en disco; en inferencia en Apple Silicon se carga en memoria unificada, por lo que el consumo es del orden de unos pocos cientos de megabytes.
- GPU recomendadas: el autor ha probado el modelo en Apple M4 con Metal. No se han publicado pruebas en GPU NVIDIA o AMD con esta variante.
- Cabe en hardware consumer: sí, en cualquier Mac con Apple Silicon; el tamaño reducido también lo hace viable en equipos con poca memoria unificada.
- Opciones de despliegue: `stems.cpp` (motor principal soportado). El autor indica que la edición CrispASR tiene un layout distinto y falla al cargar en `stems.cpp`; la herramienta Gary descarga su propio archivo F16.
- Latencia y throughput: el autor reporta un tiempo mediano de separación de 20,84 s por cada 20 s de audio en Q8_0 (frente a 20,45 s en F16 y 21,77 s en F32) sobre Apple M4 con Metal, es decir, aproximadamente tiempo real en ese hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|
| Mel-Band-RoFormer-Kim Q8_0 (esta ficha) | 228,2 M | GGUF Q8_0 | 246,0 MB | MIT | Optimizado para stems.cpp en Apple Silicon |
| Mel-Band-RoFormer-Kim F16 (`thepatch`) | 228,2 M | GGUF F16 | 457,0 MB | no disponible | Salida mas cercana a F32; mayor tamano |
| Mel-Band-RoFormer-Kim F32 | 228,2 M | GGUF F32 | 912,9 MB | no disponible | Referencia de calidad; mayor tamano |
| Mel-Band-RoFormer CrispASR Q4 (`strangelab`) | no disponible | GGUF Q4 | no disponible | no disponible | Layout distinto, no carga en stems.cpp |

No se dispone de datos comparativos con otros modelos de separación de fuentes (por ejemplo, Demucs o Spleeter) en la información proporcionada.

## Limitaciones y advertencias

- Calidad en separación de diálogo frente a música: en la prueba sobre DnR v3, la pista vocal aislada obtuvo un SI-SDR medio de -2,50 dB frente a diálogo más efectos, peor que la mezcla original (8,39 dB). En los ocho extractos probados, la pista vocal nunca superó a la mezcla original. Para conservar efectos de sonido no es la herramienta adecuada.
- Entrada de audio: el build de `stems.cpp` probado rechazó archivos MP4; es necesario extraer un WAV estéreo a 44,1 kHz con FFmpeg antes de la separación.
- Compatibilidad de formato: esta variante solo funciona con `stems.cpp`; la edición CrispASR tiene un layout distinto y no carga.
- Licencia: MIT, permisiva para uso comercial, pero el autor no detalla las condiciones del modelo base `thepatch/mel-band-roformer-kim-GGUF` más allá de la licencia declarada en esta ficha.
- Sesgos y alucinaciones: no se han publicado análisis de sesgos; al ser un modelo de separación de audio, el riesgo de artefactos se manifiesta como residuos o distorsión en las pistas separadas, no como alucinación textual.
- Datos de entrenamiento: no disponibles en la model card; se desconoce la composición del dataset original y su cobertura lingüística o de géneros musicales.
- Verificación: los resultados de benchmarks están marcados como no verificados (`verified: false`) en el `model-index`.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0
- Modelo base F16: https://huggingface.co/thepatch/mel-band-roformer-kim-GGUF
- Edicion CrispASR Q4: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4
- Repositorio Gary (integracion stems.cpp): https://github.com/betweentwomidnights/gary4juce/blob/f464c0413be02cb8e7a152c84f46524f4de9416a/Source/Stems/StemsRuntime.cpp#L137-L140
- Dataset DnR v3 ingles (test): https://huggingface.co/datasets/kwatcharasupat/dnr-v3-eng/tree/626f569ba416d2264b0718a85a0fabd4dd53ee60/flac/test
- Seccion de pruebas y limitaciones del autor: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0#speech-over-background-music
- Seccion de eliminacion de musica de video: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0#removing-music-from-video
