# wq2012/flaxsegment-fbank-conformer-small

## Resumen

FlaxSegment Fbank-Conformer-Small es un modelo de segmentacion de hablantes (speaker segmentation) de 3,59 millones de parametros desarrollado por wq2012 dentro del ecosistema FlaxSegment y compatible con la libreria `diarizers` v2.0. Resuelve cuatro tareas clasicas del preprocesado de audio para diarizacion: deteccion de actividad de voz (VAD), deteccion de habla solapada (OSD), deteccion de cambio de hablante a nivel de trama (SCD) y segmentacion de hablantes mediante un contrato de doble cabeza powerset + SCD a 50 Hz (500 tramas por cada 10 segundos de audio).

Su relevancia inmediata es doble: por un lado, es un checkpoint completamente abierto bajo licencia Apache-2.0 entrenado exclusivamente con 167,8 horas de datasets publicos permisivos (CC-BY-4.0, CC0 y Apache-2.0), sin datos privados ni destilacion de modelos con acceso restringido; por otro, ofrece una version ONNX cuantizada en INT8 de solo 4,59 MB que mantiene el 99,6% de acuerdo en argmax y funciona a 32,6 veces tiempo real sobre 2 hilos de CPU. Esto lo convierte en una pieza adecuada para pipelines de diarizacion en produccion con requisitos de peso y coste computacional muy bajos, sin necesidad de token de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (fbank_conformer_small), contrato de doble cabeza powerset + speaker change detection a 50 Hz |
| Parametros totales | 3.594.344 (3,59 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de 10 s, 500 tramas, con paso configurable, por ejemplo 1 s) |
| Tipos de cuantizacion | FP32 (ONNX, 14,67 MB) e INT8 (ONNX, 4,59 MB) |
| Idiomas soportados | no disponible (modelo acustico independiente del idioma; evaluado en Synth-MLS-8lang con 8 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8); soporte JAX/Flax y PyTorch |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `fbank_conformer_small`, es decir, un Conformer pequeno que opera sobre caracteristicas log-mel filterbank (fbank) y emite predicciones a 50 Hz, con 500 tramas por ventana de 10 segundos. Sobre esa salida se define un contrato de doble cabeza: una cabeza de segmentacion tipo powerset para asignar hablantes (hasta un numero fijo de hablantes simultaneos) y una cabeza de deteccion de cambio de hablante (SCD) a nivel de trama. El entrenamiento utiliza entropia cruzada powerset estandar (Powerset Cross-Entropy).

Los datos de entrenamiento provienen del conjunto denominado Tier-1 Permissive, con 167,8 horas de audio procedente de datasets publicos bajo licencias CC-BY-4.0, CC0 y Apache-2.0. La model card indica explicitamente que no se han usado datos privados ni destilacion desde modelos con acceso restringido. No se documenta en la informacion disponible el uso de RLHF, DPO ni otras etapas de ajuste por preferencias, lo cual es coherente con un modelo puramente acustico de segmentacion.

## Capacidades

- Deteccion de actividad de voz (VAD) a nivel de trama.
- Deteccion de habla solapada (overlapped speech detection, OSD).
- Deteccion de cambio de hablante (speaker change detection, SCD) a nivel de trama, con evaluacion reportada a 250 ms.
- Segmentacion de hablantes (speaker segmentation) con contrato de doble cabeza powerset + SCD.
- Salida en formato RTTM a traves de `diarizers` v2.0 o del propio paquete `flaxsegment`.
- Integracion como etapa de segmentacion dentro de un pipeline de diarizacion completo (`powerset_ward` con embeddings ECAPA-TDNN).
- Ejecucion sin JAX mediante ONNX (`flaxsegment.ONNXSegmenter`) o en PyTorch puro (`flaxsegment.torch_models.TorchSegmenter`).
- Procesamiento por ventanas deslizantes con duracion de chunk y paso configurables (por ejemplo, 10 s de chunk y 1 s de paso).
- Operacion en CPU con cuantizacion INT8 a 32,6 veces tiempo real usando 2 hilos.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling; es un modelo exclusivamente acustico.

## Casos de uso

- Diarizacion de reuniones corporativas: el modelo actua como primera etapa que segmenta quien habla y cuando sobre grabaciones de sala (evaluado en AMI Test IHM con 9,51% NIST DER); su ventana de 10 s con paso de 1 s permite cubrir reuniones largas por streaming sin cargar todo el audio en memoria.
- Transcripcion con etiquetas de hablante en pipelines ASR: al generar RTTM, se puede alinear la salida con un sistema de reconocimiento de voz para producir transcripciones tipo "Hablante 1: ...", usando el pipeline `diarizers` con `to_rttm`.
- Analisis de llamadas de atencion al cliente: el OSD y el SCD permiten detectar interrupciones y cambios de turno, utiles para metricas de calidad y para separar agente y cliente antes de aplicar un ASR.
- Despliegue en dispositivos o entornos sin GPU: la version INT8 de 4,59 MB a 32,6 veces tiempo real en 2 hilos de CPU permite ejecutar segmentacion en raspberry, portatiles o contenedores con CPU limitada, sin dependencias de JAX.
- Preprocesado de datasets de audio a gran escala: con 167,8 horas de entrenamiento y licencia Apache-2.0, el modelo se puede usar para etiquetar automaticamente corpus propios (VAD, solapamientos, cambios de hablante) antes de entrenar otros sistemas.
- Investigacion en diarizacion end-to-end: al estar disponible en Flax, PyTorch y ONNX, sirve como baseline reproducible y como modulo de segmentacion intercambiable dentro de experimentos con `powerset_ward` y ECAPA-TDNN.
- Filtrado de audio no verbal en grabaciones de campo: la cabeza de VAD permite descartar silencios y ruido antes de etapas costosas de reconocimiento o de embeddings de hablante.
- Deteccion de habla solapada en analisis de debates o entrevistas multiparticipante: el OSD con F1 de 65,61% en el conjunto de desarrollo permite marcar tramos donde dos o mas personas hablan a la vez.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados dentro de `diarizers` v2.0 con `powerset_ward`, ECAPA-TDNN compartido, conteo automatico de hablantes y sin oraculo de K:

| Conjunto | Metrica | Valor |
|---|---|---|
| Synth-MLS-8lang (40 grabaciones, blind) | Strict DER | 14,62% |
| Synth-MLS-8lang (40 grabaciones, blind) | NIST DER | 9,78% |
| Synth-MLS-8lang (40 grabaciones, blind) | SpkCntMAE | 0,350 |
| AMI Test IHM (16 reuniones, blind) | Strict DER | 23,62% |
| AMI Test IHM (16 reuniones, blind) | NIST DER | 9,51% |
| AMI Test SDM (16 reuniones, far-field blind) | Strict DER | 28,41% |
| AMI Test SDM (16 reuniones, far-field blind) | NIST DER | 13,96% |
| Dev (metricas por trama) | PIT Acc | 76,63% |
| Dev (metricas por trama) | OSD F1 | 65,61% |
| Dev (metricas por trama) | SCD@250ms | 22,84% |

No se han publicado en la informacion disponible resultados de benchmarks tipo MMLU, HumanEval o GSM8K, ya que no aplican a un modelo acustico de segmentacion.

## Requisitos de hardware

- VRAM estimada para inferencia: practicamente nula; el modelo pesa 14,67 MB en FP32 y 4,59 MB en INT8, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) o acelerador dedicado puede ejecutarlo, pero el caso de uso principal es CPU.
- Cabe en GPU consumer: si, en todas; incluso en CPU de bajo consumo.
- Opciones de despliegue: ONNX Runtime via `flaxsegment.ONNXSegmenter`, PyTorch puro via `flaxsegment.torch_models.TorchSegmenter`, JAX/Flax nativo, e integracion en pipeline `diarizers` v2.0. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 32,6 veces tiempo real sobre 2 hilos de CPU en la version INT8; no se proporcionan cifras de latencia absoluta ni throughput en GPU en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlaxSegment Fbank-Conformer-Small | 3,59 M | ventana de 10 s, paso configurable | NIST DER 9,51% en AMI IHM; 9,78% en Synth-MLS-8lang | Apache-2.0 | Hugging Face, sin token |
| Modelos de segmentacion de pyannote (referencia de la libreria) | no disponible en la informacion | no disponible | no disponible | se requiere aceptar condiciones en Hugging Face (token) | Hugging Face con acceso restringido |
| Modelos de segmentacion de diarizers (genericos) | no disponible | no disponible | no disponible | segun el modelo | Hugging Face |

No se dispone de cifras comparativas detalladas de otros modelos de segmentacion en la informacion proporcionada; la comparativa se limita a los extremos documentados por la propia model card (ausencia de token y licencia Apache-2.0 frente a checkpoints con acceso restringido).

## Limitaciones y advertencias

- El rendimiento en campo lejano (AMI SDM, 13,96% NIST DER / 28,41% Strict DER) es sensiblemente peor que en sala cercana (AMI IHM, 9,51% / 23,62%), por lo que no es recomendable como unica etapa en escenarios de microfono distante.
- El SCD@250ms en el conjunto de desarrollo es de solo 22,84%, lo que indica una deteccion de cambio de hablante debil; conviene apoyarse en la cabeza powerset y en embeddings posteriores.
- El OSD F1 en desarrollo (65,61%) implica un numero apreciable de falsos positivos y negativos en solapamientos, lo que puede afectar a pipelines que dependan de detectar interrupciones.
- El conteo de hablantes es automatico y presenta un error medio de 0,350 hablantes en Synth-MLS-8lang; en grabaciones con muchos participantes puede desviarse.
- Modelo acustico independiente del idioma pero entrenado con 167,8 horas de audio predominantemente en ingles y otros idiomas de MLS; su comportamiento en castellano y en acentos no estandar no esta validado en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial y no comercial sin restricciones de token, pero no incluye garantias; el modelo se distribuye tal cual.
- La cuantizacion INT8 conserva el 99,6% de acuerdo en argmax, por lo que existe una pequena perdida de precision frente a FP32 que puede notarse en tareas sensibles.
- No se han documentado sesgos especificos mas alla de los derivados de los datasets publicos de entrenamiento, pero el corpus incluye principalmente audio de dominio publico con posibles sesgos demograficos y de canal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wq2012/flaxsegment-fbank-conformer-small
- Repositorio FlaxSegment: https://github.com/wq2012/FlaxSegment
- Repositorio diarizers: https://github.com/diarizers-community/diarizers
- Coleccion FlaxSegment en Hugging Face: https://huggingface.co/collections/wq2012/flaxsegment
