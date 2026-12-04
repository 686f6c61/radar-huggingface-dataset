# senda-of-kora/kora-senda-0.5b-lora

## Resumen

Kora Senda 0.5B LoRA es un adaptador LoRA publicado por senda-of-kora sobre Qwen2.5-0.5B-Instruct, afinado para narrativa interactiva en español. El modelo no es un asistente general: recibe un plan estructurado en cinco bloques (Apertura, Lugar, Conflicto, Giro y Rumbo) y devuelve una escena de 110-145 palabras seguida de dos o tres opciones numeradas que el lector puede elegir para continuar la historia. Está pensado para ejecutarse offline en Android con llama.cpp en cuantización Q4_K_M.

El repositorio incluye pesos LoRA y artefactos GGUF derivados, con dos variantes: una sobre Qwen2.5-0.5B-Instruct (379 MB en Q4_K_M, unos 0.55 GB de RAM pico) y otra sobre Qwen2.5-1.5B-Instruct (940 MB, unos 1.1 GB de RAM pico). La model card identifica explícitamente la variante de 1.5B como la de mayor calidad narrativa, mientras que la de 0.5B está orientada a dispositivos de gama baja con 2-3 GB de RAM libre.

La relevancia de este modelo es acotada pero clara: demuestra un flujo de destilación de un maestro grande (qwen3.6:35b-a3b) hacia un estudiante pequeño con un dataset sintético validado, y lo empaqueta para inferencia local en móvil. Su utilidad práctica depende de aceptar una tarea muy específica (generación de escenas con opciones) y de asumir las limitaciones de un modelo de 494 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), adaptador LoRA sobre la base |
| Parametros totales | 494.032.768 (variante 0.5B, según safetensors) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento usa max_seq_length = 512) |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | LoRA (adaptador), GGUF (llama.cpp), safetensors (base) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El LoRA tiene rango 16, se aplica sobre 16 capas y se entrenó durante 1200 iteraciones con max_seq_length de 512. El dataset de la versión v4 consta de aproximadamente 2200 escenas sintéticas generadas por un maestro qwen3.6:35b-a3b a partir de planes deterministas producidos por el planificador Akasha. La validación fue estricta: recuento de palabras, presencia de 2-3 opciones, comprobaciones anti-bucle y claves temáticas.

La decisión de diseño más relevante es el uso de un único escritor (el maestro) para todo el dataset, con el objetivo de preservar una voz narrativa coherente. No se documentan fases de RLHF ni DPO; el ajuste es supervisado sobre datos sintéticos. Tampoco se especifica el número total de tokens de entrenamiento ni la composición completa del corpus más allá de las escenas sintéticas.

## Capacidades

- Generación de prosa narrativa en español a partir de un plan estructurado de cinco bloques.
- Producción de una escena de 110-145 palabras en una sola línea, con formato controlado.
- Generación de 2-3 opciones numeradas de continuación para narrativa interactiva.
- Capacidad conversacional heredada de Qwen2.5-0.5B-Instruct, aunque no es el foco del ajuste.
- Soporte de español e inglés, con predominio del español en el entrenamiento.
- Ejecución offline en llama.cpp y compatibilidad con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Ficción interactiva en Android: el modelo recibe el plan del planificador Akasha y devuelve escena más opciones; la variante de 0.5B en Q4_K_M ocupa 379 MB y cabe en móviles de gama baja con 2-3 GB de RAM libre.
- Prototipado de videojuegos narrativos: integración en un bucle de juego donde cada turno del jugador se traduce en un plan y el modelo genera la siguiente escena con opciones, sin dependencia de red.
- Aplicaciones educativas de escritura creativa: el formato plan-escena-opciones permite mostrar al alumno la relación entre estructura narrativa y texto generado.
- Demos de destilación maestro-estudiante: sirve como ejemplo reproducible de cómo un maestro grande genera datos sintéticos validados para ajustar un modelo pequeño.
- Generación de contenido de bajo coste en servidor: con llama.cpp o un servidor compatible con endpoints, se puede desplegar la variante de 1.5B para producir escenas en lote con latencia baja.
- Pruebas de formato y validación de pipelines: el formato de salida estricto (prosa más opciones numeradas) lo hace útil para testear parsers y validadores de salida en sistemas de narrativa automática.
- Evaluación de cuantizaciones en dispositivos: comparar Q4_K_M en 0.5B y 1.5B permite medir el compromiso entre calidad narrativa y RAM en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de calidad narrativa, perplejidad ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/RAM estimada: 0.5B en Q4_K_M ocupa 379 MB y requiere unos 0.55 GB de RAM pico; 1.5B en Q4_K_M ocupa 940 MB y requiere unos 1.1 GB de RAM pico.
- GPU recomendadas: no se especifican; el objetivo declarado es ejecución en CPU móvil mediante llama.cpp.
- Cabe en GPU de consumo: sí, ambas variantes caben en cualquier GPU con 2 GB o más de VRAM, aunque el diseño apunta a CPU.
- Opciones de despliegue: llama.cpp (llama-cli), GGUF compatible con Ollama y otros runners de llama.cpp; tag endpoints_compatible sugiere servidores compatibles con API de endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kora Senda 0.5B LoRA | 494 M | No disponible (entrenamiento a 512) | Narrativa interactiva en español | Apache-2.0 | Hugging Face, GGUF |
| Qwen2.5-0.5B-Instruct | 494 M | 32 768 tokens (según la familia Qwen2.5) | Asistente general | Apache-2.0 | Hugging Face |
| Kora Senda 1.5B LoRA | No disponible (base Qwen2.5-1.5B) | No disponible (entrenamiento a 512) | Narrativa interactiva en español | Apache-2.0 | Hugging Face, GGUF |

La comparación con la base Qwen2.5-0.5B-Instruct es la más directa: Kora añade especialización narrativa y formato controlado, pero pierde generalidad y no documenta el contexto nativo de la base. Frente a la variante 1.5B del mismo proyecto, la 0.5B sacrifica calidad por tamaño.

## Limitaciones y advertencias

- El 0.5B alucina léxico ocasionalmente (la model card cita ejemplos como "latejan" o "instantly"); es un techo de tamaño, no de entrenamiento.
- Puede introducir palabras en inglés en la variante de 0.5B; la de 1.5B lo reduce, pero no lo elimina.
- No es un asistente general: está especializado en narrativa y su rendimiento fuera de esa tarea no está documentado.
- El contexto de entrenamiento es de 512 tokens; no se documenta la ventana efectiva en inferencia, lo que limita planes largos o conversaciones extensas.
- Riesgo de repetición y bucles mitigado por validación en el dataset, pero no garantizado en producción.
- Licencia Apache-2.0 heredada de Qwen2.5, lo que permite uso comercial, aunque conviene verificar las condiciones de la base.
- No se documentan evaluaciones de sesgo, seguridad ni robustez frente a prompts adversarios.
- La fecha de creación del repositorio (2026-11-18) y la referencia a un maestro qwen3.6:35b-a3b no son verificables con la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/senda-of-kora/kora-senda-0.5b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Modelo base alternativo: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- llama.cpp: https://github.com/ggerganov/llama.cpp
