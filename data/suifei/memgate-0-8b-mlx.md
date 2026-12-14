# suifei/MemGate-0.8B-MLX

## Resumen

MemGate-0.8B-MLX es la conversión al formato MLX del modelo MemGate-0.8B, un ajuste fino de Qwen3.5-0.8B desarrollado por el usuario suifei. No es un modelo de propósito general: está especializado en actuar como "puerta de memoria" (memory gate) para agentes conversacionales, es decir, decide qué información de un diálogo debe persistir en la memoria a largo plazo de un agente, qué debe actualizarse y qué debe descartarse. Recibe como entrada un conjunto de memorias existentes (hasta diez, identificadas de `m_01` a `m_10`) junto con el último turno de diálogo, y devuelve un JSON estricto con operaciones ADD, UPDATE o DELETE, o una lista vacía para indicar que no hay nada que recordar.

El modelo tiene 752.393.024 parámetros (aproximadamente 0,8 mil millones) y se distribuye en formato safetensors en bf16, con un tamaño de repositorio de 1,5 GB. La conversión se realizó con mlx-lm 0.32, parcheando el `model_type` de `qwen3_5_text` a `qwen3_5` para que la resolución de módulos de mlx-lm funcionase. Está pensado para ejecutarse en Apple Silicon mediante Metal, por lo que su nicho es el despliegue local en Mac con coste cero de inferencia externa.

La relevancia actual del modelo radica en que aborda un problema concreto de los agentes basados en LLM: la contaminación y el crecimiento descontrolado de la memoria. Frente a enfoques de RAG solo-añadir (append-only), MemGate intenta filtrar información efímera y gestionar actualizaciones de conocimiento. Los resultados publicados, sin embargo, son mixtos: en la muestra LongMemEval Oracle respondió correctamente 13/30 frente a 23/30 del RAG append-only, aunque redujo la entrada media del lector de 2.854 a 227 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5, `model_type` `qwen3_5`), pesos bf16 |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (la configuración de referencia usa `-c 8192` en llama.cpp, pero no se especifica el máximo del modelo) |
| Tipos de cuantizacion | bf16 en este repo; la model card menciona Q8_0 para las pruebas de latencia en CPU |
| Idiomas soportados | no disponible (el contrato de inferencia usa delimitadores y prompt en chino; hay una prueba exploratoria en chino) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), cuantización GGUF Q8_0 mencionada en pruebas |

## Arquitectura y entrenamiento

MemGate-0.8B es un ajuste fino de Qwen3.5-0.8B, un transformer denso de aproximadamente 0,8 mil millones de parámetros. La model card no detalla la composición exacta del dataset de entrenamiento ni el número de tokens, pero sí indica que los 3.000 ejemplos de entrenamiento y los 200 ejemplos de evaluación reservados provienen de la misma distribución destilada de un profesor Qwen4-35B-A3B-FP8. No se menciona el uso de RLHF o DPO; el entrenamiento parece orientado a una tarea de generación estructurada (JSON con operaciones de memoria) mediante ajuste supervisado.

La innovación principal no está en la arquitectura sino en la tarea: el modelo implementa un contrato de inferencia estricto con un mensaje de sistema en chino que define los tipos de operación (ADD, UPDATE, DELETE), los tipos de contenido (`preference`, `fact`, `project`, `constraint`) y reglas de descarte (charla trivial, traducciones, errores puntuales, discusiones hipotéticas). La decodificación se realiza a `temperature=0`, `max_tokens=384` y con `enable_thinking=false`, lo que sugiere que el modelo base dispone de un modo de razonamiento que aquí se desactiva deliberadamente para obtener salidas JSON compactas y deterministas.

## Capacidades

- Generación de JSON estructurado estricto con el esquema `{"ops":[...]}` para operaciones de memoria.
- Clasificación de información en cuatro tipos: preferencia, hecho, proyecto y restricción.
- Detección de operaciones de actualización y borrado sobre memorias existentes mediante `target_id`.
- Intercepción de ruido (NOOP): descarte de charla trivial, traducciones, errores puntuales y discusiones hipotéticas.
- Cumplimiento del contrato de inferencia con mensaje de sistema en chino y delimitadores `【已有记忆】` y `【最新对话】`.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes multi-paso: no disponible como capacidad nativa; el modelo es un componente de un pipeline de agente, no un agente autónomo.
- Capacidades multilingües: no documentadas; hay una prueba exploratoria en chino con resultado 0/6.
- Modo thinking: el modelo base parece disponer de él, pero se recomienda desactivarlo (`enable_thinking=false`).

## Casos de uso

- Gestión de memoria a largo plazo en agentes conversacionales: el modelo se coloca como paso previo al almacén de memoria, recibe las memorias recuperadas y el último turno, y emite las operaciones ADD/UPDATE/DELETE que el servidor MCP ejecuta. Es adecuado porque su salida es JSON validable y determinista a temperatura cero.
- Servidor MCP local de memoria: junto con el repositorio `memgate-mcp` (servidor stdio/HTTP con recuperación híbrida BM25+BGE, deduplicación semántica y rollback de auditoría), el modelo actúa como la puerta de escritura del almacén.
- Asistentes personales en Apple Silicon: al ejecutarse en MLX sobre Metal con cero capas descargadas a GPU en el perfil de CPU medido, permite mantener la capa de memoria en local sin coste de API externa.
- Filtrado anti-contaminación de memorias: en pipelines donde un agente acumula historial, el modelo descarta información efímera (traducciones, errores puntuales) antes de escribir en la base de datos, reduciendo el ruido del contexto recuperado.
- Actualización de conocimiento del usuario: cuando un usuario cambia una preferencia o un dato de proyecto, el modelo emite UPDATE o DELETE sobre el `target_id` correspondiente en lugar de duplicar con ADD.
- Reducción del contexto del lector: al consolidar memorias, la entrada media del lector baja de 2.854 a 227 tokens en la prueba Oracle, lo que abarata y acelera la generación final del agente.
- Prototipado e investigación en memoria de agentes: la licencia Apache 2.0 y el tamaño reducido permiten experimentar con políticas de memoria en una sola máquina.

## Benchmarks y rendimiento

Resultados publicados en la model card (200 muestras reservadas, misma distribución que el entrenamiento):

| Metrica | Resultado |
|---|---|
| JSON válido | 100% |
| Intercepción NOOP (anti-contaminación) | 100% |
| `target_id` alucinado | 0% |

LongMemEval Oracle (30 preguntas en inglés, lector y juez Qwen4-35B-A3B-FP8):

| Sistema | Respuestas correctas | Actualizaciones de conocimiento | Abstenciones correctas | Entrada media del lector |
|---|---:|---:|---:|---:|
| MemGate | 13/30 | 1/10 | 10/10 | 227 tokens |
| RAG append-only | 23/30 | 7/10 | 10/10 | 2.854 tokens |

LongMemEval-S (30 preguntas en inglés: 15 de actualización y 15 de abstención):

| Sistema | Respuestas correctas |
|---|---:|
| MemGate | 15/30 |
| RAG append-only | 28/30 |

Slice de actualización de 50 preguntas en inglés (15 solapadas): 2/50 con MemGate y 43/50 con RAG append-only. Slice exploratorio de seis preguntas en chino: 0/6 con MemGate y 6/6 con RAG append-only. El modelo devolvió JSON inválido en 7 de 4.003 ventanas de historial; esas escrituras fallaron y todas las preguntas se puntuaron.

Latencia y memoria en CPU (Apple M6, 12 núcleos, 32 GiB, Q8_0, llama.cpp `-ngl 0 -t 4 -c 8192`, BGE en ONNX CPU):

| Medición | Muestra | Resultado |
|---|---|---:|
| Consolidación media | 29 turnos | 1396,5 ms |
| Throughput secuencial | 29 turnos | 0,72 turnos/s |
| Recuperación híbrida media | 6 consultas, top 6, 5 filas activas | 3,6 ms |
| RSS de la puerta | máximo de 29 muestras | 1153,3 MiB |
| RSS del proceso Python (BGE, SQLite, intérprete) | una muestra | 148,2 MiB |

## Requisitos de hardware

- VRAM estimada: en bf16, los 752 millones de parámetros ocupan aproximadamente 1,5 GB de pesos; con overhead de inferencia, alrededor de 2-3 GB. En Q8_0, aproximadamente 0,8 GB de pesos.
- GPU recomendadas: el repositorio está orientado a Apple Silicon (Metal) mediante MLX. Para CUDA, la model card referencia pruebas con llama.cpp en CPU (`-ngl 0`), sin datos de GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM en bf16, y en Apple Silicon con memoria unificada.
- Opciones de despliegue: `mlx_lm.generate`, `mlx_lm.server` (servidor compatible con OpenAI en el puerto 8080), llama.cpp con GGUF Q8_0 y el servidor MCP `memgate-mcp` (stdio/HTTP).
- Latencia y throughput: en CPU Apple M6 con Q8_0, 1396,5 ms por consolidación y 0,72 turnos/s; recuperación híbrida de 3,6 ms. No hay datos de latencia en GPU publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemGate-0.8B-MLX | 752 M | no disponible | Puerta de memoria para agentes | Apache 2.0 | Hugging Face (MLX) |
| Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Propósito general | no disponible en la información | Hugging Face |
| RAG append-only (línea base) | no aplica (sistema) | no aplica | Memoria de agente | no aplica | Referencia en benchmarks del autor |

No se dispone de datos de benchmarks de Qwen3.5-0.8B en la información proporcionada para comparar rendimiento directamente. La comparación más relevante es contra el sistema RAG append-only, que supera a MemGate en las pruebas LongMemEval publicadas (23/30 frente a 13/30 en Oracle; 28/30 frente a 15/30 en LongMemEval-S).

## Limitaciones y advertencias

- Rendimiento inferior al RAG append-only en las pruebas publicadas: 13/30 frente a 23/30 en LongMemEval Oracle y 15/30 frente a 28/30 en LongMemEval-S. Las actualizaciones de conocimiento son especialmente débiles (1/10 frente a 7/10 en Oracle).
- El slice de actualización de 50 preguntas muestra un resultado muy bajo (2/50 frente a 43/50), lo que sugiere que la política de UPDATE/DELETE no generaliza bien.
- El slice exploratorio en chino obtuvo 0/6 frente a 6/6 del RAG append-only; el multilingüismo no está validado.
- El 100% de JSON válido y el 100% de intercepción NOOP se midieron en 200 muestras de la misma distribución que el entrenamiento, no en datos fuera de distribución; en LongMemEval-S se produjeron 7 JSON inválidos en 4.003 ventanas.
- Riesgo de alucinación de `target_id`: reportado como 0% en la muestra reservada, pero no verificado en otros dominios.
- El contrato de inferencia exige un mensaje de sistema en chino con delimitadores y nombres de operación concretos; desviarse de él puede degradar la salida.
- Requiere `temperature=0`, `max_tokens=384` y `enable_thinking=false` para el comportamiento esperado; no se documenta el comportamiento con otras configuraciones.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B puede tener sus propias condiciones que conviene verificar.
- El modelo es un componente de un pipeline (necesita un almacén de memoria y un lector externo); no es un agente autónomo ni un modelo de propósito general.
- La conversión MLX parchea el `model_type` de `qwen3_5_text` a `qwen3_5`; puede haber incompatibilidades con versiones de mlx-lm distintas de 0.32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suifei/MemGate-0.8B-MLX
- Modelo base: https://huggingface.co/suifei/MemGate-0.8B
- Repositorio del servidor MCP: https://github.com/suifei/memgate-mcp
- Resultados LongMemEval Oracle: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/longmemeval_oracle.md
- Resultados LongMemEval-S y análisis de errores: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/v1_report.md
- Perfil de CPU y reproducción: https://github.com/suifei/memgate-mcp/blob/main/benchmarks/results/cpu_profile.md
- Informes de benchmark de extremo a extremo: https://github.com/suifei/memgate-mcp/tree/main/benchmarks/results
- Runtime y esquema: https://github.com/suifei/memgate-mcp/blob/main/memory_mcp.py
