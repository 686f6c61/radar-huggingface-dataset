# wq2012/flaxsegment-sincnet-bilstm

## Resumen

FlaxSegment SincNet-BiLSTM es un modelo de segmentacion de hablantes (speaker segmentation) de 1,47 millones de parametros desarrollado por wq2012 y publicado bajo licencia Apache-2.0. Resuelve tres tareas conjuntas sobre audio: deteccion de actividad de voz (VAD), deteccion de habla solapada (OSD) y deteccion de cambio de hablante a nivel de trama (SCD), emitiendo etiquetas a 50 Hz (500 tramas por cada 10 segundos de audio) mediante una cabeza dual con contrato "powerset + SCD".

Es relevante porque es un checkpoint "clean-room" entrenado exclusivamente con 167,8 horas de datos de habla publicos de permisos abiertos (CC-BY-4.0, CC0, Apache-2.0), sin datos privados ni destilacion de modelos con acceso restringido, y sin requerir token de Hugging Face. Se distribuye en tres formatos (Flax/JAX, ONNX y PyTorch), con una variante cuantizada a int8 que alcanza 43,0x tiempo real en 2 hilos de CPU con un 99,4% de acuerdo en argmax frente al modelo fp32. Su tamano reducido (1,47M de parametros, 5,5 MB en int8) lo hace apto para pipelines de diarizacion en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SincNet-BiLSTM (encoder SincNet + BiLSTM, 50 Hz, cabeza dual powerset + SCD) |
| Parametros totales | 1.473.472 (1,47M) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (procesa audio por ventanas de 10 s con paso de 1 s en el ejemplo de uso) |
| Tipos de cuantizacion | fp32 (ONNX, 5,64 MB) e int8 (ONNX, 5,51 MB) |
| Idiomas soportados | No disponible (modelo acustico independiente del idioma; evaluado en Synth-MLS-8lang) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors, ONNX (fp32 e int8), pesos Flax y PyTorch |

## Arquitectura y entrenamiento

La arquitectura `sincnet_bilstm` combina un encoder SincNet, que emplea filtros de banda parametricos sobre la forma de onda, con una capa BiLSTM sobre tramas de 50 Hz (500 tramas por cada 10 segundos de audio). La salida se genera con una cabeza dual que combina un contrato powerset para las tareas de segmentacion y una cabeza especifica de deteccion de cambio de hablante (SCD).

El entrenamiento utiliza datos de "Tier-1 Permissive": 167,8 horas de conjuntos de habla publicos bajo CC-BY-4.0, CC0 y Apache-2.0, sin datos privados y sin destilacion de modelos con acceso restringido. La funcion de perdida es entropia cruzada estandar sobre powerset (Powerset Cross-Entropy). No se indica en la informacion disponible si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Deteccion de actividad de voz (VAD) a nivel de trama.
- Deteccion de habla solapada (OSD).
- Deteccion de cambio de hablante (SCD) a nivel de trama a 50 Hz.
- Segmentacion de hablantes (speaker segmentation) por ventanas de audio.
- Salida en formato RTTM mediante la API de `flaxsegment` y del pipeline `diarizers`.
- Inferencia sin token de Hugging Face y sin dependencia de JAX usando el export ONNX.
- Integracion con pipelines de diarizacion completos (`diarizers.DiarizersPipeline` con `powerset_ward` y embeddings ECAPA-TDNN).
- Capacidad de cuantizacion int8 con 99,4% de acuerdo en argmax respecto a fp32.
- No se documentan capacidades de generacion de texto, codigo, vision, tool calling ni agentes: es un modelo exclusivamente acustico.

## Casos de uso

- Diarizacion de reuniones en CPU: el modelo segmenta el audio en ventanas de 10 s con paso de 1 s y un pipeline `diarizers` completa la asignacion de hablantes; con 43,0x tiempo real en 2 hilos de CPU permite procesar grabaciones largas sin GPU.
- Analisis de reuniones tipo AMI: el modelo fue evaluado en AMI Test IHM (16 reuniones ciegas) con 10,71% NIST DER, lo que lo hace candidato para transcripcion con atribucion de hablante en entornos corporativos.
- Detectores de solapamiento en grabaciones de llamadas: la cabeza OSD identifica tramos donde dos hablantes se superponen (OSD F1 62,40% en metrica de trama de desarrollo), util para control de calidad de audio y analisis forense.
- Preprocesado de corpus multilingues: fue evaluado en Synth-MLS-8lang (22,48% Strict / 16,25% NIST DER), por lo que sirve para segmentar audio de ocho idiomas antes de etapas de ASR.
- Integracion en pipelines de transcripcion con marca de hablante: el modelo se usa como etapa de segmentacion previa al reconocedor de voz, alimentando RTTM que luego se cruza con las transcripciones.
- Despliegue en dispositivos con memoria limitada: el modelo int8 de 5,51 MB cabe en entornos de borde y Raspberry Pi, lo que permite procesar audio local sin nube.
- Control de calidad en plataformas de podcasting: detecta cambios de hablante y silencios de forma rapida para generar capitulos, notas o marcas temporales.

## Benchmarks y rendimiento

Evaluado dentro de `diarizers` v2.0 con `powerset_ward`, conteo de hablantes automatico y sin valor oracle de K:

| Evaluacion | Resultado |
|---|---|
| Synth-MLS-8lang (40 grabaciones, ciego) | 22,48% Strict DER / 16,25% NIST DER |
| AMI Test IHM (16 reuniones, ciego) | 24,54% Strict DER / 10,71% NIST DER |
| Dev PIT Accuracy | 77,36% |
| Dev OSD F1 | 62,40% |
| Dev SCD@250ms | 22,85% |
| Rendimiento CPU (int8, 2 hilos) | 43,0x tiempo real |
| Acuerdo argmax int8 vs fp32 | 99,4% |

## Requisitos de hardware

- Modelo de 1,47M de parametros: memoria de pesos de aproximadamente 5,5 MB en int8 y 5,64 MB en fp32 (ONNX). La VRAM adicional para activaciones es despreciable.
- Cabe en cualquier GPU consumer: GTX 1650, RTX 3060, RTX 4090, incluso en CPU pura.
- GPU recomendadas: no requiere GPU; para lotes masivos se puede usar cualquier GPU NVIDIA con CUDA via ONNX Runtime o PyTorch.
- Rendimiento en CPU: 43,0x tiempo real con `model_int8.onnx` en 2 hilos; con fp32 el rendimiento es inferior (no se documenta cifra exacta).
- Opciones de despliegue: `diarizers.DiarizersPipeline`, `flaxsegment.ONNXSegmenter` (sin JAX) y `flaxsegment.torch_models.TorchSegmenter` (PyTorch puro en CPU/GPU). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: 43,0x tiempo real en CPU con 2 hilos; latencia por ventana depende del `chunk_duration_sec` (ejemplo: 10 s).

## Comparativa con modelos similares

No se dispone de una comparativa directa con otros modelos de segmentacion publicados en la informacion proporcionada. Los modelos de diarizacion tipicos (por ejemplo, pipelines basados en pyannote o NeMo) no aportan aqui datos verificables que permitan comparar parametros, DER y licencia de forma justa. Se indica, por tanto:

| Modelo | Parametros | Contexto | DER / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FlaxSegment SincNet-BiLSTM | 1,47M | No disponible | 10,71% NIST DER en AMI Test IHM | Apache-2.0 | Hugging Face, sin token |
| Alternativas de diarizacion | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Es un modelo pequeno (1,47M) entrenado con 167,8 horas; el SCD@250ms es bajo (22,85%) y el OSD F1 (62,40%), moderados, por lo que puede fallar en audio ruidoso, reverberante o con muchos hablantes.
- El DER en Synth-MLS-8lang es notablemente peor (22,48% Strict) que en AMI (24,54% Strict), lo que sugiere caida de precision en escenarios multilingues o de dominio distinto.
- No se dispone de evaluacion por idioma ni de sesgos documentados; el uso en produccion con datos muy diferentes a los corpus de entrenamiento (CC-BY-4.0/CC0/Apache-2.0) puede degradar el rendimiento sin aviso.
- Requiere un pipeline adicional (`diarizers` con ECAPA-TDNN o un modelo de embeddings) para asignar identidades reales a los hablantes; este checkpoint solo segmenta y detecta cambios.
- No debe usarse como unico sistema de identificacion biométrica de hablantes; solo etiqueta tramos y cambios, no identidades.
- La licencia Apache-2.0 permite uso comercial sin gating, pero el autor no ofrece garantias de exactitud ni soporte.
- Los resultados de benchmark son ciegos y sin K oracle, por lo que la comparacion con pipelines que si emplean K oracle puede ser desfavorable.
- No hay datos publicados de latencia ni de consumo energetico fuera del entorno de 2 hilos de CPU indicado.

## Enlaces

- Hugging Face: https://huggingface.co/wq2012/flaxsegment-sincnet-bilstm
- Coleccion FlaxSegment: https://huggingface.co/collections/wq2012/flaxsegment
- Repositorio FlaxSegment: https://github.com/wq2012/FlaxSegment
- Repositorio diarizers: https://github.com/diarizers-community/diarizers
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
