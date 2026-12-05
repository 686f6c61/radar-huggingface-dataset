# nimobi-labs/Orbit-4B-Concise-GGUF

## Resumen

Orbit-4B-Concise es un modelo de lenguaje de 4.022 millones de parámetros desarrollado por Nimobi Labs, distribuido en formato GGUF y orientado a razonamiento y conversación con un modo de pensamiento deliberadamente compacto. El modelo se construye mediante la fusión SLERP de dos modelos de la familia Qwen3-4B de Alibaba: `Qwen/Qwen3-4B-Instruct-2507` y `Qwen/Qwen3-4B-Thinking-2507`, seguida de un ajuste fino con LoRA para reducir la longitud del razonamiento interno a unos 30-50 tokens en lugar de los 500 o más habituales en modelos con modo thinking.

La propuesta de valor es concreta: mantener la capacidad de razonamiento de un modelo Thinking de 4B pero con una latencia de generación muy inferior, algo relevante para despliegues locales y entornos con restricciones de cómputo. La cuantización publicada es Q4_K_M con un tamaño de 2,50 GB, lo que lo hace ejecutable en GPUs de consumo y en CPU mediante llama.cpp u Ollama.

La licencia es Apache 2.0, heredada de los modelos base Qwen3, lo que permite uso comercial sin restricciones adicionales conocidas. El repositorio no incluye información sobre idiomas soportados más allá de lo que hereda de Qwen3, ni datos de benchmarks propios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B, fusión SLERP + LoRA) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama.cpp usa `-c 4096`) |
| Tipos de cuantización | Q4_K_M (única publicada en el repo, 2,50 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de dos checkpoints de Qwen3-4B: la variante Instruct-2507, optimizada para conversación directa sin modo thinking, y la variante Thinking-2507, que incorpora razonamiento extendido con etiquetas think. Ambas se combinan mediante SLERP (spherical linear interpolation), una técnica de fusión de pesos que interpola esféricamente los tensores de los dos modelos para preservar mejor la geometría del espacio de parámetros que una media lineal.

Sobre el modelo fusionado se aplica un ajuste fino con LoRA orientado a comprimir el razonamiento: el objetivo declarado es que el bloque de pensamiento ocupe aproximadamente 30-50 tokens en lugar de 500 o más. No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se empleó RLHF o DPO. Tampoco se detalla la configuración del merge (ratio de interpolación) ni los hiperparámetros del LoRA.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de la variante Instruct de Qwen3-4B.
- Razonamiento con modo thinking compacto: emite etiquetas think con bloques de 30-50 tokens antes de la respuesta final.
- Razonamiento matemático y lógico de nivel medio, limitado por el tamaño de 4B parámetros.
- Generación de código, con las capacidades del modelo base Qwen3-4B.
- Soporte de tool calling y function calling: no confirmado explícitamente en la model card, aunque probablemente heredado del modelo base Instruct.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Sin soporte de visión ni audio según la información disponible.

## Casos de uso

- Asistentes locales de bajo consumo: el modelo cabe en 2,50 GB en Q4_K_M, por lo que puede ejecutarse en portátiles con GPU integrada o CPU mediante Ollama, sirviendo como asistente personal sin dependencia de la nube.
- Razonamiento con latencia baja: al limitar el bloque de pensamiento a 30-50 tokens, es adecuado para aplicaciones interactivas donde un modelo Thinking estándar introduciría varios segundos de espera adicionales por consulta.
- Clasificación y extracción de información: tareas de etiquetado, resumen y extracción estructurada donde el razonamiento extendido no aporta y prima el throughput.
- Prototipado rápido de agentes: con llama.cpp u Ollama se puede levantar un endpoint compatible con la API de OpenAI (`endpoints_compatible`) para probar flujos de agente sin infraestructura dedicada.
- Generación de código en entornos con recursos limitados: autocompletado y explicación de fragmentos en IDE o scripts de CI, aprovechando la base Qwen3-4B.
- Educación y tutoría: respuestas razonadas pero breves, útiles en aplicaciones de explicación paso a paso donde el razonamiento excesivo abruma al usuario.
- Filtrado y moderación de contenido: clasificación de textos con justificación corta, apropiado por su bajo coste por inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 3 GB para el modelo Q4_K_M (2,50 GB de pesos más overhead de contexto y KV cache); con contexto de 4096 tokens el consumo adicional de KV cache es reducido.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM (RTX 3050, GTX 1660, RTX 4060, etc.). En GPUs de 8 GB o más se puede ampliar el contexto o usar cuantizaciones mayores si se publican.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs discretas modernas y en muchas integradas con memoria unificada.
- Opciones de despliegue: Ollama (`ollama run hf.co/nimobi-labs/Orbit-4B-Concise-GGUF:Q4_K_M`), llama.cpp (`llama-cli`), y cualquier runtime compatible con GGUF. El tag `endpoints_compatible` sugiere compatibilidad con endpoints estilo OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada. La reducción del bloque think a 30-50 tokens debería traducirse en una mejora significativa de latencia percibida frente a un Thinking estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Orbit-4B-Concise (este) | 4,02B | no disponible | GGUF, Apache 2.0 | Merge SLERP + LoRA, thinking compacto |
| Qwen3-4B-Instruct-2507 | 4,02B | no disponible | safetensors/GGUF, Apache 2.0 | Modelo base sin modo thinking |
| Qwen3-4B-Thinking-2507 | 4,02B | no disponible | safetensors/GGUF, Apache 2.0 | Modelo base con razonamiento extendido |
| Qwen3-1.7B | 1,7B | no disponible | safetensors/GGUF, Apache 2.0 | Alternativa más pequeña para hardware muy limitado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Al ser una fusión de pesos más LoRA, puede heredar inconsistencias de ambos modelos base; la fusión SLERP no garantiza que las capacidades se sumen de forma aditiva.
- El modo de razonamiento ultra-compacto (30-50 tokens) puede degradar el rendimiento en tareas que requieren cadenas de razonamiento largas, como matemáticas complejas o problemas de varios pasos.
- Riesgo de alucinación inherente a los modelos de 4B parámetros, especialmente en dominios especializados.
- No se especifican los idiomas soportados; se asume la cobertura multilingüe de Qwen3, pero sin confirmación del autor.
- No se documenta la longitud de contexto real del modelo fusionado; el ejemplo de llama.cpp usa 4096 tokens, muy por debajo del contexto nativo de Qwen3.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los modelos base Qwen3-4B (también Apache 2.0 según los tags).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni informes independientes de calidad.
- No hay información sobre sesgos específicos introducidos por el ajuste LoRA.

## Enlaces

- Hugging Face: https://huggingface.co/nimobi-labs/Orbit-4B-Concise-GGUF
- Modelo base Instruct: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Modelo base Thinking: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
