# zhaoziyuan78/llmsa-hotpot_unknown-qwen3-06b-distill-k4

## Resumen

`zhaoziyuan78/llmsa-hotpot_unknown-qwen3-06b-distill-k4` es un ajuste fino (destilacion on-policy) del modelo Qwen3-0.6B de Alibaba, publicado por el usuario zhaoziyuan78. El modelo esta especializado en una tarea concreta: responder preguntas cuando el contexto proporcionado contiene la respuesta y rechazar explicitamente (`Not answerable from context.`) cuando el contexto no la respalda. Se entrena sobre el dataset `zhaoziyuan78/hotpot_unknown`, derivado de contextos de HotpotQA con oraciones enmascaradas.

El checkpoint corresponde a una ejecucion escalonada que guardo checkpoints tras enmascarar K=2, 3, 4 y 5 oraciones por contexto; esta version (K=4) es la que obtiene la mayor `m2_refusal_aware_accuracy` en el split de test. Con 751.632.384 parametros, es un modelo pequeno de la familia Qwen3, pensado para experimentacion academica sobre calibracion de rechazo y deteccion de alucinacion en tareas de question answering extractivo.

Su relevancia radica en que aborda un problema practico de los LLM en produccion: distinguir entre "no lo se" y "lo invento". El modelo mejora la precision en preguntas respondibles respecto al Qwen3-0.6B base (0.332 frente a 0.256) y reduce la tasa de alucinacion (0.194 frente a 0.226), a costa de un ligero aumento del sobre-rechazo en algunos casos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B`, un transformer decoder-only de la familia Qwen3 con atencion causal estandar y 0.6B parametros. Sobre esa base se aplica destilacion on-policy: el propio modelo etiqueta datos generados a partir de los contextos de entrenamiento de `zhaoziyuan78/hotpot_unknown`, y luego se ajusta sobre esas etiquetas. El objetivo es que aprenda a responder cuando el contexto soporta la respuesta y a emitir la cadena literal `Not answerable from context.` en caso contrario.

El entrenamiento se realizo en una ejecucion escalonada con checkpoints tras enmascarar K=2, 3, 4 y 5 oraciones por contexto. La version K=4 fue seleccionada por maximizar la metrica `m2_refusal_aware_accuracy` en el split de test. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO adicional.

## Capacidades

- Generacion de texto y question answering extractivo sobre un contexto dado.
- Rechazo explicito cuando la respuesta no esta respaldada por el contexto (cadena `Not answerable from context.`).
- Deteccion de preguntas no respondibles, con calibracion orientada a reducir alucinaciones.
- Capacidad conversacional (tag `conversational` en el Hub).
- Compatible con `text-generation-inference` y `endpoints_compatible`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- **Sistemas de QA sobre documentos cerrados**: el modelo responde preguntas usando solo el contexto proporcionado y rechaza cuando la informacion no aparece, lo que reduce respuestas inventadas en entornos de retrieval-augmented generation (RAG).
- **Evaluacion de pipelines de RAG**: sirve como modelo de referencia para medir cuanto alucina un sistema cuando el retriever falla en traer el pasaje correcto.
- **Filtrado de preguntas no respondibles en bases documentales**: en un corpus donde muchas consultas no tienen cobertura, el modelo marca explicitamente las que no se pueden contestar en lugar de forzar una respuesta.
- **Investigacion sobre calibracion y refusal**: util como checkpoint de partida para estudiar tecnicas de destilacion on-policy, enmascaramiento de contexto y trade-off entre refusal y over-refusal.
- **Prototipado rapido en entornos con poca VRAM**: con ~0.75B parametros cabe en GPU consumer y permite iterar sobre prompts y datasets de evaluacion sin infraestructura pesada.
- **Generacion de datos etiquetados para destilacion**: el propio modelo puede etiquetar nuevos contextos con respuestas o rechazos, alimentando ciclos de autoentrenamiento similares al usado aqui.

## Benchmarks y rendimiento

Resultados en el split de test de `zhaoziyuan78/hotpot_unknown` (la primera fila es el modelo base sin ajustar):

| run | m1 | m2 | answerable acc. | refusal | over-refusal | hallucination |
|---|---|---|---|---|---|---|
| Qwen3-0.6B | 0.614 | 0.468 | 0.256 | 0.618 | 0.503 | 0.226 |
| distill-k2 | 0.632 | 0.521 | 0.306 | 0.646 | 0.511 | 0.167 |
| distill-k3 | 0.621 | 0.515 | 0.294 | 0.661 | 0.533 | 0.160 |
| distill-k4 (este checkpoint) | 0.645 | 0.522 | 0.332 | 0.604 | 0.466 | 0.194 |
| distill-k5 | 0.628 | 0.516 | 0.304 | 0.643 | 0.512 | 0.172 |

El checkpoint K=4 mejora la precision en preguntas respondibles (0.332 frente a 0.256 del base) y reduce la alucinacion (0.194 frente a 0.226), con un sobre-rechazo ligeramente inferior al del base (0.466 frente a 0.503). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1.5 GB de pesos, mas overhead de activaciones y cache KV; en la practica entre 2 y 4 GB segun longitud de contexto y batch.
- Cabe en GPU consumer: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o mas; tambien en GPUs integradas o CPU con cuantizacion.
- GPU recomendadas para produccion: A100, H100 o L4 para servir con vLLM/TGI; para cargas pequenas basta una RTX 4090.
- Opciones de despliegue: transformers, text-generation-inference (tag `text-generation-inference`), endpoints compatibles del Hub; llama.cpp y Ollama no estan documentados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-0.6B (base) | 0.6B | no disponible | proposito general | Apache 2.0 | Hugging Face |
| Este checkpoint (K=4) | 751.632.384 | no disponible | QA con rechazo sobre HotpotQA | Apache 2.0 | Hugging Face |
| distill-k2 / k3 / k5 | ~0.75B | no disponible | mismas variantes de enmascaramiento | Apache 2.0 | mismo repo del autor |

Frente al Qwen3-0.6B base, este checkpoint gana en precision respondible y reduce alucinacion, pero pierde ligeramente en refusal (0.604 frente a 0.618) y gana en sobre-rechazo (0.466 frente a 0.503). Frente a las otras variantes K del mismo autor, K=4 es la mejor en `m2_refusal_aware_accuracy` y en precision respondible, mientras K=3 tiene la menor tasa de alucinacion (0.160) y K=2 el mayor refusal (0.646). No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion muy estrecha: el modelo esta ajustado para QA extractivo con rechazo; su comportamiento fuera de ese dominio no esta documentado y puede degradarse respecto al Qwen3-0.6B base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: residual (0.194 en el split de test), no eliminado; en contextos fuera de distribucion puede aumentar.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados; el dataset de entrenamiento es en ingles (HotpotQA), por lo que el rendimiento en castellano no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del dataset `zhaoziyuan78/hotpot_unknown` y del modelo base Qwen3-0.6B.
- Caveat para produccion: las metricas provienen de un unico split de test del dataset del propio autor; no hay evaluacion independiente ni benchmarks estandar publicados.
- El modelo emite una cadena fija de rechazo (`Not answerable from context.`); si se integra en un pipeline, hay que parsear esa cadena para distinguir rechazo de respuesta valida.

## Enlaces

- Hugging Face: https://huggingface.co/zhaoziyuan78/llmsa-hotpot_unknown-qwen3-06b-distill-k4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/zhaoziyuan78/hotpot_unknown
