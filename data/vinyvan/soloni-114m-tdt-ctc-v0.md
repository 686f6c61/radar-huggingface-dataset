# VinyVan/soloni-114m-tdt-ctc-v0

## Resumen

`soloni-114m-tdt-ctc-v0` es un modelo de reconocimiento automático del habla (ASR) en bambara (`bm`) desarrollado por VinyVan a partir de un ajuste fino del modelo `nvidia/parakeet-tdt_ctc-110m`. Emplea una arquitectura híbrida FastConformer TDT-CTC con aproximadamente 114 millones de parámetros, orientada a transcripción de voz en una lengua con recursos limitados.

El modelo resuelve la transcripción de audio en bambara, para la que existen pocos sistemas públicos de ASR de calidad. Es relevante porque proporciona una base abierta (licencia CC-BY-4.0) para idiomas africanos de bajos recursos, entrenada sobre el conjunto `RobotsMali/bam-asr-early` de 37 horas de habla transcrita.

Se trata de una versión experimental (`v0`) publicada como parte de un esfuerzo de investigación en curso. No genera puntuación ni mayúsculas, ya que esas marcas no estaban presentes en los datos de entrenamiento. El repositorio de pesos ocupa aproximadamente 0,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer hibrido con decodificadores TDT (Transducer) y CTC |
| Parametros totales | ~114 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio; entrada tipica de ASR basada en ventanas de audio de 16 kHz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Bambara (`bm`) unicamente |
| Licencia | CC-BY-4.0 |
| Formato de pesos | No especificado; libreria NeMo (PyTorch/.nemo) |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura híbrida FastConformer-TDT-CTC. FastConformer es una variante optimizada de Conformer con downsampling convolucional separado en profundidad de factor 8. El modelo incorpora dos decodificadores independientes pero entrenados conjuntamente: un decodificador TDT autorregresivo y un decodificador convolucional con perdida CTC.

El ajuste fino se realizo con NVIDIA NeMo durante 16.296 pasos sobre el modelo base `nvidia/parakeet-tdt_ctc-110m`. El tokenizador se entrenó sobre las transcripciones del conjunto de entrenamiento de `RobotsMali/bam-asr-early`. El modelo se ajustó sobre ese mismo conjunto, compuesto por 37 horas de habla en bambara transcrita, derivado mayoritariamente (~87%) del conjunto Jeli-ASR. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Transcripcion de voz en bambara con audio de entrada de 16 kHz mono; el preprocesador del modelo realiza reescalado si se aportan muestras a mayor frecuencia.
- Decodificacion dual: rama TDT (por defecto) y rama CTC, seleccionables en inferencia.
- Salida como objeto hipotesis con cadena de texto transcrita.
- No genera puntuacion ni mayusculas (ausentes en el entrenamiento).
- No dispone de soporte documentado de tool calling, agentes, vision ni audio multimodal.
- Capacidad multilingue limitada al bambara.

## Casos de uso

- Transcripcion de audio de investigacion en linguistica africana: permite convertir grabaciones de campo en texto para analisis fonetico y lexico en bambara, dado que el modelo esta disenado para habla de baja disponibilidad de recursos.
- Sistemas de accesibilidad para hablantes de bambara: integracion en aplicaciones de subtitulado o dictado por voz para comunidades con escasa cobertura de ASR comercial.
- Generacion de datos etiquetados para entrenar modelos posteriores: transcripcion masiva de audios no etiquetados que luego pueden revisarse manualmente y servir como datos adicionales.
- Atencion ciudadana o servicios publicos en zonas donde se habla bambara: transcripcion de llamadas o mensajes de voz para su posterior indexacion y busqueda.
- Procesamiento de archivos de archivo oral (entrevistas, tradicion oral): conversion a texto para catalogacion y busqueda dentro de fondos documentales.
- Integracion en pipelines NeMo de investigacion comparativa: evaluacion de WER/CER frente a otros modelos sobre `RobotsMali/bam-asr-early` y `RobotsMali/nyana-eval`.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), WER y CER en porcentaje con decodificacion greedy y sin modelo de lenguaje externo:

| Benchmark | Decoding | WER (%) | CER (%) |
|---|---|---|---|
| Bam ASR Early | CTC | 40,56 | 22,01 |
| Nyana Eval | CTC | 40,75 | 24,70 |
| Bam ASR Early | TDT | 36,58 | 21,41 |
| Nyana Eval | TDT | 47,10 | 31,27 |

Nota: los datos del model-index oficial recogen para Bam ASR Early (split test) WER 36,5887 y CER 21,4189 (rama TDT), y para Nyana Eval WER 40,75 y CER 24,711 (rama CTC). Los resultados completos por rama figuran en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano (~114 M de parametros) es un modelo pequeno que deberia caber en GPU consumer con cuantizacion en FP16 (estimacion orientativa no confirmada).
- GPU recomendadas: no disponible. La model card senala que la decodificacion TDT usa CUDA Graphs por defecto y que no todas las GPU o versiones de CUDA lo soportan; en caso de error (`RuntimeError: CUDA error: invalid argument`) debe desactivarse `use_cuda_graph_decoder`.
- Cabeza en GPU consumer: probable, aunque no se ofrecen datos confirmados.
- Opciones de despliegue: NVIDIA NeMo (`nemo-toolkit['asr']`), con `EncDecHybridRNNTCTCBPEModel.from_pretrained`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo ASR NeMo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `VinyVan/soloni-114m-tdt-ctc-v0` | ~114 M | No disponible (ASR) | WER 36,58 / CER 21,41 (Bam ASR Early, TDT) | CC-BY-4.0 | Hugging Face |
| `nvidia/parakeet-tdt_ctc-110m` (modelo base) | ~110 M | No disponible (ASR) | No disponible en la informacion | No disponible en la informacion | Hugging Face |
| Otros modelos de ASR en bambara | No disponible | No disponible | No disponible | No disponible | No disponible |

En la informacion disponible no se documentan otros modelos comparables especificos para bambara; el unico punto de comparacion claro es el modelo base de NVIDIA, del que no se aportan metricas.

## Limitaciones y advertencias

- Modelo experimental (version `v0`) parte de un esfuerzo de investigacion en curso; se esperan versiones mejoradas.
- Generalizacion limitada segun el propio autor: puede no funcionar bien en todas las condiciones de habla y dialectos.
- No genera puntuacion ni mayusculas, lo que limita la calidad del texto transcrito en produccion.
- Riesgo de alucinacion o errores de transcripcion inherente a ASR, con WER de entre ~36% y ~47% segun la rama y el conjunto de evaluacion.
- Solo soporta bambara (`bm`); no es multilingue.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero el autor indica que se publica principalmente con fines de investigacion.
- La decodificacion TDT con CUDA Graphs puede fallar en algunas GPU/versiones de CUDA; es necesario desactivarla si se produce error.
- Los resultados de benchmark son numeros greedy sin modelo de lenguaje externo y estan marcados como no verificados.

## Enlaces

- Hugging Face: https://huggingface.co/VinyVan/soloni-114m-tdt-ctc-v0
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt_ctc-110m
- Dataset de entrenamiento: https://huggingface.co/datasets/RobotsMali/bam-asr-early
- Repositorio de codigo de ajuste fino: https://github.com/RobotsMali-AI/bambara-asr/
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Documentacion FastConformer: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
