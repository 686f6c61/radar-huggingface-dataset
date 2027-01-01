# wq2012/flaxsegment-fbank-conformer-base-extended-ccby

## Resumen

FlaxSegment Fbank-Conformer-Base (Tier-2 Extended CC-BY) es un checkpoint de segmentación de hablante, detección de actividad de voz (VAD), detección de habla solapada (OSD) y detección de cambio de hablante a nivel de trama (SCD), desarrollado por wq2012 dentro del proyecto FlaxSegment y compatible con la librería `diarizers` v2.0. El modelo resuelve el problema de segmentar audio en intervalos atribuidos a hablantes sin depender de modelos cerrados ni de tokens de acceso de Hugging Face: toda la cadena de entrenamiento usa datasets públicos con licencias abiertas (Apache-2.0 y CC-BY) y pesos publicados sin gating.

Arquitectura `fbank_conformer_base` (Conformer sobre características fbank) con una salida a 50 Hz (500 tramas por cada 10 s) que implementa un contrato dual powerset + SCD. El checkpoint tiene 9,35 M de parámetros y un tamaño de repositorio de 0,1 GB, con variantes ONNX en FP32 (36,66 MB) e INT8 dinámico (10,25 MB). Se entrenó sobre 202,0 h de audio público (Tier-2 Extended CC-BY, que añade VoxConverse dev CC-BY-4.0) sin datos privados ni destilación de modelos con acceso restringido.

Es relevante ahora porque ofrece una alternativa 100 % Apache-2.0 y sin token para pipelines de diarización en producción, con métricas ciegas publicadas (DER NIST de 8,45 % en AMI Test IHM y 9,86 % en Synth-MLS-8lang) y despliegue en ONNX, PyTorch o JAX/Flax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `fbank_conformer_base` (Conformer sobre fbank, salida a 50 Hz / 500 tramas por 10 s, contrato dual powerset + SCD) |
| Parametros totales | 9.348.072 (9,35 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa en ventanas de 10 s con paso de 1 s en el ejemplo de segmentación) |
| Tipos de cuantizacion | FP32 (ONNX, 36,66 MB) e INT8 dinámico (ONNX, 10,25 MB; 99,2 % de coincidencia de argmax frente a FP32) |
| Idiomas soportados | No disponible (modelo de audio; evaluación multilingüe en Synth-MLS-8lang con 8 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (`model_fp32.onnx`, `model_int8.onnx`); soporte PyTorch y JAX/Flax |

## Arquitectura y entrenamiento

El modelo es un Conformer base que opera sobre características fbank y produce predicciones a 50 Hz, es decir, 500 tramas por cada ventana de 10 s. La cabeza de salida sigue un contrato dual: una salida powerset para segmentación de hablante (que permite representar solapamientos) y una cabeza SCD (speaker change detection) a nivel de trama. La función de pérdida es "Overlap-Focused Focal + Dilated SCD", orientada a mejorar la detección de habla solapada y los cambios de hablante.

El entrenamiento se realizó sobre el conjunto Tier-2 Extended CC-BY, con 202,0 h de audio procedente íntegramente de datasets públicos de habla con licencias abiertas, incluyendo VoxConverse dev (CC-BY-4.0). No se usaron datos privados ni destilación de modelos con acceso restringido. No se indica en la información disponible el número de tokens de audio, la composición detallada del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Segmentación de hablante (speaker segmentation) a nivel de trama con salida powerset que modela solapamientos.
- Detección de actividad de voz (VAD).
- Detección de habla solapada (OSD, overlapped speech detection).
- Detección de cambio de hablante a nivel de trama (SCD, speaker change detection).
- Integración como modelo de segmentación en `diarizers` v2.0 con `powerset_ward` y `ECAPA-TDNN` para diarización completa con estimación automática del número de hablantes (sin oráculo K).
- Ejecución en tres backends: ONNX sin JAX (`flaxsegment.ONNXSegmenter`), PyTorch puro (`flaxsegment.torch_models.TorchSegmenter`) y JAX/Flax.
- Procesamiento por ventanas deslizantes (por ejemplo, `chunk_duration_sec=10.0`, `step_duration_sec=1.0`) y exportación de resultados a formato RTTM.
- Capacidad multilingüe evaluada en Synth-MLS-8lang (8 idiomas).
- No se documentan capacidades de generación de texto, tool calling ni agentes: es un modelo exclusivamente de audio.

## Casos de uso

- Diarización de reuniones corporativas: como modelo de segmentación dentro de `diarizers` v2.0, identifica turnos de hablante y solapamientos en grabaciones de sala; las métricas ciegas en AMI Test IHM (8,45 % DER NIST) lo hacen adecuado para actas automáticas y análisis de reuniones.
- Transcripción con etiquetado de hablante en pipelines ASR: el modelo genera RTTM que se cruza con la salida del ASR para atribuir cada frase a un hablante, con soporte de VAD para recortar silencios antes de la transcripción.
- Audio de campo lejano (far-field): la evaluación en AMI Test SDM (12,38 % DER NIST) respalda su uso en micrófonos de sala, altavoces o dispositivos de sala de reuniones.
- Análisis de llamadas y atención al cliente: la detección de cambio de hablante (SCD@250 ms = 54,80 %) y de solapamiento permite separar agente y cliente, detectar interrupciones y medir tiempos de habla por participante.
- Despliegue en el borde o en CPU: la variante ONNX INT8 de 10,25 MB con 99,2 % de coincidencia de argmax frente a FP32 permite ejecutar segmentación en dispositivos con recursos limitados sin GPU ni JAX.
- Investigación reproducible en diarización: al ser 100 % Apache-2.0 y sin token, sirve como línea base abierta para comparar arquitecturas Conformer frente a modelos cerrados o con acceso restringido.
- Etiquetado automático de corpus de audio multilingüe: la evaluación en Synth-MLS-8lang (9,86 % DER NIST) y el soporte de 8 idiomas en la evaluación lo hacen útil para preanotar datasets de habla en varios idiomas.

## Benchmarks y rendimiento

Evaluación ciega dentro de `diarizers` v2.0 (`powerset_ward`, `ECAPA-TDNN` compartido, número de hablantes automático, sin oráculo K):

| Conjunto | Metrica | Valor |
|---|---|---|
| Synth-MLS-8lang (40 grabaciones, ciego) | Strict DER | 15,03 % |
| Synth-MLS-8lang (40 grabaciones, ciego) | NIST DER | 9,86 % |
| AMI Test IHM (16 reuniones, ciego) | Strict DER | 22,67 % |
| AMI Test IHM (16 reuniones, ciego) | NIST DER | 8,45 % |
| AMI Test SDM (16 reuniones, campo lejano, ciego) | Strict DER | 26,96 % |
| AMI Test SDM (16 reuniones, campo lejano, ciego) | NIST DER | 12,38 % |
| Dev (metricas por trama) | PIT Acc | 77,40 % |
| Dev (metricas por trama) | OSD F1 | 66,63 % |
| Dev (metricas por trama) | SCD@250ms | 54,80 % |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks de texto, al tratarse de un modelo de audio.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint FP32 en ONNX ocupa 36,66 MB y el INT8 dinámico 10,25 MB; con 9,35 M de parámetros, la inferencia cabe holgadamente en cualquier GPU con más de 1 GB de VRAM libre, y en CPU.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente. Para procesamiento por lotes de audio a gran escala, A100, H100 u L4 aportan margen de paralelismo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer actual e incluso en dispositivos de borde con la variante INT8.
- Opciones de despliegue: ONNX Runtime (`flaxsegment.ONNXSegmenter`, sin JAX), PyTorch (`flaxsegment.torch_models.TorchSegmenter`, con `device="cpu"` en el ejemplo), JAX/Flax y el pipeline `diarizers.DiarizersPipeline` para diarización completa.
- Latencia y throughput estimados: no disponible. El ejemplo de segmentación usa ventanas de 10 s con paso de 1 s, pero no se publican cifras de latencia ni de RTF.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlaxSegment Fbank-Conformer-Base (Tier-2 Extended CC-BY) | 9,35 M | Ventanas de 10 s (ejemplo con paso de 1 s) | AMI IHM NIST DER 8,45 %; AMI SDM 12,38 %; Synth-MLS-8lang 9,86 % | Apache-2.0 | Hugging Face sin gating |
| Pyannote segmentation 3.0 | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Requiere acceso con token de HF |
| Diarizers (modelos base) | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | No disponible en la informacion | Comunidad diarizers-community |

Nota: los datos de los modelos comparables no se han proporcionado en la información disponible; la única diferencia verificable es que este checkpoint es Apache-2.0 y no requiere token de Hugging Face.

## Limitaciones y advertencias

- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí de errores de segmentación: el SCD@250ms es de 54,80 % y el OSD F1 de 66,63 %, lo que implica una detección de cambios de hablante y solapamientos moderada.
- El DER Strict es notablemente más alto que el NIST DER (por ejemplo, 22,67 % frente a 8,45 % en AMI IHM), lo que indica penalización por errores de frontera y de asignación estricta; conviene evaluar con la métrica que use el caso de producción.
- Depende de un modelo de embeddings de hablante externo (`ECAPA-TDNN`) y de un clustering (`powerset_ward`) para la diarización completa; el rendimiento final del pipeline no depende solo de este checkpoint.
- No se han publicado datos sobre sesgos por acento, género, edad o idioma; la evaluación multilingüe se limita a Synth-MLS-8lang y no hay métricas por idioma.
- La longitud de contexto y el comportamiento en grabaciones muy largas no están documentados; el ejemplo usa ventanas de 10 s con solapamiento de paso.
- Licencia Apache-2.0: permite uso comercial y no comercial sin gating, pero los datasets de entrenamiento tienen sus propias licencias (Apache-2.0 y CC-BY-4.0 para VoxConverse dev), que deben respetarse en caso de redistribución de datos derivados.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2027-01-01; es un checkpoint reciente sin validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/flaxsegment-fbank-conformer-base-extended-ccby
- Repositorio FlaxSegment: https://github.com/wq2012/FlaxSegment
- Repositorio diarizers v2.0: https://github.com/diarizers-community/diarizers
- Colección FlaxSegment: https://huggingface.co/collections/wq2012/flaxsegment
