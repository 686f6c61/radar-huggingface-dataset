# richardyoung/Qwen2.5-7B-Instruct-MPOA-heretic-MLX-4bit

## Resumen

Este modelo es una cuantización a 4 bits en formato MLX de `richardyoung/Qwen2.5-7B-Instruct-MPOA-heretic`, una variante "abliterated" (también etiquetada como *uncensored* o *decensored*) del conocido Qwen2.5-7B-Instruct de Alibaba. El autor, richardyoung, publica una versión optimizada para ejecutarse en hardware Apple Silicon mediante el framework MLX, manteniendo la licencia Apache 2.0 del modelo original. El interés principal reside en que combina la eficiencia del ecosistema MLX con una variante del modelo que ha eliminado (o atenuado) los mecanismos de rechazo de contenido.

Con 7.615.616.512 parámetros totales (aproximadamente 7,6 mil millones) y un repositorio de 4,3 GB, esta cuantización 4-bit está pensada para inferencia local en Macs con memoria unificada. El modelo hereda la arquitectura transformer decoder-only de Qwen2.5, con una ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5, aunque no se confirma en esta ficha). Es relevante para investigadores que necesitan evaluar comportamiento sin restricciones de alineación en entornos locales, y para desarrolladores que quieren probar modelos de 7B en portátiles Apple sin GPU dedicada.

La ficha se basa únicamente en los metadatos disponibles en Hugging Face; no se ha publicado información detallada sobre el proceso de abliteration ni sobre el dataset de entrenamiento específico de esta variante. El acceso es restringido (gated), por lo que es necesario aceptar condiciones en la plataforma antes de descargar los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 7.615.616.512 (~7,6 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en esta ficha (la familia Qwen2.5 soporta 32.768 tokens nativos, extensible a 131.072) |
| Tipos de cuantizacion | 4-bit (MLX); el modelo base admite otras cuantizaciones no especificadas |
| Idiomas soportados | No disponibles (Qwen2.5 base es multilingüe: inglés, chino y otros) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atención por ventanas deslizantes (sliding window attention) en algunas capas, RMSNorm, activación SwiGLU, embeddings rotatorios (RoPE) y sesgos QKV. El modelo base Qwen2.5-7B-Instruct fue entrenado por Alibaba con un corpus de aproximadamente 18 billones de tokens, seguido de fases de ajuste supervisado y optimización por preferencias humanas (RLHF/DPO). Sobre esa base, el autor aplicó una técnica de *abliteration* (eliminación de direcciones de rechazo en el espacio de activaciones) para producir la variante "heretic", que reduce la tendencia a rechazar peticiones.

La versión aquí descrita es una cuantización 4-bit realizada con MLX, el framework de Apple para aprendizaje automático en silicio unificado. Esta cuantización reduce el peso del modelo de ~15 GB (FP16) a 4,3 GB, permitiendo su ejecución en equipos con 8-16 GB de memoria unificada. No se dispone de información sobre el proceso exacto de cuantización (grupo de tamaño, calibración) ni sobre si se aplicaron técnicas adicionales como decodificación especulativa. Tampoco se detalla la composición del dataset usado para el ajuste de la variante heretic.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-7B-Instruct.
- Razonamiento, matemáticas y generación de código (el modelo base muestra buen rendimiento en HumanEval y GSM8K, aunque no se aportan cifras para esta variante).
- Soporte de *tool calling* y *function calling* (característica del Qwen2.5-Instruct original, presumiblemente preservada).
- Capacidad de seguir instrucciones complejas y mantener coherencia en contextos largos (hasta 32K tokens en el modelo base).
- Multilingüismo: el modelo base soporta inglés, chino y otros idiomas; no se confirma en esta ficha qué idiomas se mantienen tras la abliteration.
- Comportamiento menos restrictivo: la variante "heretic" reduce los rechazos ante peticiones que el modelo original declinaría, lo que puede ser útil para investigación sobre alineación y seguridad.
- No se mencionan capacidades de visión, audio ni *thinking mode* explícito.

## Casos de uso

- **Investigación sobre alineación y seguridad**: evaluar cómo la abliteration afecta la tasa de rechazos y la calidad de las respuestas en comparación con el Qwen2.5-7B-Instruct original. Adecuado porque elimina parcialmente los sesgos de rechazo, permitiendo estudiar el comportamiento del modelo en dominios sensibles.
- **Generación de contenido creativo sin filtros**: escritura de ficción, guiones o diálogos que requieran explorar temas controvertidos sin que el modelo se niegue a responder. La ventana de contexto de 32K permite mantener coherencia en textos largos.
- **Prototipado rápido en Mac**: desarrollo de aplicaciones de chat o asistentes locales usando MLX en Apple Silicon, gracias al tamaño reducido (4,3 GB) y a la integración con el ecosistema MLX.
- **Análisis de textos técnicos y científicos**: resumen y extracción de información de documentos extensos (hasta 32K tokens) en un portátil, sin necesidad de GPU dedicada.
- **Generación de código en entornos locales**: asistente de programación que aprovecha las capacidades de Qwen2.5 en código, ejecutándose en un Mac con 16 GB de RAM unificada.
- **Educación e investigación lingüística**: experimentación con modelos multilingües en entornos controlados, comparando respuestas con y sin abliteration para estudiar sesgos.
- **Pruebas de robustez y *red teaming***: generar respuestas a *prompts* adversarios para evaluar sistemas de moderación o filtros de seguridad en pipelines de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se aportan cifras de MMLU, HumanEval, GSM8K ni de evaluaciones de seguridad para esta variante cuantizada. El modelo base Qwen2.5-7B-Instruct reporta aproximadamente 74,2 en MMLU, 84,8 en HumanEval y 91,6 en GSM8K (datos públicos del modelo original), pero no se confirma que la abliteration y la cuantización 4-bit preserven estos valores.

## Requisitos de hardware

- **VRAM/memoria unificada estimada**: ~4,3 GB para los pesos en 4-bit, más overhead de contexto y activaciones; se recomiendan al menos 8 GB de memoria unificada para contexto corto y 16 GB para contexto largo.
- **GPU recomendadas**: Apple Silicon (M1, M2, M3, M4) con MLX; no está pensado para GPUs NVIDIA/AMD en su formato actual, aunque podría convertirse a GGUF para su uso con llama.cpp.
- **¿Cabe en consumer GPU?**: sí, en cualquier Mac con 8 GB o más de memoria unificada; en GPUs dedicadas requeriría conversión de formato.
- **Opciones de despliegue**: MLX (mlx-lm), potencialmente convertible a GGUF para llama.cpp/Ollama, pero no se proporcionan conversiones oficiales.
- **Latencia y throughput**: no disponibles; dependerán del chip Apple concreto (M1 vs M4 Max) y de la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/Qwen2.5-7B-Instruct-MPOA-heretic-MLX-4bit | ~7,6 B | No disponible (base: 32K) | Apache 2.0 | MLX 4-bit | Variante abliterated, acceso restringido |
| Qwen/Qwen2.5-7B-Instruct | ~7,6 B | 32K (ext. 131K) | Apache 2.0 | safetensors, GGUF | Modelo original alineado, benchmarks públicos |
| mlx-community/Qwen2.5-7B-Instruct-4bit | ~7,6 B | 32K | Apache 2.0 | MLX 4-bit | Cuantización oficial en MLX, sin abliteration |
| NousResearch/Hermes-2-Pro-Mistral-7B | ~7,2 B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa con menos rechazos, pero no abliterated |

No se dispone de datos de rendimiento comparativo para la variante heretic; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- **Sesgos y contenido dañino**: la abliteration elimina parte de los mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido ofensivo, ilegal o peligroso. No se recomienda su uso en aplicaciones de cara al público sin filtros adicionales.
- **Riesgo de alucinación**: inherente a los modelos de 7B; la cuantización 4-bit puede incrementar ligeramente la degradación en tareas de razonamiento complejo.
- **Limitaciones de contexto e idioma**: no se confirma la longitud de contexto efectiva tras la cuantización; el multilingüismo puede verse afectado por la abliteration.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el acceso es restringido (gated) y el usuario debe aceptar las condiciones de Hugging Face. El uso de una variante abliterated puede contravenir políticas de plataformas o normativas locales.
- **Caveat para producción**: la falta de benchmarks y de documentación sobre el proceso de abliteration hace arriesgado su despliegue en entornos críticos sin una evaluación exhaustiva previa.
- **Compatibilidad**: al estar en formato MLX, no es directamente utilizable en ecosistemas NVIDIA o en servidores Linux sin GPU Apple; requiere conversión para otros frameworks.

## Enlaces

- [Hugging Face: richardyoung/Qwen2.5-7B-Instruct-MPOA-heretic-MLX-4bit](https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-MPOA-heretic-MLX-4bit)
- [Modelo base: richardyoung/Qwen2.5-7B-Instruct-MPOA-heretic](https://huggingface.co/richardyoung/Qwen2.5-7B-Instruct-MPOA-heretic)
- [Qwen2.5-7B-Instruct original](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct)
- [Paper de referencia citado en los tags (arXiv:2611.17846)](https://arxiv.org/abs/2611.17846) — no verificado en la información disponible
- [MLX framework](https://github.com/ml-explore/mlx)
- [mlx-lm](https://github.com/ml-explore/mlx-examples/tree/main/llms)
