# tak633b/dory2.0-4b-ja-agent-gguf

## Resumen

Dory 2.0-4B JA-Agent v2 (GGUF) es un ajuste fino del modelo base `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, publicado por el usuario tak633b en Hugging Face. Se distribuye en formato GGUF cuantizado (2,69 GB con Q4_K_M) y está orientado a tareas de agente local, codigo y japones, con soporte secundario de ingles. El modelo base emplea una arquitectura hibrida de transformer con bucles ("looped transformer") y mecanismo Gated DeltaProduct combinado con atencion, con una ventana de contexto de 256.000 tokens.

La relevancia del ajuste radica en que, segun los datos de la model card, con solo 2,69 GB el modelo alcanza 20/30 (66,7%) en una bateria de pruebas multi-eje ("hard_bench_30") en modo `k=4` con pensamiento activado, acercandose a un punto de diferencia respecto a un modelo de 35B con 22 GB (Qwen3.6-35B-A3B, 21/30) y superando a un modelo de 9B con 5,5 GB (Qwen3.5-9B, 17/30). Ademas, el ajuste incorpora tecnicas de compactacion de contexto (Drexpactor), consolidacion de memoria de sesion (PHOTON Sleep) y citacion de memoria externa en la capa 0, lo que lo hace apto para agentes con memoria persistente en maquinas locales.

El modelo se ejecuta en Apple Silicon (Metal) y en CUDA via llama.cpp, con soporte para modos de bucle elastico (`k=2` o `k=4`) y pensamiento activado o desactivado, lo que permite intercambiar velocidad por capacidad de razonamiento sin cambiar de archivo de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer hibrido (Gated DeltaProduct + atencion), segun la model card |
| Parametros totales | 4B (segun el nombre del modelo base `Dory2.0-4B`) |
| Parametros activos | No disponible |
| Longitud de contexto | 256K tokens (modelo base) |
| Tipos de cuantizacion | Q4_K_M (2,69 GB, unica cuantizacion indicada en la informacion disponible) |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 |
| Bucle elastico | k=2 o k=4 configurable en tiempo de ejecucion |
| Modo de pensamiento | Think=ON / Think=OFF mediante `enable_thinking` |

## Arquitectura y entrenamiento

El modelo se basa en `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16`, una arquitectura de transformer con bucles ("looped transformer") que combina Gated DeltaProduct con mecanismos de atencion convencionales. El ajuste permite configurar el numero de bucles (`dory2.num_loops`) entre 2 y 4, de modo que el mismo archivo de pesos escala de ejecucion rapida (`k=2`) a razonamiento mas intenso (`k=4`). Ademas, expone un modo de cache KV recurrente por bucle (`per_loop` o `last_loop`), siendo este ultimo el que mantiene el consumo de memoria del cache KV al nivel de 1 bucle.

El entrenamiento del ajuste se realizo, segun la model card, en Apple Silicon con MLX y una implementacion diferenciable de "Chunkwise Parallel Gated DeltaNet". El pipeline incluyo SFT de pensamiento conciso y GRPO con recompensa verificable (RLVR) por razones, con penalizacion (`-0,40`) por etiquetas think sin cerrar y bonus (`+0,20`) por cierre conciso, lo que redujo las trazas de razonamiento excesivamente largas del modelo base. Se declara una descontaminacion en tres etapas (extraccion de simbolos AST, 61 patrones semanticos, Jaccard de N-gramas de caracteres y filtrado de terminos de memoria de evaluacion) frente a todos los conjuntos de evaluacion, de modo que las cifras reportadas corresponden a datos sin contaminacion. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de texto en japones e ingles.
- Ruido: el modelo declara 0 fugas de caracteres CJK no japoneses en todas las evaluaciones (100% compatibles con CP932 segun la model card).
- Razonamiento en modo Think=ON con trazas concisas y cierre controlado (etiquetas think).
- Codigo Python en modo estricto y libre de contaminacion: 19/25 en `eval_coding_25` segun el autor.
- Correccion de errores (bug fixing): 4/5 en `bugfix_5` en modo `k=4`.
- Esquemas estrictos de negocio en japones: 4/4 (100%) en `ja_schema_4` en todos los modos evaluados.
- Memoria externa en 3 capas: compactacion de contexto Drexpactor (JSON KEEP/EXCERPT/DROP, 4/4), consolidacion PHOTON Sleep (8/8) y citacion de memoria externa en capa 0 (23/24, 95,8%).
- Capacidad de agente local y multi-paso, orientada a ejecucion en el equipo del usuario.
- Compatibilidad con llama.cpp mediante la rama oficial con soporte para Dory 2.0.
- No se indica soporte de vision, audio ni tool calling explicito con formato estandar; las funciones de memoria se describen mediante sus propios mecanismos de prompt.

## Casos de uso

- Agentes locales en japones con memoria persistente: el modelo gestiona sesiones con consolidacion PHOTON Sleep y citacion de memoria externa en capa 0, lo que permite mantener contexto entre turnos en maquinas sin GPU dedicada.
- Generacion de codigo Python en local: con 19/25 en el conjunto de evaluacion de codigo declarado por el autor y sin contaminacion, puede usarse como asistente de programacion en equipos Apple Silicon con un GGUF de 2,69 GB.
- Correccion de errores en pipelines de desarrollo: la prueba `bugfix_5` reporta 4/5 en `k=4`, lo que lo hace adecuado para tareas de diagnostico en repositorios pequenos con requisitos de privacidad.
- Compactacion de contexto en aplicaciones de chat de larga duracion: el mecanismo Drexpactor (KEEP/EXCERPT/DROP en JSON) permite resumir y recortar el historial de conversacion para reducir el consumo de KV cache.
- Atencion al cliente o soporte tecnico en japones con salida estricta: la prueba `ja_schema_4` (4/4) demuestra que puede generar respuestas con esquema rigido, util para sistemas que requieren JSON validado.
- Razonamiento local en portatiles modestos: con `k=2` y Think=OFF alcanza 76,7-79,1 tok/s en Metal, suficiente para asistentes interactivos en tiempo real.
- Procesamiento de documentacion tecnica en ingles y japones: los dos idiomas soportados cubren casos de localizacion, resumen y traduccion controlada sin fugas de caracteres CJK no japoneses.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor y corresponden a la bateria `hard_bench_30` (30 items) y a la bateria de 4 pilares (61 items). Todos los modelos reportan 0 fugas CJK.

| Modelo | Tamano | Velocidad (Metal) | 4-Pillar (/61) | Hard-30 (/30) | Coding (/10) | Math (/6) | Bug-Fix (/5) | Long-Ctx (/5) | JA Schema (/4) |
|---|---|---|---|---|---|---|---|---|---|
| claude-haiku-5-5 | Cloud | — | — | 27 (90,0%) | 8 | 6 | 5 | 5 | 3 |
| gpt-6-luna | Cloud | — | — | 26 (86,7%) | 8 | 6 | 4 | 5 | 3 |
| Gemma 4 26B-A4B | 15,0 GB | — | 52 (85,2%) | 24 (80,0%) | 6 | 5 | 5 | 5 | 3 |
| Qwen3.6-35B-A3B | 22,0 GB | — | 55 (90,2%) | 21 (70,0%) | 5 | 3 | 5 | 5 | 3 |
| Dory 2.0-ja-v2 (k=4, Think=ON) | 2,69 GB | 41,9 t/s | — | 20 (66,7%) | 3 | 4 | 4 | 5 | 4 |
| Dory 2.0-ja-v2 (k=2, Think=OFF) | 2,69 GB | 76,7-79,1 t/s | 54 (88,5%) | 18 (60,0%) | 4 | 2 | 3 | 5 | 4 |
| Dory 2.0 Base (k=2, Think=OFF) | 2,78 GB | 47,1 t/s | 52 (85,2%) | 18 (60,0%) | 5 | 3 | 2 | 5 | 3 |
| Qwen3.5-9B (Orig) | 5,5 GB | — | 48 (78,7%) | 17 (56,7%) | 3 | 4 | 3 | 5 | 2 |
| Dory 1.0 v4.1 (Think=ON) | 2,43 GB | 70,2 t/s | 55 (90,2%) | 16 (53,3%) | 2 | 2 | 3 | 5 | 4 |
| Dory 2.0 Base (k=2, Think=ON) | 2,78 GB | 40,8 t/s | — | 7 (23,3%) | 2 | 0 | 0 | 5 | 0 |

Resultados adicionales del ajuste reportados en la model card:

| Prueba | Resultado |
|---|---|
| Drexpactor Context Compaction | 0/4 -> 4/4 (100%) |
| PHOTON Sleep Session Consolidation | 8/8 (100%) |
| Layer 0 External Memory Citation | 23/24 (95,8%) |
| Held-out Python Coding (`eval_coding_25`) | 19/25 |
| Bug-Fixing (`bugfix_5`, k=4) | 4/5 |
| Strict Japanese Schema + Memory (`ja_schema_4`) | 4/4 (100%) |

No se han publicado resultados de benchmarks independientes fuera de los suministrados por el autor.

## Requisitos de hardware

- VRAM / memoria unificada estimada para inferencia: aproximadamente 2,69 GB para el archivo de pesos en Q4_K_M, mas cache KV y margen de ejecucion; en modo `k=4` con `per_loop` la cache KV crece por bucle, mientras que con `last_loop` se mantiene al tamano de 1 bucle.
- Apple Silicon (Metal): es el entorno principal declarado, con 79,1 tok/s en `k=2` Think=OFF y 41,9 tok/s en `k=4` Think=ON.
- GPU NVIDIA (CUDA): soportado mediante llama.cpp, pero no se publican cifras de rendimiento especificas para CUDA.
- GPU de datacenter (A100, H100, RTX 4090): no se han publicado mediciones para el modelo en estas GPU; el desplegable esta pensado para equipos de 8-16 GB segun la model card.
- Despliegue: llama.cpp con la rama de soporte para Dory 2.0 (`ggml-org/llama.cpp#32766` y rama `nemotron-academia` de `shan18`), a traves de `llama-server` con API compatible con OpenAI. No se indica soporte explicito en vLLM, Ollama ni TGI.
- Opciones de ejecucion relevantes: `--flash-attn on`, `--cache-type-k f16 --cache-type-v f16`, `--no-context-shift`, `--jinja`, y `--override-kv` para `dory2.num_loops` y `dory2.recurrent_kv_cache_mode`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Tamano en disco | Rendimiento Hard-30 | Disponibilidad |
|---|---|---|---|---|---|---|
| Dory 2.0-4B JA-Agent v2 (este) | 4B (nombre del base) | 256K (base) | openmdw-1.1 | 2,69 GB (Q4_K_M) | 20/30 (k=4, Think=ON) | Hugging Face (GGUF) |
| Qwen3.5-9B | 9B | No disponible | No disponible en la informacion | 5,5 GB | 17/30 | Local |
| Qwen3.6-35B-A3B | 35B | No disponible | No disponible en la informacion | 22,0 GB | 21/30 | Local |
| Gemma 4 26B-A4B | 26B (A4B) | No disponible | No disponible en la informacion | 15,0 GB | 24/30 | Local |
| Dory 2.0 Base (k=2, Think=OFF) | 4B | 256K | openmdw-1.1 | 2,78 GB | 18/30 | Hugging Face |

## Limitaciones y advertencias

- El modelo solo soporta japones e ingles; no hay datos publicados sobre otros idiomas.
- El ajuste es altamente especializado en japones, codigo y agentes locales: el rendimiento en otros dominios no esta documentado.
- Todos los benchmarks proceden del autor, no de evaluaciones independientes; los resultados deben interpretarse con cautela en produccion.
- La licencia `openmdw-1.1` impone terminos propios; conviene revisar el texto completo de la licencia antes de uso comercial.
- El modelo base requiere una rama especifica de llama.cpp con soporte para Dory 2.0; no es compatible con versiones genericas de llama.cpp sin dicha rama.
- En modo `k=4` con `per_loop`, el consumo de KV cache crece con el numero de bucles; en equipos de 8-16 GB se recomienda `last_loop`.
- El modo Think=ON del modelo base producia trazas muy largas que agotaban el limite de tokens; este ajuste declara mitigarlo, pero sigue siendo un riesgo en prompts complejos con limite de tokens bajo.
- Riesgo de alucinacion propio de modelos de 4B: las pruebas de razonamiento avanzado no alcanzan los modelos en la nube (claude-haiku-5-5 y gpt-6-luna con 27 y 26 sobre 30).
- Las pruebas de matemáticas reportan 4/6 en k=4 y 2/6 en k=2, lo que indica menor robustez numerica en modo rapido.
- El modelo no tiene descargas ni likes registrados en el momento de la consulta, por lo que carece de validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tak633b/dory2.0-4b-ja-agent-gguf
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Rama de llama.cpp con soporte para Dory 2.0: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama `nemotron-academia` de shan18: https://github.com/shan18/llama.cpp
