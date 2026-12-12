# Siubaak/snorm-mini

## Resumen

snorm-mini es un modelo de corrección y edición de texto especializado en transcripciones de voz (ASR) para inglés y chino. Lo desarrolla Siubaak bajo la marca snorm y se distribuye como un fine-tune LoRA del modelo base Qwen/Qwen3.5-0.8B, exportado en formato MLX de 4 bits para ejecución en dispositivos Apple, concretamente en iOS dentro de la aplicación Suyu. Su función no es el reconocimiento acústico, sino la limpieza y reescritura del texto ya transcrito: convierte transcripciones en bruto en texto con puntuación, estructura y registro adecuados, manteniendo el procesamiento íntegramente en el dispositivo.

El modelo cuenta con 752.393.024 parámetros reales según los pesos en safetensors, aunque el repositorio tiene un tamaño de solo 0,4 GB debido a la cuantización de 4 bits. La arquitectura subyacente es la del transformer de Qwen3.5-0.8B, adaptada mediante LoRA con la librería mlx-lm. La longitud de contexto no está especificada en la información disponible.

Su relevancia actual radica en el nicho de privacidad en asistentes de voz: al ejecutarse localmente en el dispositivo, la transcripción nunca abandona el terminal. Está publicado con licencia Apache-2.0, lo que permite uso comercial, y su formato de entrada sigue el esquema de S1-mini de Superwhisper, con un prompt de sistema fijo seguido de una línea de control (`Styling`, `Structure`, `Context`) y la transcripción cruda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-0.8B, fine-tune LoRA) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX) |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, 4 bits) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer de aproximadamente 0,8 mil millones de parámetros, y se adapta mediante LoRA con la librería `mlx-lm`. Según la model card, el modelo base por sí solo no alcanza el rendimiento necesario para la tarea, por lo que se aplica un fine-tune específico y se exporta a MLX de 4 bits para su despliegue en iOS. El entrenamiento se realizó durante 1.800 pasos, aproximadamente 1,1 épocas, sobre 6.559 ejemplos de entrenamiento.

En el conjunto de test no visto de 400 ejemplos, el modelo alcanza una pérdida de 0,127 y una perplejidad de 1,136. La última pérdida de validación registrada durante el entrenamiento fue de 0,491, medida sobre 25 lotes. No se detalla en la información disponible la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es la especialización estrecha en edición de transcripciones con un formato de control explícito (`Styling`, `Structure`, `Context`) compatible con S1-mini.

## Capacidades

- Generación y edición de texto: reescribe transcripciones ASR en bruto aplicando puntuación, estructura y registro solicitados.
- Control de estilo y estructura mediante una línea de control con las opciones `Styling`, `Structure` y `Context`.
- Soporte bilingüe inglés-chino para la corrección de transcripciones.
- Ejecución local en dispositivo (on-device) gracias al formato MLX de 4 bits, sin envío de datos a servidores externos.
- No realiza reconocimiento de voz: opera exclusivamente sobre texto ya transcrito.
- No está diseñado para chat general ni para conversación abierta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles (el audio lo procesa el sistema ASR previo, no este modelo).

## Casos de uso

- Dictado por voz en iOS con privacidad: la aplicación Suyu transcribe localmente y pasa el texto a snorm-mini, que lo limpia y estructura antes de insertarlo en el campo de texto, sin que la transcripción salga del dispositivo.
- Notas de reuniones: tras la transcripción de una grabación, el modelo puede aplicar la estructura solicitada para convertir el texto corrido en párrafos con puntuación y formato legible.
- Mensajería por voz: el usuario dicta un mensaje y el modelo ajusta el registro (formal o informal) según la opción de estilo seleccionada, produciendo un mensaje listo para enviar.
- Documentación rápida en movilidad: redacción de correos o apuntes mediante dictado en inglés o chino, con corrección de puntuación y organización en el dispositivo.
- Subtitulado y post-procesado de transcripciones: limpieza de subtítulos generados por ASR antes de su publicación, eliminando muletillas y añadiendo puntuación.
- Aplicaciones de accesibilidad: asistencia a usuarios con movilidad reducida que dictan texto y necesitan una salida pulida sin depender de la nube.
- Integración en pipelines de ASR existentes: cualquier flujo que ya produzca texto transcrito puede insertar este modelo como etapa de post-proceso, siempre que respete el formato de prompt de S1-mini.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de entrenamiento y validación:

| Metrica | Valor |
|---|---|
| Perdida en test (400 ejemplos no vistos) | 0,127 |
| Perplejidad en test | 1,136 |
| Ultima perdida de validacion (25 lotes) | 0,491 |
| Pasos de entrenamiento | 1.800 |
| Epocas | ~1,1 |
| Ejemplos de entrenamiento | 6.559 |

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB en 4 bits; la inferencia requiere un espacio similar en memoria unificada, del orden de 0,5-1 GB incluyendo overhead.
- GPU recomendadas: el formato MLX está optimizado para silicio de Apple (series M1, M2, M3, M4); no está pensado para GPU NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no se distribuye una versión GGUF para GPU de consumo estándar.
- Opciones de despliegue: `mlx-lm` en macOS e iOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Enfoque |
|---|---|---|---|---|---|
| snorm-mini | 752 M | no disponible | Apache-2.0 | MLX 4 bits | Corrección de transcripciones ASR (en, zh) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Apache-2.0 | safetensors | Modelo generalista |
| S1-mini (Superwhisper) | no disponible | no disponible | no disponible | no disponible | Corrección de transcripciones con formato de control similar |

La comparación con S1-mini es relevante porque snorm-mini adopta su formato de entrada (prompt de sistema fijo más línea de control), aunque la model card aclara explícitamente que no es S1-mini ni usa su nomenclatura. No se dispone de datos de benchmarks comparativos entre estos modelos.

## Limitaciones y advertencias

- No realiza reconocimiento de voz: depende de un sistema ASR previo que le entregue la transcripción.
- No está diseñado para chat general; su uso fuera de la edición de transcripciones no está soportado.
- Fiabilidad limitada con interjecciones aisladas: según la model card, un `um` o `嗯` suelto es menos fiable que `ah` o `哈哈`.
- Solo soporta inglés y chino; no hay soporte declarado para castellano ni otros idiomas.
- La longitud de contexto no está especificada, lo que dificulta planificar su uso con transcripciones muy largas.
- El formato MLX limita el despliegue a hardware Apple; no hay pesos GGUF ni safetensors estándar para otros entornos.
- Los pesos son un derivado de Qwen/Qwen3.5-0.8B: debe conservarse la licencia Apache-2.0 y declararse el fine-tune.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; como modelo generativo, puede introducir cambios no deseados en el texto.
- Suyu fija una etiqueta concreta del repositorio y no sigue `main`, por lo que las actualizaciones no se reciben automáticamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Siubaak/snorm-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- S1-mini (referencia de formato): https://huggingface.co/superwhisper/s1-mini
