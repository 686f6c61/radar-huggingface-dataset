# nokkela-ai/GLM-5.4

## Resumen
GLM-5.4 es el primer modelo insignia de Z.ai (zai-org) construido sobre la arquitectura Loop Transformer, una variante en la que el modelo reutiliza bloques de atención y FFN en varios ciclos en lugar de apilar capas únicamente en profundidad. El modelo declara alcanzar niveles de inteligencia comparables a modelos de entre 2 y 3 billones de parámetros con 753.985.860.610 parámetros residentes en pesos, lo que reduce drásticamente la huella de memoria frente a sus alternativas de escala equivalente. La versión aquí analizada es un fork independiente publicado por nokkela-ai con pesos en formato `mxfp8` (MXFP8) y soporte directo para `transformers` bajo la arquitectura `glm_loop`.

El objetivo declarado del modelo es la "programación generalizada" (Generalized Coding): usar el código como sustrato para resolver tareas que exceden la generación de código en sí, incluyendo razonamiento agéntico y flujos de varios pasos. Es relevante ahora porque las arquitecturas con cómputo iterativo (loop) empiezan a ofrecer calidad de modelos de frontera con un presupuesto de parámetros mucho menor, cambiando las cuentas de coste de despliegue en producción. El modelo soporta inglés y chino, pipeline `text-generation`, y dispone de recetas oficiales para SGLang, vLLM, TokenSpeed y Transformers.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (`glm_loop`) |
| Parametros totales | 753.985.860.610 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (los pesos del repo están en `mxfp8`); no se documentan otros formatos en la información disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | other (licencia personalizada; consultar términos en el repo original) |
| Formato de pesos | safetensors (con cuantización MXFP8), librería `transformers` |

## Arquitectura y entrenamiento
GLM-5.4 emplea una arquitectura Loop Transformer, en la que una serie de bloques se ejecuta de forma iterativa (loop) antes de producir la salida final, en lugar de un stack puramente secuencial de capas. El identificador de arquitectura en Transformers es `glm_loop` y la model card enlaza la documentación específica `glm_loop.md` del repositorio de Transformers. Con 753.985.860.610 parámetros, el modelo se posiciona como una alternativa de un solo dígito de billones de parámetros frente a modelos de 2T–3T, según la afirmación del autor sobre su nivel de capacidad. El technical report asociado se titula "GLM-5: from Vibe Coding to Agentic Engineering" (arXiv:2602.15763).

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas concretas de alineación como RLHF, DPO o RL con recompensa verificable. Tampoco se detallan innovaciones específicas como decodificación especulativa, atención lineal o mecanismos de atención alternativa. Este fork, publicado por nokkela-ai, conserva el modelo base `zai-org/GLM-5.4` y añade un banner de fork y metadatos de región (`region:eu`), sin cambios arquitectónicos documentados.

## Capacidades
- Generación de texto y conversación multi-turno en inglés y chino.
- Programación: generación, razonamiento sobre código y uso de código como base para resolver tareas más amplias ("Generalized Coding").
- Razonamiento agéntico y flujos de varios pasos orientados a ingeniería agéntica (según el título del technical report).
- Se infiere soporte de tool calling y function calling por su posicionamiento como modelo agéntico y `endpoints_compatible`, aunque no se detalla explícitamente en la información disponible.
- Capacidades multilingües limitadas a en y zh.
- Capacidad de "thinking" (modo de razonamiento prolongado): no se detalla en la información disponible si emplea etiquetas think explícitas.

## Casos de uso
- Generación y refactorización de código en producción: el modelo está orientado a "Generalized Coding", lo que lo hace adecuado para pipelines de análisis estático, generación de parches y revisión automatizada de cambios.
- Ingeniería agéntica: su designación como modelo de razonamiento agéntico permite encadenar pasos de planificación, ejecución y verificación en tareas de desarrollo asistido.
- Asistentes de programación en IDE: con soporte en transformers y pesos MXFP8, puede servirse desde infraestructura propia con vLLM o SGLang para asistencia en tiempo real.
- Codificación competitiva y resolución de problemas algorítmicos: el objetivo de "programación generalizada" encaja con tareas de razonamiento y síntesis de código.
- Traducción técnica bidireccional inglés-chino en contextos de documentación de software.
- Despliegue soberano en la UE: el tag `region:eu` del fork y su naturaleza open-weights permiten ejecución en entornos con requisitos de residencia de datos.
- Evaluación interna de arquitecturas loop: investigadores pueden usar el modelo como referencia para estudiar el impacto del cómputo iterativo frente a modelos densos de mayor tamaño.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 753.985.860.610 parámetros en MXFP8 (aproximadamente 8 bits por parámetro), el modelo requiere del orden de 750 GB de memoria para los pesos, además de KV cache y overhead. Repo total de 780,3 GB.
- GPU recomendadas: configuraciones multi-GPU de clase H100/H200/B200 (o nodos con varias GPUs de 80–192 GB); no cabe en una única GPU estándar.
- GPU de consumo (RTX 4090, 24 GB): no cabe, ni siquiera con cuantización agresiva hasta 4 bits (que seguiría requiriendo ~380 GB).
- Opciones de despliegue: SGLang (cookbook oficial), vLLM (recipes oficiales), TokenSpeed (recetas oficiales) y Transformers (`model_doc/glm_loop`). No se documenta soporte GGUF/llama.cpp ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4 (nokkela-ai, fork) | 753,98 B | no disponible | no disponible | other | Hugging Face |
| GLM-5.4 (zai-org, oficial) | 753,98 B | no disponible | no disponible | other | Hugging Face |
| Modelos de escala 2T–3T declarados como comparables por el autor | 2T–3T | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos concretos de la misma categoría (Loop Transformer de código abierto) con los que realizar una comparativa numérica fiable.

## Limitaciones y advertencias
- La licencia es "other": es obligatorio revisar los términos concretos del repositorio original antes de cualquier uso comercial.
- Idiomas limitados a inglés y chino; el rendimiento en castellano u otros idiomas no está garantizado ni documentado.
- No se han publicado benchmarks verificables en la información disponible, por lo que las afirmaciones de "nivel comparable a 2T–3T" proceden del autor y no están validadas de forma independiente en esta ficha.
- Riesgo de alucinación no cuantificado; como modelo de código y razonamiento, debe validarse su salida en pipelines críticos.
- Este repositorio es un fork de terceros (nokkela-ai) con metadatos autodeclarados (`region:eu`, `endpoints_compatible`); se recomienda contrastar con el repositorio oficial `zai-org/GLM-5.4` para producción.
- Los pesos en MXFP8 pueden requerir kernels y versiones de framework específicos; la portabilidad a hardware no amparado por MXFP8 no está documentada.
- No se documentan sesgos conocidos en la información disponible.
- Requisitos de hardware muy elevados (≈750 GB de pesos); no apto para despliegue en una sola GPU ni en hardware de consumo.

## Enlaces
- Fork analizado: https://huggingface.co/nokkela-ai/GLM-5.4
- Modelo base oficial: https://huggingface.co/zai-org/GLM-5.4
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Technical report (arXiv): https://arxiv.org/abs/2602.15763
- Documentación API Z.ai: https://docs.z.ai/guides/llm/GLM-5.4
- Cookbook SGLang: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Recipes vLLM: https://recipes.vllm.ai/zai-org/GLM-5.4
- TokenSpeed recipes: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentación transformers `glm_loop`: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
