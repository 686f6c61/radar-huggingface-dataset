# strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q5

## Resumen

Mel-Band-RoFormer-CrispASR-GGUF-Q5 es una cuantización en formato GGUF (Q5_K) del modelo Mel-Band-RoFormer orientado a la separación de voz cantada y pista instrumental en música, publicada por el usuario strangelab y derivada del modelo base `cstr/mel-band-roformer-vocals-GGUF`. Su propósito es generar pistas de karaoke o stems vocales/instrumentales en equipos Apple Silicon mediante la herramienta CrispASR, reduciendo el tamaño de descarga un 64,6 % respecto al archivo F16 original (161,6 MB frente a 457,0 MB).

El modelo resuelve un problema concreto de despliegue: ejecutar separación de fuentes musicales de calidad cercana a F16 en un Mac con GPU integrada (Metal), sin renunciar apenas a precisión. Con 228.208.215 parámetros, es un modelo de tamaño medio diseñado para inferencia local en audio, no un modelo de lenguaje. Su relevancia actual radica en que demuestra que la cuantización Q5_K de arquitecturas RoFormer aplicadas a audio mantiene la métrica SI-SDR con una desviación mediana inferior a 0,1 dB respecto a F16 en dos de los conjuntos de prueba declarados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mel-Band-RoFormer (transformer con atención por bandas Mel, orientado a separación de fuentes) |
| Parametros totales | 228.208.215 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K (este repositorio); el modelo base ofrece F16 y Q4_K en repositorios hermanos |
| Idiomas soportados | no disponible (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamano del repositorio | 0,2 GB |
| Tamano del archivo Q5_K | 161.597.536 bytes (161,6 MB) |
| Tamano del archivo F16 de referencia | 457.014.016 bytes (457,0 MB) |
| Reduccion de tamano frente a F16 | 64,6 % |
| Pipeline | audio-to-audio |
| Modelo base | cstr/mel-band-roformer-vocals-GGUF |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Mel-Band-RoFormer, un transformer con mecanismo de atención aplicado sobre bandas Mel, diseñado específicamente para separación de fuentes musicales. El modelo base `cstr/mel-band-roformer-vocals-GGUF` se distribuye en F16 y ha sido cuantizado a Q5_K por strangelab para su uso con CrispASR en Apple Silicon mediante el backend Metal.

No se dispone de información sobre el número de tokens o horas de audio empleados en el entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste fino como RLHF o DPO (no aplicables en un modelo de separación de audio). La innovación técnica destacable de esta publicación es la propia cuantización Q5_K: el autor reporta que mantiene las métricas SI-SDR muy cerca del F16 con una reducción del 64,6 % en el tamaño de descarga, y que en su prueba con seis artistas independientes no se produjo ninguna pérdida superior a 0,30 dB frente a F16 en voz ni en pista de acompañamiento.

## Capacidades

- Separación de voz cantada (vocals) y pista instrumental (backing track) a partir de una mezcla musical.
- Generación de pistas de karaoke eliminando la voz principal.
- Extracción de stems vocales para postproducción, remezcla o análisis.
- Procesamiento de audio a audio (pipeline `audio-to-audio`).
- Ejecución local en Apple Silicon mediante CrispASR con backend Metal.
- No soporta generación de texto, razonamiento, código, visión ni tool calling: es un modelo exclusivamente de audio.
- Soporte multilingüe: no aplica (el modelo opera sobre señal de audio, no sobre texto).
- Capacidades especiales: cuantización Q5_K optimizada para reducir descarga manteniendo fidelidad de separación.

## Casos de uso

- Generación de pistas de karaoke en local: el modelo separa la voz cantada de la mezcla para producir una pista instrumental reproducible en un Mac con Apple Silicon, con un archivo de 161,6 MB y backend Metal.
- Producción musical y remezclas: extracción de stems vocales e instrumentales para reutilizarlos en nuevas mezclas o edición, con una desviación mediana de SI-SDR inferior a 0,1 dB respecto a F16 en las pruebas declaradas.
- Aplicaciones de escritorio para macOS: integración en herramientas de audio que necesiten separar voz sin depender de servicios en la nube, aprovechando el tamaño reducido del archivo Q5_K.
- Análisis y transcripción previa: aislar la voz antes de pasar el audio a un sistema de reconocimiento de voz o de alineación de letras, mejorando la relación señal-ruido del canal vocal.
- Educación y práctica vocal: obtener la pista instrumental de una canción para cantar sobre ella, o aislar la voz de referencia para estudio.
- Procesamiento por lotes en equipos de gama consumer: al caber en un archivo de 161,6 MB y ejecutarse en GPU integrada Apple Silicon, permite procesar catálogos musicales sin infraestructura dedicada.
- Evaluación comparativa de cuantizaciones: usar este Q5_K junto al Q4_K (133,5 MB) y al F16 (457,0 MB) para medir el compromiso entre tamaño y calidad de separación en un flujo de trabajo propio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en el model-index de la model card. La prueba AlbumDB usa cuatro extractos de 12 segundos de dos canciones reservadas de un álbum, con CrispASR 0.8.61 Metal, promedio mono y sin test de escucha. La métrica es SI-SDR mediano en dB contra referencias aisladas (mayor es mejor); la "brecha" es la diferencia absoluta mediana respecto a F16 en clips emparejados (menor es mejor).

| Metrica | F16 | Q4_K | Q5_K | Brecha Q4_K | Brecha Q5_K |
|---|---:|---:|---:|---:|---:|
| Vocals (SI-SDR mediano, dB) | 9,8991 | 9,511 | 9,7906 | 0,429 | 0,0901 |
| Instrumental / backing track (SI-SDR mediano, dB) | 17,5532 | 17,8435 | 17,4799 | 0,3597 | 0,0912 |

Peor cambio emparejado respecto a F16 (dB):

| Metrica | Q4_K | Q5_K |
|---|---:|---:|
| Vocals, peor cambio emparejado | -0,5588 | -0,1503 |
| Instrumental, peor cambio emparejado | -0,4274 | -0,1185 |

Prueba con seis artistas independientes (12 extractos de 12 segundos, CrispASR 0.8.61 Metal):

| Metrica | Valor |
|---|---:|
| Artistas independientes | 6 |
| Extractos de 12 segundos | 12 |
| Perdidas de vocals Q4 > 0,30 dB frente a F16 | 6 |
| Brecha mediana absoluta vocals Q4 (dB) | 0,2794 |
| Perdidas de vocals Q5 > 0,30 dB frente a F16 | 0 |
| Brecha mediana absoluta vocals Q5 (dB) | 0,0686 |
| Perdidas de backing track Q4 > 0,30 dB frente a F16 | 6 |
| Brecha mediana absoluta backing track Q4 (dB) | 0,2826 |
| Perdidas de backing track Q5 > 0,30 dB frente a F16 | 0 |
| Brecha mediana absoluta backing track Q5 (dB) | 0,0685 |

Tamanos de descarga:

| Metrica | Valor |
|---|---:|
| Descarga Q5_K (bytes) | 161.597.536 |
| Descarga F16 (bytes) | 457.014.016 |
| Reduccion frente a F16 (%) | 64,6 |

## Requisitos de hardware

- VRAM estimada: el archivo Q5_K ocupa 161,6 MB en disco; la memoria en ejecución será del orden de unos cientos de MB, aunque el autor no publica cifras exactas de VRAM.
- GPU recomendadas: Apple Silicon con backend Metal (entorno de prueba declarado: CrispASR 0.8.61 Metal en macOS arm64). No se indican modelos concretos de chip (M1, M2, M3, etc.) ni GPU NVIDIA/AMD.
- Cabe en GPU consumer: sí, en equipos Apple Silicon; el autor indica que para uso en CPU debe elegirse el F16 del modelo base, ya que este archivo Q5_K falló con `--no-gpu`.
- Opciones de despliegue: CrispASR 0.8.61 para macOS arm64 (con FFmpeg en el PATH y backend Metal por defecto). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este modelo de audio).
- Latencia y throughput: no disponible. El autor no publica tiempos de inferencia ni velocidad de procesamiento.
- Nota de uso: la selección del archivo Q5_K debe hacerse manualmente con el argumento `-m`; sin ese argumento, CrispASR descargó el archivo F16 completo en la prueba del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (vocals SI-SDR mediano, dB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mel-Band-RoFormer-CrispASR-GGUF-Q5 (este) | 228.208.215 | no disponible | 9,7906 (brecha 0,0901 frente a F16) | MIT | GGUF, 161,6 MB |
| Mel-Band-RoFormer-CrispASR-GGUF-Q4 | no disponible | no disponible | 9,511 (brecha 0,429 frente a F16) | MIT | GGUF, 133,5 MB |
| cstr/mel-band-roformer-vocals-GGUF (F16, base) | no disponible | no disponible | 9,8991 (referencia) | MIT | GGUF, 457,0 MB |
| Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0 | no disponible | no disponible | no disponible | no disponible | GGUF, formato stems.cpp distinto |

El Q5_K se sitúa entre el Q4_K (más pequeño, 133,5 MB, pero con mayor brecha respecto a F16) y el F16 (referencia de calidad, 457,0 MB, apto para CPU). El autor recomienda Q4_K si prima el tamaño y F16 si se va a usar CPU.

## Limitaciones y advertencias

- El archivo Q5_K falló con `--no-gpu` en la prueba del autor: no es apto para inferencia en CPU; para ese caso debe usarse el F16 del modelo base.
- La selección del archivo no es automática: hay que pasar `-m` manualmente o CrispASR descargará el F16 completo.
- Los benchmarks son declarados por el autor y no están verificados (`verified: false` en el model-index); la muestra es muy pequeña (2 canciones reservadas, 4 extractos de 12 segundos; 6 artistas, 12 extractos).
- El autor advierte explícitamente de que la prueba no establece qué suena mejor: las métricas SI-SDR no sustituyen una prueba de escucha, y no se realizó listening test.
- En la prueba AlbumDB, Q4_K puntuó más alto que Q5_K en un pasaje vocal silencioso, lo que indica que la cuantización mayor no garantiza superioridad en todos los casos.
- Sesgos conocidos: no disponible. Al operar sobre audio musical, la calidad puede degradarse en mezclas con voces muy procesadas, coros densos o instrumentación que solape el rango vocal, aunque el autor no documenta estos casos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la aparición de artefactos o fugas de voz en la pista instrumental, no cuantificado en la información disponible.
- Restricciones de licencia: MIT, permite uso comercial con atribución; no obstante, el modelo base y los datos de entrenamiento originales pueden tener condiciones propias no detalladas aquí.
- Caveat de producción: el entorno de prueba es CrispASR 0.8.61 en macOS arm64 con Metal; no hay datos de rendimiento en otras plataformas ni de latencia en streaming.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q5
- Modelo base F16: https://huggingface.co/cstr/mel-band-roformer-vocals-GGUF
- Cuantización Q4_K hermana: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q4
- Variante Kim stems.cpp: https://huggingface.co/strangelab/Mel-Band-RoFormer-Kim-stems.cpp-GGUF-Q8_0
- Release de CrispASR 0.8.61 para macOS arm64: https://github.com/CrispStrobe/CrispASR/releases/tag/v0.8.61
- Protocolo de comparación AlbumDB: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q5#song-test
- Comparación con seis artistas: https://huggingface.co/strangelab/Mel-Band-RoFormer-CrispASR-GGUF-Q5#six-artist-check
