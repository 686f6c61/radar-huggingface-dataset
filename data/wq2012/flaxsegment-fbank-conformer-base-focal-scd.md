# wq2012/flaxsegment-fbank-conformer-base-focal-scd

## Resumen

FlaxSegment Fbank-Conformer-Base (Focal+SCD) es un modelo de segmentación de hablante (speaker segmentation) desarrollado por wq2012 dentro del proyecto FlaxSegment, distribuido bajo licencia Apache-2.0 sin gating ni token de Hugging Face. Resuelve tres tareas sobre audio: detección de actividad de voz (VAD), detección de habla solapada (OSD) y detección de cambio de hablante a nivel de trama (SCD), con un contrato dual-head a 50 Hz (500 tramas por ventana de 10 s).

El checkpoint tiene 9,35 M de parámetros y se ha entrenado desde cero con datos exclusivamente permisivos (167,8 h de datasets públicos CC-BY-4.0, CC0 y Apache-2.0), sin datos privados ni destilación de modelos con gating. Esto lo convierte en una alternativa reproducible y completamente abierta a `pyannote/segmentation-3.0`, que requiere aceptar condiciones y un token de acceso.

Su relevancia actual radica en que combina una huella de parámetros pequeña (36,66 MB en FP32 ONNX, 10,25 MB en INT8 dinámico) con métricas de diarización competitivas en benchmarks ciegos (12,18 % Strict DER en Synth-MLS-8lang, 7,79 % NIST DER en AMI Test IHM), lo que permite desplegarlo en CPU o GPU de consumo dentro de pipelines de diarización completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer base con entrada de features log-Mel Fbank (`fbank_conformer_base`), doble cabeza powerset + SCD a 50 Hz |
| Parametros totales | 9.348.072 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible como contexto de texto; ventana de audio de 10 s (500 tramas a 50 Hz) con solapamiento de chunk (step de 1 s en el ejemplo de la model card) |
| Tipos de cuantizacion | FP32 y INT8 dinámico (ONNX); 99,0 % de acuerdo por argmax entre FP32 e INT8 |
| Idiomas soportados | No disponibles (el benchmark usa audio multilingüe de MLS-8, pero no se declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model_fp32.onnx`, `model_int8.onnx`), safetensors, pesos JAX/Flax y PyTorch |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer (convolución + autoatención) de tamaño base, con 9,35 M de parámetros, que procesa características log-Mel Fbank y emite predicciones a 50 Hz, es decir, 500 tramas por ventana de 10 s. La salida se estructura como un contrato de doble cabeza: una cabeza powerset para la segmentación de hablante con solapamiento y una cabeza SCD para la detección de cambio de hablante a nivel de trama, con una ventana dilatada de agregación.

El entrenamiento se realizó desde cero sobre 167,8 h de datos de nivel "Tier-1 Permissive" (CC-BY-4.0, CC0 y Apache-2.0), sin datos privados ni destilación de modelos con gating. La función de pérdida combina Focal Loss con foco en solapamiento (Overlap-Focused Focal) y una pérdida SCD dilatada. El checkpoint se identifica como la mejor variante "from-scratch MLS-8" del proyecto. No se dispone de más detalle sobre hiperparámetros, composición exacta del dataset por fuente ni esquema de optimización más allá de lo indicado en la model card.

## Capacidades

- Segmentación de hablante a nivel de trama con salida compatible con RTTM mediante las utilidades del proyecto (`to_rttm`).
- Detección de actividad de voz (VAD).
- Detección de habla solapada (OSD), con F1 de 72,61 % en el conjunto de desarrollo.
- Detección de cambio de hablante (SCD) con resolución de 250 ms, con 61,11 % en dev y una mejora de 35,85 pp frente al baseline CE.
- Inferencia sobre ventanas de 10 s a 50 Hz, con solapamiento configurable por chunk y paso.
- Integración como modelo de segmentación en `diarizers` v2.0, que además asigna hablantes con ECAPA-TDNN y agrupación `powerset_ward`, sin oráculo de número de hablantes.
- Ejecución standalone en tres backends: ONNX sin JAX (`ONNXSegmenter`), PyTorch puro (`TorchSegmenter`) y JAX/Flax.
- No dispone de capacidades de generación de texto, razonamiento, tool calling ni multilingüismo textual; es un modelo puramente acústico.

## Casos de uso

- Transcripción de reuniones multipartícipe: el modelo segmenta el audio en tramas de hablante y solapamiento, y `diarizers` añade la asignación de identidades, generando un RTTM que se alinea con cada transcripción de ASR para etiquetar quién habla en cada segmento.
- Pipelines de subtitulado automático: la combinación de VAD y SCD permite cortar el audio en fronteras de hablante antes de pasar los segmentos al ASR, reduciendo errores de transcripción en puntos de transición y en tramos solapados.
- Analítica de calidad en centros de contacto: se puede ejecutar en CPU para medir tiempo de habla por participante, pausas y solapamiento a partir del RTTM generado, con un modelo de 10 MB en INT8 integrable en servidores sin GPU.
- Investigación en diarización abierta: el checkpoint funciona como línea base reproducible y sin gating para comparar nuevos métodos de agrupación o de asignación de hablantes sobre AMI y MLS-8.
- Preprocesado en dispositivos con recursos limitados: la versión INT8 dinámica (10,25 MB, 99 % de acuerdo por argmax) permite VAD y segmentación local en edge o en contenedores pequeños antes de enviar solo los segmentos relevantes a la nube.
- Evaluación de datos de audio para conjuntos de entrenamiento ASR: detectar y filtrar segmentos con solapamiento o con múltiples hablantes antes de añadir grabaciones a un corpus de entrenamiento de reconocimiento de voz.

## Benchmarks y rendimiento

Evaluación en `diarizers` v2.0 (`powerset_ward`, ECAPA-TDNN compartido, número de hablantes automático, sin oráculo de K):

| Benchmark | Metrica | Resultado | Referencia |
|---|---|---|---|
| Synth-MLS-8lang (40 recs, ciego) | Strict DER | 12,18 % | Mejor global MLS-8; -6,32 pp vs `pyannote/segmentation-3.0` |
| Synth-MLS-8lang (40 recs, ciego) | NIST DER | 7,62 % | - |
| Synth-MLS-8lang | SpkCntMAE | 0,325 | - |
| AMI Test IHM (16 reuniones, ciego) | Strict DER | 20,98 % | - |
| AMI Test IHM (16 reuniones, ciego) | NIST DER | 7,79 % | -1,14 pp vs CE |
| Dev (metricas de trama) | PIT Acc | 80,37 % | - |
| Dev (metricas de trama) | OSD F1 | 72,61 % | +4,52 pp vs CE |
| Dev (metricas de trama) | SCD@250ms | 61,11 % | +35,85 pp vs CE |

## Requisitos de hardware

- VRAM estimada: al tratarse de 9,35 M de parámetros, la inferencia cabe en cualquier GPU moderna con muy poco margen; en FP32 el fichero ONNX ocupa 36,66 MB y en INT8 10,25 MB, por lo que la memoria requerida ronda unos pocos cientos de MB a 1 GB incluyendo buffers de audio y activaciones.
- GPU recomendadas: cualquier GPU de consumo es suficiente (RTX 4060, RTX 4090); para despliegue en servidor se puede usar A100, H100 o L4, aunque el modelo no las necesita.
- CPU: es viable en CPU (el backend `TorchSegmenter` de ejemplo soporta `device="cpu"` y el ONNX INT8 está pensado para ello), lo que permite desplegarlo sin GPU.
- Opciones de despliegue: `diarizers` v2.0 como pipeline completo, `flaxsegment.ONNXSegmenter` (ONNX Runtime, sin JAX), `flaxsegment.torch_models.TorchSegmenter` (PyTorch) y pesos JAX/Flax. No se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo acústico).
- Latencia y throughput: no disponibles; la arquitectura procesa ventanas de 10 s a 50 Hz con paso de 1 s, pero no se publican cifras de latencia ni de audio procesado por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wq2012/flaxsegment-fbank-conformer-base-focal-scd | 9,35 M | 10 s por ventana, 50 Hz | 12,18 % Strict DER (MLS-8); 7,79 % NIST DER (AMI IHM) | Apache-2.0 | Abierta, sin token |
| pyannote/segmentation-3.0 | No disponible en la informacion | No disponible | Referenciado en la model card: 6,32 pp peor en Strict DER que este modelo | Gated (requiere aceptar condiciones y `HF_TOKEN`) | Con gating |
| Variante CE de FlaxSegment (misma familia) | No disponible | 10 s / 50 Hz | OSD F1 4,52 pp peor; SCD@250ms 35,85 pp peor; AMI NIST DER 1,14 pp peor | Apache-2.0 | Abierta |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de segmentacion o diarizacion fuera de los citados.

## Limitaciones y advertencias

- El modelo no asigna identidades de hablante por sí solo: requiere un pipeline de agrupacion (como `diarizers` con ECAPA-TDNN) para producir diarizacion completa.
- Los errores de frontera se miden a resolucion de 250 ms; SCD@250ms de 61,11 % indica que las transiciones de hablante no son perfectas y afectan al DER Strict (20,98 % en AMI IHM, considerablemente mayor que el NIST DER de 7,79 %).
- El entrenamiento usa 167,8 h de audio publico, un volumen limitado frente a modelos entrenados con miles de horas, lo que puede degradar el rendimiento en dominios acusticos alejados de MLS y AMI (microfonos lejanos, ruido industrial, canales telefonicos).
- No se declara la lista de idiomas soportados; aunque el benchmark cubre MLS-8 (multilingue), no hay garantia por idioma.
- No se documentan analisis de sesgos por genero, edad o acento; el rendimiento puede variar segun la composicion demografica de los hablantes.
- El modelo no genera texto, por lo que no hay riesgo de alucinacion textual, pero si de errores de segmentacion (falsos positivos de actividad de voz o de cambio de hablante) que se propagan al RTTM.
- La licencia Apache-2.0 permite uso comercial sin gating; no obstante, los datos de entrenamiento tienen licencias CC-BY-4.0, CC0 y Apache-2.0, por lo que conviene verificar el cumplimiento de atribucion de las fuentes CC-BY en productos derivados.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado y actualizado el 2027-01-01, por lo que se trata de un checkpoint muy reciente sin validacion comunitaria extendida.
- La cuantizacion INT8 dinamica reduce el acuerdo de argmax al 99,0 %, lo que introduce una pequena deriva respecto al modelo FP32 que debe tenerse en cuenta en evaluaciones estrictas.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/flaxsegment-fbank-conformer-base-focal-scd
- Coleccion FlaxSegment: https://huggingface.co/collections/wq2012/flaxsegment
- Repositorio FlaxSegment: https://github.com/wq2012/FlaxSegment
- Repositorio diarizers: https://github.com/diarizers-community/diarizers
- Modelo de referencia citado: `pyannote/segmentation-3.0` (con gating; no se proporciona URL en la informacion disponible)
