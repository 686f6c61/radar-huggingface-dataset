# wq2012/flaxsegment-fbank-conformer-base

## Resumen

FlaxSegment Fbank-Conformer-Base es un modelo de segmentación de hablantes (speaker segmentation) de código abierto, desarrollado por el usuario wq2012 dentro del proyecto FlaxSegment y el paquete `diarizers` v2.0. Resuelve una tarea concreta del pipeline de diarización: detectar actividad de voz (VAD), habla solapada (OSD), cambios de hablante a nivel de trama (SCD) y asignar hablantes mediante un contrato de cabezas duales con representación powerset. Está pensado como checkpoint "control de ablación" de nivel Tier-1, entrenado exclusivamente con datos permisivos.

El modelo tiene 9,35 millones de parámetros y opera a 50 Hz (500 tramas por cada 10 segundos de audio), con una entrada basada en características filtro-bank (fbank) y una arquitectura Conformer. Se distribuye en formatos ONNX (FP32 e INT8 dinámico) y safetensors, con implementaciones en JAX/Flax y PyTorch, además de integración directa con `diarizers`. Su relevancia actual radica en que ofrece un pipeline de segmentación 100 % Apache-2.0, sin tokens ni modelos con acceso restringido, lo que facilita su uso comercial y su reproducibilidad en investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer sobre características fbank (50 Hz, 500 tramas por 10 s), con cabezas duales powerset + SCD |
| Parametros totales | 9.348.072 (9,35 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de 10 s con paso de 1 s en la inferencia de ejemplo) |
| Tipos de cuantizacion | FP32 (ONNX, 36,66 MB) e INT8 dinámico (ONNX, 10,25 MB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8); implementaciones JAX/Flax y PyTorch |
| Tamano del repositorio | 0,1 GB |
| Libreria | flaxsegment |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Conformer (transformer con convoluciones) que procesa características fbank a 50 Hz y produce 500 tramas por cada ventana de 10 segundos. La salida se organiza en un contrato de cabezas duales: una cabeza powerset para la asignación de hablantes y una cabeza SCD para la detección de cambios de hablante a nivel de trama. La función de pérdida utilizada es entropía cruzada powerset estándar (Powerset Cross-Entropy).

El entrenamiento se realizó sobre el conjunto Tier-1 Permissive, con 167,8 horas de audio procedente de datasets públicos con licencias CC-BY-4.0, CC0 y Apache-2.0. El autor indica que no se emplearon datos privados ni destilación desde modelos con acceso restringido. No se especifica en la información disponible si hubo fases de RLHF o DPO, ni la composición detallada del dataset más allá del total de horas y las licencias.

## Capacidades

- Detección de actividad de voz (VAD) a nivel de trama a 50 Hz.
- Segmentación de hablantes con asignación powerset.
- Detección de habla solapada (OSD): identifica tramas con más de un hablante activo.
- Detección de cambio de hablante (SCD) a nivel de trama, con métrica reportada a 250 ms.
- Salida en formato RTTM para integrarse en pipelines de diarización.
- Inferencia en tres modos: pipeline `diarizers` v2.0, ONNX autónomo sin JAX y PyTorch puro.
- Cuantización INT8 dinámica con un 100,0 % de acuerdo en argmax respecto a FP32.
- No se reportan capacidades de generación de texto, razonamiento, código, visión ni tool calling, al tratarse de un modelo exclusivamente de audio.

## Casos de uso

- Diarización de reuniones: integrado en `diarizers` v2.0 con `powerset_ward` y un modelo de embeddings ECAPA-TDNN compartido, el modelo segmenta reuniones completas y produce RTTM con recuento automático de hablantes, sin necesidad de conocer el número de participantes (evaluado en AMI Test IHM con 22,12 % Strict DER y 8,33 % NIST DER).
- Transcripción con etiquetado de hablante: al combinarse con un ASR, las salidas VAD y SCD permiten asignar cada segmento transcrito a un hablante, útil en actas automáticas y subtitulado.
- Detección de habla solapada en grabaciones de call center: la cabeza OSD (F1 68,09 % en dev) permite marcar tramas donde dos interlocutores hablan a la vez, para control de calidad o análisis de interrupciones.
- Análisis de audio multilingüe: el checkpoint se evaluó en Synth-MLS-8lang (40 grabaciones, 8 idiomas) con 13,72 % Strict DER y 9,39 % NIST DER, lo que lo hace adecuado para prototipos de diarización en entornos multilingües.
- Despliegue en entornos con recursos limitados: la versión ONNX INT8 (10,25 MB) permite ejecutar segmentación en CPU o dispositivos edge sin dependencias de JAX, con inferencia por ventanas de 10 s y paso de 1 s.
- Investigación reproducible en diarización: al ser un checkpoint de control de ablación con datos 100 % permisivos y licencia Apache-2.0, sirve como línea base para comparar mejoras de arquitectura o de datos sin restricciones de acceso.
- Procesado por lotes de archivos largos: el esquema de ventana deslizante (10 s con paso de 1 s) permite trocear grabaciones extensas y recomponer las salidas RTTM.

## Benchmarks y rendimiento

Métricas verificadas en evaluación ciega dentro de `diarizers` v2.0 (`powerset_ward`, ECAPA-TDNN compartido, recuento automático de hablantes, sin oráculo de K):

| Benchmark | Strict DER | NIST DER |
|---|---|---|
| Synth-MLS-8lang (40 grabaciones, ciego) | 13,72 % | 9,39 % |
| AMI Test IHM (16 reuniones, ciego) | 22,12 % | 8,33 % |

Métricas de trama en dev:

| Metrica | Valor |
|---|---|
| PIT Acc | 77,71 % |
| OSD F1 | 68,09 % |
| SCD@250ms | 25,26 % |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB. El modelo tiene 9,35 M de parámetros; el ONNX FP32 ocupa 36,66 MB y el ONNX INT8 10,25 MB, por lo que el peso en memoria es mínimo y el consumo dominante será el de las activaciones de la ventana de 10 s.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060 o superiores. En entornos de servidor, A100, H100 o L4 están sobradamente dimensionadas.
- Cabe en consumer GPU: sí, en cualquier GPU consumer moderna y también en CPU sin GPU dedicada.
- Opciones de despliegue: `diarizers` v2.0 (`DiarizersPipeline.from_pretrained`), ONNX Runtime mediante `flaxsegment.ONNXSegmenter` (sin JAX), PyTorch mediante `flaxsegment[torch]` con `TorchSegmenter`, y ejecución en CPU o GPU.
- Latencia y throughput estimados: no disponibles. La información proporcionada no incluye medidas de latencia ni de throughput.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no se reportan alternativas con parámetros, contexto, rendimiento o licencia comparables). La comparativa queda como no disponible.

| Modelo | Parametros | Contexto | Rendimiento (DER) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wq2012/flaxsegment-fbank-conformer-base | 9,35 M | no disponible | Synth-MLS-8lang 9,39 % NIST / AMI 8,33 % NIST | Apache-2.0 | Hugging Face, sin token |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El SCD@250ms en dev es de 25,26 %, un valor bajo que indica que la detección de cambios de hablante a resolución de 250 ms es la capacidad más débil del checkpoint; conviene combinarlo con un modelo de embeddings robusto.
- El OSD F1 de 68,09 % implica una precisión moderada en la detección de habla solapada; en escenarios con mucho solapamiento los errores pueden acumularse en el pipeline completo.
- El DER Strict en AMI Test IHM (22,12 %) es sensiblemente peor que el NIST DER (8,33 %); la métrica estricta penaliza más los errores de asignación y de recuento de hablantes, por lo que el modelo puede no ser adecuado para aplicaciones que exijan identificación exacta de hablantes sin post-proceso.
- El modelo se entrenó solo con 167,8 horas de datos permisivos; el dominio y la cobertura de acentos, ruido y condiciones de grabación son limitados en comparación con modelos entrenados con datasets masivos.
- Los idiomas soportados no están especificados; la evaluación multilingüe se hizo en Synth-MLS-8lang, pero no hay garantía de cobertura fuera de esos idiomas.
- Riesgo de alucinación no aplicable en el sentido de generación de texto, pero sí existe riesgo de segmentaciones espurias (falsos positivos de VAD/OSD) en audio con ruido o música.
- Restricciones de licencia: Apache-2.0 permite uso comercial y no comercial sin token ni gating; no se identifican restricciones adicionales en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en 2027-01-01, por lo que la validación comunitaria es inexistente; conviene evaluarlo en el dominio objetivo antes de llevarlo a producción.
- No se reportan sesgos conocidos en la información disponible, pero al ser un modelo de audio podría heredar sesgos de los datasets de entrenamiento (CC-BY-4.0, CC0, Apache-2.0), no detallados.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/flaxsegment-fbank-conformer-base
- Colección FlaxSegment: https://huggingface.co/collections/wq2012/flaxsegment
- Repositorio FlaxSegment: https://github.com/wq2012/FlaxSegment
- Repositorio diarizers v2.0: https://github.com/diarizers-community/diarizers
