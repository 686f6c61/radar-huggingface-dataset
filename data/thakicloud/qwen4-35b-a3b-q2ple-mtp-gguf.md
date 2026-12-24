# ThakiCloud/Qwen4-35B-A3B-Q2PLE-MTP-GGUF

## Resumen
Qwen4-35B-A3B-Q2PLE-MTP-GGUF es una build cuantizada en GGUF del modelo MoE Qwen4-35B-A3B, desarrollada por ThakiCloud. El modelo base cuenta con 35.000 millones de parametros totales y 3.000 millones activos, lo que permite inferencia a un coste computacional propio de un modelo 3B pese a su capacidad de representacion de 35B. La cuantizacion emplea el esquema GSQ-RCO IQ3_XXS del que ya partia una build de ISTA-DASLab, a la que ThakiCloud re-codifica seis tensores de expertos y una tabla n-gram de 20.500 millones de parametros (PLE), e incorpora una capa MTP (multi-token prediction) publicada tras la actualizacion del modelo base de Qwen el 7 de diciembre de 2026, habilitando decodificacion especulativa.

El paquete se distribuye en dos shards GGUF que suman 21,50 GB y funciona con llama.cpp sin modificaciones. El modelo esta orientado a generacion de texto con soporte de coreano e ingles, y su principal atractivo es encajar un MoE de 35B en GPUs de gama alta consumer y en servidores con un presupuesto de VRAM reducido, ademas de acelerar la generacion un 30% con MTP activado (218 frente a 167 tok/s en una H200 NVL). La licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (arquitectura del base Qwen4-35B-A3B, no detallada en la informacion disponible) |
| Parametros totales | 35B (segun nombre del ID); el paquete cuantizado incluye ademas una tabla PLE de 20,5B |
| Parametros activos | 3B (segun nombre del ID; no detallado en la model card) |
| Longitud de contexto | No especificada oficialmente; probado a 4K y 40K en mediciones de VRAM |
| Tipos de cuantizacion | GGUF, esquema GSQ-RCO IQ3_XXS con re-codificacion de seis tensores de expertos y tabla PLE (Q2) |
| Idiomas soportados | Coreano (ko) y ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF en dos shards (model-00001-of-00002.gguf, model-00002-of-00002.gguf) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion de Qwen4-35B-A3B, un modelo Mixture of Experts con 35B parametros totales y 3B activos por token. ThakiCloud parte de la build GSQ-RCO IQ3_XXS de ISTA-DASLab y re-codifica seis tensores de expertos junto con una tabla n-gram PLE de 20,5B parametros leida por filas desde disco, lo que reduce el pico de memoria durante la inferencia. Ademas se anade la capa MTP (multi-token prediction) que Qwen publico tras la actualizacion del base el 7 de diciembre de 2026; esta capa permite activar decodificacion especulativa con `--spec-type draft-mtp` en llama.cpp.

No se dispone de informacion sobre datos de entrenamiento del base (tokens, composicion del dataset, uso de RLHF o DPO). La model card documenta que la cuantizacion introduce degradaciones measurables frente al BF16 original en tareas de lectura de tablas/logs con multiples condiciones (−18,8 puntos en 80 preguntas) y planificacion (−10,9), aunque mantiene la media global dentro de ±1,5 puntos. Las mediciones se realizaron con decodificacion greedy, thinking off y sobre conjuntos de desarrollo propios mas benchmarks publicos (GSM8K, HumanEval).

## Capacidades
- Generacion de texto en coreano e ingles con calidad cercana al BF16 original (91,4% frente a 92,5% en tareas scored).
- Razonamiento matematico: GSM8K 96,7% (mejora marginal frente al original).
- Generacion de codigo: HumanEval 92,7% (ligera perdida frente al 93,9%).
- Instrucciones de formato en coreano y resolucion de problemas verbales en coreano.
- Soporte de decodificacion especulativa mediante capa MTP integrada (draft length 1–3), con 73% de borradores aceptados a longitud 1.
- Compatible con llama.cpp y llama-server (opcion `--jinja`).
- No dispone de encoder de vision ni de capacidades de audio.
- El modo thinking existe en el modelo base pero no ha sido evaluado en esta build.
- No hay soporte de tool calling documentado en la informacion disponible.

## Casos de uso
- Asistente de codigo en local: HumanEval 92,7% y soporte de llama-server lo hacen viable en estaciones de trabajo con una RTX 4090 o superior, sin depender de API externa, gracias a los 21,5 GB del paquete GGUF.
- Servicio de generacion con presupuesto de VRAM ajustado: con pico de 14,3 GiB a 4K de contexto y 15,2 GiB a 40K, cabe en GPUs de 24 GB en configuracion completa en GPU, algo inviable para un modelo denso de 35B.
- Chatbots en coreano e ingles: apropiado si se controla la temperatura (≤0,5) para minimizar el código foráneo y se asume la perdida en tareas de formato coreano (−4,0 pp).
- Informes matematicos y problemas de razonamiento numeral: GSM8K 96,7% y problemas verbales coreanos 98,3% lo hacen adecuado para explicaciones paso a paso en contextos academicos o de tutoria.
- Inferencia acelerada por decodificacion especulativa: en entornos GPU donde la latencia importa, MTP aporta un 30% adicional de throughput (218 frente a 167 tok/s) sin recalibracion.
- Prototipado e investigacion en cuantizacion: el paquete documenta con detalle las degradaciones por tarea, sirviendo de referencia metodologica para evaluar tecnicas GSQ-RCO con tabla PLE y MTP.
- Despliegue on-premise con licencia permisiva: la Apache 2.0 permite integrarlo en productos comerciales sin restricciones de derivacion.

## Benchmarks y rendimiento

Tareas scored (442 prompts, greedy, thinking off, llama.cpp `ade310008647` en CPU, MTP on draft 1):

| Tarea | BF16 original | Esta build | Diferencia (IC 95%) |
|---|---:|---:|---:|
| Media tareas scored | 92,5% | 91,4% | −1,1 pp [−3,4; +1,1] |
| GSM8K (150) | 95,3% | 96,7% | +1,3 [−1,3; +4,0] |
| HumanEval (82) | 93,9% | 92,7% | −1,2 [−7,3; +4,9] |
| Instrucciones de formato coreano (150) | 86,7% | 82,7% | −4,0 [−8,7; +0,7] |
| Problemas verbales en coreano (60) | 98,3% | 98,3% | 0,0 [−5,0; +5,0] |
| Respuestas coreanas con script foraneo (310) | 27,1% | 38,7% | +11,6 [+5,2; +18,1] |

Opcion multiple (1.702 preguntas, 4 ordenes de respuesta, MTP off):

| Tarea | BF16 original | Esta build | Diferencia (IC 95%) |
|---|---:|---:|---:|
| Todas | 64,5% | 64,9% | +0,4 pp [−0,7; +1,5] |
| Localizar valor valido en log con varias condiciones (80) | 79,4% | 60,6% | −18,8 [−24,1; −13,4] |
| Encajar tarea en horario (80) | 47,2% | 36,2% | −10,9 [−17,2; −4,7] |
| Juegos de palabras en ingles (345) | 77,1% | 83,7% | +6,6 [+4,4; +8,8] |

Rendimiento en una NVIDIA H200 NVL (todas las capas en GPU, un request cada vez, 24 prompts, 256 tokens nuevos, 4K contexto):

| Modo | Generacion | Tiempo por token (IC 95%) | Borradores aceptados |
|---|---:|---:|---:|
| MTP off | 167 tok/s | 1,00 | — |
| MTP on, draft 1 | 218 tok/s | 0,77 [0,75; 0,79] | 73% |
| MTP on, draft 3 | 218 tok/s | 0,77 [0,70; 0,84] | 48% |

VRAM pico: 14,3 GiB (4K contexto) y 15,2 GiB (40K contexto) con MTP off. Prefill: 5.000–6.500 tok/s. En CPU, 33 tok/s con y sin MTP.

## Requisitos de hardware
- VRAM estimada: 14,3 GiB a 4K de contexto y 15,2 GiB a 40K de contexto (medido con MTP off). El paquete completo ocupa 21,50 GB en disco; con offload parcial de la tabla PLE el footprint de VRAM puede reducirse.
- GPUs recomendadas: NVIDIA H200 NVL (medicion oficial, 218 tok/s con MTP on); cualquier GPU con ≥16 GB de VRAM en configuracion todas-las-capas-en-GPU.
- Cabe en GPU consumer: si, en modelos con 16 GB o mas de VRAM (RTX 4080/4090, RTX 5080/5090 en configuracion apropiada; no probado explicitamente en la model card).
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte nativo de GGUF y de decodificacion especulativa MTP. No se documentan otras herramientas (vLLM, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: 218 tok/s en H200 NVL con MTP on, 167 con MTP off; 33 tok/s en CPU.
- Nota importante: en CPU el MTP no proporciona ganancia; su activacion puede alterar el texto generado por sensibilidad al redondeo del batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (ThakiCloud) | 35B (3B activos) | No especificado; probado 40K | GGUF (2 shards, 21,50 GB) | Apache-2.0 | 91,4% scored; 64,9% opcion multiple; 218 tok/s (H200, MTP on) | Hugging Face |
| qmint QM-IQ3_S-2bitPLE | 35B (3B activos) | No indicado | GGUF (21,42 GB) | No indicado | 21,42 GB; misma precision media que esta build; mejor en lectura de logs condicionales (70,9% vs 60,6%) y menos script foraneo en coreano (23,9% vs 34,5%); peor en composicion de frases coreanas (59,9% vs 62,9%) | Hugging Face |
| ISTA-DASLab GSQ-RCO IQ3_XXS | 35B (3B activos) | No indicado | GGUF | No indicado | Es la base sobre la que esta build re-codifica expertos y anade MTP; sin capa MTP | Hugging Face |
| Qwen4-35B-A3B BF16 (base) | 35B (3B activos) | No indicado | BF16 (original) | Apache-2.0 (inferida del base) | 92,5% scored; 64,5% opcion multiple; sin re-cuantizacion | Hugging Face |

No se dispone de otros modelos MoE comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias
- Script foraneo intercalado en coreano: 38,7% de respuestas frente al 27,1% del BF16 original (+11,6 pp). Se atenua con temperatura ≤0,5 (34,5% a greedy; 38,1% a t=0,5; 56,1% a t=1,0).
- Degradacion significativa en lectura de logs y registros con multiples condiciones (−18,8 pp) y planificacion (−10,9 pp) frente al BF16 original. No recomendado para estas tareas sin verificacion.
- Sensibilidad al batching y redondeo: en CPU, procesar tokens en grupos de 2 o 4 altera el siguiente token mas probable en ~5% de posiciones; activar MTP puede cambiar el texto generado.
- Diferencias CPU/GPU: 94,0% de coincidencia en 400 peticiones de opcion multiple; cambiar solo kernels de CPU altera la misma proporcion de respuestas (92,5% de acuerdo).
- No evaluado: modo thinking, calidad en contexto largo, seguridad, idiomas distintos de coreano e ingles. El modelo no dispone de encoder de vision.
- Sin verificacion independiente: los datos son de conjuntos de desarrollo propios y benchmarks publicos parciales; el test set reservado aun no se ejecuto. No se puede descartar una diferencia de hasta ~3 puntos en precision de tareas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero no se ha documentado la licencia efectiva del modelo base usado como punto de partida respecto a la de Qwen; conviene verificar.
- Sin datos de concurrencia: no se han probado solicitudes concurrentes con MTP ni en otras GPUs.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-Q2PLE-MTP-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GSQ-RCO base (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Build alternativa QM-IQ3_S-2bitPLE: https://huggingface.co/qmint-ai/Qwen4-35B-A3B-GGUF
- Model card en coreano: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-Q2PLE-MTP-GGUF/blob/main/MODEL_CARD.ko.md
- Guia de ejecucion: https://huggingface.co/ThakiCloud/Qwen4-35B-A3B-Q2PLE-MTP-GGUF/blob/main/RUNNING.md
- Paper arXiv 2604.18556: https://arxiv.org/abs/2604.18556
- Paper arXiv 2605.00649: https://arxiv.org/abs/2605.00649
