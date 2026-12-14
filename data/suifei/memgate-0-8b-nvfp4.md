# suifei/MemGate-0.8B-NVFP4

## Resumen

MemGate-0.8B-NVFP4 es un checkpoint cuantizado en formato NVFP4 nativo de NVIDIA TensorRT ModelOpt, derivado de MemGate-0.8B, un modelo especializado en gestión de memoria a largo plazo para agentes conversacionales. El modelo base es un fine-tuning de Qwen3.5-0.8B orientado a una tarea muy concreta: recibir un conjunto de memorias existentes y el último turno de diálogo, y emitir un JSON estricto con operaciones ADD / UPDATE / DELETE (o un NOOP vacío) sobre ese almacén de memoria.

La relevancia de este checkpoint reside en el formato de cuantización: NVFP4 con escalado de dos niveles (escala global F32 por tensor más escala E4M3 por grupo de 16), valores E2M1 empaquetados dos por byte, y un conjunto de módulos cuantizados limitado a las proyecciones de atención y MLP. El resto de componentes (embeddings atados, capas Gated DeltaNet, conv1d y normas) se mantienen en F16, siguiendo la receta oficial de ModelOpt.

El modelo está pensado para desplegarse como "puerta de memoria" dentro de un servidor MCP local, con recuperación híbrida BM25+BGE y deduplicación semántica. Su tamaño reducido y su naturaleza determinista (temperature=0) lo hacen adecuado para ejecución en CPU o en GPU con aceleración nativa NVFP4 en Blackwell, sin depender de APIs externas de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B, con capas de atención lineal Gated DeltaNet y capas de atención estándar; módulos cuantizados en NVFP4 |
| Parametros totales | 0,8B (según denominación del modelo; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | NVFP4 (E2M1 empaquetado 2 por byte, escala global F32 + escala E4M3 por grupo de 16); existe build GGUF en Q8_0 y Q4_K_M en repo hermano |
| Idiomas soportados | No disponible; el contrato de inferencia y los benchmarks publicados usan chino e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVFP4 nativo ModelOpt); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base MemGate-0.8B es un fine-tuning de Qwen3.5-0.8B. La arquitectura combina capas de atención estándar con capas de atención lineal Gated DeltaNet, y mantiene embeddings atados entre `embed_tokens` y `lm_head`. En el checkpoint NVFP4 se cuantizan 96 tensores: las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj` de autoatención y las proyecciones `gate_proj`, `up_proj`, `down_proj` del MLP. Permanecen en F16 los embeddings atados, todas las capas `linear_attn.*` (Gated DeltaNet), las `conv1d` y las normas.

El proceso de cuantización emplea escalado de dos niveles: una escala global F32 por tensor (`weight_scale_2`) más una escala E4M3 por grupo de 16 pesos (`weight_scale`). El `input_scale` se fija a 1.0 porque las activaciones tras RMSNorm caen holgadamente dentro del rango E4M3, lo que evita la necesidad de un conjunto de calibración. El error de round-trip de pesos reportado es de media ~6e-4, típico de 4 bits. La paridad de comportamiento se verificó comparando el build GGUF NVFP4 con Q8_0 en el barrido completo de operaciones ADD/NOOP/UPDATE/DELETE, con resultados idénticos.

El entrenamiento del modelo base se realizó mediante destilación desde un profesor Qwen4-35B-A3B-FP8: 3.000 ejemplos de entrenamiento y 200 de validación muestreados del mismo pool destilado. No se detalla en la información disponible si hubo RLHF o DPO adicionales sobre el checkpoint final.

## Capacidades

- Generación de JSON estricto para operaciones de memoria: ADD, UPDATE, DELETE y NOOP, con campos `action`, `type`, `content`, `confidence` y `target_id` según corresponda.
- Interceptación de NOOP (anti-contaminación): el modelo decide no registrar información efímera, charla trivial, traducciones puntuales o errores de una sola vez.
- Actualización y borrado de memorias existentes mediante `target_id`, evitando duplicados por ADD repetido.
- Integración como servidor MCP local (stdio/HTTP) con recuperación híbrida BM25+BGE, deduplicación semántica y rollback de auditoría.
- Ejecución determinista con `temperature=0`, `max_tokens=384` y `enable_thinking=false`.
- Soporte de decodificación en vLLM con aceleración nativa NVFP4 en GPUs Blackwell y ruta de dequantización en Hopper o anteriores.
- Capacidades multilingües limitadas: los benchmarks publicados incluyen muestras en inglés y una rebanada exploratoria en chino; no se declaran idiomas oficiales en la model card.
- No se documentan capacidades de tool calling genérico, agentes multi-paso, visión, audio ni modo de razonamiento extendido más allá del contrato JSON específico.

## Casos de uso

- Gestión de memoria a largo plazo en asistentes conversacionales: el modelo actúa como puerta que decide qué información del último turno merece persistir, actualizarse o eliminarse, manteniendo un almacén limpio y sin duplicados.
- Servidor MCP local para agentes: se integra mediante `suifei/memgate-mcp` como servicio stdio/HTTP que expone operaciones de consolidación y recuperación de memoria con deduplicación semántica y rollback de auditoría.
- Filtrado anti-contaminación en pipelines RAG: al interceptar NOOP de forma fiable (100% en la muestra de validación de 200 ejemplos), evita que charla trivial o consultas puntuales contaminen el índice vectorial.
- Consolidación de memoria en asistentes de soporte técnico: permite distinguir entre un error transitorio reportado por el usuario y un hecho estable sobre su configuración, aplicando UPDATE cuando la información previa queda obsoleta.
- Despliegue en CPU sin GPU: con Q8_0 en llama.cpp (`-ngl 0 -t 4 -c 8192`) el modelo consolida 29 turnos con latencia media de 1396,5 ms y throughput de 0,72 turnos/s, con un RSS máximo de 1153,3 MiB, lo que permite ejecutarlo en portátiles o servidores sin acelerador.
- Reducción de coste en pipelines de memoria: al comprimir el contexto que se pasa al lector (de 2.854 a 227 tokens de media en la muestra LongMemEval Oracle), disminuye el coste por consulta en el modelo lector.
- Prototipado de agentes con memoria persistente en entornos de investigación: la licencia Apache 2.0 y el tamaño de 0,8B permiten iterar sobre el contrato de inferencia sin restricciones comerciales.

## Benchmarks y rendimiento

| Benchmark | MemGate (NVFP4/GGUF) | RAG append-only | Notas |
|---|---:|---:|---|
| JSON válido (200 muestras held-out) | 100% | No aplica | Mismo pool destilado que el entrenamiento |
| Interceptación NOOP (200 muestras) | 100% | No aplica | Métrica de anti-contaminación |
| `target_id` alucinado (200 muestras) | 0% | No aplica | — |
| LongMemEval Oracle EN (30 preguntas) | 13/30 | 23/30 | Lector y juez: Qwen4-35B-A3B-FP8 |
| Actualizaciones de conocimiento (10 preguntas) | 1/10 | 7/10 | — |
| Abstención en preguntas sin respuesta (10) | 10/10 | 10/10 | — |
| LongMemEval-S EN (30 preguntas) | 15/30 | 28/30 | 15 de actualización, 15 de abstención |
| Rebanada de actualización EN (50 preguntas) | 2/50 | 43/50 | 15 preguntas solapan con LongMemEval-S |
| Rebanada exploratoria en chino (6 preguntas) | 0/6 | 6/6 | Traducción del slice de actualización |
| Ventanas de historial con JSON inválido | 7/4003 | No aplica | Escrituras fallidas, todas las preguntas puntuadas |

| Medición en CPU (Apple M6, Q8_0, llama.cpp) | Muestra | Resultado |
|---|---:|---:|
| Consolidación media | 29 turnos | 1396,5 ms |
| Throughput secuencial | 29 turnos | 0,72 turnos/s |
| Recuperación híbrida media | 6 consultas, top 6, 5 filas activas | 3,6 ms |
| RSS del gate | máximo de 29 muestras | 1153,3 MiB |
| RSS del proceso Python (BGE, SQLite, intérprete) | una muestra | 148,2 MiB |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo pesa 1,6 GB y el modelo base es de 0,8B, por lo que en NVFP4 el checkpoint ocupa del orden de cientos de MB, aunque el autor no publica la cifra exacta.
- GPU recomendadas: Blackwell (por ejemplo, B200, RTX 50) para aceleración nativa NVFP4; en Hopper (H100) o anteriores vLLM ejecuta la ruta de dequantización, que el autor describe como mejor que el ancho de banda de memoria de 16 bits.
- Cabe en GPU de consumo: sí, dado el tamaño de 0,8B y el formato NVFP4; no se especifican modelos concretos de consumer GPU.
- Opciones de despliegue: vLLM (`vllm serve suifei/MemGate-0.8B-NVFP4 --port 8091 --alias memory-agent-0.8b`), llama.cpp vía el repo hermano GGUF (Q8_0 / Q4_K_M), y servidor MCP local `suifei/memgate-mcp` con stdio/HTTP.
- Latencia y throughput: en CPU con Q8_0 y llama.cpp, 1396,5 ms de consolidación media por turno y 0,72 turnos/s secuenciales; la recuperación híbrida tarda 3,6 ms. No se publican cifras de latencia en GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemGate-0.8B-NVFP4 | 0,8B | No disponible | Puerta de memoria para agentes (JSON ADD/UPDATE/DELETE) | Apache 2.0 | Hugging Face, repo GGUF hermano, MCP |
| MemGate-0.8B (base) | 0,8B | No disponible | Mismo modelo en FP16/BF16 | Apache 2.0 | Hugging Face |
| RAG append-only (línea base) | No aplica | No aplica | Recuperación sin consolidación | No aplica | Referencia en benchmarks del autor |
| Qwen4-35B-A3B-FP8 (profesor/lector) | 35B totales, 3B activos | No disponible | Modelo generalista usado como profesor y lector en los benchmarks | No disponible | Hugging Face |

No se dispone de comparativas con otros modelos de puerta de memoria de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento en tareas de lectura final es peor que el de RAG append-only en los benchmarks publicados: 13/30 frente a 23/30 en LongMemEval Oracle y 15/30 frente a 28/30 en LongMemEval-S. La ventaja del modelo está en la compresión de contexto y en las actualizaciones de conocimiento, no en la calidad final de respuesta.
- En la rebanada de actualización en inglés (50 preguntas) el resultado es 2/50 frente a 43/50 de RAG append-only, lo que indica una debilidad clara en escenarios de actualización de conocimiento.
- En la rebanada exploratoria en chino (6 preguntas) el modelo obtiene 0/6 frente a 6/6 de RAG append-only; el soporte multilingüe no está validado.
- El modelo devolvió JSON inválido en 7 de 4.003 ventanas de historial en LongMemEval-S; esas escrituras fallaron y deben gestionarse con reintentos o validación en producción.
- Las métricas de 100% JSON válido, 100% NOOP y 0% `target_id` alucinado se midieron sobre 200 muestras del mismo pool destilado que los 3.000 ejemplos de entrenamiento, por lo que no garantizan generalización fuera de esa distribución.
- El contrato de inferencia exige un system message en chino con delimitadores y nombres de operación literales; cambiarlo puede degradar el comportamiento.
- La cuantización NVFP4 introduce un error de round-trip medio de ~6e-4; aunque la paridad funcional se verificó contra Q8_0, no se publican evaluaciones de calidad del JSON bajo NVFP4 frente a FP16 en todas las tareas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener condiciones adicionales que conviene revisar.
- No se declaran idiomas oficiales ni sesgos conocidos en la model card; la evaluación se limita a inglés y chino.

## Enlaces

- Hugging Face (NVFP4): https://huggingface.co/suifei/MemGate-0.8B-NVFP4
- Hugging Face (modelo base): https://huggingface.co/suifei/MemGate-0.8B
- Hugging Face (GGUF Q8_0 / Q4_K_M): https://huggingface.co/suifei/MemGate-0.8B-GGUF
- GitHub del servidor MCP: https://github.com/suifei/memgate-mcp
- Resultados LongMemEval Oracle: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/longmemeval_oracle.md
- Informe v1 y análisis de errores: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/v1_report.md
- Perfil de CPU y reproducción: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/cpu_profile.md
- Directorio de benchmarks: https://github.com/suifei/memgate-mcp/tree/main/benchmarks/results
- Runtime y esquema: https://github.com/suifei/memgate-mcp/blob/main/memory_mcp.py
