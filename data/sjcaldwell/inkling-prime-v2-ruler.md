# SJCaldwell/inkling-prime-v2-ruler

## Resumen

Inkling-Prime v2 RULER es un adaptador LoRA de tipo *attention-only* (`r=32`, `alpha=32`) publicado por SJCaldwell sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de un ajuste posterior orientado a agentes (agentic coding-agent) que emplea una receta de RL denominada Agentic RLM-Judging-RLM RULER, en la que un juez de la misma familia (Inkling-2-Small) inspecciona los rollouts dentro de un intérprete `python_repl` para romper empates en grupos de recompensa.

El adaptador está pensado para servirse de forma nativa con vLLM (`--enable-lora`, `--max-lora-rank 32`) junto con el modelo base, con una ventana de contexto de 131.072 tokens y parsers específicos de tool calling y razonamiento (`--tool-call-parser inkling`, `--reasoning-parser inkling`). El repositorio pesa 0,1 GB y contiene 288 tensores remapeados a `base_model.model.model.llm.*`.

Su relevancia radica en que demuestra mejoras medibles en tareas de agente de largo horizonte (BrowseComp-Plus, CodeQA) frente a su predecesor `v2-rlvr` y al modelo base, manteniendo una tasa de errores de herramienta del 0,0 %. No obstante, se trata de un adaptador experimental de un autor individual, sin descargas ni validación externa en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA *attention-only* sobre transformer (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | No disponible (adaptador LoRA: 288 tensores, rango 32; totales del modelo base no especificados) |
| Parametros activos | No disponible |
| Longitud de contexto | 131.072 tokens (según la configuración de servicio vLLM indicada en la model card) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA *attention-only* con `r=32` y `alpha=32`, compuesto por 288 tensores remapeados a `base_model.model.model.llm.*` para permitir el servicio nativo con `vllm --enable-lora`. Se aplica sobre `thinkingmachines/Inkling-2-Mini` y se inicializa (warm-start) directamente desde `SJCaldwell/inkling-prime-v2-rlvr`.

La receta de post-entrenamiento se denomina Agentic RLM-Judging-RLM RULER y se ejecuta sobre el framework `PrimeIntellect-ai/prime-agent`. Los hiperparámetros citados son: KL `k1` con `beta=0.005` anclado a `v2-rlvr`, `lr=1.5e-5`, combinación Dr. GRPO + CISPO con pesos `0.2/0.28`, y 25 pasos con 8×4 = 32 episodios por paso. La innovación principal es el uso de un juez de la misma familia (`thinkingmachines/Inkling-2-Small`) que inspecciona programáticamente cada grupo de `G=4` rollouts (incluidos todos los turnos raíz y los subagentes hijos de profundidad 1) dentro de `python_repl`. Los bonos heurísticos de shaping están desactivados y la composición de recompensas garantiza `fail < pass`: los rollouts correctos se mapean a `[0.70, 1.00]` (`0.70 + 0.30 * ruler_score`) y los fallidos a `[0.00, 0.65]` (`0.45 * raw_reward + 0.20 * ruler_score`). Según la model card, esto rompe el 92,6 % (112/121) de los empates todo-aprobado `[1,1,1,1]` y el 36,8 % de los empates todo-fallido en 200 grupos juzgados, con un 85,0 % de veredictos JSON válidos.

## Capacidades

- Generación de texto con soporte de modo razonamiento (parsers `inkling` de razonamiento y tool calling en vLLM).
- Tool calling / function calling nativo mediante `--enable-auto-tool-choice`.
- Ejecución de agentes multi-paso con subagentes anidados (transcripciones de profundidad 1 en los rollouts).
- Uso de `python_repl` como herramienta de ejecución de código durante la trayectoria del agente.
- Tareas de búsqueda y recuperación de información de contexto largo (BrowseComp-Plus, CodeQA).
- Tareas de razonamiento sobre contexto largo tipo RULER/OOLONG.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Agente de búsqueda web con contexto largo: el adaptador está entrenado y evaluado en BrowseComp-Plus (100 documentos, ~4,2 M tokens), donde alcanza un 90,0 % exacto, por lo que es adecuado para pipelines de recuperación y síntesis sobre corpus extensos servidos con 131K de contexto.
- Asistente de código sobre repositorios grandes: en CodeQA (~3,4 M caracteres) obtiene un 90,0 % con 19,1 s de mediana de tiempo, lo que lo hace viable para consultas sobre bases de código extensas con baja latencia percibida.
- Agente de codificación con ejecución de código: el entrenamiento con `python_repl` y la tasa de 0,0 % de errores de herramienta en 40 tareas lo orientan a flujos donde el modelo invoca herramientas de forma fiable desde el primer turno.
- Orquestación de subagentes: el entrenamiento incluye transcripciones de subagentes de profundidad 1, por lo que puede emplearse en arquitecturas jerárquicas donde un agente raíz delega en hijos.
- Servicio multi-adaptador con vLLM: al ser un LoRA remapeado a `base_model.model.model.llm.*`, puede cargarse junto al modelo base con `--enable-lora` y `--max-lora-rank 32`, permitiendo servir varias variantes sobre la misma instancia.
- Evaluación de agentes en entornos controlados: el harness `rlm_evals/` y el binario sin modificar de `prime-agent` permiten reproducir las métricas publicadas para comparar configuraciones de RL.

## Benchmarks y rendimiento

Evaluación con el binario sin modificar de `prime-agent`, `--limit 10 --concurrency 4 --timeout 420`, servido en 1×H100 con vLLM y contexto de 131K:

| Benchmark (N=10 cada uno) | Base (Inkling-2-Mini) | v1 | v2-rlvr (Step 25) | s3b-step50 (+25 Binary) | v2-ruler (este modelo) |
|---|---:|---:|---:|---:|---:|
| BrowseComp-Plus (100d, ~4,2M) | 90,0 % (60 % ex) | 80,0 % (80 % ex) | 80,0 % (70 % ex) | 80,0 % (70 % ex) | 90,0 % (90 % exact) |
| CodeQA (~3,4M chars) | 80,0 % (25,1 s) | 80,0 % (32,3 s) | 80,0 % (33,5 s) | 60,0 % (21,4 s) | 90,0 % (19,1 s) |
| OOLONG-Pairs (32K, F1 O(N²)) | 47,31 % (420 s) | 64,47 % (349 s) | 88,98 % (233 s) | 62,25 % (283 s) | 63,62 % (267 s) |
| OOLONG (131K, O(N)) | 0,0 % | 0,0 % | 0,0 % | 0,0 % | 0,0 % |
| Tool Errors / Turn-1 Unknown Tool (40 tareas) | 0,42 % / 2,5 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % |

La model card destaca máximos históricos en BrowseComp-Plus (90,0 % exacto, con un 30 % menos de llamadas a herramientas frente a `v2-rlvr`) y en CodeQA (90,0 %, 19,1 s de mediana, +30 puntos sobre 25 pasos adicionales de RLVR binario). En OOLONG-Pairs el resultado (63,62 %) queda por debajo de `v2-rlvr` (88,98 %), lo que el autor atribuye a la necesidad de asignación de crédito a nivel de turno en trayectorias de más de 20 turnos. OOLONG a 131K se mantiene en 0,0 % en todas las variantes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la evaluación se realizó en 1×H100 con vLLM y contexto de 131K, lo que implica que el modelo base más el adaptador deben caber en 80 GB para esa configuración.
- GPU recomendadas: H100 (configuración usada en la evaluación). No se especifican alternativas.
- GPU de consumo: no disponible; no hay datos sobre si cabe en RTX 4090 u otras tarjetas consumer.
- Despliegue: vLLM con `--enable-lora --max-lora-rank 32 --lora-modules inkling-prime-v2-ruler=SJCaldwell/inkling-prime-v2-ruler --enable-auto-tool-choice --tool-call-parser inkling --reasoning-parser inkling --max-model-len 131072`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; en CodeQA se reporta una mediana de 19,1 s por tarea (N=10).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | BrowseComp-Plus | CodeQA | OOLONG-Pairs | Licencia |
|---|---|---:|---:|---:|---:|---|
| Inkling-Prime v2 RULER (este) | LoRA sobre Inkling-2-Mini | 131K | 90,0 % | 90,0 % | 63,62 % | Apache-2.0 |
| Inkling-Prime v2-rlvr | LoRA sobre Inkling-2-Mini | 131K | 80,0 % | 80,0 % | 88,98 % | Apache-2.0 |
| Inkling-Prime v1 | LoRA sobre Inkling-2-Mini | 131K | 80,0 % | 80,0 % | 64,47 % | Apache-2.0 |
| Inkling-2-Mini (base) | Modelo base | 131K | 90,0 % | 80,0 % | 47,31 % | No disponible |

No se dispone de datos de parámetros totales del modelo base ni de comparativas con modelos de otras familias.

## Limitaciones y advertencias

- El adaptador no mejora en todas las tareas: en OOLONG-Pairs cae a 63,62 % frente al 88,98 % de `v2-rlvr`, y OOLONG a 131K permanece en 0,0 % en todas las variantes evaluadas.
- Las evaluaciones son con N=10 por benchmark, lo que implica alta varianza estadística; las diferencias de 10 puntos porcentuales pueden no ser significativas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa ni revisión por pares.
- El autor indica explícitamente que las trayectorias largas de más de 20 turnos motivan asignación de crédito a nivel de turno, lo que sugiere debilidades en horizontes largos.
- No se especifican idiomas soportados ni tipos de cuantización; la cuantización del adaptador LoRA no está documentada.
- La licencia Apache-2.0 del adaptador no cubre necesariamente el modelo base `thinkingmachines/Inkling-2-Mini`, cuya licencia no está disponible en la información proporcionada; verificar antes de uso comercial.
- Riesgo de alucinación y sesgos: no documentados en la model card.
- El adaptador requiere remapeo de tensores a `base_model.model.model.llm.*`; su uso fuera de vLLM con `--enable-lora` no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/SJCaldwell/inkling-prime-v2-ruler
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Warm-start parent (v2-rlvr): https://huggingface.co/SJCaldwell/inkling-prime-v2-rlvr
- Predecesor (v1): https://huggingface.co/SJCaldwell/inkling-prime-v1
- Código de entrenamiento y harness de evaluación: https://github.com/SJCaldwell/inkling-prime-rl
- Framework prime-agent: https://github.com/PrimeIntellect-ai/prime-agent
