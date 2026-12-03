# zimplex/roboturn-pear-rl-task512-t50-lr1e6-b32-20261126

## Resumen

Roboturn PEAR-RL (checkpoint 80) es un modelo multimodal de tipo image-text-to-text desarrollado por el usuario zimplex, derivado de la receta base Qwen3.8-27B y afinado mediante el procedimiento PEAR-RL (reinforcement learning) sobre un conjunto de 512 tareas con horizontes de 50 turnos. El modelo tiene 27.356.728.560 parámetros y se distribuye en formato safetensors en bfloat16, con licencia Apache 2.0.

Se trata de un checkpoint intermedio de un experimento de entrenamiento más amplio: el export se guardó tras 80 actualizaciones de optimizador de una ejecución planificada de 100 pasos, con learning rate 1e-6, batch de 32 grupos y ocho trayectorias por grupo. La configuración de inferencia declara la clase `Qwen3_5ForConditionalGeneration`, tipo de modelo `qwen3_5`, y admite entradas de visión.

Su relevancia es principalmente experimental: documenta de forma exhaustiva el estado de un run de RL con validación nativa (223 casos task/seed sobre 157 tareas, 16/99 éxitos en held-out y 39/124 en el pool original). No es un modelo orientado a producción ni un lanzamiento estable, sino un artefacto de investigación reproducible con checksums verificados de los 14 ficheros estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), clase `Qwen3_5ForConditionalGeneration`, tipo `qwen3_5` |
| Parametros totales | 27.356.728.560 (27,36 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 172.032 tokens totales (8.192 de prompt + 163.840 de respuesta en la receta de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (2 shards), con tokenizer.json, merges.txt, vocab.json y plantilla de chat Jinja |

## Arquitectura y entrenamiento

El modelo parte de la receta base Qwen3.8-27B y se afina con PEAR-RL, un procedimiento de reinforcement learning con 512 tareas de entrenamiento, 50 turnos por episodio, batch de 32 grupos y ocho trayectorias por grupo, learning rate 1e-6 y una ventana de contexto de 172.032 tokens (8.192 de prompt más 163.840 de respuesta, presupuesto de fallback de contexto completo). El checkpoint 80 se produjo por continuación de estado completo desde el checkpoint 40 verificado, con restauración independiente de modelo, optimizador, scheduler, RNG, data-loader y cola de transferencia. Los guardados y la validación se realizan cada 10 actualizaciones, sin validación inicial.

La arquitectura concreta es un transformer multimodal con entradas de visión, configurado en bfloat16, que procesa imágenes y texto de forma conjunta. El repositorio incluye `preprocessor_config.json` y `video_preprocessor_config.json`, lo que sugiere soporte de entrada de vídeo además de imagen. No se detalla en la información disponible la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF/DPO adicionales más allá del propio bucle PEAR-RL. La validación nativa 80 cubrió 223 casos task/seed distintos sobre 157 tareas, con temperatura 0,2 y una trayectoria por caso.

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat Jinja incluida.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text).
- Entrada de vídeo, según la presencia de `video_preprocessor_config.json`.
- Razonamiento multi-paso y ejecución de tareas en horizontes largos (hasta 50 turnos en entrenamiento).
- Soporte de contextos muy extensos (172.032 tokens totales en la receta).
- Capacidades de agente entrenadas mediante RL sobre tareas específicas del simulador Roboturn.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Investigación en reinforcement learning para agentes: el checkpoint sirve como referencia reproducible de un run PEAR-RL con estado de optimizador, scheduler y RNG separados, útil para estudiar la evolución del rendimiento entre actualizaciones.
- Evaluación de modelos multimodales en tareas de horizonte largo: los 50 turnos y 172.032 tokens de contexto permiten probar degradación de política en conversaciones o episodios prolongados.
- Reproducción de experimentos: los checksums SHA256 de los 14 ficheros estándar y la revisión de origen permiten verificar la integridad del artefacto antes de reutilizarlo.
- Análisis de curvas de entrenamiento: los enlaces a curvas y logs numéricos del repositorio Roboturn permiten correlacionar el checkpoint 80 con la métrica de validación (16/99 held-out, 39/124 pool original).
- Prototipado de asistentes con entrada visual: al aceptar imagen y texto, puede emplearse en demos de descripción de imágenes o respuesta a preguntas visuales, siempre con validación adicional.
- Estudio de estabilidad de checkpoints intermedios: comparar el checkpoint 80 con el 40 y con el resultado final de 100 pasos ayuda a caracterizar la varianza del procedimiento RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica reportada es la validación nativa del checkpoint 80:

| Métrica | Resultado |
|---|---|
| Casos task/seed evaluados | 223 sobre 157 tareas |
| Temperatura de evaluación | 0,2 (una trayectoria por caso) |
| Éxitos en held-out | 16/99 |
| Éxitos en pool original | 39/124 |
| Objetos nativos verificados | 67/67 |
| Objetos privados de export verificados | 17/17 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55 GB solo para pesos (27,36 mil millones de parámetros × 2 bytes), más overhead de activaciones y caché KV para contextos largos.
- Para contexto completo de 172.032 tokens, la caché KV puede añadir decenas de GB adicionales según la configuración de cabezas y capas; se recomienda planificar con margen amplio.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para inferencia en bfloat16 con contexto largo.
- En GPU de consumo (RTX 4090 24 GB) no cabe en bfloat16; requeriría cuantización a 4 bits (no publicada en el repo) y aun así el contexto completo sería inviable.
- Opciones de despliegue: transformers (librería declarada), con posibilidad de vLLM o TGI si se valida compatibilidad con `qwen3_5`; llama.cpp/Ollama requerirían conversión a GGUF no incluida.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Roboturn PEAR-RL ckpt80 | 27,36 B | 172.032 tokens (receta) | Apache 2.0 | Hugging Face (147 descargas) | Checkpoint experimental de RL, multimodal |
| Qwen3.8-27B (base) | ~27 B | no disponible | no disponible | no disponible | Receta base declarada por el autor |
| Alternativas multimodales de ~27 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables verificados |

No se dispone de información suficiente para una comparativa rigurosa con modelos de la misma categoría; los datos de alternativas no están incluidos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 80 de 100); el resultado final del run está pendiente y el rendimiento puede no ser representativo del modelo terminado.
- La tasa de éxito en validación es baja (16/99 en held-out, 39/124 en pool original), lo que sugiere un rendimiento limitado en las tareas evaluadas.
- Solo se conserva una ventana de log nativa en modo tail-only; la cobertura histórica completa de errores es desconocida, según la propia model card.
- La model card declara explícitamente que no se hace ninguna afirmación de "public-readiness"; no debe asumirse aptitud para producción.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación específicos.
- El repositorio ocupa 445,1 GB, muy por encima del tamaño de los pesos (los 14 ficheros estándar suman ~55 GB), lo que implica artefactos de entrenamiento adicionales y un coste de almacenamiento considerable.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación estándar y de garantías de calidad desaconseja su uso en producción sin validación propia.
- La compatibilidad con tooling estándar (vLLM, TGI, llama.cpp) no está verificada en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zimplex/roboturn-pear-rl-task512-t50-lr1e6-b32-20261126
- Estado en vivo del proyecto: https://github.com/zhouqqhh/roboturn/issues/12
- Curvas de entrenamiento y logs numéricos: https://github.com/zhouqqhh/roboturn/tree/codex/pear-rl-training-artifacts-20261126
