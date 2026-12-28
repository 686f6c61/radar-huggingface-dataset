# turkishai/GLM-5-FP8

## Resumen

GLM-5-FP8 es la versión cuantizada en FP8 de GLM-5, un modelo de lenguaje de gran escala desarrollado por zai-org (Z.ai) que se distribuye bajo licencia MIT. Esta ficha corresponde a la réplica publicada por turkishai en Hugging Face, que conserva los pesos originales del modelo y los acompaña de material divulgativo en turco. GLM-5 está orientado a ingeniería de sistemas complejos y tareas agénticas de horizonte largo, y sucedió a la familia GLM-4.x ampliando drásticamente tanto el número de parámetros como los datos de preentrenamiento.

El modelo emplea una arquitectura MoE (mixture of experts) con DeepSeek Sparse Attention (DSA), una variante de atención dispersa que reduce el coste de despliegue en contextos largos. Según la model card, GLM-5 escala desde los 355B parámetros (32B activos) de GLM-4.5 hasta los 744B parámetros (40B activos), y los datos de preentrenamiento crecen de 23T a 28,5T tokens. El peso total en el Hub es de 753,9 mil millones de parámetros (753.864.139.008), coherente con el tamaño aproximado del checkpoint.

La relevancia de esta publicación es doble: por un lado, la versión FP8 busca abaratar la inferencia de un modelo de casi 3/4 de billón de parámetros; por otro, el repositorio es una copia comunitaria que documenta un caso de uso concreto de evaluación de código (tareas de filtrado de grabaciones por duración). La model card original incluye comparativas frente a DeepSeek-V3.2, Kimi K2.5, Claude Opus 4.5, Gemini 3 Pro y GPT-5.2 en benchmarks de razonamiento, matemáticas, código y agentes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con DeepSeek Sparse Attention (DSA) |
| Parámetros totales | 753.864.139.008 (≈744B según la model card) |
| Parámetros activos | 40B (según la model card) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | FP8 |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 756,2 GB |
| Librería | transformers |
| Pipeline | text-generation |
| Compatibilidad | endpoints_compatible |

## Arquitectura y entrenamiento

GLM-5 es un modelo transformer de tipo MoE (mixture of experts) con 744B parámetros totales y 40B activos por token, según la model card original. La innovación técnica destacable es la integración de DeepSeek Sparse Attention (DSA), que reduce el coste de despliegue preservando la capacidad de contexto largo. El salto respecto a GLM-4.5 (355B totales, 32B activos) es casi el doble de parámetros totales y un 25% más de parámetros activos.

El preentrenamiento se realizó sobre 28,5T tokens (frente a 23T en GLM-4.5). En la fase de post-entrenamiento, el equipo de zai-org introdujo `slime`, una infraestructura de RL asíncrona diseñada para mejorar el throughput y la eficiencia del entrenamiento por refuerzo a escala. La model card indica que GLM-5 se sitúa como "best-in-class" entre los modelos de código abierto en razonamiento, código y tareas agénticas, acercándose a los modelos frontera. No se especifica en la información disponible la composición exacta del dataset ni el uso de RLHF o DPO concretos; sí se menciona RL de forma genérica.

## Capacidades

- Generación de texto y razonamiento complejo, orientado a ingeniería de sistemas y tareas agénticas de horizonte largo.
- Programación y resolución de tareas de código, con evaluación documentada en SWE-bench Verified y tareas de filtrado condicional (ver ejemplo en la model card turca).
- Razonamiento matemático, con resultados en AIME 2026 I, HMMT y IMOAnswerBench.
- Uso de herramientas (tool calling): la model card reporta una evaluación "with Tools" (HLE w/ Tools) que implica soporte de herramientas.
- Capacidades agénticas y razonamiento multi-paso, dado el enfoque declarado en tareas agénticas de horizonte largo.
- Multilingüismo limitado a inglés y chino según los tags del Hub.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito en la información disponible.

## Casos de uso

- **Evaluación de código y tareas de filtrado condicional**: el ejemplo de la model card turca muestra el modelo generando una función Python que decide si una grabación entra en un archivo según una condición de duración (≥10 s). Es un caso adecuado para validar razonamiento sobre casos límite (9, 10 y 11 segundos) y comprobar regresiones al cambiar la condición.
- **Generación de código en producción**: SWE-bench Verified indica capacidad de resolver issues reales de repositorios, por lo que puede integrarse en pipelines de CI/CD para reparar fallos y proponer parches.
- **Agentes de ingeniería de software multi-paso**: el enfoque declarado en tareas agénticas de horizonte largo lo hace adecuado para agentes que planifican, editan ficheros y ejecutan pruebas sobre repositorios grandes.
- **Asistentes de razonamiento matemático**: con resultados destacados en AIME, HMMT y IMOAnswerBench, puede usarse como tutor o resolvedor de problemas matemáticos avanzados en inglés y chino.
- **Automatización de búsqueda y recuperación con herramientas**: el modo "with Tools" reportado en HLE sugiere uso en agentes que combinan búsqueda web, cálculo y bases de datos para tareas abiertas.
- **Evaluación comparativa de modelos abiertos**: por su licencia MIT y su escala, es candidato para estudios comparativos frente a DeepSeek-V3.2, Kimi K2.5 y modelos propietarios.
- **Despliegue interno con cuantización FP8**: la versión cuantizada permite servir el modelo en infraestructura propia cuando el peso en BF16 sería prohibitivo, a costa de una pequeña pérdida de precisión no cuantificada en la información disponible.

## Benchmarks y rendimiento

| Benchmark | GLM-5 | GLM-4.7 | DeepSeek-V3.2 | Kimi K2.5 | Claude Opus 4.5 | Gemini 3 Pro | GPT-5.2 (xhigh) |
|---|---|---|---|---|---|---|---|
| HLE | 30,5 | 24,8 | 25,1 | 31,5 | 28,4 | 37,2 | 35,4 |
| HLE (w/ Tools) | 50,4 | 42,8 | 40,8 | 51,8 | 43,4* | 45,8* | 45,5* |
| AIME 2026 I | 92,7 | 92,9 | 92,7 | 92,5 | 93,3 | 90,6 | - |
| HMMT Nov. 2025 | 96,9 | 93,5 | 90,2 | 91,1 | 91,7 | 93,0 | 97,1 |
| IMOAnswerBench | 82,5 | 82,0 | 78,3 | 81,8 | 78,5 | 83,3 | 86,3 |
| GPQA-Diamond | 86,0 | 85,7 | 82,4 | 87,6 | 87,0 | 91,9 | 92,4 |
| SWE-bench Verified | 7... (dato truncado en la fuente) | - | - | - | - | - | - |

Los asteriscos en las filas de HLE (w/ Tools) indican notas al pie no disponibles en la información proporcionada. El dato de SWE-bench Verified aparece truncado en la fuente ("7") y no se puede completar.

## Requisitos de hardware

- El repositorio ocupa 756,2 GB, lo que da una estimación inferior de almacenamiento para los pesos FP8; la VRAM necesaria para inferencia es al menos el tamaño de los pesos más las cachés de atención y activaciones, no cuantificadas en la información disponible.
- Para un modelo de 744B totales con 40B activos, la inferencia en FP8 exige nodos multi-GPU de alta capacidad; se recomienda A100 80GB, H100 80GB o H200 en configuraciones multi-GPU. No se especifica el número exacto de GPUs.
- No es viable en GPUs de consumo (RTX 4090, RTX 3090) en FP8 por el tamaño del checkpoint, aunque un offload a disco/NVMe podría permitir ejecuciones muy lentas.
- Opciones de despliegue: transformers (librería declarada), y presumiblemente vLLM, TGI y llama.cpp, aunque la información proporcionada no confirma compatibilidades específicas. La model card menciona `endpoints_compatible` como tag.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Rendimiento destacado |
|---|---|---|---|---|
| GLM-5-FP8 | ∼744B / 40B | No disponible | MIT | HLE 30,5; GPQA-Diamond 86,0; HMMT 96,9 |
| GLM-4.7 | 355B / 32B (según model card) | No disponible | No disponible en la información | HLE 24,8; GPQA-Diamond 85,7 |
| DeepSeek-V3.2 | No disponible | No disponible | No disponible | HLE 25,1; GPQA-Diamond 82,4 |
| Kimi K2.5 | No disponible | No disponible | No disponible | HLE 31,5; GPQA-Diamond 87,6 |

La comparativa se limita a los modelos citados en la tabla de benchmarks de la model card. No se dispone de datos de parámetros ni contexto de DeepSeek-V3.2 ni de Kimi K2.5 en la información proporcionada.

## Limitaciones y advertencias

- La licencia MIT permite uso comercial, modificación y redistribución, pero se recomienda citar el trabajo original de zai-org al usar esta copia (la model card indica explícitamente: "Atıf için özgün çalışmayı kullanın").
- Esta es una copia comunitaria (turkishai) con material en turco; el autor de los pesos es zai-org, y parte del contenido del repositorio está en un idioma distinto de los idiomas declarados del modelo (en, zh).
- Riesgo de alucinación no cuantificado en la información disponible; como todo modelo de lenguaje de gran escala, debe verificarse en aplicaciones de producción.
- Sesgos conocidos no documentados en la información proporcionada.
- Contexto máximo no especificado en la información disponible; aunque DSA está pensado para contexto largo, el límite concreto no aparece en la model card citada.
- Capacidades multilingües limitadas a inglés y chino; el ejemplo en turco de la model card es material divulgativo del autor de la copia, no evidencia de soporte del idioma.
- La cuantización FP8 puede degradar el rendimiento respecto a la versión original en BF16; la magnitud de la degradación no está documentada en la información disponible.
- No se especifica si la copia ha sido validada por el equipo original; la versión de referencia se cita como zai-org/GLM-5-FP8.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turkishai/GLM-5-FP8
- Repositorio original: https://huggingface.co/zai-org/GLM-5-FP8
- Versión de referencia de los pesos: https://huggingface.co/zai-org/GLM-5-FP8/tree/4f96cc5eec29dcee5d6ded54f7ffe889438f9516
- Paper (arXiv): https://arxiv.org/abs/2602.15763
- Paper (Hugging Face Papers): https://huggingface.co/papers/2602.15763
- Repositorio GitHub: https://github.com/zai-org/GLM-5
- Infraestructura RL `slime`: https://github.com/THUDM/slime
- Plataforma API Z.ai: https://docs.z.ai/guides/llm/glm-5
- Chat GLM-5: https://chat.z.ai
- Discord: https://discord.gg/QR7SARHRxK
- WeChat: https://raw.githubusercontent.com/zai-org/GLM-5/refs/heads/main/resources/wechat.png
- Dataset de ejemplo: https://huggingface.co/datasets/zonay/turkish-code-tasks
- Tarjeta de ejemplo (turco): https://turkishai-blog.static.hf.space/kartlar/glm-5-fp8.html
- Post relacionado (turco): https://turkishai-blog.static.hf.space/posts/turkce-test-secimi.html
- Otras referencias: https://turkishai-blog.static.hf.space/modeller.html
- Licencia MIT: https://opensource.org/license/mit
