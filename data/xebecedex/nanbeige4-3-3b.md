# xebecedeX/Nanbeige4.3-3B

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto de tipo agéntico desarrollado por Nanbeige y distribuido en el Hub de Hugging Face bajo el identificador `xebecedeX/Nanbeige4.3-3B`. Se construye como un ajuste fino de Nanbeige4.2-3B y emplea una arquitectura Looped Transformer con 3.000 millones de parámetros no de embedding (4.169.800.704 parámetros totales según los metadatos del Hub). Su propósito es cubrir tareas de programación, uso de herramientas, trabajo de oficina profesional, investigación profunda y razonamiento dentro de un presupuesto de cómputo reducido.

La relevancia del modelo radica en su estrategia de entrenamiento: una destilación on-policy (OPD) desde Nanbeige4.3-33B intercalada entre el ajuste supervisado (SFT) y el aprendizaje por refuerzo (RL), que combina alineación densa a nivel de token mediante KL inversa con ponderación de respuestas por recompensa. El autor afirma que supera a todas las referencias de 4B o menos en 41 benchmarks y que lidera de forma global frente a modelos de 9B y 15B, además de ofrecer un modo sin razonamiento (`enable_thinking=False`) para interacción de baja latencia. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucles), modelo base Nanbeige4.2-3B |
| Parametros totales | 4.169.800.704 (según metadatos del Hub); 3B no de embedding según la model card |
| Parametros activos | no disponible (no es un modelo MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se detallan en la información proporcionada) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, con `custom_code`) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Looped Transformer, es decir, un transformer en el que determinados bloques se aplican de forma iterativa, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Según la model card, cuenta con 3B de parámetros no de embedding y parte del modelo Nanbeige4.2-3B como base. No se especifican en la información disponible el número de capas, la dimensión oculta, el número de cabezas de atención ni la longitud de contexto soportada.

El entrenamiento incorpora una etapa de destilación on-policy (OPD) desde Nanbeige4.3-33B situada entre el SFT y el RL. Esta etapa consta de dos componentes: (1) curación de datos consciente de capacidades, que trocea trayectorias multiturno en los límites de turno del asistente, mezcla formatos de contexto con y sin razonamiento (Hybrid-Thinking Mixing) y sobremuestrea casos de recuperación de errores (fallos de herramientas y bucles de repetición) junto con turnos estructurales críticos (planificación, resumen y finalización), filtrando después con un juez para retener historiales donde el profesor destaca y el estudiante falla; y (2) un objetivo OPD ponderado por recompensa que combina ventajas densas de KL inversa a nivel de token respecto al profesor congelado de 33B con pesos de respuesta normalizados por lote obtenidos de una evaluación por pares frente a la referencia cacheada del profesor. No se detallan en la información disponible el volumen de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento y resolución de problemas, con un modo de razonamiento activable o desactivable (`enable_thinking`).
- Programación y tareas de ingeniería de software, incluyendo tareas de horizonte largo como DeepSWE y Terminal-Bench 4.1 según la model card.
- Uso de herramientas y llamadas a funciones (tool use), con recuperación ante errores de herramientas y bucles de repetición.
- Comportamiento agéntico multiturno y generalización entre distintos arneses de agente (CodeBuddy Code, DeepSeek Harness y Claude Code según la model card).
- Investigación profunda (deep research) y trabajo de oficina profesional, evaluados en benchmarks como OfficeQA-Pro v2.
- Modo sin razonamiento (`enable_thinking=False`) orientado a interacción local de baja latencia.
- Capacidades multimodales (visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistente de programación en local: el modelo puede integrarse en un arnés de agente tipo Claude Code o CodeBuddy Code para resolver tareas de edición de código y ejecución de comandos en terminal, aprovechando su entrenamiento específico en trayectorias agénticas y su capacidad de recuperarse de errores de herramientas.
- Automatización de tareas de oficina profesional: generación y revisión de documentos, hojas de cálculo y flujos administrativos, un dominio evaluado explícitamente en OfficeQA-Pro v2 y en el conjunto de 19 benchmarks de trabajo profesional y deep research mencionado en la model card.
- Investigación profunda asistida: el modelo puede encadenar búsquedas, lectura de fuentes y síntesis de conclusiones en tareas de múltiples pasos, gracias a su entrenamiento en trayectorias de horizonte largo destiladas de un profesor de 33B.
- Atención al cliente y conversación multiturno: su formato conversacional y su soporte de modo sin razonamiento permiten respuestas rápidas en inglés y chino; la longitud de contexto no está disponible, por lo que habría que validarla antes de desplegar conversaciones muy largas.
- Agentes de automatización con llamadas a herramientas: integración en pipelines donde el modelo decide qué función invocar, interpreta el resultado y corrige errores, con especial énfasis en la recuperación de fallos de herramientas según la curación de datos descrita.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 3B no de embedding, es candidato para inferencia en GPU de consumo o en CPU con cuantización, aunque los formatos de cuantización concretos no están documentados en la información disponible.
- Evaluación comparativa de arneses de agente: por su generalización declarada entre CodeBuddy Code, DeepSeek Harness y Claude Code, puede usarse como modelo de referencia para probar la portabilidad de un arnés agéntico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona de forma cualitativa que el modelo supera a todas las referencias de 4B o menos en 41 benchmarks y que lidera globalmente frente a modelos de 9B y 15B, así como que ocupa el primer puesto en todas las combinaciones benchmark-arnés evaluadas (CodeBuddy Code, DeepSeek Harness y Claude Code) y que su modo sin razonamiento supera en promedio a referencias de 4B o menos con razonamiento activado en 19 benchmarks. Sin embargo, la información proporcionada no incluye las tablas numéricas con los valores concretos, por lo que no se presentan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, un modelo de aproximadamente 4,17B de parámetros en fp16 requiere del orden de 8-9 GB solo para pesos, más memoria para el contexto y las cachés KV; en cuantización de 8 bits rondaría los 4-5 GB y en 4 bits los 2-3 GB. Estos cálculos son estimaciones generales, no datos publicados para este modelo.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabe en GPU de consumo: previsiblemente sí en tarjetas con 8 GB o más en cuantización, y en tarjetas de 16-24 GB en precisión completa, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: la librería declarada es `transformers` con `custom_code`, lo que implica que la arquitectura Looped Transformer requiere cargar código personalizado del repositorio. No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B | 4,17B totales (3B no de embedding) | no disponible | Supera a referencias ≤4B en 41 benchmarks según el autor; sin cifras publicadas en la información disponible | Apache 2.0 | Hugging Face (`xebecedeX/Nanbeige4.3-3B`) |
| Nanbeige4.2-3B | no disponible | no disponible | Modelo base del que deriva | no disponible | Hugging Face (`Nanbeige/Nanbeige4.2-3B`) |
| Nanbeige4.3-33B | 33B (según el nombre) | no disponible | Profesor en la destilación OPD | no disponible | Hugging Face (`Nanbeige/Nanbeige4.3-33B`) |

No se dispone en la información proporcionada de datos numéricos de modelos de terceros de la misma categoría para una comparación cuantitativa.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte para castellano ni otros idiomas, por lo que su uso en español requeriría validación previa.
- La longitud de contexto no está documentada en la información disponible, lo que impide garantizar el comportamiento en conversaciones o documentos largos.
- Riesgo de alucinación: no se documenta en la model card; como en cualquier modelo de 3B, cabe esperar errores factuales y requiere verificación en producción.
- Sesgos conocidos: no disponibles en la información proporcionada.
- La arquitectura requiere `custom_code` en `transformers`, lo que puede limitar la compatibilidad con motores de inferencia estándar y complicar el despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 15 de diciembre de 2026, lo que indica que se trata de una publicación muy reciente y sin validación comunitaria.
- El identificador del repositorio (`xebecedeX/Nanbeige4.3-3B`) no coincide con la organización oficial Nanbeige referenciada en la model card (`Nanbeige/Nanbeige4.3-3B`), por lo que conviene verificar la procedencia antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Nanbeige4.2-3B conviene revisar también las condiciones del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/xebecedeX/Nanbeige4.3-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.2-3B
- Modelo profesor: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Organización Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organización Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Informe técnico (PDF): https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Twitter: https://x.com/nanbeige
- Discord: https://discord.gg/H6pNjbt8Ad
