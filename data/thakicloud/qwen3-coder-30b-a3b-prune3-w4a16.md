# ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16

## Resumen

Qwen3-Coder-30B-A3B-Prune3-W4A16 es una version podada y cuantizada del modelo Qwen3-Coder-30B-A3B-Instruct, publicada por ThakiCloud. Combina una poda del 3,1% de los expertos de su arquitectura Mixture-of-Experts (se conservan 124 de los 128 expertos por capa) con cuantizacion W4A16, reduciendo el tamano del checkpoint de 61,1 GB a 16,2 GB, una compresion de 3,76x.

El objetivo del modelo es facilitar el despliegue de un modelo de codigo de 30B en hardware mas modesto sin perdida detectable de calidad en generacion de codigo. La model card documenta tanto el punto de operacion elegido como el "acantilado" de degradacion al aumentar la poda, y compara el rendimiento frente a las variantes sin podar en W4A16, FP8 y NVFP4.

Es relevante ahora porque ejemplifica una practica util para el ecosistema open source: publicar checkpoints comprimidos junto a sus mediciones de rendimiento, tamano y degradacion, permitiendo a desarrolladores elegir el compromiso adecuado entre capacidad, velocidad y calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 MoE (transformer Mixture-of-Experts), cuantizada W4A16 |
| Parametros totales | 30B (modelo base Qwen3-Coder-30B-A3B-Instruct); poda del 3,1% de expertos en este checkpoint |
| Parametros activos | No disponible (el nombre A3B indica aproximadamente 3B activos en el base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A16, GPTQ, compressed-tensors |
| Idiomas soportados | Ingles (segun la model card); no se indican otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,2 GB |
| Modelo base | Qwen/Qwen3-Coder-30B-A3B-Instruct |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Coder-30B-A3B-Instruct, un transformer con arquitectura Mixture-of-Experts. Sobre ese base se aplican dos transformaciones: una poda estructurada del 3,1% de los expertos (124 de 128 expertos por capa) y cuantizacion W4A16 mediante llm-compressor con formato compressed-tensors y GPTQ.

La model card documenta barridos de poda en bf16 sin cuantizacion: sin poda (base) HumanEval pass@1 de 0,9267; con 3,1% de poda 0,9400; con 6,25% 0,7733; con 7,8% 0,7000; con 8,6% 0,4467; con 10,16% 0,3667. La caida mas abrupta ocurre entre el 7,8% y el 8,6%, donde 0,8 puntos porcentuales adicionales de poda cuestan 25 puntos de pass@1. El autor destaca que un checkpoint interno podado al 10,16% mantenia IFEval (0,79) y GSM8K (0,93) aparentemente intactos mientras HumanEval caia a 0,28, lo que sugiere que las capacidades de generacion de codigo dependen de un subconjunto de expertos no redundante. No se detallan los datos de entrenamiento originales del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo y completado de funciones (HumanEval pass@1 de 0,9467 segun mediciones del autor).
- Seguimiento de instrucciones (IFEval prompt strict de 0,84).
- Razonamiento matematico basico (GSM8K strict de 0,8867).
- Generacion de texto conversacional y multi-turno (pipeline text-generation, formato chat completions).
- Compatibilidad con la libreria transformers y endpoints compatibles.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Autocompletado y generacion de codigo en IDE: el modelo puede servir peticiones de completado de funciones con una latencia y un tamano de checkpoint aptos para inferencia en una o pocas GPU, gracias a su compresion a 16,2 GB desde los 61,1 GB del base.
- Asistente de codigo en pipelines de integracion continua: integrable via transformers o vLLM para generar parches, tests o revisiones automaticas en cada commit, con requerimientos de VRAM reducidos respecto al modelo bf16.
- Evaluacion y experimentacion academica con modelos MoE comprimidos: util como caso de estudio reproducible del compromiso entre poda de expertos, cuantizacion y degradacion de calidad en tareas de codigo.
- Servicio de chat tecnico con multiples usuarios concurrentes: el autor mide hasta 4169,99 tok/s con concurrencia 50 en una B200, lo que permite atender carga concurrente con una sola GPU de centro de datos.
- Despliegue en infraestructura con GPU de menor memoria: la reduccion de 3,76x en tamano permite alojar el modelo en GPUs donde el base bf16 no cabe, priorizando capacidad sobre velocidad.
- Fine-tuning y adaptacion posteriores: al estar en formato safetensors y licencia Apache 2.0, puede servir como punto de partida para quantizacion LoRA o ajustes especificos de dominio sobre un modelo ya compacto.

## Benchmarks y rendimiento

Resultados medidos por el autor con una B200 unica, vLLM, lm-eval y 150 preguntas por tarea:

| Modelo | Tamano | HumanEval | IFEval (prompt strict) | GSM8K (strict) |
|---|---|---|---|---|
| Base bf16 | 61,1 GB | 0,9267 | No disponible | No disponible |
| W4A16 sin poda | 16,69 GB | 0,9400 | No disponible | No disponible |
| Este modelo (3,1% poda + W4A16) | 16,2 GB | 0,9467 | 0,84 | 0,8867 |

Barrido de poda en bf16 (sin cuantizacion), HumanEval pass@1:

| Expertos eliminados | HumanEval pass@1 |
|---|---|
| 0% (base) | 0,9267 |
| 3,1% | 0,9400 |
| 6,25% | 0,7733 |
| 7,8% | 0,7000 |
| 8,6% | 0,4467 |
| 10,16% | 0,3667 |

Rendimiento en inferencia (B200 unica, vLLM, entrada 512 / salida 256, ignore-eos):

| Concurrencia | Este modelo | Poda 6,25% | FP8 baseline (29 GB) |
|---|---|---|---|
| 1 | 206,97 tok/s | 206,99 tok/s | 284,66 tok/s |
| 10 | 1346,8 tok/s | 1368,17 tok/s | 1704,2 tok/s |
| 50 | 4169,99 tok/s | 4401,59 tok/s | 5974,8 tok/s |

Comparativa bf16/FP8/W4A16/NVFP4 (entrada 1746, salida 256, vLLM 0.27.1, 2026-08-13, modelo base sin poda para W4A16):

| Concurrencia | FP8 | W4A16 | NVFP4 | NVFP4/FP8 |
|---|---|---|---|---|
| 1 | 257,6 tok/s | 215,9 tok/s | 303,3 tok/s | 1,18x |
| 32 | 3978,8 tok/s | 3013,3 tok/s | 5099,2 tok/s | 1,28x |
| 128 | 8130,3 tok/s | 5427,7 tok/s | 9941,8 tok/s | 1,22x |
| 512 | 6302,0 tok/s | 4103,3 tok/s | 6925,4 tok/s | 1,10x |

El autor precisa que el margen de error es de unos 2 puntos con 150 preguntas, por lo que el 0,9467 en HumanEval debe interpretarse como ausencia de perdida detectable, no como mejora sobre el base. FP8 supera a W4A16 en 1,27x-1,43x en todo el rango de concurrencia, y NVFP4 supera a W4A16 en 1,40x-1,83x.

## Requisitos de hardware

- El checkpoint ocupa 16,2 GB en disco; la VRAM necesaria para inferencia no esta documentada, pero el tamano de pesos da una referencia minima cercana a esa cifra mas memoria para KV cache y runtime.
- GPU de referencia en las mediciones: NVIDIA B200. No se han publicado mediciones en otras GPU.
- No se confirma compatibilidad ni rendimiento en GPU de consumo como RTX 4090; hay que verificar empiricamente.
- Opciones de despliegue documentadas: transformers y vLLM. No se mencionan llama.cpp, Ollama ni TGI.
- Rendimiento segun el autor: 206,97 tok/s a concurrencia 1 y 4169,99 tok/s a concurrencia 50 en una B200, con p99 de 475 ms a concurrencia 50.
- El autor indica que la poda no aporta velocidad de servicio; este checkpoint es una herramienta de capacidad (ajustar un modelo de 61 GB en menos memoria), no de rendimiento.

## Comparativa con modelos similares

| Modelo | Tamano | HumanEval | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Prune3-W4A16) | 16,2 GB | 0,9467 | W4A16 | Apache 2.0 | 3,1% poda de expertos |
| Qwen3-Coder-30B-A3B-W4A16 (hermano) | 16,69 GB | 0,9400 | W4A16 | Apache 2.0 | Sin poda |
| Qwen3-Coder-30B-A3B-NVFP4 (hermano) | No disponible | No disponible | NVFP4 | Apache 2.0 | 1,40x-1,83x mas rapido que W4A16 |
| FP8 baseline del autor | 29 GB (registro 2026-08-06) / 31,20 GB en disco (2026-08-14) | No disponible | FP8 | No disponible | 1,27x-1,43x mas rapido que W4A16 |
| Qwen3-Coder-30B-A3B-Instruct (base) | 61,1 GB | 0,9267 | bf16 | Apache 2.0 | Sin compresion |

El autor deja constancia de la discrepancia en el tamano del FP8 baseline (29 GB frente a 31,20 GB) y advierte de que no han confirmado si ambos datos corresponden a la misma build.

## Limitaciones y advertencias

- La poda de expertos es fragil: a partir del 6-7% de expertos eliminados la calidad en generacion de codigo cae de forma pronunciada; este checkpoint esta cerca del limite de seguridad documentado.
- Los benchmarks se basan en 150 preguntas por tarea con un error estandar de aproximadamente 2 puntos; las diferencias pequenas entre este modelo y su base no son estadisticamente significativas.
- El rendimiento en GSM8K (0,8867) es ligeramente inferior al del base segun el propio autor (0,93-0,94), dentro o cerca del ruido pero consistente a la baja.
- Este formato no mejora la velocidad: W4A16 queda por detras de FP8 y NVFP4 en todas las concurrencias medidas, con peor latencia de cola (475 ms frente a 322 ms p99 a concurrencia 50).
- El margen frente al hermano sin podar es de solo 0,46 GB (2,8%); el beneficio incremental de la poda es limitado.
- Los datos de cuantizacion y W4A16 dependen de kernels de dequantizacion en tiempo de computo; en hardware Blackwell el formato FP8/NVFP4 explota tensor cores nativos y W4A16 no.
- No se documentan sesgos, alucinacion ni comportamiento multilingue; la model card solo declara ingles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-Coder-30B-A3B-Instruct.
- No hay mediciones publicadas en GPU fuera de B200 ni en entornos de consumo.

## Enlaces

- [Hugging Face: ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-Prune3-W4A16)
- [Hermano sin poda W4A16: Qwen3-Coder-30B-A3B-W4A16](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-W4A16)
- [Hermano NVFP4: Qwen3-Coder-30B-A3B-NVFP4](https://huggingface.co/ThakiCloud/Qwen3-Coder-30B-A3B-NVFP4)
- [Modelo base: Qwen/Qwen3-Coder-30B-A3B-Instruct](https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct)
