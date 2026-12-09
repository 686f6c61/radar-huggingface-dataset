# SonoJot/sonojot-parakeet-v2

## Resumen

SonoJot Parakeet v2 es un modelo de reconocimiento automatico del habla (ASR) multilingue publicado por SonoJot, derivado del modelo base `moondream/parakeet-ultra` y de la arquitectura upstream `nvidia/parakeet-tdt-0.6b-v3`. Se distribuye como un paquete ONNX de 4 bits (Gram-GPTQ) de 352,7 MB, disenado para ejecutarse exclusivamente en CPU mediante ONNX Runtime, sin necesidad de GPU. Cubre 25 idiomas europeos y esta pensado para despliegues ligeros donde el coste de infraestructura y el consumo de memoria son criticos.

La arquitectura es un FastConformer-TDT de 24 capas con feed-forward de 4096 dimensiones, cuantizado a INT8/4 bits y con los pesos del encoder externalizados en un fichero `.onnx.data` aparte. El modelo reporta un WER macro del 11,917 % sobre el conjunto completo FLEURS de 25 idiomas (20.146 utterances) y un WER macro del 3,979 % en el subconjunto EU5 (italiano, espanol, portugues, aleman, frances), con un rendimiento de 1.950 % en LibriSpeech test-clean.

Su relevancia actual reside en la combinacion de tamano reducido, consumo de memoria contenido (1.141 MB de pico VmHWM en audio de 60 segundos) y velocidad en CPU (hasta 70,3x en tiempo real con 4 hilos en un Ryzen 9 9900X), lo que lo hace adecuado para transcripcion en entornos sin acelerador hardware. La licencia CC-BY-4.0 permite uso comercial con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-TDT (24 capas, FF 4096), cuantizacion Gram-GPTQ 4-bit |
| Parametros totales | no disponible (el paquete ASR ONNX pesa 352,7 MB; el cabezal VAD upstream tiene 213.377 parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa audio de forma no streaming; evaluado con clips de 10, 30 y 60 s) |
| Tipos de cuantizacion | INT8 (`acc4`) y FP32 (`acc1`); pesos 4-bit Gram-GPTQ; encoder externalizado en `encoder.int8.onnx.data` |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (con datos externos `.onnx.data`), metadatos VAD en JSON |

## Arquitectura y entrenamiento

El modelo es un FastConformer con decodificacion TDT (Token-and-Duration Transducer), una variante de conformer que combina atencion por bloques con convoluciones depthwise y un decodificador transducer que predice conjuntamente tokens y duraciones. La red consta de 24 capas con feed-forward de 4096 dimensiones. La cuantizacion se realizo con Gram-GPTQ a 4 bits, y el paquete ONNX resultante mantiene el encoder en un fichero de datos externo para reducir el peso del grafo principal.

El entrenamiento parte de los pesos de `moondream/parakeet-ultra` (CC-BY-4.0), cuya arquitectura y tokenizer provienen de `nvidia/parakeet-tdt-0.6b-v3`. La calibracion de la cuantizacion uso 168 clips publicos estrictamente permisivos: 128 en ingles de `train_mini` (LibriSpeech CC-BY-4.0, AMI CC-BY-4.0, VoxPopuli CC0-1.0 y LoquaciousSet) y 40 clips multilingues de MLS (CC-BY-4.0). Las transcripciones de `train_mini` se generaron con `nvidia/parakeet-tdt-0.6b-v2` y se conservaron solo cuando coincidian con la referencia humana dentro de un umbral de error por fuente. No se documenta en la informacion disponible el uso de RLHF o DPO.

Una innovacion destacable es la regla de frontend "NeMo-Exact 128-Mel": el calculo de media y desviacion por caracteristica se restringe a `[:valid_T]` y las tramas finales se enmascaran a cero, lo que garantiza paridad con el preprocesado de NeMo. Ademas, el modelo exige opciones de sesion ORT especificas (`enable_cpu_mem_arena=False`, `enable_mem_pattern=False`, `set_denormal_as_zero="1"`, `intra_op_num_threads=4`, `inter_op_num_threads=1`) para reproducir el rendimiento medido.

## Capacidades

- Reconocimiento automatico del habla multilingue en 25 idiomas europeos, con especial robustez en el grupo EU5 (it, es, pt, de, fr).
- Transcripcion de audio de formato largo (evaluado hasta 60 segundos por clip) en modo no streaming.
- Reconocimiento de voz en ingles de alta precision: 1.950 % WER en LibriSpeech test-clean.
- Evaluacion en dominios concretos: dictado (1.902 % WER agregado) y reuniones (4.645 % WER agregado).
- Rendimiento en VoiceCodeBench CTEM del 80,63 % (con SSD v1), orientado a tareas de voz especificas.
- Inferencia puramente en CPU mediante ONNX Runtime, sin dependencia de GPU ni CUDA.
- Ejecucion con cuantizacion INT8 practicamente sin perdida frente a FP32 (3,979 % vs 3,968 % WER macro EU5).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio mas alla de ASR en la informacion disponible.
- No se documenta modo thinking ni capacidades de razonamiento en la informacion disponible.

## Casos de uso

- Transcripcion de reuniones y actas: el modelo logra un 4.645 % WER agregado en dominio de reunion y procesa clips de hasta 60 segundos con 1.141 MB de pico de memoria, lo que permite desplegarlo en servidores de bajo coste para generar actas automaticas.
- Dictado por voz en aplicaciones de escritorio: con 1.902 % WER agregado en dictado y velocidad de 70,3x en tiempo real, puede integrarse en herramientas de escritorio que transcriben en local sin GPU.
- Subtitulado multilingue de contenido europeo: al cubrir 25 idiomas con un WER macro del 11,917 % en FLEURS, es adecuado para generar subtitulos en plataformas que operan en varios paises de la UE.
- Atencion al cliente por voz en CPU: el bajo consumo de memoria (1.141 MB) y la ejecucion sin acelerador permiten desplegar transcripcion en contenedores ligeros junto a pipelines de analitica de llamadas.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: la velocidad de 51,3x en clips de 60 segundos con 4 hilos hace viable transcribir grandes volumenes en hardware commodity.
- Investigacion en ASR multilingue de bajo recurso: al ser un paquete ONNX reproducible con reglas de frontend documentadas, sirve como base para experimentos de cuantizacion y evaluacion en idiomas minoritarios (hr, sl, lv, lt, et, mt, el).
- Cumplimiento y auditoria de grabaciones: la licencia CC-BY-4.0 y la ejecucion local permiten transcribir audio sensible sin enviarlo a servicios en la nube.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| FLEURS 25 idiomas, WER macro (20.146 utts) | 11,917 % |
| FLEURS EU5, WER macro (4.230 utts) | 3,979 % |
| FLEURS EU5, WER agrupado | 3,912 % |
| FLEURS EU5 por idioma | it 2,51 %; es 3,22 %; pt 4,39 %; de 4,71 %; fr 5,06 % |
| FLEURS 19 idiomas restantes, WER macro | 14,303 % |
| `acc4` (INT8) vs `acc1` (FP32), EU5 macro | 3,979 % vs 3,968 % (-0,010 pp) |
| LibriSpeech test-clean (200), WER | 1,950 % |
| VoiceCodeBench CTEM (+SSD v1) | 80,63 % |
| Dictado / reunion, WER agregado | 1,902 % / 4,645 % |
| Velocidad CPU 4T (10 s / 30 s / 60 s) | 70,3x / 66,5x / 51,3x |
| Pico VmHWM (60 s, single-shot) | 1.141 MB (ligero) / 1.214,56 MB |
| Reduccion de memoria vs `parakeet-v3` | -44 % |

No se han publicado en la informacion disponible comparaciones directas con otros modelos en estos benchmarks.

## Requisitos de hardware

- Inferencia exclusivamente en CPU mediante ONNX Runtime; no requiere GPU.
- VRAM estimada: no aplica (modelo CPU-only).
- Memoria RAM: pico de 1.141 MB (modo ligero, `enable_cpu_mem_arena=False`) y 1.214,56 MB en configuracion por defecto para audio de 60 segundos.
- GPU recomendadas: no aplica; el modelo esta disenado para CPU.
- Cabe en cualquier equipo consumer: validado en Ryzen 9 9900X con 4 hilos; el consumo de memoria permite ejecutarlo en portatiles y mini-PC.
- Opciones de despliegue: ONNX Runtime con las opciones de sesion documentadas (`enable_cpu_mem_arena=False`, `enable_mem_pattern=False`, `set_denormal_as_zero="1"`, `intra_op_num_threads=4`, `inter_op_num_threads=1`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 70,3x en tiempo real para clips de 10 s, 66,5x para 30 s y 51,3x para 60 s con 4 hilos.
- Almacenamiento: 352,7 MB para el paquete ONNX completo (incluye `encoder.int8.onnx.data`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Parakeet v2 | no disponible (352,7 MB ONNX) | clips hasta 60 s evaluados | FLEURS 25 WER macro 11,917 %; LibriSpeech test-clean 1,950 % | CC-BY-4.0 | Hugging Face, ONNX CPU |
| `moondream/parakeet-ultra` (base) | no disponible | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v3` (upstream) | ~0,6 B | no disponible | no disponible | CC-BY-4.0 | Hugging Face |
| `nvidia/parakeet-tdt-0.6b-v2` | ~0,6 B | no disponible | no disponible | CC-BY-4.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks de los modelos comparables para establecer una comparacion cuantitativa directa.

## Limitaciones y advertencias

- El cabezal VAD incluido (`vad_head`) no se recomienda para endpointing en streaming: en AMI-SDM logra ROC-AUC 0,686, latencia de 1.068 ms y una tasa de falsos cortes del 83,7 %. El autor recomienda usar Silero VAD en produccion.
- El modelo es no streaming: procesa clips completos y no esta disenado para transcripcion en tiempo real continua.
- El rendimiento cae en los 19 idiomas distintos del grupo EU5 (WER macro del 14,303 % frente al 3,979 % de EU5), por lo que la calidad es desigual segun el idioma.
- Requiere seguir estrictamente las reglas de runtime (opciones ORT, frontend 128-Mel, filtro de detokenizacion) para reproducir los resultados; desviarse puede degradar la precision.
- Riesgo de alucinacion y errores en audio con ruido, acentos no representados en calibracion o dominios alejados de los datos de evaluacion; la calibracion de cuantizacion uso solo 168 clips.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribucion a `moondream/parakeet-ultra`, `nvidia/parakeet-tdt-0.6b-v3` y los datasets de calibracion; consultar `LICENSE_CC_BY_4_0.txt` para el aviso de modificacion.
- No se documentan sesgos especificos en la informacion disponible.
- El modelo tiene 42 descargas y 0 likes en el momento de la consulta, lo que indica validacion comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-parakeet-v2
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Arquitectura upstream: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Modelo de transcripcion de calibracion: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2
- Dataset LoquaciousSet: https://huggingface.co/datasets/speechbrain/LoquaciousSet
- Paper Loquacious Set (Interspeech 2025): T. Parcollet et al., "Loquacious Set: 25,000 Hours of Transcribed and Diverse English Speech Recognition Data for Research and Commercial Use"
- Paper MLS (Interspeech 2020): V. Pratap et al., "MLS: A Large-Scale Multilingual Dataset for Speech Research"
