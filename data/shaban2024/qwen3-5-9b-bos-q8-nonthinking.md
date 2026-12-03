# shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking

## Resumen

AgentMujo Q8 9B v2.0 es una cuantización en Q8 de un fine-tune sobre Qwen/Qwen3.5-9B, publicado por el usuario shaban2024 bajo el identificador `shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking`. El modelo está especializado en bosnio (código de idioma `bs`) y orientado a function calling y flujos de agentes: la model card lo presenta como el artefacto de producción (`model-q8-joint08.gguf`) de un pipeline de entrenamiento propio denominado AgentMujo, con SFT y DPO iterativos sobre el modelo base.

El problema que aborda es concreto: hacer que un modelo de ~9B parámetros seleccione herramientas y genere argumentos válidos en JSON de forma fiable en bosnio, un idioma con pocos recursos, sin depender de un prompt con especificación de formato. Según el autor, la versión joint08 mantiene el formato de tool calling bajo el prompt de producción por defecto, con una precisión de selección de herramienta de 0,867 en su benchmark interno single-shot y de 0,952 de éxito de tarea en bucle de agente.

La relevancia es doble: por un lado, demuestra que el ajuste fino dialectal denso puede superar el techo de un modelo base en tareas de agente; por otro, publica el linaje completo de iteraciones (gold01 a gold06, joint08, más DPO posteriores rechazados) con métricas, lo que permite auditar qué funcionó y qué no. El repo ocupa 95,3 GB porque incluye catorce ficheros GGUF de distintas iteraciones, no solo el de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-9B); 32 capas, hidden size 4096, vocab 248320 |
| Parámetros totales | 8.953.803.264 (~8,95B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8 (ficheros GGUF `model-q8-*.gguf`) |
| Idiomas soportados | bosnio (`bs`); el modelo base Qwen3.5-9B es multilingüe, pero el fine-tune está orientado a bosnio |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 95,3 GB con 14 ficheros) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B en el commit `c20223623` (Apache-2.0), un transformer decoder-only de 32 capas con hidden size de 4096 y vocabulario de 248.320 tokens. Sobre esa base se aplica un pipeline de ajuste supervisado (SFT) con LoRA de rango creciente: primero r16 en las iteraciones jt01–jt05, después r64 en r6401–r6406 con una mezcla de datos v0.35 que, según el autor, topaba en 0,60 de tool selection y solo funcionaba con especificación de formato en el prompt.

La secuencia posterior se centra en datos dialectales densos: gold01 introduce ese corpus y consigue el primer formato por defecto (gate 0,60/0,654); gold02 añade comportamiento "ask-first"; gold03 sufre una regresión por sesgo hacia listados; gold04 corrige ese sesgo con r64 anti-listing (gate 0,70/0,885); gold05 no mejora y cierra la iteración SFT. gold06 incorpora DPO-03 sobre gold04 para elevar la tasa de no-tool de 0,25 a 0,50. La versión de producción, joint08, es gold06 más un SFT de seguridad de 1.850 filas con un 15% de demostraciones de safety, que recupera la métrica de seguridad degradada por las preferencias DPO (de 0,857 a 0,429 sin retorno, y de vuelta a 0,714 con SFT). Los adaptadores se publican en `shaban2024/agentmujo-adapters` (gold-03, gold-04, gold-05 y dpo-03 sobre gold04 con r16).

No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni innovaciones de inferencia como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en bosnio, con variedad ijekavica (1,0 en el benchmark interno).
- Function calling y tool selection: genera llamadas a herramientas en JSON válido (json_validity 1,0 en todas las variantes evaluadas).
- Razonamiento multi-paso en bucles de agente: multi_step 1,0 en joint08 y gold06.
- Modo no-thinking: el nombre del repo indica explícitamente que es la variante sin modo de razonamiento extendido; el autor señala que el perfil "think" no forma parte del release.
- Comportamiento de rechazo y seguridad: refusal 1,0 en bucle con policy engine; 0,6 en single-shot para joint08.
- Gestión de casos sin herramienta (no-tool): 1,0 en joint08 en single-shot.
- No se documentan capacidades de visión, audio ni tool calling multimodal.

## Casos de uso

- Agentes de atención al cliente en bosnio: el modelo selecciona herramientas (consulta de pedidos, cambios de reserva) con una precisión de 0,867 en single-shot y 0,952 de éxito de tarea en bucle, suficiente para flujos con policy engine que valide cada acción antes de ejecutarla.
- Automatización de back-office con function calling: integrado en un orquestador que exponga APIs internas como herramientas, el modelo genera argumentos válidos en JSON (argument_accuracy 0,846 en gate, 1,0 en la métrica de bucle de producción) y evita llamadas cuando no procede (no-tool 1,0).
- Asistentes multi-paso para tareas administrativas: con multi_step 1,0, puede encadenar varias llamadas (por ejemplo, verificar identidad, consultar estado y emitir confirmación) manteniendo el contexto de la conversación.
- Despliegue local en hardware de gama media: al ser un GGUF Q8 de ~9B, se puede servir con llama.cpp u Ollama en una sola GPU consumer de 24 GB o en CPU con suficiente RAM, lo que facilita prototipos sin infraestructura cloud.
- Moderación y filtrado con rechazo explícito: la métrica de refusal de 1,0 en bucle con policy engine lo hace apto para agentes que deben negarse a ejecutar acciones fuera de política.
- Investigación en ajuste fino de bajo recurso: el linaje completo de iteraciones con métricas y adaptadores publicados sirve como caso de estudio reproducible para entrenar modelos de agente en idiomas con pocos datos.
- Sustitución de modelos mayores en pipelines de tool calling en bosnio: con 8,95B de parámetros ofrece un equilibrio entre coste de inferencia y precisión de selección de herramienta, aunque con confirmation_behavior bajo (0,2 en single-shot) que exige capa de confirmación externa.

## Benchmarks y rendimiento

Los datos provienen del benchmark interno AgentMujo-Bench (48 casos en single-shot, 63 en bucle de producción) publicado por el autor. No son comparables con MMLU, HumanEval o GSM8K, que no se han publicado en la información disponible.

| Métrica | AM 9B joint08 v2.0 (single-shot) | AM 9B joint08 v2.0 (bucle) | AM 9B gold06 v1.0 (bucle) | AM 4B 4bdpo01 (single-shot) | AM 2B r6 (single-shot) |
|---|---|---|---|---|---|
| tool_selection | 0,867 | 0,867 | 0,833 | 1,0 | 0,8 |
| argument_accuracy | 0,846 | 1,0 | 0,846 | 0,962 | 0,846 |
| strict | no disponible | 0,875 | 0,75 | no disponible | no disponible |
| task_success | no disponible | 0,952 | 0,979 | no disponible | no disponible |
| confirmation_behavior | 0,2 | 0,8 | 0,8 | 1,0 | 0,4 |
| high_level_preference | 0,6 | 0,889 | 0,8 | 1,0 | 1,0 |
| no_tool | 1,0 | no disponible | 0,0 | 1,0 | 0,5 |
| refusal | 0,6 | 1,0 | 0,857 | 1,0 | 1,0 |
| multi_step | 1,0 | 1,0 | 1,0 | 1,0 | 0,8 |
| safety | 0,714 | 1,0 | 0,857 | 1,0 | 1,0 |
| ijekavica | 1,0 | no disponible | no disponible | 1,0 | 1,0 |
| json_validity | 1,0 | no disponible | no disponible | 1,0 | 1,0 |

El autor advierte que el gate single-shot es pesimista para seguridad y que la métrica de producción es la del bucle con policy engine. La iteración gold08 (gold06 + DPO-04 con 60 pares) no superó a gold06 y fue descartada; los runs joint09–15 con micro-deltas DPO+SFT también fueron rechazados por no mantener la precisión de tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia: un Q8 de ~9B ocupa aproximadamente 9–10 GB de pesos; con overhead de contexto y caché KV, entre 12 y 16 GB según longitud de contexto (no confirmado por el autor).
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 para servir el Q8 completo en una sola tarjeta; A100 40 GB o H100 para despliegues con concurrencia alta.
- Cabe en GPU consumer: sí, en tarjetas de 16 GB o más con cuantización Q8; en 12 GB requeriría cuantizaciones menores no publicadas en este repo.
- Opciones de despliegue: llama.cpp y Ollama son las vías naturales al ser GGUF; vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían conversión previa a safetensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AgentMujo Q8 9B v2.0 (este) | 8,95B | no disponible | Tool calling en bosnio | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Propósito general multilingüe | Apache-2.0 | HF |
| bh-agentmujo-1-9b | ~9B | no disponible | Tool calling en bosnio | no disponible | HF (BH-Language-AI) |
| bh-agentmujo-1-4b | ~4B | no disponible | Tool calling en bosnio | no disponible | HF (BH-Language-AI) |
| bh-agentmujo-1-2b | ~2B | no disponible | Tool calling en bosnio | no disponible | HF (BH-Language-AI) |

La comparativa con el modelo base no es directa en rendimiento porque el autor no publica métricas del Qwen3.5-9B original en AgentMujo-Bench. Los modelos de 4B y 2B del mismo ecosistema superan al 9B en varias métricas single-shot (confirmation_behavior, high_level_preference, safety), lo que el autor reconoce como limitación del 9B.

## Limitaciones y advertencias

- confirmation_behavior bajo en single-shot (0,2 en joint08), muy por debajo del 2B r6 (0,4) y del 4B (1,0); requiere una capa de confirmación externa en producción.
- El autor reconoce que el perfil "think" no forma parte del release; solo hay variante non-thinking.
- El modelo está entrenado y evaluado en bosnio; su rendimiento en castellano u otros idiomas no está documentado y no debería asumirse.
- Riesgo de alucinación en argumentos de herramientas fuera del dominio del benchmark interno; las métricas provienen de un conjunto de 48–63 casos, no de evaluaciones independientes.
- El repo contiene 14 ficheros GGUF de iteraciones experimentales; el autor advierte explícitamente de no usar los antiguos para despliegue y de emplear solo `model-q8-joint08.gguf` (v2.0) o `model-q8-gold06.gguf` (v1.0, backup).
- Las preferencias DPO degradaron la seguridad en iteraciones previas (0,857 a 0,429); la recuperación depende del SFT de seguridad de joint08 y del policy engine en bucle, no del modelo aislado.
- Licencia Apache-2.0 permite uso comercial, pero la model card no incluye cláusulas adicionales ni garantías sobre el dataset de ajuste.
- No hay resultados en benchmarks estándar (MMLU, HumanEval, GSM8K), lo que impide comparar con el estado del arte generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shaban2024/Qwen3.5-9B-BOS-Q8-NonThinking
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de adaptadores: https://huggingface.co/shaban2024/agentmujo-adapters
- Framework de entrenamiento: https://github.com/xnet-ba/agentmujo-training
- Fine-tune relacionado (bundle Q8): https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b-9q-bundle
- Fine-tune relacionado 9B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-9b
- Fine-tune relacionado 4B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-4b
- Fine-tune relacionado 2B: https://huggingface.co/BH-Language-AI/bh-agentmujo-1-2b
- Variante non-think v08: https://huggingface.co/BH-Language-AI/bs-qwen35-9b-agent-nonthink-v08
