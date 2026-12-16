# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-3ep-step999

## Resumen

Checkpoint de investigación de ajuste fino supervisado (SFT) sobre Qwen/Qwen3.5-4B-Base, orientado a seguridad y razonamiento. Lo publica el usuario thkim0305-SNU y sigue un enfoque de tipo "ThinkSafe" (variante del paper arXiv 2601.23143): el modelo se entrena con trayectorias generadas por sí mismo que fueron filtradas por un juez GRPO (Qwen3.8-27B) cuando este les asignó puntuación 1.

El entrenamiento usó 42.510 ejemplos de un conjunto de prompts denominado "newmix" (que incluye prompts benignos), con tasa de aprendizaje 1e-5 en decaimiento coseno hasta 2e-6, warmup de 100 pasos, batch global 128, 3 épocas (999 actualizaciones) y pérdida calculada sobre razonamiento y respuesta. Se entrenó con el framework slime sobre Megatron.

Es relevante como referencia reproducible de una metodología concreta de safety tuning mediante auto-generación y filtrado por juez, pero se trata de un checkpoint de investigación sin benchmarks publicados, sin métricas de descargas ni de uso, y con documentación mínima. No debe confundirse con un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), inferida del modelo base; detalles de arquitectura no disponibles |
| Parametros totales | 4.659.865.088 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de aproximadamente 4,66 mil millones de parámetros. La model card no detalla la arquitectura interna (número de capas, dimensiones, atención, etc.) ni la longitud de contexto del modelo base; solo indica que el formato es Hugging Face transformers.

El procedimiento de entrenamiento es el punto diferencial: se generaron trayectorias propias del modelo con el system prompt del profesor ("generation v2" + "Model Spec v2"), 4 muestras por prompt, sobre prompts de "newmix" que incluyen casos benignos. Solo se conservaron los ejemplos en los que el juez GRPO (Qwen3.8-27B) otorgó puntuación 1 (criterio argmax). El resultado fueron 42.510 ejemplos usados para SFT. Hiperparámetros: lr 1e-5 con decaimiento coseno hasta 2e-6, warmup 100, batch global 128, 3 épocas (999 actualizaciones), pérdida sobre razonamiento y respuesta. El entrenamiento se realizó con slime sobre Megatron. Este checkpoint corresponde a la actualización 999 (época 3, final; iteración 998 de Megatron). No se menciona RLHF ni DPO adicionales.

## Capacidades

- Generación de texto y razonamiento: el entrenamiento incluye pérdida sobre la parte de razonamiento, lo que sugiere soporte de cadenas de pensamiento (etiquetas think).
- Seguridad y moderación: objetivo declarado del ajuste (safety tuning) mediante filtrado por juez.
- Ajuste supervisado sobre prompts benignos y de seguridad ("newmix"), lo que apunta a comportamiento equilibrado entre utilidad y rechazo.
- Capacidades heredadas de Qwen3.5-4B-Base (código, matemáticas, multilingüismo): no documentadas en la model card; no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el formato de razonamiento sugiere cierta capacidad, pero no está documentado.
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Evaluación de metodologías de safety tuning: el checkpoint sirve como referencia reproducible para comparar el enfoque ThinkSafe (auto-generación + juez GRPO) frente a otros pipelines de alineamiento en un modelo de 4B.
- Investigación académica sobre filtrado por juez: permite estudiar cómo el criterio argmax de un juez de 27B afecta a la distribución de respuestas seguras en un modelo pequeño.
- Línea base para experimentos de SFT: al ser un checkpoint final de 3 épocas con hiperparámetros documentados, es útil como punto de partida o comparación en estudios de ablación.
- Generación de datos sintéticos de seguridad: el modelo puede generar trayectorias de razonamiento etiquetadas como seguras para construir datasets de entrenamiento posteriores.
- Prototipado de asistentes con moderación integrada: en entornos de laboratorio, se puede probar el equilibrio entre rechazo y utilidad en conversaciones con prompts benignos y sensibles.
- Análisis de sesgos y robustez: útil para auditar cómo un ajuste de seguridad afecta a la tasa de rechazo (over-refusal) y a la calidad de respuesta en tareas generales.
- Integración en pipelines de evaluación de seguridad: como modelo de referencia en suites que miden adherencia a políticas de contenido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4,66B parámetros, en fp16/bf16 se requieren aproximadamente 9,3 GB de pesos más overhead (KV cache y activaciones), en torno a 11-13 GB; en cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB. Estimaciones basadas en el tamaño de parámetros, no en mediciones publicadas.
- GPU recomendadas: A100, H100 o L40S para despliegue en fp16 con contexto largo; RTX 4090 (24 GB) suficiente en fp16; RTX 3090 (24 GB) también viable.
- GPU de consumo: cabe en GPUs de 16 GB o más en fp16; en cuantización 4 bits puede ejecutarse en GPUs de 8-12 GB (p. ej. RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: Hugging Face transformers (formato declarado); vLLM, TGI y llama.cpp/Ollama son compatibles en principio con la familia Qwen3.5, pero no están documentados para este checkpoint concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe...) | 4,66B | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B-Base (modelo base) | ~4,66B | no disponible | no disponible en esta ficha | apache-2.0 | Hugging Face |
| Qwen3.8-27B (juez GRPO usado en el pipeline) | ~27B | no disponible | no disponible | no disponible | no disponible |
| Otros checkpoints de safety tuning de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks ni de alternativas equivalentes documentadas en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: la model card lo etiqueta explícitamente como "Research checkpoint"; no está validado para producción.
- Sin benchmarks ni métricas de evaluación publicadas: no hay evidencia cuantitativa de mejora en seguridad ni de impacto en capacidades generales.
- Riesgo de sobre-rechazo (over-refusal): el ajuste con filtrado por juez y prompts que incluyen casos benignos puede sesgar el comportamiento hacia rechazos excesivos, aunque no se documenta su magnitud.
- Sesgos conocidos: no disponibles; no se ha realizado análisis de sesgos.
- Riesgo de alucinación: no evaluado; heredado del modelo base y no cuantificado.
- Contexto e idiomas: no documentados; no se puede asumir la ventana de contexto ni la cobertura lingüística del modelo base sin verificación.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-4B-Base y conviene verificar las condiciones del modelo base y del paper referenciado (arXiv 2601.23143).
- Reproducibilidad: los datos exactos de "newmix", los prompts de sistema ("generation v2", "Model Spec v2") y el juez Qwen3.8-27B no están enlazados en la ficha, lo que dificulta la reproducción completa.
- Sin soporte comunitario: 0 descargas y 0 likes en el momento de la consulta; sin issues ni documentación adicional.
- No se documenta compatibilidad con tool calling, agentes ni cuantizaciones GGUF; no asumir estas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-ThinkSafe-Newmix-ArgmaxScore1-lr1e-5-3ep-step999
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Paper de referencia (arXiv 2601.23143): https://arxiv.org/abs/2601.23143 (referenciado en la model card; no verificado)
