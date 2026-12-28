# tirab/chess-commnet-qwen35-9b-ft

## Resumen

ChessCommNet-Qwen3.5-9B-FT-v3 es un ajuste fino mediante LoRA de Qwen/Qwen3.5-9B, desarrollado por el usuario tirab, especializado en generar comentarios de ajedrez fundamentados en los análisis de Stockfish 19 y en explicar movimientos verificados contra el tablero. Forma parte de la aplicación de escritorio local ChessCommNet, escrita en Rust, que integra el motor UCI de Stockfish, una hoja de hechos de posición (`PositionFactSheet`) y un verificador de alucinaciones denominado `ACT-Eval` con bucle de reparación.

El modelo emplea un adaptador LoRA de rango 16 aplicado a las 32 capas del transformer base, entrenado con QLoRA de 4 bits (NF4) sobre una A100 de 40 GB durante 450 pasos. El repositorio incluye tanto el adaptador PEFT en safetensors como una cuantización GGUF Q4_K_M lista para usar con llama.cpp u Ollama, lo que facilita el despliegue local en Apple Silicon y en GPUs NVIDIA.

Su relevancia radica en que demuestra un enfoque de anclaje factual (grounding) para un dominio cerrado: los comentarios generados se contrastan con información objetiva del motor de ajedrez, y las métricas publicadas (77,5 % en ChessQA semántico estratificado y 100 % de cero alucinaciones en la auditoría Lichess-30) ilustran cómo el ajuste fino con datos estructurados reduce las alucinaciones en tareas de análisis técnico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) (heredada del modelo base Qwen3.5-9B) |
| Parámetros totales | No disponible (recuento no verificado en el repositorio) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M; LoRA en safetensors (entrenamiento QLoRA 4-bit NF4) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT LoRA), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica un adaptador LoRA de rango 16 sobre las 32 capas del transformer: `q_proj`, `k_proj`, `v_proj`, `o_proj`, las proyecciones específicas de mezcla de expertos (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`) y las capas feed-forward (`gate_proj`, `up_proj`, `down_proj`), con `lora_alpha = 32` y `dropout = 0.05`.

El entrenamiento se realizó con QLoRA de 4 bits (NF4) en precisión de cómputo bfloat16 y optimizador `paged_adamw_8bit` sobre una NVIDIA A100-SXM4-40GB, durante 450 pasos con una tasa de aprendizaje coseno de 4e-5 a 0. El conjunto de datos `sft_v3` contiene 3.125 filas de entrenamiento y 376 de validación, compuestas por preguntas de ChessQA con opción múltiple y puntuación puntual ancladas en Stockfish 19, entrenamiento de coaching de Lichess y contrafactuales, y datos de repetición de UltraChat; sin solapamiento de FEN con las particiones de evaluación bloqueadas.

La innovación técnica destacada no reside en la arquitectura del modelo en sí, sino en el sistema de grounding y verificación que lo acompaña: `PositionFactSheet` suministra hechos objetivos de la posición (evaluaciones del motor, motivos tácticos) y `ACT-Eval` comprueba y repara las respuestas generadas para eliminar afirmaciones no fundamentadas.

## Capacidades

- Generación de comentarios de ajedrez en inglés fundamentados en evaluaciones de Stockfish 19.
- Explicación de movimientos con verificación contra el tablero y motivos tácticos.
- Modo conversacional y razonamiento con etiquetas think (el modelo exhibe las características del Qwen3.5 base).
- Soporte de opción múltiple semántica (ChessQA) y puntuación puntual (pointwise log-odds).
- Capacidades multilingües limitadas: únicamente inglés declarado.
- Integración mediante API HTTP compatible con endpoints (etiqueta `endpoints_compatible`).
- Uso en bucles de agente multi-paso con el verificador `ACT-Eval` para la corrección de respuestas.
- Capacidad de ejecución local tanto en Apple Silicon (M4, 16 GB de memoria unificada) como en GPUs NVIDIA.
- Capacidad de coaching de ajedrez con datos de Lichess y contrafactuales.

## Casos de uso

- **Comentario en directo de partidas por Lichess API:** el modelo se integra en la aplicación ChessCommNet para recibir posiciones en tiempo real, consultar Stockfish 19 y generar narraciones en inglés con una latencia media de 6.237 ms en M4, verificadas por `ACT-Eval` para evitar alucinaciones.
- **Análisis post-partida para jugadores amateur:** a partir de la hoja de hechos de la posición, el modelo explica los motivos tácticos (14/14 de recuerdo de motivos tácticos en la auditoría Lichess-30), lo que resulta adecuado como asistente de estudio.
- **Generación de puzles tácticos con explicación:** el pipeline de evaluación usa preguntas de ChessQA ancladas al motor, de modo que el modelo puede generar y validar explicaciones de posiciones de entrenamiento.
- **Coaching contrafactual:** el dataset `sft_v3` incluye coaching de Lichess y ejemplos contrafactuales, lo que permite plantear al modelo alternativas de movimientos y justificar por qué son peores.
- **Integración en pipelines de herramientas UCI:** el adaptador se puede desplegar en servidores compatibles con la API de endpoints y consultarse desde un backend Rust que orqueste Stockfish.
- **Despliegue local en portátiles con Apple Silicon:** el GGUF Q4_K_M (5,2 GB) permite ejecutar comentarios fuera de la nube en un Mac con 16 GB de memoria unificada, escenario donde el modelo base de 9B cumpliría a duras penas.
- **Investigación en métodos de grounding de LLM:** el sistema `ACT-Eval` y las métricas publicadas lo convierten en referencia para estudiar el efecto del anclaje factual sobre la alucinación en dominios cerrados.

## Benchmarks y rendimiento

| Métrica | Qwen3-8B-FT-v3 (4,7 GB) | Qwen3.5-9B-FT-v3 (5,2 GB) |
|---|---:|---:|
| ChessQA semántico estratificado (n = 120, mezcla equilibrada) | 73,3 % (88/120) | 77,5 % (93/120) |
| Top-2 Recall estratificado (n = 120) | 91,7 % (110/120) | 95,0 % (114/120) |
| Opción múltiple fundamentada (MC_g, n = 120) | 60,0 % (72/120) | 67,5 % (81/120) |
| Raw LLM sin hoja de hechos (n = 120) | 40,0 % (48/120) | 47,5 % (57/120) |
| Pointwise log-odds (PW_lo, n = 120) | 68,3 % (82/120) | 69,2 % (83/120) |
| Lichess-30 verificación en primera pasada (ACT-Eval) | 90,0 % (27/30) | 90,0 % (27/30) |
| Lichess-30 cero alucinaciones / recuerdo de motivos | 100 % / 100 % | 100 % / 100 % |
| Latencia media en M4 (16 GB) | 3.880 ms | 6.237 ms |

No se han publicado en la información disponible resultados de benchmarks generales de propósito general (MMLU, HumanEval, GSM8K, etc.) para este ajuste.

## Requisitos de hardware

- Con la cuantización GGUF Q4_K_M (5,2 GB), se necesita aproximadamente 5,2 GB de VRAM solo para los pesos del modelo, más memoria para el contexto y el estado K/V; un Mac con 16 GB de memoria unificada (Apple Silicon M4) ejecuta la auditoría Lichess-30 con una latencia media de 6.237 ms por respuesta.
- Con el adaptador PEFT sobre el modelo base en bfloat16, los requisitos se aproximan a los de Qwen3.5-9B completo (orientativamente 18–20 GB, aunque el dato no se especifica en la información disponible).
- GPUs recomendadas: NVIDIA A100-SXM4-40GB para entrenamiento (según la sección de entrenamiento); para inferencia se puede usar cualquier GPU consumer con 8–12 GB de VRAM con el Q4_K_M, pero no se han publicado tiempos medidos en GPU.
- Despliegue: compatible con `llama.cpp` (versión `llama-cpp-2 0.1.161+`), Ollama y cualquier servidor compatible con endpoints; la aplicación ChessCommNet incluye un `Dockerfile` con CUDA, soporte nativo para Vulkan y compilación para macOS.
- No se han publicado cifras de throughput ni de latencia en GPU; la única medida reportada es la del Mac M4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| ChessCommNet-Qwen3.5-9B-FT-v3 (este modelo) | Base 9B, adaptador LoRA r=16 | No disponible | 77,5 % ChessQA semántico; 100 % cero alucinaciones en Lichess-30 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3-8B-FT-v3 (versión anterior del mismo autor) | Base 8B, adaptador LoRA r=16 | No disponible | 73,3 % ChessQA semántico; 90,0 % primera pasada; latencia 3.880 ms | Apache 2.0 (heredada del autor) | No disponible en la información; mencionado en benchmarks |
| Qwen/Qwen3.5-9B (modelo base) | 9B (recuento sin verificar) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Raw LLM (línea base sin hoja de hechos) | Modelo base sin grounding | No disponible | 47,5 % ChessQA, 90,0 % ACT-Eval, 100 % cero alucinaciones con verificador | — | Línea base experimental |

## Limitaciones y advertencias

- El modelo está especializado en ajedrez y grounding con Stockfish; su comportamiento fuera del dominio puede degradarse respecto al modelo base.
- Las métricas publicadas provienen de evaluaciones del propio autor (`benchmarks/` del repositorio); no hay validación independiente.
- Solo se declara inglés; el rendimiento multilingüe no está evaluado.
- El recuento de parámetros del repositorio no está verificado, por lo que no se deben derivar cifras de VRAM a partir de etiquetas de tamaño.
- La latencia en M4 (6.237 ms media) es superior a la versión anterior (3.880 ms); en uso interactivo puede resultar alta si no se combina con streaming.
- Los comentarios dependen de la integración con Stockfish 19; sin el pipeline de `PositionFactSheet` y `ACT-Eval`, el modelo actúa como un LLM ajustado de dominio con riesgo de alucinación, como evidencian los resultados del modo Raw LLM (47,5 % frente al 67,5 % con grounding).
- La licencia Apache 2.0 aplica al modelo, pero conviene revisar la licencia de los datos de entrenamiento (Stockfish, Lichess, UltraChat) antes de uso comercial extensivo; no se especifican restricciones adicionales en la model card.
- El número reducido de filas de entrenamiento (3.125) limita la diversidad de estilos de comentario y puede producir respuestas repetitivas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tirab/chess-commnet-qwen35-9b-ft
- Repositorio de la aplicación ChessCommNet (MIT): https://github.com/tirab/chess-commnet
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Referencia de Stockfish 19 (motor UCI): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demos: no disponibles en la información proporcionada
