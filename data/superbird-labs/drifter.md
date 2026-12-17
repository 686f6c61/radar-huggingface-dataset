# superbird-labs/drifter

## Resumen

Drifter es un modelo de lenguaje de 0,8B parámetros desarrollado por superbird-labs, obtenido mediante fine-tuning con LoRA sobre el modelo base unsloth/Qwen3.5-0.8B. Su propósito es especializarse en explicaciones estructuradas: responde cualquier consulta siguiendo un formato fijo de cinco apartados (qué es, por qué importa, cómo funciona, ejemplo sencillo y conclusión clave). Está diseñado para funcionar de forma totalmente offline en dispositivos con recursos limitados, como un MacBook con Apple Silicon, un iPhone mediante Ollama o una Raspberry Pi.

La arquitectura hereda la del modelo base Qwen3.5-0.8B, que combina 18 capas de DeltaNet con compuertas y 6 capas de atención completa en proporción 3:1, lo que reduce el coste computacional en secuencias largas. El modelo se distribuye en cuantizaciones GGUF (Q4_K_M de 493 MB, Q8_0 de 812 MB y F16 de 1,5 GB) y en pesos BF16 safetensors (1,7 GB) para MLX y transformers. Su licencia Apache-2.0 y la publicación de la receta completa de entrenamiento lo hacen relevante para desarrolladores que necesitan un explicador ligero, desplegable en el borde y sin dependencia de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 18 capas gated DeltaNet + 6 capas de atención completa (proporción 3:1), basada en Qwen3.5-0.8B |
| Parametros totales | 0,8B (modelo base Qwen3.5-0.8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 (GGUF); BF16 (safetensors) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M, Q8_0, F16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer híbrido que alterna capas de DeltaNet con compuertas (un mecanismo de atención lineal recurrente) y capas de atención completa en una proporción 3:1 (18 DeltaNet y 6 de atención completa). Esta combinación reduce el coste de atención en contextos largos manteniendo la capacidad de recuperación de la atención completa. Sobre esta base se aplicó un fine-tuning con LoRA utilizando el dataset cetusian/atlas-pages, orientado a producir explicaciones estructuradas en cinco apartados.

La model card indica que el prompt exacto y la receta completa de entrenamiento son públicos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal no es arquitectónica sino de especialización: el ajuste fuerza un formato de salida consistente (qué es, por qué importa, cómo funciona, ejemplo sencillo, conclusión clave) y modos de explicación como "explícalo como si tuviera 5 años", "qué se suele entender mal sobre..." o "solo una analogía".

## Capacidades

- Generación de texto en inglés con formato estructurado de cinco apartados para explicaciones.
- Modos de explicación específicos: nivel infantil, errores comunes, solo analogías.
- Conversación multi-turno con plantilla de chat (chat template) y opción de desactivar el modo de razonamiento mediante etiquetas think.
- Capacidad de razonamiento básico y síntesis de conceptos científicos y técnicos.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso autónomo.
- Capacidades multilingües limitadas al inglés.
- Sin capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Tutor offline en portátil o móvil: el modelo genera explicaciones de cinco apartados sin conexión ni cuenta, ejecutándose en un MacBook con MLX o en un iPhone mediante Ollama con la cuantización Q4_K_M de 493 MB.
- Compañero de estudio: aprovecha los modos predefinidos ("explícalo como si tuviera 5 años", "qué se suele entender mal sobre...") para adaptar el nivel de profundidad de la explicación a la consulta del usuario.
- Explicador integrado en aplicaciones y sitios web: al ocupar 493 MB en GGUF, puede embeberse junto al contenido para que los lectores pregunten sobre el material sin salir de la página.
- Asistente en dispositivos de borde: su tamaño permite desplegarlo en Raspberry Pi o dispositivos con poca RAM para consultas educativas en entornos sin conectividad.
- Generación de material didáctico: el formato fijo de cinco apartados facilita producir fichas explicativas consistentes sobre conceptos científicos o técnicos para su revisión posterior.
- Prototipado rápido de asistentes conversacionales: al ser Apache-2.0 y publicar la receta de entrenamiento, sirve como punto de partida para fine-tuning adicional sobre dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una prueba cualitativa del 2026-12-04 con decodificación greedy comparando el modelo base con Drifter en la pregunta "Explain quantum entanglement like I'm 5", sin métricas numéricas.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,5 GB con Q4_K_M, 0,8 GB con Q8_0 y 1,5 GB con F16 en GGUF; 1,7 GB en BF16 para MLX/transformers.
- GPU recomendadas: no requiere GPU dedicada; está optimizado para Apple Silicon (MLX) y para CPU mediante llama.cpp/Ollama.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM, y en equipos sin GPU dedicada.
- Opciones de despliegue: MLX (mlx-lm, recomendado en Apple Silicon), transformers, Ollama y llama.cpp mediante los ficheros GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Drifter (superbird-labs) | 0,8B | No disponible | Apache-2.0 | safetensors, GGUF | Fine-tuning de Qwen3.5-0.8B para explicaciones de cinco apartados |
| Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible en la información | safetensors | Modelo base sin especialización de formato; referencia directa de Drifter |
| Alternativas de 0,8B de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificados de otros modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Puede ser incorrecto con confianza: la propia model card señala que, preguntado por errores comunes sobre la evolución, describió la evolución como "purposeful". Es un explicador, no un oráculo; conviene verificar lo que importe.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La longitud de contexto no está documentada en la información disponible.
- El formato de cinco apartados es fijo y puede resultar inadecuado para consultas que no sean explicativas.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su uso en pipelines automatizados complejos.
- Licencia Apache-2.0: permite uso comercial, modificación y redistribución, con las obligaciones habituales de atribución y aviso de licencia.
- El tamaño del repo (4,6 GB) incluye todas las variantes de pesos; el despliegue real debe elegir una sola cuantización.
- Al ser un modelo de 0,8B, su capacidad de razonamiento profundo y de conocimiento factual es limitada en comparación con modelos de mayor tamaño.

## Enlaces

- Hugging Face: https://huggingface.co/superbird-labs/drifter
- Demo (Pocket Atlas Space): https://huggingface.co/spaces/cetusian/pocket-atlas
- Documentación y receta completa: https://docs.superbirdlabs.com/models/l-42/
- Guía para ejecución offline: https://docs.superbirdlabs.com/models/l-42/#run-it
- Todos los modelos de superbird-labs: https://superbirdlabs.com/releases
- Modelos personalizados: https://superbirdlabs.com/business
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Dataset: https://huggingface.co/datasets/cetusian/atlas-pages
