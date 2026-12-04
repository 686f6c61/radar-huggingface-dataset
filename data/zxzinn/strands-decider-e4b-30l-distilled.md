# zxzinn/strands-decider-E4B-30l-distilled

## Resumen

strands-decider-E4B-30l-distilled es un modelo derivado del checkpoint StrandsAgents/strands-decider-E4B-gemma4-v2-2611, publicado por el usuario zxzinn. Se trata de una variante podada estructuralmente y destilada por el autor, orientada a tareas de clasificación y enrutamiento de decisiones dentro del ecosistema Strands. El modelo conserva 30 de las 42 capas del original (bloques 0-23 y 36-41) y ha sido reentrenado mediante destilación KL con el profesor original, con el objetivo de reducir coste de inferencia manteniendo el comportamiento del modelo grande.

La arquitectura subyacente es de tipo transformer multimodal (image-text-to-text) con torre de visión y tablas de embeddings por capa (PLE), heredada del linaje Gemma 4. El modelo pesa 5.712.768.542 parámetros (unos 5,7 mil millones) y se distribuye en safetensors con un repositorio de 11,5 GB. Está pensado como clasificador de decisiones: recibe texto (y potencialmente imagen) y emite decisiones de enrutamiento, hooks de agente, validación Text-to-SQL y detección de fugas de datos (DLP), en inglés y chino.

Su relevancia radica en que demuestra que la poda estructural combinada con destilación de profesor permite reducir el coste de inferencia drásticamente (de 14,2 GiB a 5,5 GiB de VRAM en modo cuantizado) manteniendo una concordancia del 93,61 % con el profesor en el conjunto de validación. Es un modelo de nicho, con solo 2 descargas en el momento de la consulta, pensado para despliegues de agentes que necesitan un clasificador ligero y rápido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), linaje Gemma 4, con torre de vision y tablas PLE por capa; 30 capas conservadas de 42 |
| Parametros totales | 5.712.768.542 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 y fp8 en tiempo de ejecucion (runtime quant); BF16; no se documentan GGUF ni otras |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint StrandsAgents/strands-decider-E4B-gemma4-v2-2611 (commit 1717bca732ba4ef8c8c531fbc9875fafaf858811), un transformer multimodal con torre de vision y mecanismo de embeddings por capa (PLE). La variante aquí descrita aplica una poda estructural: conserva las 24 capas estándar del decodificador (0-23) intactas más las 6 últimas capas con KV compartida (36-41), eliminando 12 capas intermedias de KV compartida y recortando las tablas embed_tokens_per_layer y per_layer_model_projection correspondientes a las capas eliminadas.

Sobre esa estructura podada se aplica una destilación KL con el profesor original ("zero-leakage"), durante 2 épocas, sobre tareas de clasificación fuera de dominio y tareas sintéticas bilingües de enrutamiento, hooks de agente, Text-to-SQL y DLP en chino tradicional (zh-TW), con temperatura 1.4052. El ajuste LoRA se aplica estrictamente a language_model.layers (sin tocar vision_tower) y se fusiona en pesos BF16 completos junto con los readouts y norms ajustados. La convergencia en validación pasa de una concordancia con el profesor de 0.7177 (483/673) en zero-shot a 0.9361 (630/673), con KL media que baja de 0.39551 a 0.02816.

## Capacidades

- Clasificación de decisiones y enrutamiento: el modelo está entrenado para emitir decisiones de routing (suite de smoke, boundary R-M, invariancia, imagen).
- Hooks de agente: soporte de decisiones multi-paso dentro de flujos de agentes (suite de 50 casos).
- Validación Text-to-SQL: clasificación de límites y corrección de consultas (suite de 32 casos).
- Detección de fugas de datos (DLP) en chino tradicional: clasificación de subcategorías y compuestos de cuatro cabeceras.
- Procesamiento multimodal: hereda torre de visión del modelo base (image-text-to-text), aunque el ajuste no modifica vision_tower.
- Capacidades multilingües limitadas a inglés y chino.
- Calibración de confianza: métricas ECE y errores de alta confianza documentadas, útil para umbrales en producción.
- No se documenta tool calling genérico ni function calling fuera de las tareas de enrutamiento/hooks.

## Casos de uso

- Enrutamiento de peticiones en sistemas de agentes: el modelo clasifica la intención de una consulta y decide a qué subagente o herramienta derivarla, con latencias p50 de 27,92 ms en modo INT8+FP8, adecuado para routers de alta concurrencia.
- Validación de hooks de agente en pipelines multi-paso: comprueba si una acción propuesta por un agente cumple las condiciones esperadas antes de ejecutarse, con una suite de 45/50 casos superados.
- Puerta de seguridad Text-to-SQL: filtra y valida consultas SQL generadas por un LLM antes de ejecutarlas, detectando límites peligrosos (30/32 casos en la suite de boundary).
- DLP en entornos zh-TW: detección de fugas de datos en chino tradicional con cuatro cabeceras compuestas, con 24/24 casos superados y p50 de 46,54 ms, apto para inspección en línea.
- Clasificación de contenido multimodal: al conservar la torre de visión, puede clasificar pares imagen-texto en tareas de decisión, aunque el ajuste se centró en texto.
- Despliegue en hardware limitado: con 5,5 GiB de VRAM activa en modo INT8+FP8, cabe en GPUs de consumo con 8 GB o más, permitiendo clasificadores de decisión en estaciones de trabajo sin GPU de datacenter.
- Filtrado previo en pipelines de generación: actúa como clasificador de bajo coste (25,51 QPS a batch 1) para descartar o redirigir peticiones antes de invocar un modelo generativo grande.

## Benchmarks y rendimiento

Evaluación held-out en GB10 comparando la variante 30L INT8+FP8, la 30L BF16 con compile y el profesor 42L bf16_eager:

| Metrica | 30L INT8+FP8 | 30L BF16 (compile) | 42L profesor |
|---|---:|---:|---:|
| VRAM activa / pico (GiB) | 5,504 / 6,02 | 10,655 / 11,197 | 14,230 / 14,346 |
| Latencia p50 / p95 (ms) | 27,92 / 47,76 | 39,25 / 61,04 | 121,19 / 153,98 |
| DLP zh-TW 4 cabeceras p50 (ms) | 46,54 | 59,73 | 177,79 |
| Throughput B1 / B4 / B8 (QPS) | 25,51 / 34,62 / 35,11 | 19,26 / 26,86 / 27,71 | 8,09 / 8,07 / 8,06 |
| Suite 1 routing (smoke / boundary R-M / inv / img) | 12-12 / 27-25 / True / 4/4 | 12-12 / 27-25 / True / 4/4 | 12-12 / 27-26 / True / 4/4 |
| Suite 2 agent hooks | 45/50 | 45/50 | 49/50 |
| Suite 3 Text-to-SQL boundary | 30/32 | 29/32 | 31/32 |
| Suite 4 DLP zh-TW (single+multi / subheads) | 24/24 (16/16) | 24/24 (16/16) | 24/24 (16/16) |
| ECE / errores alta confianza (>=0,90) | 0,0789 / 0/134 | 0,0868 / 0/132 | 0,0477 / 0/169 |
| Flips vs profesor (max abs dp) | 8/202 (0,4818) | 7/202 (0,4555) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 5,5 GiB activa y 6,02 GiB de pico en modo INT8+FP8; 10,655 GiB activa y 11,197 GiB de pico en BF16 con compile; 14,23 GiB en BF16 eager para el profesor de 42 capas.
- GPU recomendadas: el modo INT8+FP8 se midió en GB10; por tamaño, cabe en GPUs de consumo con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) en cuantización, y en A100/H100 con holgura para BF16.
- Cabe en GPU de consumo: sí, en modo cuantizado INT8+FP8 con 8 GB o más.
- Opciones de despliegue: transformers (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: p50 de 27,92 ms y p95 de 47,76 ms en INT8+FP8; 25,51 QPS a batch 1, 34,62 a batch 4 y 35,11 a batch 8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM (modo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| strands-decider-E4B-30l-distilled | 5,71 B | no disponible | 5,5 GiB (INT8+FP8) | apache-2.0 | Hugging Face |
| strands-decider-E4B-gemma4-v2-2611 (profesor, 42L) | no disponible | no disponible | 14,23 GiB (BF16 eager) | apache-2.0 | Hugging Face |
| 30L BF16 (compile) | 5,71 B | no disponible | 10,66 GiB | apache-2.0 | misma familia |

No se dispone de datos de otros modelos comparables de la misma categoría (clasificadores de decisión para agentes) en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho: solo 2 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- Idiomas limitados a inglés y chino; no se garantiza comportamiento en castellano ni en otras lenguas.
- La poda elimina 12 capas intermedias de KV compartida: puede degradar tareas fuera de las suites evaluadas (routing, hooks, Text-to-SQL, DLP).
- Riesgo de alucinación en clasificación: aunque el ECE es bajo (0,0789), los flips respecto al profesor alcanzan 8/202 con max abs dp de 0,4818, lo que indica decisiones potencialmente divergentes en casos límite.
- El ajuste LoRA no toca vision_tower: las capacidades de imagen heredadas del modelo base no han sido reentrenadas ni validadas en esta variante.
- No se documentan resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que dificulta comparaciones externas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo deriva de un checkpoint de terceros (StrandsAgents) cuyo linaje Gemma 4 conviene verificar en cuanto a términos de uso.
- No hay pesos GGUF publicados, lo que limita el despliegue en CPU o en herramientas tipo llama.cpp/Ollama.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones o documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zxzinn/strands-decider-E4B-30l-distilled
- Modelo base: https://huggingface.co/StrandsAgents/strands-decider-E4B-gemma4-v2-2611
- Commit del modelo base: 1717bca732ba4ef8c8c531fbc9875fafaf858811
