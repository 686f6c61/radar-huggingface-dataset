# PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5

## Resumen

Nemotron LID v5.0 es un modelo de identificacion de idioma hablado (LID, *spoken language identification*) en streaming, de causalidad estricta y con cobertura de 100 idiomas. Lo desarrolla el usuario PyRin como un ajuste fino independiente sobre las 16 primeras capas del encoder FastConformer de NVIDIA Nemotron 3.5 ASR Streaming 0.6B, sin *lookahead* (cero frames futuros). El modelo resuelve la deteccion del idioma de una señal de audio en tiempo real, con ventanas de 200 ms y agregacion sobre hasta 4 segundos de contexto causal cacheado.

La relevancia de esta version (v5.0) frente a la v1.0 radica en tres cambios: un `TemporalHead` multi-escala de 4 segundos (64 frames, frente a los 16 frames / 1,28 s de la v1.0), ajuste fino completo del encoder con CTC BPE multilingue y destilacion de logits desde Whisper-large-v3, y un mecanismo *Rejector* consciente de musica y ruido de fondo que descarta 199 de 216 clips de musica o ruido puros en el conjunto de test retenido. El checkpoint completo en FP32 ocupa 1.645,7 MB y existe una variante cuantizada a 4 bits de 233,1 MB.

El modelo se publica bajo licencia OpenMDW-1.1, con pipeline `audio-classification` y soporte multilingue. Los pesos completos declarados en los metadatos del Hub suman 411.399.632 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder causal, 16 primeras capas) + `TemporalHead` multi-escala |
| Parametros totales | 411.399.632 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 4,0 s (50 frames causales cacheados); rama `strict` de 1,0 s; ventana de cabeza de 64 frames (5,12 s) |
| Tipos de cuantizacion | FP32 (checkpoint por defecto) y 4-bit group-32 `signed-ls` empaquetado (se descomprime a FP32/BF16 al cargar) |
| Idiomas soportados | 100 idiomas hablados (multilingue) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (PyTorch); existe exportacion ONNX independiente |

## Arquitectura y entrenamiento

El modelo parte del encoder FastConformer de NVIDIA Nemotron 3.5 ASR Streaming 0.6B, del que se conservan las 16 primeras capas con causalidad estricta (sin *lookahead*). Sobre ese encoder se anade una cabeza temporal (`TemporalHead`) que atiende hasta 50 frames causales cacheados (4,0 s de audio) mientras el encoder solo procesa incrementalmente el bloque de 200 ms entrante; la rama `strict` mantiene 1,0 s para deteccion rapida de cambios de idioma. El checkpoint final es un *model soup* con promedio de pesos iguales (`0.5 * step5000 + 0.5 * step6000`).

El entrenamiento combina ajuste fino completo del encoder, CTC BPE multilingue y destilacion de caracteristicas y logits desde Whisper-large-v3. Los datos incluyen VoxLingua107 ampliado (~78.000 clips nativos en 100 idiomas), FLEURS, ingles conversacional L2 real (EdAcc, CC BY-SA 4.0), aumentacion con musica real de 10 generos (GTZAN) y ruido MUSAN con regularizacion de maxima entropia para musica pura, y perturbacion VTLP de ±12%. El *Rejector* consciente de musica de fondo y la agregacion `detect()` ponderada por entropia completan el diseno.

## Capacidades

- Identificacion de idioma hablado en 100 idiomas, en modo offline sobre un clip o en modo streaming.
- Streaming causal real con pasos de 200 ms (hops de 3.200 muestras a 16 kHz) y eventos incrementales con `end`, `language`, `confidence`, `reason` y `change`.
- Deteccion rapida de cambio de idioma mediante la rama `strict` de 1,0 s.
- Rechazo de musica pura y ruido de fondo (199/216 clips rechazados en test retenido).
- Agregacion ponderada por entropia en `detect()` para reducir el peso de ventanas inciertas.
- Sesgos de idioma y listas de idiomas permitidos (`allowed_languages`, `language_bias`) en el motor `audio-stream-lid` para desambiguar pares acusticamente proximos (por ejemplo `id`/`jw` o `hi`/`ur`).
- No es un modelo de transcripcion (ASR): no genera texto, solo etiqueta de idioma y confianza.

## Casos de uso

- Enrutado automatico en centralitas y atencion al cliente: el modelo clasifica el idioma del hablante en bloques de 200 ms y permite derivar la llamada al agente o al flujo correcto sin esperar a que termine la frase, gracias a la rama `strict` de 1,0 s.
- Subtitulado y transcripcion multilingue en directo: como etapa previa a un pipeline ASR, selecciona el modelo de reconocimiento adecuado por segmento y detecta cambios de idioma dentro de una misma intervencion.
- Moderacion y analitica de contenido audiovisual: etiqueta el idioma dominante de emisiones de radio, podcast o video para indexacion, cumplimiento normativo o cuotas de emision.
- Sistemas de transcripcion de reuniones internacionales: con 100 idiomas y 4 s de contexto causal, gestiona intervenciones mezcladas y cambios de idioma entre participantes.
- Deteccion de idioma en dispositivos con recursos limitados: la variante Q4 de 233,1 MB permite ejecucion en CPU (AVX2/AVX-512) o GPU de consumo mediante el motor Rust/Python/C o el export ONNX (ROCm, DirectML, OpenVINO NPU).
- Filtrado previo en corpus de entrenamiento ASR: descarta clips de musica o ruido y etiqueta idioma a escala en lotes, reduciendo el coste de anotacion manual.
- Aplicaciones de accesibilidad: identifica el idioma de entrada para activar la interfaz o el modelo de traduccion correspondiente en tiempo real.

## Benchmarks y rendimiento

Resultados auditados con comprobacion de fuga por huella de bloque (0 clips solapados con entrenamiento) e intervalos de confianza bootstrap al 95% por cluster de hablante. Todos los modelos evaluados con clips identicos de 4 s, 16 kHz mono (RMS >= -50 dB).

| Benchmark | Descripcion | Nemotron LID v5.0 (FP32) | Nemotron LID v5.0 (Q4) | whisper-small | whisper-large-v3 | MMS-LID-126 (CC BY-NC) |
|---|---|---:|---:|---:|---:|---:|
| CV22 Pure Cross-Corpus Major-17 | 1.700 clips, 17 idiomas no ingleses, 0% CV en entrenamiento | 90,18% [88,6-91,8] | no disponible | 93,35% [92,0-94,6] | 97,53% [96,7-98,2] | 94,00% [92,7-95,2] |
| FLEURS Official test (82 no EN) | 16.246 clips, 82 idiomas no ingleses de FLEURS | 87,82% [87,3-88,3] | no disponible | 59,20% [58,5-60,0] | 70,28% [69,7-71,0] | 94,56% [94,2-94,9] |
| EdAcc Clean L2 English (198 clips) | Ingles conversacional L2 real, 8 hablantes retenidos no vistos | 93,43% [89,9-97,0] | 89,39% | 93,94% [90,4-97,0] | 98,99% [97,5-100,0] | 39,39% [32,8-46,0] |
| 100-Language Local test_clean | 1.000 clips | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible |

Adicionalmente, el modelo rechaza 199 de 216 clips de musica o ruido puros en el test retenido, con `correct_speech = 811/1.000`.

## Requisitos de hardware

- VRAM estimada: ~1,65 GB para el checkpoint FP32 en inferencia; ~233 MB para la variante Q4 empaquetada (se descomprime a FP32/BF16 en memoria al cargar, por lo que el pico en VRAM es mayor que el tamano del fichero).
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM libre para FP32; el modelo es pequeno (411 M parametros) y no requiere A100 ni H100.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs integradas con memoria compartida suficiente.
- Opciones de despliegue: PyTorch (`nemotron_lid.py` con CLI incluida), motor `audio-stream-lid` en Rust/Python/C con backend CPU AVX2/AVX-512, CUDA o Metal, y exportacion ONNX Runtime con ROCm, DirectML y OpenVINO NPU.
- Latencia y throughput: procesamiento incremental de bloques de 200 ms con coste O(1) por bloque en la rama de streaming; no se publican cifras de throughput ni latencia absoluta en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | FLEURS 82 no EN | EdAcc L2 EN | Licencia |
|---|---|---|---:|---:|---|
| Nemotron LID v5.0 (este modelo) | 411 M | 4,0 s causales (50 frames), pasos de 200 ms | 87,82% | 93,43% | openmdw-1.1 |
| whisper-small | no disponible | 30 s (no causal) | 59,20% | 93,94% | no disponible en la informacion |
| whisper-large-v3 | no disponible | 30 s (no causal) | 70,28% | 98,99% | no disponible en la informacion |
| MMS-LID-126 | no disponible | no disponible | 94,56% | 39,39% | CC BY-NC (no comercial) |

La ventaja diferencial de Nemotron LID v5.0 es la causalidad estricta con streaming de 200 ms, ausente en los modelos Whisper y no documentada en MMS-LID-126. En precision bruta sobre FLEURS, MMS-LID-126 supera al modelo, pero bajo licencia no comercial; en ingles conversacional L2 real, MMS-LID-126 cae al 39,39% frente al 93,43% de este modelo. Whisper-large-v3 obtiene mejor precision en varios conjuntos, pero no es causal y no esta disenado para LID en streaming.

## Limitaciones y advertencias

- No es un modelo ASR: no transcribe audio, solo etiqueta idioma. No debe usarse para generar texto.
- Riesgo de confusion en pares acusticamente proximos (por ejemplo `id`/`jw` o `hi`/`ur`); el autor recomienda usar `language_bias` o `allowed_languages` en despliegue.
- El rendimiento en FLEURS (87,82%) queda por debajo de MMS-LID-126 (94,56%) y de Whisper-large-v3 en CV22 (97,53% frente a 90,18%).
- La variante Q4 pierde precision (89,39% frente a 93,43% en EdAcc L2 English); usar FP32 cuando la exactitud sea critica.
- El modelo se apoya en las 16 primeras capas de un encoder ASR de NVIDIA; la licencia OpenMDW-1.1 debe revisarse para uso comercial y redistribucion, y conviene verificar las condiciones heredadas del modelo base.
- La evaluacion cubre 100 idiomas, pero no se publican metricas por idioma individual en la informacion disponible; el rendimiento puede variar notablemente entre idiomas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: modelo muy reciente, sin validacion comunitaria extensa.
- El rechazo de musica/ruido no es perfecto (199/216 rechazados), por lo que pueden colarse falsos positivos en clips musicales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5
- Version ONNX Runtime independiente: https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid-v5-onnx
- Version v1.0: https://huggingface.co/PyRin/nemotron-3.5-asr-streaming-0.6b-lid
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Motor de streaming Rust/Python (`audio-stream-lid`): https://github.com/PyRin-c/audio-stream-lid
