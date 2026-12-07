# ossia-music/piano-transcription-onnx

## Resumen

Piano Transcription with pedals — ONNX for Ossia es una conversión al formato ONNX FP32 del checkpoint oficial de transcripción de piano con pedales publicado por Qiuqiang Kong en Zenodo (2020). El modelo original implementa la arquitectura descrita en el artículo "High-resolution Piano Transcription with Pedals by Regressing Onsets and Offsets Times" y predice, a partir de audio de piano, las notas (onset, offset, frame y velocidad) y los eventos de pedal de sostenido. La conversión la mantiene el usuario ossia-music para integrarla en Ossia, un reproductor y procesador de audio open source, y no cuenta con el respaldo de los autores originales.

El interés de esta ficha radica en que ofrece un artefacto ONNX autocontenido (154 MB, opset 17) que reproduce con alta fidelidad numérica el comportamiento del modelo PyTorch original (diferencia máxima absoluta de 0,00002349 en las pruebas de conversión), lo que facilita su despliegue en entornos sin PyTorch, como el worker en Rust de Ossia. No se ha reentrenado ni cuantizado el modelo: es una exportación directa del checkpoint.

Conviene subrayar que no se trata de un modelo de lenguaje ni de un sistema multimodal general, sino de un modelo especializado de transcripción musical automática (AMT) para piano solista. Su entrada es una ventana fija de 10 segundos de audio mono a 16 kHz y su salida son tensores de activación que requieren preprocesado (remuestreo, troceado con solapamiento) y postprocesado (decodificación a notas y MIDI) fuera del grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional y recurrente para transcripción de piano (arquitectura del proyecto piano_transcription_inference, basada en el trabajo de Kong et al. 2020); detalles internos de capas no disponibles en la información proporcionada |
| Parametros totales | No disponible (el checkpoint oficial pesa 171.966.578 bytes; el ONNX, 154.214.202 bytes) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica; ventana de entrada fija de 10 segundos (160.000 muestras a 16 kHz) |
| Tipos de cuantizacion | No disponible; la conversión es FP32 sin cuantización |
| Idiomas soportados | No aplica (modelo de audio); la model card declara `en` para la documentación |
| Licencia | CC BY 4.0 para los pesos; código de inferencia upstream MIT; scripts de exportación de Ossia GPL-3.0-or-later; repositorio de entrenamiento Apache-2.0; datos MAESTRO CC BY-NC-SA 4.0 |
| Formato de pesos | ONNX (opset 17), FP32 |

## Arquitectura y entrenamiento

El modelo es una red de transcripción de piano de alta resolución que regresa tiempos de onset y offset, tal como describe el artículo de Kong et al. (2020). La salida se compone de siete tensores: `reg_onset_output`, `reg_offset_output`, `frame_output` y `velocity_output` con forma `[1, 1001, 88]` (88 teclas de piano), y `reg_pedal_onset_output`, `reg_pedal_offset_output` y `pedal_frame_output` con forma `[1, 1001, 1]`. La dimensión 1001 corresponde a los frames temporales de la ventana de 10 segundos. El modelo no incluye en el grafo el remuestreo de audio, el stitching con solapamiento ni el postprocesado a notas y MIDI.

El entrenamiento se realizó sobre el dataset MAESTRO v2, según indica el proyecto oficial de entrenamiento. No se dispone de información sobre el número exacto de tokens o clips, la composición detallada del dataset ni si hubo etapas de ajuste fino con datos adicionales. La conversión a ONNX se realizó sin reentrenamiento ni cuantización, verificando el SHA-256 del checkpoint original (`c3fa9730...`) y cargando ambos modelos en modo estricto. Se exportó con Python 3.11.14, `piano-transcription-inference==0.0.6`, `torchlibrosa==0.1.0`, PyTorch 2.15.0 y ONNX 1.20.1. Dos exportaciones en la misma máquina macOS arm64 produjeron hashes idénticos; no se ha verificado reproducibilidad byte a byte entre plataformas.

## Capacidades

- Transcripción de notas de piano: predice onset, offset, frame de actividad y velocidad para las 88 teclas.
- Detección de pedal de sostenido: predice onset, offset y frame de pedal.
- Procesamiento de audio mono a 16 kHz en ventanas fijas de 10 segundos.
- Salida en tensores numéricos compatible con postprocesado a MIDI (fuera del grafo).
- Ejecución en CPU sin dependencia de PyTorch mediante ONNX Runtime.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step.
- No tiene capacidades multilingües, de visión ni de audio general más allá de la transcripción de piano.
- No dispone de modo thinking ni etiquetas think.

## Casos de uso

- Integración en Ossia: el worker en Rust de Ossia puede cargar el ONNX y generar MIDI a partir de grabaciones de piano sin arrastrar PyTorch, gracias a que la conversión produce MIDI byte a byte idéntico al de la comunidad en las pruebas realizadas.
- Herramientas de práctica musical: transcribir grabaciones de piano a MIDI para visualizar las notas en un editor o piano roll, permitiendo al estudiante comparar su interpretación con la partitura.
- Generación de partituras asistida: usar la salida de notas y pedal como paso previo a un motor de notación (MusicXML, LilyPond) para producir partituras editables.
- Análisis musicológico: extraer velocidades y eventos de pedal de grabaciones históricas para estudiar dinámica y pedalización de intérpretes concretos.
- Producción musical y remezcla: convertir interpretaciones de piano en MIDI para reutilizar la interpretación con instrumentos virtuales o samples distintos.
- Investigación en AMT: servir como línea base reproducible en formato ONNX para comparar nuevos modelos de transcripción de piano en entornos sin GPU.
- Archivado y catalogación: indexar colecciones de audio de piano generando representaciones MIDI que permitan búsqueda por contenido musical.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (F1 de notas, onset, offset o pedal) en la información disponible. La model card solo aporta comprobaciones de conversión, no una evaluación independiente de exactitud de transcripción:

| Metrica | Valor |
|---|---|
| Diferencia maxima absoluta frente a PyTorch oficial (4 extractos reales de 10 s, audio corto con padding y silencio) | 0,00002349 |
| MIDI identico byte a byte frente al ONNX comunitario (LanOss) | 2 extractos de piano y 1 extracto corto |
| Tiempo de inferencia mediano solo modelo, CPU macOS arm64, 4 hilos, 4 ventanas de 10 s (3 ejecuciones) | 1,359–1,379 s (este ONNX) |
| Tiempo de inferencia mediano, mismo entorno | 1,353–1,406 s (ONNX comunitario LanOss) |
| Tiempo de inferencia mediano, mismo entorno | 0,684–0,694 s (PyTorch oficial) |

Estos tiempos excluyen carga del modelo, decodificación, stitching de ventanas y procesado MIDI. No se han verificado GPU, cuantización, memoria pico, grabaciones largas ni exactitud anotada amplia.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo es de 154 MB en FP32 y está pensado para ejecución en CPU.
- GPU recomendadas: no se han verificado; cualquier GPU compatible con ONNX Runtime (CUDA o TensorRT) podría ejecutarlo, pero no hay datos publicados.
- GPU de consumo: probablemente cabe en cualquier GPU con al menos 1 GB de VRAM libre, aunque no está verificado.
- Despliegue: ONNX Runtime (CPU o GPU), integración en el worker Rust de Ossia; no se distribuye en GGUF ni en formatos para llama.cpp u Ollama, que no aplican a este tipo de modelo.
- Latencia: en CPU macOS arm64 con 4 hilos, aproximadamente 1,36–1,38 s por ventana de 10 s (solo modelo). El PyTorch oficial es aproximadamente el doble de rápido en ese mismo entorno (0,68–0,69 s), lo que sugiere una penalización de rendimiento de la exportación ONNX en CPU.
- Throughput: no disponible para GPU ni para grabaciones largas con stitching.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto / ventana | Licencia | Notas |
|---|---|---|---|---|---|
| Piano Transcription ONNX (Ossia) | ONNX FP32 | No disponible (154 MB) | 10 s fijos | CC BY 4.0 (pesos) | Conversion del checkpoint oficial de Kong et al. 2020; incluye pedal |
| Piano Transcription oficial (PyTorch) | Checkpoint PyTorch | No disponible (172 MB) | 10 s fijos | CC BY 4.0 | Referencia original; requiere PyTorch y `piano-transcription-inference` |
| LanOss mobimml-piano-transcription | ONNX | No disponible | No disponible | No disponible en la informacion proporcionada | ONNX comunitario previo; MIDI byte a byte identico en las pruebas de Ossia |
| Otros modelos AMT (p. ej. Basic Pitch, Onsets and Frames) | Varios | No disponible | No aplica | No disponible en la informacion proporcionada | No comparados en la model card; precision no verificada |

No se dispone de datos de benchmarks comparativos de exactitud entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La licencia de los pesos es CC BY 4.0, pero los datos de entrenamiento (MAESTRO v2) son CC BY-NC-SA 4.0; la relación entre las condiciones del dataset y la redistribución o el uso comercial del checkpoint no está resuelta de forma concluyente. El usuario debe evaluar su propio uso y buscar asesoramiento si es necesario.
- El código de inferencia upstream y `torchlibrosa` son MIT; los scripts de exportación de Ossia son GPL-3.0-or-later, lo que puede condicionar la redistribución de dichos scripts (no de los pesos).
- El modelo solo transcribe piano solista; no está diseñado para mezclas, otros instrumentos ni audio con ruido de fondo.
- Requiere preprocesado (remuestreo a 16 kHz mono, ventanas de 10 s con solapamiento) y postprocesado (decodificación a notas y MIDI) fuera del grafo; sin ellos no produce MIDI.
- Se ha observado al menos un caso en el que el postprocesador oficial de Python generó una nota cuyo fin era anterior a su inicio; Ossia la descartó. Pueden aparecer artefactos similares en otras grabaciones.
- No se ha verificado la reproducibilidad byte a byte entre plataformas distintas de macOS arm64.
- No hay evaluación independiente de exactitud de transcripción; las métricas publicadas son solo de conversión.
- El rendimiento en CPU es aproximadamente el doble de lento que el PyTorch oficial en el mismo entorno; en GPU y con cuantización no está verificado.
- Riesgo de alucinación en el sentido de notas espurias o pedalizaciones falsas en pasajes con pedales resonantes, silencios o audio de baja calidad; no cuantificado.
- La model card declara `en` como idioma, pero el modelo no procesa texto; es un metadato de documentación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ossia-music/piano-transcription-onnx
- Checkpoint oficial en Zenodo: https://zenodo.org/records/4034264
- DOI del checkpoint: https://doi.org/10.5281/zenodo.4034264
- Términos de la licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Proyecto oficial de entrenamiento (ByteDance): https://github.com/bytedance/piano_transcription#0-prepare-data
- Código de inferencia oficial: https://github.com/qiuqiangkong/piano_transcription_inference/tree/566057930a8423aa31b91296e7002c513269446d
- Dataset MAESTRO y su licencia: https://magenta.tensorflow.org/datasets/maestro#license
- ONNX comunitario LanOss: https://huggingface.co/LanOss/mobimml-piano-transcription/tree/7dff58faf160d4c0bf13be48e30e614faecdba72
- Ossia: https://github.com/micooz/ossia
