# suifei/MemGate-0.8B-NVFP4

## Resumen

MemGate-0.8B-NVFP4 es un checkpoint cuantizado en formato NVFP4 nativo de NVIDIA TensorRT ModelOpt, derivado del modelo base suifei/MemGate-0.8B. Este modelo base es un ajuste fino de Qwen3.5-0.8B especializado en una tarea muy concreta: actuar como compuerta de memoria a largo plazo (memory gate) para agentes. Recibe como entrada un listado de memorias existentes identificadas con ids (m_01 a m_10) junto con el último turno de diálogo, y devuelve un JSON estricto con operaciones ADD, UPDATE o DELETE, o bien un objeto vacío para indicar que no hay nada que hacer (NOOP).

Con 752.393.024 parámetros reales (0,75B) y un repositorio de 1,6 GB, el modelo no busca competir en capacidades generales de razonamiento o generación, sino resolver un subproblema acotado dentro de arquitecturas de agentes: decidir qué información persistir, actualizar o descartar tras cada interacción. El autor reporta sobre 200 muestras de validación un 100% de JSON válido, un 100% de interceptación NOOP (anti-contaminación de memoria) y un 0% de target_id alucinados, lo que lo hace interesante como componente determinista en pipelines de memoria de agentes.

La variante NVFP4 aplica cuantización de 4 bits con escalado de dos niveles (escala global F32 por tensor y escala E4M3 por grupo de 16), manteniendo en F16 los embeddings atados, las capas de atención lineal Gated DeltaNet, las convoluciones y las normas. La licencia es Apache 2.0 y el despliegue recomendado es vLLM, con aceleración nativa en GPU Blackwell y ruta de dequantización en Hopper o anteriores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido derivado de Qwen3.5 (atención estándar + atención lineal Gated DeltaNet), según la model card |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits E2M1 empaquetado 2 por byte en U8, con escala global F32 y escala E4M3 por grupo de 16); repositorio hermano con GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato NVIDIA TensorRT ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo base MemGate-0.8B es un ajuste fino de Qwen3.5-0.8B, una arquitectura híbrida que combina capas de atención estándar con capas de atención lineal Gated DeltaNet, según se deduce de la nomenclatura de módulos en la model card (`linear_attn.*`, `conv1d`). El checkpoint NVFP4 cuantiza 96 tensores: las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj`, y las proyecciones MLP `gate_proj`, `up_proj` y `down_proj`. Se mantienen en F16, siguiendo la receta oficial de ModelOpt, los embeddings atados `embed_tokens`/`lm_head`, todas las capas `linear_attn.*` (Gated DeltaNet), las `conv1d` y las normas.

La cuantización emplea dos niveles de escalado: una escala global F32 por tensor (`weight_scale_2`) y una escala E4M3 por grupo de 16 pesos (`weight_scale`), con valores E2M1 empaquetados. El `input_scale` se fija a 1.0 porque las activaciones tras RMSNorm caen dentro del rango E4M3, evitando la necesidad de un conjunto de calibración. El error de ida y vuelta de pesos reportado es de ~6e-4 de media. El autor indica que la build GGUF NVFP4 pasa la misma batería de pruebas ADD/NOOP/UPDATE/DELETE que Q8_0, con la misma matemática de dos niveles. No se detalla en la información disponible el volumen de datos de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste fino del modelo base.

## Capacidades

- Generación de JSON estricto para gestión de memoria de agentes: emite `{"ops":[...]}` con operaciones ADD, UPDATE y DELETE, o `{"ops":[]}` para NOOP.
- Interceptación NOOP: el autor reporta 100% de acierto en la detección de casos en los que no debe modificarse la memoria (anti-contaminación).
- Manejo de identificadores de memoria: procesa hasta 10 memorias de entrada con ids m_01 a m_10 y el autor reporta 0% de target_id alucinados en la evaluación.
- Modo de razonamiento desactivable: las instrucciones de inferencia indican `enable_thinking=false`, lo que sugiere soporte de etiquetas think en el modelo base, aunque no se recomienda su uso para esta tarea.
- Integración con MCP: el autor publica un servidor MCP local (stdio/HTTP) con recuperación híbrida BM25+BGE, deduplicación semántica y auditoría con rollback.
- Capacidades generales de lenguaje, código, matemáticas, visión o tool calling: no disponibles ni documentadas para este ajuste fino; el modelo está especializado en la tarea de compuerta de memoria.

## Casos de uso

- Gestión de memoria a largo plazo en agentes conversacionales: tras cada turno, el agente invoca MemGate con las memorias existentes y el último diálogo para decidir si añadir un dato nuevo del usuario, actualizar uno obsoleto o eliminar información caducada. Su formato JSON estricto y el 100% de JSON válido reportado lo hacen adecuado para pipelines automatizados sin post-procesado.
- Prevención de contaminación de memoria: la interceptación NOOP al 100% evita que el agente escriba memorias redundantes o irrelevantes en cada interacción, reduciendo el crecimiento del almacén y el ruido en la recuperación posterior.
- Servidor MCP de memoria para asistentes de código: el repositorio memgate-mcp permite conectar el modelo como servidor local (stdio o HTTP) que otros agentes consumen para persistir preferencias, decisiones de arquitectura o contexto de proyecto entre sesiones.
- Deduplicación semántica de memorias: combinado con la recuperación híbrida BM25+BGE del servidor MCP, el modelo puede decidir UPDATE en lugar de ADD cuando detecta que una memoria existente cubre el mismo hecho, manteniendo el almacén compacto.
- Auditoría y rollback de cambios de memoria: el servidor MCP incluye auditoría con rollback, de modo que las operaciones emitidas por el modelo pueden revertirse si una actualización resulta incorrecta, un requisito habitual en entornos de producción con agentes autónomos.
- Despliegue de bajo coste en GPU de consumo: con 0,75B de parámetros en NVFP4 y un repositorio de 1,6 GB, el modelo puede servirse en una única GPU consumer para dar soporte de memoria a un agente mayor, sin competir por VRAM con el modelo principal.
- Prototipado de arquitecturas de memoria para investigación: al ser un modelo pequeño, determinista (temperature=0) y con licencia Apache 2.0, sirve como banco de pruebas reproducible para estudiar políticas de memoria (ADD/UPDATE/DELETE) antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El autor reporta una evaluación sobre 200 muestras reservadas (held-out):

| Metrica | Resultado |
|---|---|
| JSON valido | 100% |
| Interceptacion NOOP (anti-contaminacion) | 100% |
| target_id alucinados | 0% |
| Error de ida y vuelta de pesos (cuantizacion) | ~6e-4 de media |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint NVFP4 ocupa aproximadamente 1,6 GB en disco; en GPU, el peso cuantizado a 4 bits ronda los 0,4-0,5 GB, más las capas en F16 (embeddings, atención lineal, normas) y la caché KV, por lo que en la práctica cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: NVIDIA Blackwell para aceleración nativa de NVFP4; en Hopper (H100) o anteriores, vLLM ejecuta la ruta de dequantización, que el autor describe como aún mejor que el ancho de banda de memoria de 16 bits.
- GPU de consumo: sí cabe en cualquier GPU consumer moderna con al menos 4 GB de VRAM (RTX 3060 en adelante); el modelo base en GGUF Q4_K_M del repositorio hermano permite además ejecución en CPU.
- Opciones de despliegue: vLLM (`vllm serve suifei/MemGate-0.8B-NVFP4 --port 8091 --alias memory-agent-0.8b`); llama.cpp mediante el repositorio hermano suifei/MemGate-0.8B-GGUF (Q8_0 / Q4_K_M); servidor MCP propio del autor (stdio/HTTP).
- Latencia y throughput: no disponibles en la informacion proporcionada. Las instrucciones de inferencia fijan `temperature=0` y `max_tokens=384`, lo que acota la longitud de salida y, por tanto, el coste por invocación.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparación se limita a características estructurales:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemGate-0.8B-NVFP4 | 0,75B | no disponible | NVFP4 nativo (ModelOpt) | Apache 2.0 | Hugging Face, vLLM, GGUF hermano |
| MemGate-0.8B (base) | 0,75B | no disponible | FP8 y otras (repo del autor) | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (modelo de partida) | 0,8B aprox. | no disponible | múltiples | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Modelo altamente especializado: no está pensado para generación de texto general, razonamiento abierto, código ni matemáticas; su uso fuera de la tarea de compuerta de memoria no está validado.
- Sesgos conocidos: no documentados en la información disponible; al derivar de Qwen3.5, puede heredar sesgos del corpus de entrenamiento del modelo base.
- Riesgo de alucinación: el autor reporta 0% de target_id alucinados en 200 muestras, pero la muestra es pequeña y no cubre dominios diversos; conviene mantener validación del JSON y de los ids en producción.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; el ajuste fino se describe en inglés y la calidad en castellano no está verificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5 del que deriva.
- Dependencia de la ruta NVFP4: la aceleración nativa requiere GPU Blackwell; en otras arquitecturas se ejecuta dequantización, con el coste asociado.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicación reciente sin validación externa independiente.
- Formato de salida rígido: el modelo espera un esquema de entrada concreto (memorias con ids m_01 a m_10 y último diálogo) y devuelve JSON estricto; desviarse del formato puede degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suifei/MemGate-0.8B-NVFP4
- Modelo base: https://huggingface.co/suifei/MemGate-0.8B
- Repositorio GGUF hermano: https://huggingface.co/suifei/MemGate-0.8B-GGUF
- Servidor MCP (GitHub): https://github.com/suifei/memgate-mcp
