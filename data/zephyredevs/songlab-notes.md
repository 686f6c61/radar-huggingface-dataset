# zephyredevs/songlab-notes

## Resumen

songlab-notes es una réplica byte a byte del modelo ONNX `nmp.onnx` de Basic Pitch, desarrollado originalmente por Spotify y publicado en el paper de Bittner et al. para ICASSP 2022. El repositorio, mantenido por zephyredevs, no introduce cambios en los pesos ni en la arquitectura: solo renombra el fichero a `basic-pitch-nmp-r1.onnx` y lo acompaña de un JSON con los parámetros de inferencia. El modelo resuelve la transcripción polifónica de notas musicales a partir de audio mono a 22 050 Hz, produciendo matrices de activación de nota, onset y contorno de afinación que se convierten después en eventos MIDI.

Es relevante porque ofrece una alternativa ligera (230 444 bytes, unos 225 KB) para transcripción musical en dispositivo, sin dependencia de servicios en la nube y con licencia Apache-2.0. La arquitectura es una red neuronal convolucional de tipo NMP (note, multipitch) que opera sobre ventanas de 43 844 muestras con solapamiento de 7 680 muestras y devuelve 172 fotogramas por ventana a 86 fotogramas por segundo. El contexto no aplica porque no es un modelo de lenguaje, sino un modelo de audio especializado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional NMP (note/multipitch) de Basic Pitch, exportada a ONNX |
| Parametros totales | No disponible (el fichero ONNX ocupa 230 444 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de entrada de 43 844 muestras a 22 050 Hz (aproximadamente 1,99 s) con solapamiento de 7 680 muestras |
| Tipos de cuantizacion | No disponible; el artefacto publicado es ONNX en float32 |
| Idiomas soportados | No aplica (modelo de audio, no de texto) |
| Licencia | Apache-2.0 (heredada de Spotify) |
| Formato de pesos | ONNX (`basic-pitch-nmp-r1.onnx`) acompañado de `basic-pitch-nmp-r1.json` |

## Arquitectura y entrenamiento

El modelo es el `nmp.onnx` de Basic Pitch en el commit `fa5997af0a8210982619003269994a1be25eddf3` del repositorio de Spotify, copiado sin modificaciones el 15 de diciembre de 2026. La arquitectura, descrita en Bittner et al. (ICASSP 2022), es una red convolucional instrument-agnostic que estima simultáneamente tres salidas por fotograma: activación de nota (`StatefulPartitionedCall:1`, forma [batch, 172, 88] para las 88 teclas A0–C8), onset (`StatefulPartitionedCall:2`, misma forma) y contorno de afinación (`StatefulPartitionedCall:0`, forma [batch, 172, 264], tres bins por semitono).

La entrada es audio mono a 22 050 Hz en ventanas de 43 844 muestras (`serving_default_input_2:0`, float32 [batch, 43844, 1]). Las ventanas se solapan 30 fotogramas (7 680 muestras), lo que fija un hop de 36 164 muestras, y el audio se precede de 3 840 muestras en cero. La salida entrega 172 fotogramas por ventana a 86 fotogramas por segundo; el postprocesado descarta 15 fotogramas en cada borde de ventana, une los resultados y recorta a la longitud del audio original. Los detalles de entrenamiento (número de tokens, composición del dataset, si hubo RLHF o DPO) no están disponibles en la información proporcionada, más allá de la referencia al paper de ICASSP 2022.

## Capacidades

- Transcripción polifónica de notas musicales a partir de audio mono a 22 050 Hz.
- Estimación de onsets por separado, útil para alinear eventos rítmicos.
- Estimación de contorno de afinación con resolución de tres bins por semitono, lo que permite detectar desviaciones de afinación y vibrato.
- Soporte de instrumentos polifónicos genéricos (instrument-agnostic), según el título del paper original.
- Conversión posterior a MIDI mediante el postprocesado de `basic_pitch/inference.py` en el mismo commit.
- Ejecución en dispositivo mediante ONNX Runtime, sin llamadas a red.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, por ser un modelo de audio especializado.

## Casos de uso

- Transcripción de grabaciones de piano o guitarra a MIDI para edición en DAW: el modelo entrega notas y onsets por fotograma con resolución de 86 fps, suficientes para reconstruir interpretaciones monofónicas y polifónicas sencillas.
- Afinación automática asistida: el contorno de tres bins por semitono permite detectar cuánto se desvía cada nota respecto al temperamento igual y corregirla o marcarla.
- Anotación de datasets musicales: procesar lotes de audio a 22 050 Hz en ventanas de 43 844 muestras para generar etiquetas de nota y onset de forma reproducible y offline.
- Aplicaciones móviles o de escritorio de práctica musical: al ocupar 230 444 bytes en ONNX y ejecutarse con ONNX Runtime, cabe en dispositivos con recursos limitados y funciona sin conexión.
- Herramientas educativas de solfeo y transcripción: convertir ejercicios grabados en partituras o archivos MIDI para su revisión.
- Sincronización de letras o vídeos con eventos musicales: los onsets detectados sirven como marcas temporales para alinear contenido audiovisual.
- Análisis de vibrato y expresión en instrumentos de cuerda o viento: el contorno de afinación por semitono permite estudiar modulaciones de pitch a lo largo de una interpretación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper de referencia (Bittner et al., ICASSP 2022) reporta métricas propias de transcripción, pero no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero ONNX ocupa 230 444 bytes y la entrada por ventana es de 43 844 muestras float32 (aproximadamente 175 KB por ventana), por lo que cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU consumer (por ejemplo, GTX 1060 o superior) acelera el procesado por lotes.
- Cabe en GPU consumer: sí, en cualquier modelo actual y en la mayoría de sistemas embebidos con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML, WebAssembly), integración con el paquete `basic-pitch` de Spotify y cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependen del runtime y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| songlab-notes (Basic Pitch ONNX) | No disponible (ONNX de 230 444 bytes) | Ventana de 43 844 muestras a 22 050 Hz | Transcripción polifónica audio a MIDI | Apache-2.0 | Hugging Face (zephyredevs/songlab-notes) |
| Basic Pitch original (Spotify) | Mismo modelo | Misma ventana | Transcripción polifónica audio a MIDI | Apache-2.0 | GitHub spotify/basic-pitch |
| Otros transcriptores polifónicos (por ejemplo, MT3, Onsets and Frames) | No disponible en la información proporcionada | No disponible | Transcripción polifónica | No disponible | No disponible |

La comparativa se limita al modelo original de Spotify, del que songlab-notes es copia byte a byte; no se dispone de datos de otros transcriptores en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo propio de zephyredevs: es una copia sin cambios de Basic Pitch de Spotify, y así lo declara la model card.
- Licencia Apache-2.0 heredada de Spotify; es necesario conservar `LICENSE` y `NOTICE` al redistribuir.
- El modelo está entrenado para audio mono a 22 050 Hz; el audio estéreo o con otra frecuencia de muestreo debe remuestrearse y convertirse a mono antes de la inferencia.
- La ventana de 43 844 muestras con solapamiento de 30 fotogramas y el descarte de 15 fotogramas por borde son parte del protocolo de inferencia; ignorarlos degrada la calidad de la transcripción.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier uso fuera de transcripción musical queda fuera de su ámbito.
- Riesgo de errores en pasajes muy densos, instrumentos con armónicos complejos o percusión, propio de los transcriptores polifónicos; no se dispone de métricas publicadas en esta ficha para cuantificarlo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no consta pipeline declarado en Hugging Face.
- El modelo se actualiza creando ficheros nuevos (r2, r3…), no reemplazando los existentes; hay que fijar la versión por nombre de fichero para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/zephyredevs/songlab-notes
- Repositorio original de Basic Pitch: https://github.com/spotify/basic-pitch (commit `fa5997af0a8210982619003269994a1be25eddf3`)
- Paper: Bittner et al., "A Lightweight Instrument-Agnostic Model for Polyphonic Note Transcription and Multipitch Estimation", ICASSP 2022 (no se proporciona URL directa en la información disponible)
