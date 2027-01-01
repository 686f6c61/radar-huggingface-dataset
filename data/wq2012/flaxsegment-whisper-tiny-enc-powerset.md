# wq2012/flaxsegment-whisper-tiny-enc-powerset

## Resumen

FlaxSegment Whisper-Tiny-Enc Powerset es un modelo de segmentacion de hablantes (speaker diarization a nivel de trama) desarrollado por wq2012 dentro del proyecto FlaxSegment y compatible con la libreria `diarizers` v2.0. Resuelve la tarea de segmentacion de voz: deteccion de actividad de voz (VAD), deteccion de solapamiento de habla (OSD) y deteccion de cambio de hablante (SCD) a nivel de trama, emitiendo un contrato de cabezas duales powerset + SCD a 50 Hz (500 tramas por cada 10 s de audio).

El modelo tiene 10,03 millones de parametros y reutiliza el encoder de Whisper-Tiny como backbone, por lo que su huella de memoria es muy reducida (39,06 MB en ONNX FP32, 13,74 MB en ONNX INT8 y 0,1 GB de repositorio completo). Su principal valor diferencial es que se distribuye al 100% con licencia Apache-2.0 y sin token de Hugging Face, lo que permite sustituir directamente modelos de segmentacion con acceso restringido (como `pyannote/segmentation-3.0`) en pipelines comerciales.

Es relevante ahora porque el ecosistema de diarizacion abierta esta dominado por checkpoints con gating y licencias restrictivas; este checkpoint se entrenó exclusivamente con datos publicos permisivos (167,8 h de datasets CC-BY-4.0, CC0 y Apache-2.0) y sin destilado de modelos con acceso restringido, y se publica con resultados de benchmarks ciegos frente a `pyannote/segmentation-3.0`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `whisper_enc_powerset` (encoder de Whisper-Tiny con cabezas duales powerset + SCD), 50 Hz / 500 tramas por 10 s |
| Parametros totales | 10.032.776 (~10,03 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de inferencia de 10 s con solapamiento configurable, p. ej. `step_duration_sec=1.0`) |
| Tipos de cuantizacion | FP32 (recomendado) e INT8 dinamico (desaconsejado para el backbone del encoder: la concordancia de argmax por trama cae al 89,6%) |
| Idiomas soportados | No disponible (el benchmark Synth-MLS-8lang se evalua sobre habla en 8 idiomas, pero no se lista el conjunto exacto) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, ONNX (`model_fp32.onnx`, `model_int8.onnx`), PyTorch |
| Tamano de artefactos | ONNX FP32: 39,06 MB; ONNX INT8: 13,74 MB; repositorio: 0,1 GB |
| Libreria | `flaxsegment` (con soporte JAX/Flax, PyTorch y ONNX sin JAX) |
| Tarea en el Hub | voice-activity-detection |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura `whisper_enc_powerset`: utiliza el encoder de Whisper-Tiny como extractor de caracteristicas de audio y añade cabezas de prediccion de tipo powerset a 50 Hz (500 tramas por ventana de 10 s), junto con un contrato de doble cabeza que incluye deteccion de cambio de hablante (SCD). La salida powerset permite modelar simultaneamente multiples hablantes activos por trama, lo que cubre el solapamiento de habla, mientras que la cabeza SCD detecta cambios de hablante a nivel de trama con una resolucion nominal de 250 ms.

El entrenamiento se realizo sobre el corpus Tier-1 Permissive: 167,8 horas de datasets publicos con licencias CC-BY-4.0, CC0 y Apache-2.0, sin datos privados y sin destilado de modelos con gating. La funcion de perdida combina un termino "Overlap-Focused Focal" (que pondera las regiones con solapamiento de habla) con un termino "Dilated SCD". El checkpoint se integra en `diarizers` v2.0 con el algoritmo de clustering `powerset_ward` y embeddings `ECAPA-TDNN`, estimando el numero de hablantes automaticamente sin oraculo de K.

## Capacidades

- Deteccion de actividad de voz (VAD) a nivel de trama con F1 de 96,68% en el conjunto de desarrollo.
- Deteccion de solapamiento de habla (OSD) a nivel de trama con F1 de 72,18%.
- Deteccion de cambio de hablante (SCD) a 250 ms con precision de 63,95%.
- Segmentacion de hablantes multi-hablante mediante salidas powerset, con precision PIT por trama de 83,07%.
- Inferencia autonoma en tres backends: ONNX (sin JAX), PyTorch puro y JAX/Flax.
- Integracion directa como modelo de segmentacion en el pipeline `diarizers.DiarizersPipeline`, con generacion de transcripciones en formato RTTM.
- Procesamiento por ventanas de 10 s con paso configurable (por defecto 1,0 s), lo que permite ajustar el compromiso entre precision en los bordes y coste computacional.
- Soporte de audio mono a 16 kHz (formato estandar de Whisper).

## Casos de uso

- Diarizacion de reuniones corporativas: el modelo segmenta quien habla en cada trama dentro de reuniones grabadas (AMI IHM), con 6,22% de NIST DER en el conjunto de test, lo que permite generar transcripciones RTTM anotadas por hablante para actas automaticas.
- Transcripcion de audio en entornos de campo (far-field): con 9,47% de NIST DER en AMI SDM, es adecuado para salas con microfonos de techo o arrays lejanos donde la relacion señal-ruido es baja.
- Deteccion de solapamiento en analisis de conversaciones: la cabeza OSD permite marcar regiones donde dos o mas personas hablan a la vez, util en analisis de calidad de llamadas o investigacion conversacional.
- Pipelines comerciales sin friccion de licencia: al ser Apache-2.0 puro y no requerir `HF_TOKEN`, se puede desplegar en productos SaaS sin negociar acceso con terceros ni incurrir en restricciones de uso.
- Segmentacion previa a ASR en lotes: al consumir solo 39 MB en FP32 y con RTF de 0,657 en CPUs, se puede ejecutar en paralelo al reconocedor de voz para trocear el audio antes de transcribir, reduciendo el coste total del pipeline.
- Deteccion de actividad de voz en dispositivos edge: la variante ONNX FP32 (39,06 MB) cabe en memoria de dispositivos con poca RAM y permite activar grabacion o procesamiento solo cuando hay voz, con F1 de VAD de 96,68%.
- Analisis de reuniones multilingues: el benchmark Synth-MLS-8lang (12,66% Strict / 8,38% NIST DER) sugiere buen comportamiento sobre habla en varios idiomas, aunque no se detallan los idiomas concretos.
- Investigacion en diarizacion reproducible: el modelo se publica con dataset de entrenamiento permisivo y resultados ciegos, lo que facilita la replicacion academica sin modelos con gating.

## Benchmarks y rendimiento

| Conjunto de evaluacion | Metrica | FlaxSegment Whisper-Tiny-Enc Powerset | pyannote/segmentation-3.0 |
|---|---|---|---|
| Synth-MLS-8lang (40 recs, ciego) | Strict DER | 12,66% | 18,50% |
| Synth-MLS-8lang (40 recs, ciego) | NIST DER | 8,38% | 10,23% |
| Synth-MLS-8lang (40 recs, ciego) | RTF | 0,657 | no disponible |
| AMI Test IHM (16 reuniones, ciego) | Strict DER | 19,07% | 19,26% |
| AMI Test IHM (16 reuniones, ciego) | NIST DER | 6,22% | 6,49% |
| AMI Test SDM (16 reuniones, far-field) | Strict DER | 22,31% | 22,53% |
| AMI Test SDM (16 reuniones, far-field) | NIST DER | 9,47% | no disponible |
| AMI Test SDM (16 reuniones, far-field) | SpkCntMAE | 0,438 | 0,562 |
| VoxConverse Test (232 recs, zero-shot OOD) | Strict DER | 17,23% | no disponible |
| VoxConverse Test (232 recs, zero-shot OOD) | NIST DER | 11,92% | no disponible |
| VoxConverse Test (232 recs, zero-shot OOD) | SpkCntMAE | 1,780 | 1,815 |

Metricas de trama en desarrollo: PIT Acc 83,07%, VAD F1 96,68%, OSD F1 72,18%, SCD@250ms 63,95%. Las evaluaciones se realizaron dentro de `diarizers` v2.0 con `powerset_ward` y embeddings compartidos `ECAPA-TDNN`, con conteo automatico de hablantes (sin oraculo de K). Todos los numeros proceden de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 1 GB en FP32 para el modelo (39,06 MB de pesos ONNX + activaciones del encoder de Whisper-Tiny para ventanas de 10 s). En INT8 el modelo ocupa 13,74 MB, aunque el autor desaconseja su uso por perdida de calidad (89,6% de concordancia de argmax).
- GPU recomendadas: no requiere GPU especifica; funciona en CPU con RTF de 0,657 en el benchmark Synth-MLS-8lang. Para procesamiento en lote, cualquier GPU consumer tipo RTX 3060/4090 o de datacenter A100/H100 aporta margen sobrado.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `diarizers.DiarizersPipeline` v2.0, `flaxsegment.ONNXSegmenter` (sin JAX), `flaxsegment.torch_models.TorchSegmenter` (PyTorch puro). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI por ser un modelo de audio y no de texto.
- Latencia y throughput: RTF de 0,657 reportado en Synth-MLS-8lang dentro de `diarizers` v2.0; no se detalla la plataforma exacta de medida (CPU/GPU) ni el numero de hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento relevante | Licencia | Acceso |
|---|---|---|---|---|---|
| FlaxSegment Whisper-Tiny-Enc Powerset | 10,03 M | 10 s (500 tramas a 50 Hz) | Strict DER 12,66% (Synth-MLS-8lang), 19,07% (AMI IHM) | Apache-2.0 | Abierto, sin token |
| pyannote/segmentation-3.0 | no disponible | no disponible en la informacion | Strict DER 18,50% (Synth-MLS-8lang), 19,26% (AMI IHM) | Restringida (gated) | Requiere `HF_TOKEN` |
| ECAPA-TDNN (embeddings para diarizacion) | no disponible | no disponible en la informacion | Se usa como extractor de embeddings en la evaluacion; no es comparable como segmentador | Diversas segun checkpoint | Abierto |

No hay mas modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT8 dinamica degrada la concordancia de argmax por trama al 89,6%; el autor recomienda usar FP32 (`model.safetensors` o `model_fp32.onnx`) en produccion.
- La deteccion de cambio de hablante (SCD) a 250 ms es la metrica mas debil (63,95%), lo que indica imprecision en los bordes de turno; conviene combinarla con un post-procesado de refinado de fronteras.
- El OSD F1 de 72,18% implica que las regiones de solapamiento de habla se detectan con errores no despreciables; en aplicaciones que dependen de contabilizar solapamientos hay que tratarlo como un indice aproximado, no exacto.
- En VoxConverse (zero-shot OOD) el SpkCntMAE sube a 1,780, lo que refleja un error de conteo de hablantes alto fuera de dominio.
- El modelo es un segmentador, no genera identificaciones de hablante globales: necesita un extractor de embeddings (ECAPA-TDNN) y un algoritmo de clustering (`powerset_ward`) en `diarizers` v2.0 para producir diarizacion completa.
- La informacion disponible no detalla sesgos por acento, genero o grupo demografico, ni lista los idiomas concretos de entrenamiento; no se puede asumir cobertura uniforme entre idiomas.
- El rendimiento puede degradarse en audio con ruido de fondo fuerte, reverberacion o hablantes solapados mas de dos simultaneamente; el contrato powerset no documenta cuantos hablantes simultaneos modela como maximo.
- Las cifras de DER proceden de la model card del autor y no de una evaluacion independiente; en produccion conviene validar sobre el dominio objetivo antes de fijar umbrales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/flaxsegment-whisper-tiny-enc-powerset
- Coleccion FlaxSegment: https://huggingface.co/collections/wq2012/flaxsegment
- Repositorio FlaxSegment: https://github.com/wq2012/FlaxSegment
- Repositorio diarizers v2.0: https://github.com/diarizers-community/diarizers
- No se han proporcionado papers, blogs, demos ni otros enlaces adicionales en la informacion disponible.
