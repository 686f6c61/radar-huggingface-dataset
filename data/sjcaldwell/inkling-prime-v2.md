# SJCaldwell/inkling-prime-v2

## Resumen

Inkling-Prime v2 (RLM Edition) es un adaptador LoRA de atencion publicado por SJCaldwell sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Se trata de un post-entrenamiento orientado a agentes de codigo que ejecutan tareas de razonamiento de contexto largo mediante el harness `prime-agent` de Prime Intellect, con una unica herramienta `python_repl`, llamadas programaticas a herramientas y subagentes paralelos por eventos (`rlm.spawn()` / `rlm.end_turn()`).

El adaptador se entrena con un curriculum de cuatro etapas que combina RLVR multi-turno, SFT destilado de trayectorias RLM y un esquema de asignacion de credito a nivel de turno ("turn-level credit assignment") con un juez de la misma familia (`Inkling-2-Small`) ejecutandose dentro de un sandbox. El checkpoint publicado corresponde a la etapa 4c ("20-Turn Turn-Level Agentic RULER") y se presenta como el mejor checkpoint global de una ablacion de 8 etapas.

Su relevancia actual radica en que aborda un problema practico de los agentes de contexto largo: la asignacion de credito en trayectorias multi-turno con subagentes, donde el exito o fracaso final no indica que turnos concretos fueron buenos o malos. El autor reporta mejoras de +11,74 puntos sobre el modelo base y +9,95 puntos sobre `inkling-prime-v1` en una media de cuatro benchmarks externos con `prime-agent`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini`; r=32, alpha=32, 288 tensores remapeados a `base_model.model.model.llm.*` |
| Parametros totales | no disponible (adaptador de 0,1 GB; parametros del modelo base no disponibles) |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens en la evaluacion con vLLM (contexto nativo del base no disponible) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el base puede servirse con vLLM) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 y alpha 32 con 288 tensores remapeados para permitir el servicio nativo con `vLLM --enable-lora`. El entrenamiento se realizo en cuatro etapas sobre Tinker (tier de 256K de entrenamiento / 1M de muestras), con continuidad de token-ID TITO entre turnos y plegado de contexto, usando Dr. GRPO + CISPO (0,2/0,28) con KL `k1` desacoplada, y sandboxes de Modal alineados con la API exacta de `prime-agent`.

Las etapas son: (1+2) RLVR multi-turno de codigo y agentes mas limpieza del turno 1 que elimina alucinaciones de la herramienta `bash` (de 62,5% a 0,0%); (3a) SFT destilado de contexto con trayectorias limpias de `rlm.spawn()`, `rlm.end_turn()` y `rlm.inbox.read()`, eliminando el busy-polling con `asyncio.sleep()` (de 79 a 0 llamadas); (3b) RLVR online multi-turno en 7 pools estratificados durante 25 pasos; y (4c) 20-Turn Turn-Level Agentic RULER durante 25 pasos adicionales con un coste de 32,93 USD en Tinker.

La innovacion principal de la etapa 4c es el esquema de recompensa anti-hacking con verificacion primero: los episodios que pasan se mapean a [0,70, 1,00] y los que fallan a [0,00, 0,65], garantizando matematicamente que fallo < exito (0 inversiones de orden en 499 comparaciones sobre 600 grupos juzgados). Cada turno raiz se etiqueta con `builder.current_turn_index` para alineacion 1:1 con `TITOSegment`; las puntuaciones del juez por turno (en [-1, +1]) se centran y se normalizan con un suelo de desviacion tipica de 0,25 (recortado a [-2, 2]) y se mezclan con `turn_credit_weight=0,25`. Ampliar el presupuesto de turnos del juez de 8 a 20 elevo la cobertura de veredictos de 83,0% a 99,5% (199/200) y la media externa de 4 benchmarks en +6,56 puntos, con solo 1,01 USD de computo adicional.

## Capacidades

- Generacion de texto y razonamiento multi-turno orientado a tareas de agente.
- Llamada programatica a herramientas: una unica herramienta `python_repl` con la que el modelo escribe y ejecuta codigo Python.
- Subagentes paralelos por eventos mediante `rlm.spawn()`, `rlm.end_turn()` y `rlm.inbox.read()`.
- Compactacion de contexto para trayectorias largas (hasta 131.072 tokens en evaluacion).
- Razonamiento de contexto largo medido en benchmarks RLM: `BrowseComp+`, `CodeQA`, `OOLONG` y `OOLONG-Pairs`.
- Capacidad de agente de codigo: el checkpoint se etiqueta como `coding-agent` y se evalua con el CLI sin modificar de `prime-agent`.
- Servicio con vLLM mediante `--enable-lora` gracias al remapeo de tensores.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agentes de investigacion web de contexto largo: el modelo puede gestionar tareas tipo `BrowseComp+` con hasta 131K tokens de contexto y subagentes paralelos, lo que permite descomponer una consulta en ramas de busqueda que se ejecutan concurrentemente y se agregan en la respuesta final.
- Analisis de codigo sobre repositorios extensos (`CodeQA`): el modelo ejecuta Python en un REPL para inspeccionar ficheros, ejecutar pruebas y responder preguntas sobre el codigo sin salir del bucle de herramientas.
- Procesamiento map-reduce sobre documentos largos (`OOLONG` / `OOLONG-Pairs`): los subagentes `rlm.spawn()` permiten dividir un corpus en fragmentos, procesarlos en paralelo y combinar los resultados, con compactacion de contexto para mantener la trayectoria dentro de la ventana.
- Orquestacion de subagentes en pipelines de agentes: el soporte nativo de `rlm.spawn()` y `rlm.end_turn()` encaja con harnesses que necesitan fan-out controlado y recogida de resultados por eventos, evitando el busy-polling que degradaba al modelo base.
- Servicio multi-tenant con LoRA dinamico: al ser un adaptador PEFT remapeado para vLLM, puede cargarse junto al base en un servidor `--enable-lora` y servirse a traves de la API compatible con OpenAI sin duplicar el modelo base.
- Evaluacion y ajuste de agentes de codigo en entornos sandbox: el checkpoint esta entrenado contra la API de `prime-agent` y sandboxes de Modal, por lo que es adecuado para experimentos de RLVR y evaluacion de politicas de agente en entornos aislados.
- Tareas de razonamiento multi-paso con verificacion programatica: la recompensa verificable primero y el juez en sandbox hacen que el modelo sea util en escenarios donde la respuesta final puede comprobarse ejecutando codigo, como calculos, transformaciones de datos o consultas sobre ficheros.

## Benchmarks y rendimiento

Resultados reportados por el autor con el CLI sin modificar de `prime-agent` (`-p --mode json --no-session`), vLLM sobre 1xH100, contexto de 131.072, `--limit 10 --concurrency 4 --timeout 420`:

| Checkpoint | Etapa | Media 4 benchmarks | BrowseComp+ | CodeQA | OOLONG (131K) | OOLONG-Pairs | Llamadas `sleep()` | Timeouts |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Inkling-2-Mini` | Base | 54,33% | 90,0% (41,6s) | 80,0% (15,0t) | 0,0% | 47,31% (420,0s) | 79 | 17/40 |
| `inkling-prime-v1` | Stage 1+2 RLVR | 56,12% | 80,0% (38,4s) | 80,0% (9,5t) | 0,0% | 64,47% (348,9s) | 78 | 14/40 |
| `s3a-sft` | Context-Distilled SFT | 53,60% | 80,0% (65,6s) | 80,0% (11,6t) | 0,0% | 54,40% (250,6s) | 0 | 16/40 |
| `inkling-prime-v2-rlvr` | Stage 3b Binary RLVR (25s) | 62,24% | 80,0% (51,7s) | 80,0% (13,6t) | 0,0% | 88,98% (232,9s) | 8 | 14/40 |
| `s3b-step50` | Stage 3b Binary RLVR (50s) | 50,56% | 80,0% (41,8s) | 60,0% (1... | no disponible | no disponible | no disponible | no disponible |

Datos adicionales reportados para el checkpoint publicado (`inkling-prime-v2`, etapa 4c):

- Media externa de 4 benchmarks con `prime-agent`: 66,07% (+11,74 puntos sobre el base y +9,95 sobre `inkling-prime-v1`).
- Dev `pass@1` en held-out: 85,29% (mejora de +17,64 puntos frente a 67,65% de la etapa anterior).
- Cobertura de veredictos del juez: 99,5% (199/200), con 100% en `rlm_mapreduce_pairs`, `rlm_mapreduce_linear` y `scale800`.
- 100% de grupos informativos en los 25/25 pasos de entrenamiento.
- 0 inversiones de orden entre episodios que pasan y que fallan en 499 comparaciones sobre 600 grupos juzgados.

La tabla del autor esta truncada en la fila `s3b-step50`, por lo que los datos restantes de esa fila y de los checkpoints posteriores no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el adaptador ocupa 0,1 GB y requiere cargar el modelo base `Inkling-2-Mini` completo, cuyos parametros no se indican.
- GPU recomendadas: el autor evalua con 1xH100 y vLLM con contexto de 131.072 tokens, `--limit 10 --concurrency 4 --timeout 420`.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM con `--enable-lora` (soportado explicitamente por el remapeo de los 288 tensores a `base_model.model.model.llm.*`); no se documentan otras opciones como llama.cpp, Ollama o TGI.
- Latencia y throughput: no se publican cifras agregadas de throughput; la model card reporta latencias por benchmark en la tabla comparativa (por ejemplo, 232,9s en `OOLONG-Pairs` para `inkling-prime-v2-rlvr` y 420,0s con timeout para el modelo base) y afirma que el checkpoint publicado ofrece la latencia mas baja y menos timeouts de la familia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media 4 benchmarks (`prime-agent`) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `SJCaldwell/inkling-prime-v2` (este) | LoRA r=32 sobre `Inkling-2-Mini` | 131.072 en evaluacion | 66,07% | Apache 2.0 | Hugging Face |
| `SJCaldwell/inkling-prime-v2-rlvr` | LoRA sobre `Inkling-2-Mini` | 131.072 en evaluacion | 62,24% | Apache 2.0 | Hugging Face |
| `SJCaldwell/inkling-prime-v1` | LoRA sobre `Inkling-2-Mini` | 131.072 en evaluacion | 56,12% | Apache 2.0 | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | 54,33% | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador esta especializado en el harness `prime-agent` y en un unico conjunto de herramientas (`python_repl` mas la API de subagentes); su comportamiento fuera de ese entorno no esta documentado.
- La evaluacion se limita a cuatro benchmarks RLM (`BrowseComp+`, `CodeQA`, `OOLONG`, `OOLONG-Pairs`) con `--limit 10` por benchmark; el tamano de muestra es reducido y no se reportan intervalos de confianza.
- El autor reporta 0% en `OOLONG` (131K) en todos los checkpoints mostrados, lo que indica una debilidad persistente en esa tarea concreta.
- El modelo base `Inkling-2-Mini` presenta 17/40 timeouts en la evaluacion y el checkpoint publicado reduce ese numero, pero los datos completos de timeouts del checkpoint final no aparecen en la informacion disponible.
- Riesgo de alucinacion de herramientas: el entrenamiento de la etapa 1+2 corrige las alucinaciones de `bash`, pero no se documenta el comportamiento frente a otras herramientas no presentes en el entrenamiento.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- La licencia Apache 2.0 se aplica al adaptador; la licencia del modelo base `thinkingmachines/Inkling-2-Mini` no se indica en la informacion proporcionada y debe verificarse antes de uso comercial.
- El esquema de recompensa depende de un juez de la misma familia (`Inkling-2-Small`) ejecutandose en sandbox; posibles sesgos del juez no estan analizados en la model card.
- El checkpoint se creo y actualizo el 17 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJCaldwell/inkling-prime-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo de entrenamiento, tareas RLM y harness de evaluacion: https://github.com/SJCaldwell/inkling-prime-rl
- Proyecto W&B: https://forge.coreweave.com/wandb/sjcaldwell/Inkling-2-Mini-prime-adapted
- Harness `prime-agent`: https://github.com/PrimeIntellect-ai/prime-agent
- Checkpoint `inkling-prime-v1`: https://huggingface.co/SJCaldwell/inkling-prime-v1
- Checkpoint `inkling-prime-v2-rlvr`: https://huggingface.co/SJCaldwell/inkling-prime-v2-rlvr
- Checkpoint `inkling-prime-v2-ruler`: https://huggingface.co/SJCaldwell/inkling-prime-v2-ruler
- Checkpoint `inkling-prime-v2-turn-ruler-8t`: https://huggingface.co/SJCaldwell/inkling-prime-v2-turn-ruler-8t
