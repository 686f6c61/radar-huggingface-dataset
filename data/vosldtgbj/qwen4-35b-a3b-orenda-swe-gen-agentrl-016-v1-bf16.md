# vosldtgbj/Qwen4-35B-A3B-Orenda-SWE-Gen-AgentRL-016-V1-BF16

## Resumen

Qwen4-35B-A3B-Orenda-SWE-Gen-AgentRL-016-V1-BF16 es un checkpoint de inferencia en BF16 derivado del modelo base Qwen/Qwen4-35B-A3B mediante un único paso de actualización con aprendizaje por refuerzo (RL) orientado a tareas de ingeniería de software. Lo publica el usuario independiente vosldtgbj bajo el paraguas del proyecto "Orenda", sin vinculación con el equipo de Qwen. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parámetros totales y aproximadamente 3B activos por token (la nomenclatura A3B), especializado de origen en tareas de código y agentes.

El experimento entrena al modelo como agente de software multirretorno: cada tarea se resuelve con un arnés de agente (Mini-SWE-Agent, OpenCode, Claude Code o Codex) que interactúa durante múltiples turnos con un entorno aislado, y un verificador específico de la tarea asigna una recompensa binaria. La relevancia de esta ficha es doble: por un lado, documenta un caso real de RL sobre un MoE grande a escala de 48 GPU H200; por otro, deja claro que el autor no ha realizado ninguna evaluación formal de capacidades sobre V1, por lo que no debe asumirse una mejora sobre el modelo base.

El checkpoint se distribuye con licencia Apache 2.0, en 33 shards de safetensors (113,7 GB de repositorio), e incluye configuración, tokenizador y procesador del modelo original. Está pensado para ejecutarse con runtimes compatibles con Qwen4 (por ejemplo SGLang), sustituyendo la ruta del modelo base por el directorio descargado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con módulo de visión y módulo de predicción multi-token; embedding PLE |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre comercial indica 35B-A3B |
| Parametros activos | Aproximadamente 3B por token (según nomenclatura A3B del modelo base) |
| Longitud de contexto | 262.144 tokens configurados en el motor de generación durante el entrenamiento; límite por llamada de 131.072 tokens |
| Tipos de cuantizacion | No disponible (el checkpoint publicado es BF16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (33 shards, BF16), con tokenizador y procesador incluidos |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención densa sobre una capa de expertos dispersos, embedding PLE, un módulo de visión para entrada image-text-to-text y un módulo de predicción multi-token. El checkpoint V1 conserva congelados el embedding PLE y sus buffers, el módulo de visión y el módulo de predicción multi-token; solo se actualizan los pesos del modelo de lenguaje mediante una actualización directa de pesos (sin LoRA).

El entrenamiento consistió en un único paso de optimizador sobre una ventana sellada de 32 tareas extraídas de un pool de 4.998 tareas de cinco datasets de Harbor Hub (swe-gen-js, swe-gen-rust, swe-gen-go, swe-gen-java y swe-gen-cpp). Cada tarea se ejecutó con 16 slots de rollout independientes sobre arneses de agente; se admitieron solo tareas con al menos ocho trayectorias puntuadas y ambas recompensas (0 y 1) representadas. La actualización usó 423 trayectorias puntuadas, 27.932 llamadas al modelo y 22.707.110 tokens de acción. El objetivo de política adapta la ecuación (1) de MiMo-V2.6: ventaja por trayectoria igual a recompensa menos media de recompensas de la misma tarea, con ratios de importancia a nivel de token, replay de enrutamiento de expertos MoE y normalización por tokens de acción aceptados. Se usó AdamW con tasa de aprendizaje constante de 1e-6, betas 0,9 y 0,98, epsilon 1e-8, weight decay 0,1 y clipping de norma de gradiente 1,0. El muestreo de rollout empleó temperatura 1,0, top-p 0,95 y top-k 20, con ajuste de razonamiento xhigh y etiquetas think preservadas. La infraestructura fue de 48 GPU NVIDIA H200 con SGLang para generación y Miles con Megatron para la actualización (TP 2, PP 2, DP 12, EP 8).

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Qwen4-35B-A3B.
- Generación y edición de código en JavaScript, Rust, Go, Java y C++ (los lenguajes cubiertos por los datasets de entrenamiento).
- Resolución de tareas de ingeniería de software en formato de agente: interacción multirretorno con un entorno, ejecución de comandos y verificación de resultados.
- Soporte de tool calling y function calling, implícito en el pipeline image-text-to-text y en el uso con arneses de agente.
- Razonamiento multi-paso y modo de razonamiento extendido (ajuste xhigh con etiquetas think preservadas).
- Capacidades multimodales de entrada image-text-to-text heredadas del modelo base, aunque no evaluadas en este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Reparación automática de bugs en repositorios: el modelo puede recibir un issue, explorar el árbol de ficheros, ejecutar tests y proponer un parche, aprovechando su contexto de hasta 262.144 tokens para mantener a la vista varios ficheros y la traza de ejecución.
- Generación de tests unitarios para proyectos en Rust, Go, Java, C++ o JavaScript: el modelo ha sido entrenado con verificadores binarios sobre tareas de estos lenguajes, por lo que puede producir candidatos de test y comprobar su ejecución en un entorno aislado.
- Migración de código entre lenguajes o refactorizaciones grandes: la ventana de contexto larga permite cargar módulos completos y aplicar transformaciones consistentes en varias pasadas.
- Agente de CI/CD para triaje de fallos: integrado vía tool calling, el modelo puede leer logs de compilación, localizar el fichero culpable y abrir una propuesta de cambio automática.
- Asistente de revisión de código en pull requests: con contexto largo puede analizar el diff junto con el resto del repositorio y señalar regresiones o inconsistencias.
- Automatización de tareas de mantenimiento de dependencias: actualizar versiones, adaptar APIs y verificar que la suite de tests sigue pasando, usando el bucle de agente con verificación.
- Investigación en RL para agentes: el checkpoint sirve como referencia reproducible de un paso de optimización con recompensa verificada, útil para estudiar dinámicas de entrenamiento en MoE grandes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha realizado ninguna evaluación formal de capacidades sobre V1 y que las recompensas de entrenamiento describen el proceso de selección, no una mejora demostrada sobre el modelo base.

## Requisitos de hardware

- El checkpoint se publica en BF16 con 56.823.261.843 parámetros, lo que implica aproximadamente 113,6 GB solo en pesos; la inferencia en BF16 requiere al menos 120 GB de VRAM agregada, repartida entre varias GPU.
- GPU recomendadas: H200 o H100 de 80 GB en configuraciones de 2 o más unidades; el autor validó la carga y generación de texto con SGLang en dos GPU.
- No cabe en una GPU de consumo (RTX 4090 de 24 GB) en BF16; sería necesario cuantizar a 4 bits (no se distribuyen cuantizaciones oficiales) para intentar encajar en 48 GB o más de VRAM agregada, con pérdida de calidad no evaluada.
- Opciones de despliegue: SGLang (validado por el autor), runtimes compatibles con Qwen4; llama.cpp, Ollama o TGI no están documentados para este checkpoint en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B-A3B | 262.144 (según configuración del experimento) | Apache 2.0 | Hugging Face, oficial | Modelo de referencia sin el paso de RL |
| Orenda SWE-Gen AgentRL-016 V1 | 56.823.261.843 en pesos | 262.144 | Apache 2.0 | Hugging Face, comunitario | Un solo paso de optimizador; sin evaluación formal |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- No hay evaluación formal de capacidades: el autor advierte que las recompensas de entrenamiento no demuestran mejora sobre el modelo base.
- El entrenamiento se hizo solo con tareas de código basadas en texto; las capacidades multimodales no fueron evaluadas y podrían haberse degradado.
- Un único paso de optimizador con 423 trayectorias y 32 tareas es una muestra muy pequeña; el riesgo de sobreajuste a esos entornos y verificadores concretos es alto.
- Riesgo de alucinación y de generar código incorrecto o inseguro: el autor recomienda ejecutar cualquier código generado en un entorno aislado y revisarlo antes de usarlo.
- Los idiomas soportados no están documentados; no se puede garantizar un rendimiento multilingüe más allá del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen4-35B-A3B y se distribuye sin garantías; conviene revisar también las condiciones del modelo base.
- El repositorio no incluye estado del optimizador, logs internos, espacios de trabajo de tareas, rollouts ni trazas de enrutamiento de expertos, por lo que la reproducibilidad del entrenamiento es limitada.
- El checkpoint se publica con fecha de diciembre de 2026 y sin descargas ni valoraciones en el Hub; su madurez en producción es nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vosldtgbj/Qwen4-35B-A3B-Orenda-SWE-Gen-AgentRL-016-V1-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revisión del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/c93e56b88723044caa5fb44d752795e41f7a0cc8
- Instrucciones de servicio del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Notas del tokenizador: README-tokenizer.md (incluido en el repositorio)
- Licencia: LICENSE (Apache 2.0, incluida en el repositorio)
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
