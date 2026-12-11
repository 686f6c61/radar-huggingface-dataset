# suifei/MemGate-0.8B-FP8

## Resumen

MemGate-0.8B-FP8 es la versión cuantizada en FP8 del modelo MemGate-0.8B, un ajuste fino de Qwen3.5-0.8B desarrollado por el usuario suifei. No se trata de un modelo de propósito general, sino de un "gate" (compuerta) especializado en gestionar la memoria a largo plazo de agentes conversacionales: recibe el conjunto de memorias existentes junto con el último turno de diálogo y emite un JSON estricto con operaciones ADD, UPDATE, DELETE o un NOOP vacío. Resuelve el problema de la contaminación y duplicación de memorias en sistemas RAG append-only, donde cada nuevo turno se añade sin consolidar.

La arquitectura subyacente es la de Qwen3.5-0.8B (transformer con atención híbrida, incluyendo capas Gated DeltaNet según la model card), con 752.393.024 parámetros reales en safetensors. Esta variante FP8 aplica cuantización block-wise E4M3 con bloques de 128x128 sobre las proyecciones de atención y MLP, manteniendo en F16 las capas de atención lineal, embeddings, lm_head, conv1d y normalizaciones, siguiendo la receta oficial de Qwen para FP8.

Su relevancia actual radica en que propone una capa de consolidación de memoria local y de bajo coste (sin GPU offload, ejecutable en CPU) para agentes LLM, con un contrato de inferencia explícito y métricas publicadas de latencia y precisión de formato. El modelo está pensado para integrarse en el servidor MCP memgate-mcp del mismo autor, que combina recuperación híbrida BM25+BGE, deduplicación semántica y rollback auditable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (atención híbrida con capas Gated DeltaNet), cuantización FP8 block-wise E4M3 |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (la model card menciona `-c 8192` en el perfil de CPU, pero no se declara contexto máximo oficial) |
| Tipos de cuantizacion | FP8 E4M3 block-wise ([128,128]) en esta variante; el repo hermano GGUF ofrece Q8_0, Q4_K_M, FP8 y NVFP4 |
| Idiomas soportados | No disponible (la model card incluye ejemplos y contrato en chino e inglés; se reporta una prueba exploratoria en chino con resultados degradados) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (nativo, 96 tensores cuantizados + tensores F16 conservados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y conserva su arquitectura de transformer con atención híbrida: la model card cita explícitamente capas `linear_attn.*` de tipo Gated DeltaNet, que se mantienen en F16 junto con `conv1d`, normalizaciones, `embed_tokens` y `lm_head` (atados). La cuantización FP8 afecta únicamente a `self_attn.{q,k,v,o}_proj` y `mlp.{gate,up,down}_proj`, con escalas por bloque `weight_scale_inv` en F32 y esquema de activación dinámico. El error de round-trip reportado es de media ~1,5e-4 y máximo relativo del 2–3 %, típico de E4M3 block-wise.

El ajuste fino se realizó sobre 3.000 ejemplos destilados de un profesor Qwen4-35B-A3B-FP8, según indica la model card. El entrenamiento está orientado a una tarea única de consolidación de memoria: dado un conjunto de hasta diez memorias recuperadas (mapeadas a `m_01`–`m_10`) y el último turno de diálogo, producir un JSON compacto con operaciones ADD, UPDATE, DELETE o NOOP. La model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo RLHF/DPO. El contrato de inferencia exige `temperature=0`, `max_tokens=384`, `enable_thinking=false` y un `MEMORY_SCHEMA` como formato de respuesta JSON.

## Capacidades

- Generación de operaciones de memoria estructuradas en JSON estricto (ADD, UPDATE, DELETE, NOOP) a partir de memorias existentes y diálogo reciente.
- Interceptación de NOOP para evitar contaminación de memoria con información efímera, traducciones, discusiones hipotéticas o consultas de terceros.
- Actualización y borrado de memorias existentes mediante `target_id`, con prohibición explícita de ADD duplicados.
- Clasificación de memorias por tipo: `preference`, `fact`, `project`, `constraint`.
- Asignación de confianza numérica por operación (ejemplo de la model card: 0.95).
- Integración con tool calling a través del servidor MCP `memgate-mcp` (stdio/HTTP), con recuperación híbrida BM25+BGE, deduplicación semántica y rollback auditable.
- Ejecución en CPU sin capas offloaded a GPU, según el perfil publicado.
- Soporte de despliegue en vLLM y en llama.cpp vía el repo GGUF hermano.
- Capacidades multilingües: no declaradas; la prueba exploratoria en chino reportó 0/6 en el slice de actualizaciones, frente a 6/6 en inglés.

## Casos de uso

- Consolidación de memoria en agentes conversacionales: el modelo actúa como compuerta entre el turno de diálogo y la base de memorias, emitiendo ADD/UPDATE/DELETE para mantener un store limpio y sin duplicados. Es adecuado porque su salida es JSON estricto y su contrato de inferencia está fijado.
- Prevención de contaminación en asistentes de atención al cliente: el NOOP permite descartar charla trivial, traducciones puntuales o preguntas de terceros, evitando que se persistan datos irrelevantes en el perfil del usuario.
- Actualización de preferencias de usuario en productos personalizados: cuando el usuario cambia una preferencia, el modelo emite UPDATE sobre el `target_id` correspondiente en lugar de un ADD duplicado, lo que reduce el crecimiento del store.
- Capa de memoria para agentes con presupuesto de contexto ajustado: la model card reporta una reducción del input medio al lector de 2.854 a 227 tokens en LongMemEval Oracle, lo que permite reservar más ventana para el razonamiento del agente.
- Despliegue local en entornos sin GPU: con ~1,15 GiB de RSS en el gate bajo llama.cpp Q8_0 en CPU (Apple M6, 12 núcleos), es viable en portátiles y estaciones de trabajo sin acelerador dedicado.
- Integración en pipelines MCP: el servidor `memgate-mcp` expone el modelo como servicio de memoria para agentes que ya usan el protocolo MCP, con auditoría y rollback de escrituras.
- Investigación en consolidación de memoria: el modelo y sus benchmarks sirven como baseline para comparar estrategias de memoria (append-only RAG frente a gate con operaciones) en tareas LongMemEval.

## Benchmarks y rendimiento

Resultados publicados en la model card (lector y juez: Qwen4-35B-A3B-FP8):

| Benchmark | Metrica | MemGate | Append-only RAG |
|---|---|---|---|
| 200 muestras held-out (misma distribución que entrenamiento) | JSON válido | 100 % | No aplica |
| 200 muestras held-out | Interceptación NOOP (anti-contaminación) | 100 % | No aplica |
| 200 muestras held-out | `target_id` alucinado | 0 % | No aplica |
| LongMemEval Oracle (inglés, 30 preguntas) | Respuestas correctas | 13/30 | 23/30 |
| LongMemEval Oracle | Actualizaciones de conocimiento | 1/10 | 7/10 |
| LongMemEval Oracle | Abstención en no respondibles | 10/10 | 10/10 |
| LongMemEval Oracle | Input medio al lector | 227 tokens | 2.854 tokens |
| LongMemEval-S (inglés, 30 preguntas: 15 update + 15 abstention) | Respuestas correctas | 15/30 | 28/30 |
| LongMemEval-S | Ventanas de historial con JSON inválido | 7/4.003 | No aplica |
| Slice de actualizaciones (inglés, 50 preguntas) | Respuestas correctas | 2/50 | 43/50 |
| Slice exploratorio traducido al chino (6 preguntas) | Respuestas correctas | 0/6 | 6/6 |

Perfil de latencia y memoria en CPU (Apple M6, 12 núcleos, 32 GiB, llama.cpp Q8_0, `-ngl 0 -t 4 -c 8192`, BGE en ONNX CPU):

| Medida | Muestra | Resultado |
|---|---|---|
| Consolidación media | 29 turnos | 1.396,5 ms |
| Throughput secuencial | 29 turnos | 0,72 turnos/s |
| Recuperación híbrida media | 6 consultas, top 6, 5 filas activas | 3,6 ms |
| RSS del gate | máximo de 29 muestras post-request | 1.153,3 MiB |
| RSS del proceso Python (BGE, cliente SQLite, intérprete) | una muestra post-recall | 148,2 MiB |

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: no disponible de forma explícita; el repo pesa 2,0 GB y el modelo tiene ~752 M parámetros, por lo que en FP8 cabe holgadamente en GPUs de 4–8 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con ≥4 GB de VRAM debería alojar el checkpoint FP8 en vLLM; no se publican cifras de throughput en GPU.
- Cabe en GPU consumer: sí, por tamaño (RTX 3060, RTX 4060, RTX 4090, etc.), aunque no hay benchmarks publicados en GPU.
- Despliegue: vLLM (`vllm serve suifei/MemGate-0.8B-FP8 --port 8091 --alias memory-agent-0.8b`), llama.cpp vía GGUF (Q8_0, Q4_K_M, FP8, NVFP4) y servidor MCP `memgate-mcp` (stdio/HTTP).
- Latencia y throughput en CPU: 1.396,5 ms por consolidación y 0,72 turnos/s en Apple M6 con Q8_0, `-ngl 0 -t 4 -c 8192`; RSS del gate 1.153,3 MiB.
- Latencia en GPU: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemGate-0.8B-FP8 | 752 M | No disponible | Gate de memoria de agente | Apache 2.0 | Hugging Face (este repo) + GGUF hermano |
| MemGate-0.8B (base) | No disponible en la información | No disponible | Gate de memoria de agente | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B | No disponible en la información | No disponible | Modelo de propósito general | No disponible en la información | Hugging Face |
| Append-only RAG (baseline) | No aplica | No aplica | Memoria de agente | No aplica | Implementación de referencia en los benchmarks del autor |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una compuerta de memoria especializada, no un modelo de chat general; su uso fuera del contrato de inferencia (system message en chino, JSON schema, `temperature=0`, `max_tokens=384`, `enable_thinking=false`) puede degradar la validez del JSON.
- Los resultados en LongMemEval son peores que el baseline append-only RAG en respuestas finales (13/30 frente a 23/30 en Oracle; 15/30 frente a 28/30 en LongMemEval-S), aunque mejoran la eficiencia de tokens de entrada.
- El rendimiento en actualizaciones de conocimiento es muy bajo en los benchmarks publicados (1/10 en Oracle, 2/50 en el slice de 50 preguntas), lo que limita su uso en escenarios con cambios frecuentes de información.
- El slice exploratorio en chino reportó 0/6 frente a 6/6 del baseline; el soporte multilingüe no está garantizado y el contrato de inferencia está redactado en chino.
- Se observaron 7 ventanas de historial con JSON inválido sobre 4.003 en LongMemEval-S; esas escrituras fallaron, lo que implica necesidad de manejo de errores en producción.
- Las métricas de 100 % JSON válido y 0 % de `target_id` alucinado se midieron en 200 muestras de la misma distribución que los 3.000 ejemplos de entrenamiento, por lo que no garantizan generalización fuera de esa distribución.
- La model card no detalla sesgos conocidos, composición del dataset de entrenamiento ni evaluación de seguridad.
- Licencia Apache 2.0: permite uso comercial, pero no se ofrece garantía ni soporte por parte del autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, y fue creado en diciembre de 2026; la madurez del ecosistema y la validación comunitaria son mínimas.

## Enlaces

- Hugging Face (FP8): https://huggingface.co/suifei/MemGate-0.8B-FP8
- Hugging Face (modelo base): https://huggingface.co/suifei/MemGate-0.8B
- Hugging Face (GGUF hermano): https://huggingface.co/suifei/MemGate-0.8B-GGUF
- GitHub del servidor MCP: https://github.com/suifei/memgate-mcp
- Runtime y schema: https://github.com/suifei/memgate-mcp/blob/main/memory_mcp.py
- Resultados LongMemEval Oracle: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/longmemeval_oracle.md
- Informe v1 y análisis de errores: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/v1_report.md
- Perfil de CPU: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/cpu_profile.md
- Informes de benchmark end-to-end: https://github.com/suifei/memgate-mcp/tree/main/benchmarks/results
