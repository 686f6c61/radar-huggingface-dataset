# tonydamage/parakeet-tdt-0.6b-v3-sk-onnx

## Resumen

`tonydamage/parakeet-tdt-0.6b-v3-sk-onnx` es una exportacion a ONNX en INT8 del modelo de reconocimiento automatico del habla `kinit/parakeet-tdt-0.6b-v3-sk`, un ajuste fino al eslovaco realizado por el equipo de KInIT (Instituto Kempelen de Tecnologias Inteligentes) sobre el modelo base `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA. El modelo emplea la arquitectura NeMo Conformer con decodificacion TDT (Token-and-Duration Transducer) y ronda los 0,6 mil millones de parametros.

La relevancia de esta publicacion es practica: ofrece los grafos ONNX ya convertidos (encoder, decoder-joint y preprocesador de 128 mel) en un formato consumido por el motor Parakeet de Meetily sobre ONNX Runtime en CPU, lo que permite transcripcion de audio en eslovaco sin GPU ni dependencias de PyTorch. La conversion INT8 mantiene la fidelidad numerica respecto al checkpoint NeMo en FP32 segun la verificacion del autor.

No se han modificado los pesos ni el tokenizador respecto al modelo base; es exclusivamente una distribucion de artefactos de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Conformer con decodificacion TDT (Token-and-Duration Transducer) |
| Parametros totales | aproximadamente 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinamico (grafo ONNX); FP32 tambien incluido en el repo |
| Idiomas soportados | eslovaco (sk) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (opset 20) |

Artefactos incluidos en el repositorio (tamano total del repo: 0,9 GB):

| Archivo | Tamano (bytes) |
|---|---|
| `encoder-model.int8.onnx` | 862.627.434 |
| `decoder_joint-model.int8.onnx` | 23.543.873 |
| `nemo128.onnx` | 139.764 |
| `vocab.txt` | 93.939 |
| `config.json` | 252 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Parakeet TDT 0.6B v3 de NVIDIA: un encoder Conformer (convoluciones + atencion, estilo NeMo) y un cabezal de decodificacion TDT, que predice conjuntamente tokens y duraciones. El ajuste al eslovaco fue realizado por KInIT sobre el checkpoint base.

La exportacion a ONNX se realizo en tres pasos segun la model card: restauracion del checkpoint `.nemo` con NeMo 3.1, exportacion de grafos en FP32 mediante `NemoASR.export` de `onnx-asr` (con `torch.export`, opset 20) y conversion dinamica a INT8 con el script `wrappers.convert`. No se modificaron los pesos; el tokenizador es identico al del modelo base. No se detallan datos de entrenamiento (volumen de tokens, composicion del corpus ni uso de RLHF/DPO) en la informacion disponible.

## Capacidades

- Reconocimiento automatico del habla (ASR) en eslovaco, con salida de texto transcrito.
- Decodificacion TDT, que modela explicitamente duraciones de token.
- Preprocesador NeMo de 128 mel incluido como grafo ONNX (`nemo128.onnx`).
- Formato orientado a inferencia en CPU mediante ONNX Runtime.
- Normalizacion inversa de texto (ITN) para formatos numericos (observada en las diferencias benignas de la verificacion).
- No se documentan capacidades de vision, audio clasificacion, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones en eslovaco: el modelo puede integrarse en el motor Parakeet de Meetily (ONNX Runtime, CPU) para generar actas o subtitulos sin GPU.
- Subtitulado de contenido audiovisual eslovaco: la exportacion ONNX permite ejecutar la transcripcion en servidores sin acelerador dedicado.
- Procesamiento por lotes de audio en pipelines de datos: los grafos ONNX son invocables desde Python/ONNX Runtime para transcribir corpus completos y construir datasets etiquetados.
- Archivado y busqueda de audio: convertir grabaciones en texto indexable para motores de busqueda o sistemas de gestion documental en eslovaco.
- Asistencia a personas con discapacidad auditiva: subtitulado en tiempo casi real en entornos con CPU, dado el tamano contenido del modelo.
- Integracion en aplicaciones de escritorio o edge: el tamano del repo (0,9 GB) y la ejecucion en CPU facilitan su despliegue local sin dependencias de CUDA.
- Validacion de sistemas ASR: uso como referencia para comparar transcripciones frente a otros motores en eslovaco (la model card reporta WER/CER en un conjunto de prueba).

## Benchmarks y rendimiento

El autor proporciona una verificacion propia sobre 30 enunciados eslovacos sintetizados con ElevenLabs (3 voces, 5 dominios: texto plano, numeros, nombres, forma larga y cambio de codigo), comparando frente a la referencia NeMo FP32 del mismo checkpoint:

| Sistema | WER | CER |
|---|---|---|
| Referencia NeMo FP32 | 5,68 % | 5,06 % |
| ONNX INT8 | 5,33 % | 4,40 % |
| GGUF Q8_0 | 5,68 % | 5,06 % |

De los 30 enunciados, 26 fueron identicos byte a byte a FP32 en INT8; las 4 diferencias benignas corresponden a formato ITN de numeros, guionado y un error de mayuscula. El GGUF Q8_0 fue identico byte a byte en 30/30. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, LibriSpeech, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint INT8 ocupa aproximadamente 886 MB en disco (862,6 MB encoder + 23,5 MB decoder-joint), por lo que la RAM necesaria para inferencia en CPU ronda 1-2 GB segun el framework.
- GPU recomendadas: no se especifican; el destino declarado es CPU con ONNX Runtime. Cualquier GPU con al menos 2 GB de memoria podria ejecutarlo, pero no se aportan datos.
- Cabe en GPU consumer: si, en cualquier GPU consumer con al menos 2 GB de VRAM (por el tamano del grafo INT8), aunque el caso de uso objetivo es CPU.
- Opciones de despliegue: ONNX Runtime (destino principal via motor Parakeet de Meetily), `onnx-asr`, y, segun la model card, existe una conversion GGUF Q8_0 distribuida por separado.
- Latencia y throughput: no disponible. Solo se reporta que la ejecucion se valida en CPU mediante ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tonydamage/parakeet-tdt-0.6b-v3-sk-onnx` | 0,6B | no disponible | WER 5,33 % / CER 4,40 % (30 enunciados sinteticos) | CC-BY-4.0 | Hugging Face, ONNX INT8 |
| `kinit/parakeet-tdt-0.6b-v3-sk` | 0,6B | no disponible | WER 5,68 % / CER 5,06 % (mismo conjunto, referencia FP32) | CC-BY-4.0 | Hugging Face, NeMo |
| `nvidia/parakeet-tdt-0.6b-v3` | 0,6B | no disponible | no disponible | CC-BY-4.0 | Hugging Face, modelo base |

La unica comparativa con datos proporcionados es frente a su modelo base en FP32 y a la variante GGUF Q8_0; no se dispone de comparativas frente a otros sistemas ASR eslovacos.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en eslovaco; el rendimiento en otros idiomas no esta caracterizado.
- La verificacion de calidad se basa en 30 enunciados sinteticos de ElevenLabs, no en audio real ni en corpus publicos estandar; el riesgo de alucinacion o errores en dominios reales (ruido, acentos, jerga) no esta medido.
- Requiere una anotacion `ModelSpec` adicional para que Meetily reconozca el modelo, ya que la deteccion de modelos de la aplicacion valida especificaciones con tamanos exactos de bytes.
- La licencia CC-BY-4.0 exige atribucion al modelo derivado, a KInIT y a NVIDIA en usos redistribuidos.
- No se documentan sesgos conocidos, limitaciones de longitud de contexto ni restricciones adicionales de uso comercial mas alla de la licencia CC-BY-4.0.

## Enlaces

- Hugging Face: https://huggingface.co/tonydamage/parakeet-tdt-0.6b-v3-sk-onnx
- Modelo base (ajuste eslovaco): https://huggingface.co/kinit/parakeet-tdt-0.6b-v3-sk
- Modelo base original NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio `onnx-asr`: https://github.com/istupakov/onnx-asr
- Repositorio Meetily: https://github.com/Zackriya-Solutions/meetily
