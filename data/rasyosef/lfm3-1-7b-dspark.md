# rasyosef/LFM3-1.7B-DSpark

## Resumen

LFM3-1.7B-DSpark es un modelo borrador (draft model) para decodificacion especulativa, desarrollado por rasyosef y disenado exclusivamente para acelerar la inferencia de LiquidAI/LFM3-1.7B. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo verificador valida en bloque, reduciendo el numero de pasos de decodificacion sin alterar la distribucion de salida (decodificacion sin perdida, lossless). Con aproximadamente 316 millones de parametros en bfloat16, se situa en el orden de 0,3B, muy por debajo del modelo base de 1.7B que acelera.

El modelo se entrena con la libreria speculators del proyecto vLLM y emplea el metodo DSpark, que combina estados ocultos auxiliares del verificador (capas 3, 11, 19 y 23) con un vocabulario de borrador reducido a 32.000 tokens. Los resultados reportados por el autor indican aceleraciones de hasta 3,14x en matematicas y 2,63x en codigo, con una media de 2,88x sobre el modelo base sin decodificacion especulativa, manteniendo una longitud media de aceptacion de 4,10 tokens en matematicas y 3,24 en codigo con tamano de bloque 8.

Su relevancia practica es directa: permite servir LFM3-1.7B con una mejora de throughput cercana al triple en una unica GPU A100 40GB, lo que reduce costes de inferencia en produccion. La licencia Apache 2.0 y la disponibilidad de pesos en safetensors y GGUF facilitan su integracion tanto en vLLM como en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificacion especulativa (DSpark), derivado de LFM3-1.7B; usa estados ocultos auxiliares del verificador (capas 3/11/19/23) |
| Parametros totales | 316.395.009 (~0,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con muestras de 2.560 tokens empaquetadas a 8.192) |
| Tipos de cuantizacion | bfloat16 en el repo principal; GGUF Q8_0 disponible en repo separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, custom_code); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo es un borrador DSpark entrenado con speculators (vllm-project/speculators). Emplea un vocabulario de borrador de 32.000 tokens y consume estados ocultos auxiliares extraidos de las capas 3, 11, 19 y 23 del verificador LFM3-1.7B, lo que le permite alinear sus predicciones con la representacion interna del modelo objetivo. Opera con tamano de bloque 8, es decir, propone hasta 8 tokens por paso de verificacion.

El entrenamiento uso 100.000 prompts filtrados de mlabonne/open-perfectblend con respuestas generadas por el verificador, longitud de muestra de 2.560 tokens empaquetados a 8.192, durante 4 epocas con learning rate 4e-4, scheduler coseno con 4% de warmup y split 98/2 train/val. La funcion de perdida combina entropia cruzada (peso 0,1) y una perdida de variacion total (peso 0,9), lo que prioriza la alineacion distribucional sobre la mera prediccion del siguiente token.

## Capacidades

- Decodificacion especulativa sin perdida para LFM3-1.7B: acelera la generacion manteniendo identica la distribucion de salida del verificador.
- Propuesta de hasta 8 tokens por bloque (block size 8) con aceptacion media ponderada de 2,83 tokens por paso de verificacion.
- Alineacion con estados ocultos intermedios del verificador mediante vocabulario de borrador reducido (32.000 tokens).
- Integracion con vLLM mediante `--speculative-config` (requiere build nightly con PR #66323).
- Integracion con llama.cpp mediante el tipo de especulacion `draft-dspark` y pesos GGUF.
- No soporta generacion autonoma, tool calling, agentes ni capacidades multilingues propias: hereda el comportamiento del verificador, no lo anade.

## Casos de uso

- Servicio de LFM3-1.7B en produccion con vLLM: desplegar el verificador junto al borrador con `--speculative-config` para triplicar aproximadamente el throughput en una sola GPU, reduciendo coste por token en APIs internas.
- Razonamiento matematico interactivo: el subconjunto math_reasoning alcanza 3,14x de aceleracion (692,9 tokens/s frente a 220,8), adecuado para asistentes de resolucion de problemas paso a paso.
- Generacion de codigo en pipelines: HumanEval muestra 2,63x (580,2 tokens/s), util para autocompletado y generacion de tests en herramientas de desarrollo.
- Despliegue en llama.cpp sobre hardware consumer: el GGUF Q8_0 del borrador junto al GGUF Q8_0 del verificador permite aceleracion en equipos sin vLLM, con `--spec-type draft-dspark`.
- Reduccion de latencia en chatbots multi-turno: la aceptacion en subconjuntos de qa (2,446) y question (2,573) sigue ofreciendo ganancias medibles frente a la decodificacion estandar.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: usar los benchmarks de RedHatAI/speculator_benchmarks para medir aceptacion y throughput de DSpark frente a otros borradores sobre el mismo verificador.
- Traduccion y resumen por lotes: aunque la aceptacion es menor (2,630 y 2,467 respectivamente), el modelo sigue acelerando cargas de trabajo de procesamiento masivo de texto.

## Benchmarks y rendimiento

Evaluacion sobre RedHatAI/speculator_benchmarks con parametros por defecto (temperature 0,1, top_k 50, repetition_penalty 1,1), una A100 40GB, concurrencia 1. Baseline: LFM3-1.7B sin decodificacion especulativa.

| Subconjunto | Baseline (tokens/s) | DSpark (tokens/s) | Aceleracion |
|---|---|---|---|
| math_reasoning | 220,8 | 692,9 | 3,14x |
| HumanEval | 221,0 | 580,2 | 2,63x |
| Media | 220,9 | 636,6 | 2,88x |

Longitud de aceptacion por subconjunto (block size 8, maximo 9,0 incluyendo token bonus):

| Subconjunto | acceptance_length |
|---|---|
| math_reasoning | 4,101 |
| HumanEval | 3,243 |
| rag | 2,971 |
| tool_call | 2,684 |
| translation | 2,630 |
| writing | 2,586 |
| question | 2,573 |
| summarization | 2,467 |
| qa | 2,446 |
| Ponderado global | 2,832 (485.518 pasos de verificacion) |

## Requisitos de hardware

- VRAM estimada: el borrador en bfloat16 ocupa aproximadamente 0,6 GB; el repo completo pesa 1,2 GB. Debe sumarse a la VRAM del verificador LFM3-1.7B (unos 3,4 GB en bf16, mas cache KV).
- GPU recomendada segun la evaluacion del autor: A100 40GB (medicion oficial, concurrencia 1).
- Cabe en GPU consumer: si, tanto el borrador como el verificador en cuantizacion GGUF Q8_0 caben en GPUs de 8-12 GB (por ejemplo, RTX 3060 12GB, RTX 4070, RTX 4090).
- Despliegue en vLLM: requiere build nightly con PR #66323; comando `vllm serve LiquidAI/LFM3-1.7B --speculative-config '{"model": "rasyosef/LFM3-1.7B-DSpark", "num_speculative_tokens": 8}'`.
- Despliegue en llama.cpp: `llama-server` con `--spec-type draft-dspark --spec-draft-n-max 4 --spec-draft-n-min 0 -fa on -ngl 99`, emparejando GGUF Q8_0 de verificador y borrador.
- Throughput medido: 636,6 tokens/s de media en A100 40GB; no se han publicado datos de latencia ni de throughput bajo carga concurrente.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Contexto | Aceleracion reportada | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM3-1.7B-DSpark | ~0,3B | Borrador DSpark para LFM3-1.7B | no disponible | 2,88x media (3,14x math, 2,63x code) | Apache 2.0 | HF (safetensors + GGUF) |
| LFM3-1.7B (sin borrador) | 1,7B | Modelo generativo base | no disponible | 1x (referencia) | no disponible en la informacion | HF |
| Otros borradores DSpark para LFM3-1.7B | no disponible | Borrador de decodificacion especulativa | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos en la informacion proporcionada sobre borradores alternativos (EAGLE, Medusa u otros DSpark) para este mismo verificador, por lo que la comparativa cuantitativa con modelos de la misma categoria no esta disponible.

## Limitaciones y advertencias

- Solo funciona con LFM3-1.7B como verificador; no es reutilizable con otros modelos base.
- No es un modelo generativo autonomo: no debe desplegarse sin el verificador.
- El throughput solo se midio en math_reasoning y HumanEval; el resto de subconjuntos solo tiene datos de aceptacion.
- No se evaluo con temperature 0, bajo carga concurrente ni con contextos superiores a las muestras de entrenamiento de 2.560 tokens.
- La integracion con vLLM requiere una build nightly (PR #66323 no incluida en release estable), lo que implica riesgo de inestabilidad en produccion.
- Riesgo de alucinacion y sesgos: heredados del verificador LFM3-1.7B; el borrador no los corrige ni los amplifica en la salida final, pero tampoco los mitiga.
- Idiomas soportados no documentados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base LiquidAI/LFM3-1.7B antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark
- GGUF del borrador: https://huggingface.co/rasyosef/LFM3-1.7B-DSpark-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Libreria speculators: https://github.com/vllm-project/speculators
- Codigo de entrenamiento: https://github.com/rasyosef/train-dspark-draft-models
- PR de vLLM #66323: https://github.com/vllm-project/vllm/pull/66323
- Dataset de benchmarks: https://huggingface.co/datasets/RedHatAI/speculator_benchmarks
- Dataset de entrenamiento: https://huggingface.co/datasets/mlabonne/open-perfectblend
