# Synchopate/Inkling-2-Mini-Monza-RS-v3-Darwin-v71-GGUF

## Resumen

Inkling-2-Mini-Monza-RS-v3-Darwin-v71-GGUF es una distribucion compilada en formato GGUF del modulo de aprendizaje continuo Darwin v7.1, integrado sobre el modelo base Inkling-2-Mini-Monza-RS-v3, a su vez derivado de thinkingmachines/Inkling-2-Mini. Lo publica el usuario Synchopate bajo licencia Apache 2.0 y su proposito es empaquetar en pesos GGUF estandar la competencia de ingenieria inversa de binarios aprendida por Darwin v7.1, de modo que pueda ejecutarse sin hooks personalizados ni codigo propietario de inferencia.

El modelo emplea una arquitectura MoE de transformer con bucles (looped transformer): 26.070.385.152 parametros fisicos, 3.4B parametros activos por token y 24 capas fisicas que se recorren como 48 capas logicas. El checkpoint pesa 18.20 GiB en disco, lo que permite inferencia en hosts CPU de 24-32 GB de RAM, Macs Apple Silicon de 24 GB o GPUs con 24 GB de VRAM. Su relevancia radica en que permite verificar de forma independiente, con llama.cpp estandar, el comportamiento certificado en la suite OOD-454 de reparacion ciega de ingenieria inversa.

El modelo esta orientado a conversacion y tareas de analisis de codigo y binarios, con soporte declarado de ingles e italiano. No se han publicado datos sobre longitud de contexto nativa, tipos de cuantizacion disponibles mas alla del archivo Q8Down distribuido, ni resultados de benchmarks generales como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con looped transformer (24 capas fisicas / 48 logicas) |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | 3.4B por token |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa -c 16384) |
| Tipos de cuantizacion | Q8Down (archivo unico distribuido); no se detallan otras variantes |
| Idiomas soportados | en, it |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 estandar (compatible con llama.cpp b12604+, Ollama, LM Studio) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos (MoE) y capas recurrentes en bucle: 24 capas fisicas se ejecutan como 48 capas logicas, lo que reduce el coste de memoria frente a un modelo denso equivalente manteniendo profundidad efectiva. El checkpoint contiene 26,07B parametros fisicos con 3,4B activos por token. El modelo base es thinkingmachines/Inkling-2-Mini, sobre el que Synchopate publico la variante Monza-RS v3 y, posteriormente, esta compilacion con Darwin v7.1.

Darwin v7.1 se describe como un modulo de aprendizaje continuo de backbone congelado de 21,68 MB que aportaba competencia de ingenieria inversa de binarios. En esta release, esa competencia se ha compilado directamente en los pesos GGUF, sin hooks de runtime ni neuronas adicionales. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La validacion publicada se centra en la suite OOD-454 de reparacion ciega en dos turnos con oraculo diferencial clang ASan/UBSan, no en benchmarks generales de lenguaje.

## Capacidades

- Generacion de texto conversacional en ingles e italiano.
- Razonamiento y reparacion iterativa de codigo en tareas de ingenieria inversa de binarios (reparacion ciega en dos turnos, CEGAR).
- Capacidad de compilacion y verificacion de codigo C11, segun los controles C11 del benchmark General-36.
- Ejecucion en CPU con llama.cpp estandar, Ollama y LM Studio, y en GPU via CUDA, Metal o Vulkan.
- Aceleracion opcional en CPU/hibrido con llama-modchip v4.2.0 (kernels AVX-512).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; la reparacion en dos turnos de OOD-454 es el unico flujo multi-paso documentado.
- Capacidades multimodales (vision, audio): no disponibles.

## Casos de uso

- Reparacion automatica de codigo en pipelines de ingenieria inversa: el modelo puede recibir un binario o fragmento de codigo y una traza de fallo del oraculo diferencial, y proponer parches en dos turnos. Es adecuado porque su entrenamiento y validacion se centran precisamente en reparacion ciega CEGAR sobre OOD-454.
- Verificacion independiente de releases de modelos: al ser un GGUF v3 estandar sin hooks, cualquier investigador puede descargarlo y ejecutar la suite OOD-454 en llama.cpp sin modificar el runtime, lo que permite auditar las afirmaciones del autor.
- Analisis de codigo C11 y compilacion: los controles C11 del General-36 (6/6) indican que el modelo mantiene competencia en generacion y correccion de codigo C conforme a estandar.
- Asistente conversacional bilingue ingles-italiano en entornos con recursos limitados: al caber en 24-32 GB de RAM y ejecutarse en CPU, puede desplegarse en estaciones de trabajo sin GPU para tareas de chat y soporte tecnico en esos dos idiomas.
- Evaluacion de tecnicas de aprendizaje continuo: investigadores que estudien compilacion de modulos de continual learning en pesos estandar pueden usar este checkpoint como caso de estudio reproducible con SHA-256 publicado.
- Despliegue en Apple Silicon: con 24 GB o mas de memoria unificada, el modelo puede servirse localmente en Macs mediante llama.cpp con Metal, util para prototipado y pruebas de concepto sin infraestructura cloud.
- Investigacion sobre arquitecturas looped transformer y MoE: el checkpoint permite medir latencia, throughput y calidad de un MoE con 24 capas fisicas y 48 logicas en hardware consumer.

## Benchmarks y rendimiento

Los datos publicados corresponden a mediciones directas sobre este GGUF compilado con llama-server estandar, decodificacion greedy y reparacion ciega en dos turnos:

| Subconjunto | Monza-RS v3 Base (GGUF) | Darwin v7.1 Raw Hook | Este GGUF compilado (sin hooks) |
|---|---:|---:|---:|
| General-36 (QA20 + GEN10 + CTRL6) | 36 / 36 | 36 / 36 | 36 / 36 (20/20, 10/10, 6/6 C11) |
| OOD-454 Discordant-21: Blind Repair (CG) | 6 / 21 (28,6%) | 15 / 21 (71,4%) | 15 / 21 (71,4%) |
| OOD-454 Discordant-21: Single-Shot Pass 1 (1P) | 3 / 21 (14,3%) | 8 / 21 (38,1%) | 12 / 21 (57,1%) |
| Tamano en disco | 14,34 GiB | 14,34 GiB + 21,7 MB | 18,20 GiB (19.538.982.272 B) |

El autor certifica en el scorecard original 434/454 en reparacion ciega de dos turnos para Darwin v7.1 con hook, frente a 429/454 de Rosetta rank-32 LoRA GRPO (p = 0,3593) y 425/454 de Monza Base congelado. Sin embargo, la reevaluacion completa de las 454 tareas no se ha repetido sobre este GGUF compilado: solo se han medido las 36 tareas generales y las 21 tareas discordantes donde base y Darwin discrepaban. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo Q8Down ocupa 18,20 GiB (19,54 GB) en disco; el autor indica que funciona en hosts CPU de 24-32 GB de RAM, Macs Apple Silicon de 24 GB o mas y GPUs con 24 GB de VRAM. Contextos largos incrementan el consumo de KV cache.
- GPU recomendadas: no se especifican modelos concretos; por tamano, encaja en GPUs de 24 GB o mas (por ejemplo, RTX 3090, RTX 4090, A5000, L40S). Compatible con CUDA, Metal y Vulkan.
- Cabe en GPU consumer: si, en GPUs de 24 GB o mas con cuantizacion Q8Down; con cuantizaciones menores no documentadas podria caber en GPUs de 16 GB, aunque no hay datos publicados al respecto.
- Opciones de despliegue: llama.cpp b12604+ (llama-server), Ollama, LM Studio, y llama-modchip v4.2.0 como acelerador CPU/hibrido con kernels AVX-512.
- Latencia y throughput: no disponible. El ejemplo de despliegue usa -c 16384 -fa on -ctk q8_0 -ctv q8_0 con --temp 0.0 --top-k 1, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OOD-454 (reparacion ciega) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este GGUF (Inkling-2-Mini Monza-RS v3 + Darwin v7.1) | 26,07B totales / 3,4B activos | no disponible | 15/21 en discordantes; 434/454 certificado solo con hook | Apache 2.0 | GGUF v3 estandar |
| Inkling-2-Mini-Monza-RS-v3-GGUF (base) | 26,07B totales / 3,4B activos | no disponible | 6/21 en discordantes; 425/454 | Apache 2.0 | GGUF |
| Darwin v7.1 raw (modulo de 21,68 MB sobre Monza) | 26,07B totales / 3,4B activos + modulo | no disponible | 15/21 en discordantes; 434/454 | Apache 2.0 | Requiere hook propietario |
| Rosetta rank-32 LoRA GRPO | no disponible | no disponible | 429/454 | no disponible | no disponible |

## Limitaciones y advertencias

- La reevaluacion completa de las 454 tareas OOD-454 no se ha ejecutado sobre este GGUF compilado; las cifras de 434/454 provienen del scorecard de Darwin v7.1 con hook, no de esta release.
- El autor declara explicitamente que no reclama un 434/454 recertificado de forma independiente para el artefacto compilado.
- El modelo solo declara soporte de ingles e italiano; el rendimiento en otros idiomas no esta documentado.
- No hay datos publicados sobre sesgos, tasa de alucinacion ni evaluaciones de seguridad.
- La longitud de contexto nativa no se especifica; el ejemplo usa 16384 tokens, pero no se confirma cual es el maximo soportado.
- El modelo esta especializado en ingenieria inversa y reparacion de codigo; su competencia general fuera de ese dominio no esta medida mas alla de General-36.
- Aunque la licencia Apache 2.0 permite uso comercial, el modulo Darwin original sigue siendo propietario; esta release solo distribuye los pesos compilados, no el pipeline de entrenamiento ni el compilador.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.
- El identificador de fecha de creacion (2026-12-18) es posterior a la fecha actual; conviene verificar la procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Inkling-2-Mini-Monza-RS-v3-Darwin-v71-GGUF
- Modelo base GGUF: https://huggingface.co/Synchopate/Inkling-2-Mini-Monza-RS-v3-GGUF
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Scorecard OOD-454 y verificador SHA-256: https://github.com/synchopate/darwin-ood454-scorecard
- Acelerador CPU/hibrido llama-modchip: https://github.com/synchopate/llama-modchip
