# vanshnawander/LLaDA-8B-Instruct-SinkAware-30

## Resumen

LLaDA-8B-Instruct-SinkAware-30 es un checkpoint podado del modelo de difusión LLaDA-8B-Instruct (GSAI-ML), un transformer de 8.015.581.184 parámetros que genera texto mediante difusión discreta en lugar de decodificación autorregresiva. El autor del checkpoint, vanshnawander, aplica una poda estructurada del 30 % con patrón 3:10 y criterio sink-aware sobre las revisiones fijadas del modelo base (commit 08b83a6feb34df1a6011b80c3c00c7563e963b07), reduciendo el tamaño del repositorio a 16,0 GB en safetensors.

El interés técnico de este checkpoint reside en que documenta una evaluación estructurada propia (perplejidad en C4 y WikiText-2 y tareas de conocimiento y razonamiento como ARC, BoolQ, OpenBookQA, PIQA, WinoGrande y tinyGSM8k) con BF16, semilla 42 y 128 muestras Monte Carlo por tarea, lo que permite medir de forma repetible el coste de la poda en un modelo de difusión. Su relevancia para desarrolladores es limitada: se trata de un artefacto de investigación con 18 descargas, sin licencia declarada, sin idiomas declarados y sin evaluación de instrucciones ni de generación abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión discreta (LLaDA), con código personalizado (`custom_code`) |
| Parametros totales | 8.015.581.184 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base LLaDA-8B-Instruct emplea bloques de 512 tokens en generación) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors, presumiblemente BF16; el despliegue requiere `trust_remote_code`) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors, con tokenizer guardado; repo de 16,0 GB |
| Poda | Estructurada al 30 %, patrón 3:10, criterio sink-aware |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura LLaDA (Large Language Diffusion with mAsking) del modelo base GSAI-ML/LLaDA-8B-Instruct: un transformer denso que sustituye la predicción autorregresiva del siguiente token por un proceso de difusión con enmascaramiento, en el que el modelo denoisa tokens enmascarados de forma iterativa. El autor no aporta detalles adicionales sobre capas, dimensión de atención ni datos de preentrenamiento; tampoco indica si el modelo base se entrenó con RLHF o DPO, ni la composición de su corpus.

La intervención propia de este repositorio es una poda estructurada con objetivo del 30 % y patrón de semi-estructuración 3:10 (tres pesos conservados por cada diez), aplicada con un criterio "sink-aware" orientado a preservar los mecanismos de atención en los que etapas iniciales acumulan activaciones atípicas. El autor indica que las estadísticas medidas están en `pruning_statistics.json` y que los pesos y el tokenizer se guardaron y verificaron con una pasada forward tras recargar; no proporciona detalles del algoritmo de poda ni de si hubo reajuste o recuperación posterior.

## Capacidades

- Generación de texto mediante difusión enmascarada, no autorregresiva, con denoising iterativo por bloques (por ejemplo, 512 pasos de denoising para un bloque de 512 tokens en las evaluaciones reportadas).
- Las capacidades de ajuste de instrucciones heredadas dependen del modelo base LLaDA-8B-Instruct; el autor no las documenta ni las evalúa en este checkpoint.
- Razonamiento de sentido común y conocimiento factual evaluados en tareas de opción múltiple (ARC-Challenge, ARC-Easy, OpenBookQA, PIQA, WinoGrande, BoolQ).
- Aritmética elemental evaluada en tinyGSM8k en modo 5-shot.
- Soporte de tool calling, function calling, agentes y multi-step reasoning: no disponible.
- Capacidades multilingües o de visión, audio y modo de pensamiento: no disponibles.

## Casos de uso

- Investigación sobre el coste de la poda estructurada en modelos de difusión: el checkpoint permite comparar perplejidad en C4 (20,83) y WikiText-2 (11,50) frente al modelo base sin podar, midiendo qué tareas degradan más el patrón 3:10.
- Experimentos de reducción de memoria con `transformers.AutoModel.from_pretrained(..., trust_remote_code=True)` para validar el coste real de un checkpoint podado al 30 % en una tarjeta consumer.
- Reproducción de la evaluación estructurada del autor: el repositorio publica los JSON crudos por tarea con ajustes de generación, semilla y revisión de pesos, lo que sirve como referencia de metodología reproducible para evaluar modelos de difusión.
- Estudio de métodos de atención "sink-aware": permite analizar si la poda guiada por criterios de atención mantiene la coherencia en tareas de razonamiento como ARC y PIQA.
- Prototipado de generación por denoising en flujos interactivos, donde la decodificación en paralelo de un bloque de tokens puede interesar frente a la generación secuencial en escenarios de edición de texto.
- Base de partida para *fine-tuning* de bajo coste sobre datos específicos del dominio: al tener un 30 % menos de parámetros que el original, el ajuste cabe en menos memoria, siempre que se asuma la falta de garantías de calidad del checkpoint.

## Benchmarks y rendimiento

Evaluación publicada por el autor: BF16, semilla 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k (5-shot incorporado); HumanEval y tinyGSM8k con 512 tokens y 512 pasos de denoising. Pesos evaluados: revisión 354ef39bb56f.

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplejidad | 20,833831 |
| ppl:wikitext2 | perplejidad | 11,498211 |
| arc_challenge | acc | 0,515358 |
| arc_challenge | acc_norm | 0,543515 |
| arc_easy | acc | 0,779882 |
| arc_easy | acc_norm | 0,763889 |
| boolq | acc | 0,858716 |
| openbookqa | acc | 0,302000 |
| openbookqa | acc_norm | 0,436000 |
| piqa | acc | 0,745919 |
| piqa | acc_norm | 0,749728 |
| tinyGSM8k | exact_match (strict) | 0,155973 |
| tinyGSM8k | exact_match (flexible) | 0,221685 |
| winogrande | acc | 0,676401 |

El autor indica que un benchmark ausente está pendiente, no que valga cero, y que no se ha ejecutado evaluación de HumanEval (figura en la configuración de generación pero no en la tabla de resultados completos). No se publican resultados del modelo base sin podar en esta ficha, por lo que no se ha calculado la pérdida atribuible a la poda.

## Requisitos de hardware

- VRAM estimada en BF16: no disponible de forma oficial; con 8.015.581.184 parámetros y pesos de 16 bits rondaría 16 GB solo de pesos, más activaciones y caché KV, por lo que no cabe en una GPU consumer de 16 GB sin cuantizar.
- GPU recomendadas: no indicadas por el autor; por tamaño (8B) encajaría en A100 40/80 GB, H100 80 GB o RTX 4090 24 GB en BF16 ajustando el batch.
- Consumer GPU: solo con cuantización o *offload*; el repositorio no publica pesos GGUF y requiere `trust_remote_code`, por lo que llama.cpp y Ollama no son compatibles sin conversión propia.
- Despliegue: el único método documentado es `transformers` con `trust_remote_code=True`. No hay instrucciones ni soporte conocido para vLLM o TGI, y la generación por difusión exige bucles de denoising propios.
- Latencia y throughput: no disponible; el autor solo indica los ajustes de generación de la evaluación (512 tokens, 512 pasos de denoising, batch 32).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Evaluacion publicada | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| LLaDA-8B-Instruct-SinkAware-30 | 8.015.581.184 (poda estructural 30 %) | No disponible | Perplejidad y tareas academicas (tabla anterior) | No disponible | Hugging Face, 18 descargas |
| GSAI-ML/LLaDA-8B-Instruct | ~8B (modelo base) | No disponible | No disponible en la informacion proporcionada | No disponible | Hugging Face |
| Otros 8B densos podados o de difusión | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no declarada: sin licencia explícita, el uso comercial no está autorizado por defecto; hay que consultar los términos del modelo base GSAI-ML/LLaDA-8B-Instruct antes de cualquier despliegue.
- Idiomas no declarados: no hay garantías de cobertura multilingüe, en particular para castellano.
- Alucinación: es un modelo de difusión enmascarada sin documentación de alineación específica; el autor no reporta evaluaciones de fidelidad ni de seguridad.
- Evaluación incompleta: HumanEval no está completado, y no se reportan resultados de seguimiento de instrucciones, tool calling ni agentes.
- Rendimiento débil en aritmética: tinyGSM8k con exact_match estricto de 0,156 y flexible de 0,222 indica escasa capacidad de cálculo de varios pasos.
- Requiere código personalizado (`trust_remote_code=True`): conlleva ejecutar código del repositorio y complica la integración en infraestructuras endurecidas.
- Deployment: no hay pesos cuantizados listos ni soporte documentado para servidores de inferencia habituales; la generación por difusión demanda bucles de denoising y consume más pasos que la autorregresiva.
- Artefacto de investigación: 18 descargas y 0 *likes*; sin mantenimiento ni garantías de estabilidad del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SinkAware-30
- Modelo base: https://huggingface.co/GSAI-ML/LLaDA-8B-Instruct
- Estadísticas de poda: `pruning_statistics.json` en el repositorio
- Evaluaciones crudas: `eval/354ef39bb56f01f8489252f6d9c048de3b7281e2/` en el repositorio
- Paper de LLaDA y demás documentación del modelo base: no disponibles en la información proporcionada
