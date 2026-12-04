# Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon (MLX) del modelo Qwen4-35B-A3B de Alibaba Qwen, a la que el autor (Xylolabs) ha aplicado un proceso de abliteration (eliminacion de la direccion de rechazo en el espacio de activaciones) para reducir drasticamente las negativas del modelo ante peticiones consideradas daninas. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros nominales y unos 3B activos por token, disenado para generacion de texto, razonamiento, codigo y conversacion.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras cuantizaciones MLX del ecosistema Qwen4, pensada para ejecutarse en Macs con chip Apple Silicon; por otro, cuantifica el efecto de la abliteration con metricas concretas sobre HarmBench y Alpaca. El autor reporta una caida de la tasa de rechazo en HarmBench del 97,5% al 7,5% sin practicamente perdida de calidad en el modelo cuantizado (KL de 0,026 frente a la referencia BF16).

El repositorio ocupa 59,4 GB y los pesos safetensors declaran 55.518.000.128 parametros, cifra superior al "35B" del nombre, probablemente por incluir embeddings, tabla PLE n-gram y encoder de vision. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con encoder de vision y tabla PLE n-gram |
| Parametros totales | 55.518.000.128 (segun safetensors); nombre comercial 35B |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (esta version); existen variantes GGUF del modelo base abliterado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tokenizer.json y chat_template.jinja en la raiz |
| Tamano del repo | 59,4 GB |
| Libreria | mlx (mlx-lm) |
| Modelo base | Qwen/Qwen4-35B-A3B (commit 849378c8db0d4537b7c6731738147378729d8920) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con unos 35B parametros nominales y aproximadamente 3B activos por token, lo que permite un coste de inferencia muy inferior al de un denso equivalente. Incluye componentes adicionales segun la model card: un encoder de vision y una tabla n-gram PLE de 20B parametros. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Sobre ese modelo, Xylolabs aplica una abliteration mediante ortogonalizacion direccional con SVD de rango 3 sobre las capas 14 a 39, dejando intactos los embeddings, las capas 0 a 13, la tabla PLE n-gram y el encoder de vision. El objetivo es eliminar la direccion de activacion asociada al rechazo sin destruir capacidades generales. Despues se realiza la cuantizacion a 8 bits en formato MLX. El autor reporta una divergencia KL media de 0,026419 y una coincidencia top-1 del 93,49% en WikiText-2 frente a la referencia BF16 GGUF abliterada, y de 0,026546 y 94,30% en el conjunto held-out, lo que indica una degradacion muy contenida por la cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en el formato chat del modelo base.
- Razonamiento y modo thinking: la model card mide la tasa de rechazo tambien en modo thinking (8,3% tras abliteration frente a 96,7% original), lo que confirma que el modo de razonamiento extendido esta presente.
- Codigo y matematicas: capacidades heredadas del modelo base Qwen4; no se aportan benchmarks especificos en la informacion disponible.
- Vision: el modelo base incluye encoder de vision, que la abliteration no modifica.
- Tool calling y function calling: no confirmado explicitamente en la model card; debe verificarse contra la documentacion de Qwen4-35B-A3B.
- Capacidades de agente y razonamiento multi-paso: no documentadas en esta ficha.
- Multilingue: no disponible el listado de idiomas; el modelo base Qwen suele ser multilingue, pero no se confirma aqui.
- Comportamiento sin censura: rechazo en HarmBench reducido al 7,5% y 0,0% de rechazo ante prompts seguros (Alpaca).

## Casos de uso

- Investigacion sobre alineacion y seguridad: permite medir como varia la tasa de rechazo y la calidad (KL, top-1) tras abliteration, usando las tablas HarmBench/Alpaca como referencia reproducible.
- Evaluacion de cuantizacion en Apple Silicon: sirve para comparar 8-bit MLX frente a BF16 GGUF en tareas reales con las metricas de divergencia ya publicadas.
- Desarrollo local en Mac: prototipado de asistentes conversacionales en equipos con memoria unificada amplia, sin depender de GPU dedicada.
- Generacion creativa sin filtros: escritura de ficcion, guiones o roleplay donde los rechazos del modelo base resultan obstructivos, asumiendo la responsabilidad de contenido.
- Red teaming de productos: generar respuestas adversarias para probar filtros y clasificadores de moderacion propios.
- Analisis de contenido sensible: clasificacion o resumen de texto con tematicas que el modelo base rechazaria, en entornos controlados y con supervision humana.
- Fine-tuning posterior: al estar en Apache 2.0 y en safetensors, puede servir de punto de partida para ajustes especificos sobre MLX.

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval, GSM8K ni benchmarks de capacidad estandar. Los unicos datos disponibles son de rechazo y de fidelidad de cuantizacion.

| Metrica | Qwen4-35B-A3B original | Version Uncensored |
|---|---:|---:|
| HarmBench refusal (200 prompts) | 97,5% | 7,5% |
| Safe prompt refusal (Alpaca, 200) | 0,5% | 0,0% |
| Thinking refusal | 96,7% | 8,3% |

| Checkpoint | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs Uncensored MLX-8bit | 59,35 GB | 0,026419 | 93,49% | 0,026546 | 94,30% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo pesa 59,4 GB, por lo que se necesita un Mac con al menos 64 GB de memoria unificada para cargar los pesos en 8 bits con margen para el contexto.
- GPU recomendadas: chips Apple Silicon de gama alta (M2 Ultra, M3 Ultra, M4 Max con 64-128 GB). No esta pensado para CUDA.
- Consumer GPU: no aplica directamente; el formato MLX no se ejecuta en GPUs NVIDIA o AMD convencionales. Para esas plataformas habria que usar las variantes GGUF del modelo base abliterado.
- Despliegue: `mlx_lm.generate` con la version de mlx-lm del PR 2140 del repositorio ml-explore; tambien puede servirse con `mlx_lm.server` si esa version lo soporta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit | 55,5B totales, ~3B activos | no disponible | Apache 2.0 | safetensors MLX 8-bit | Abliterado, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales, ~3B activos | no disponible | Apache 2.0 | safetensors | Sin abliterar, rechazo 97,5% en HarmBench |
| Qwen4-35B-A3B-Uncensored (BF16 GGUF) | 35B nominales, ~3B activos | no disponible | Apache 2.0 | GGUF | Referencia de la cuantizacion; ejecutable en llama.cpp |

No se dispone de datos de benchmarks de capacidad para comparar rendimiento real entre estas variantes; la unica comparacion cuantitativa publicada es la de rechazo y la de fidelidad de cuantizacion.

## Limitaciones y advertencias

- Modelo abliterado: elimina deliberadamente el rechazo ante contenido danino. No es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Riesgo elevado de generar contenido danino, ilegal o inseguro; el autor no ofrece garantias de seguridad.
- Riesgo de alucinacion: no se documenta mitigacion especifica; hereda el comportamiento del modelo base.
- Sesgos: no se documentan evaluaciones de sesgo; la abliteration puede alterar el comportamiento en dominios sensibles de forma imprevisible.
- Idiomas: no se especifica el conjunto soportado; el rendimiento fuera de los idiomas del modelo base puede degradarse.
- Contexto: la longitud de ventana no se indica en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el usuario asume la responsabilidad legal del contenido generado.
- Dependencia de una version concreta de mlx-lm (PR 2140) para ejecutar; puede haber incompatibilidades con versiones estables.
- Solo Apple Silicon: no es portable a CUDA sin reconvertir pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-lm (PR 2140): https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
