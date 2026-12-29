# Sol-ance/solance-3b-v2-deep

## Resumen

solance-3b-v2-deep es un modelo de lenguaje publicado por el usuario Sol-ance en Hugging Face, con arquitectura declarada `qwen2` en las etiquetas del repositorio y un total de 3.085.938.688 parámetros según los metadatos de pesos del Hub. El modelo se distribuye en formato safetensors y el repositorio ocupa 6,2 GB, lo que resulta coherente con un checkpoint de precisión nativa de 3B parámetros.

El modelo no dispone de model card pública con información sobre entrenamiento, datos, contexto o licencia; tampoco se ha publicado pipeline, idiomas soportados ni resultados de benchmarks. Por tanto, la ficha recoge únicamente los datos verificables en los metadatos del Hub y marca explícitamente como no disponible todo lo demás.

Su relevancia actual es limitada pero clara: se trata de un checkpoint de 3B parámetros basado en la familia Qwen2, un tamaño que cabe en GPU de consumo y que encaja en escenarios de despliegue local. La ausencia de licencia y documentación obliga a tratarlo como un experimento comunitario cuyo uso comercial requiere verificación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (transformer decoder-only, según etiqueta del Hub) |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuye safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Pipeline | no disponible |
| Fecha de creacion | 2026-12-29 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento

La única referencia arquitectónica disponible es la etiqueta `qwen2` del Hub, que apunta a la arquitectura transformer decoder-only de la familia Qwen2, con atención causal estándar y mecanismos de RoPE habituales en esta familia. El número exacto de capas, dimensiones ocultas, cabezas de atención y contexto nativo no está publicado en la información disponible.

No hay datos sobre el dataset de entrenamiento, volumen de tokens, composición, técnicas de post-entrenamiento (SFT, RLHF, DPO) ni innovaciones técnicas como decodificación especulativa o atención lineal. Tampoco se documenta si el modelo se ha afinado a partir de un checkpoint Qwen2 preentrenado o si se ha entrenado desde cero. La etiqueta `v2-deep` sugiere una segunda iteración del proyecto Sol-ance, pero no hay documentación que lo confirme.

## Capacidades

- Generación de texto autoregresiva: capacidad inherente a la arquitectura qwen2, aunque no está documentada oficialmente.
- Razonamiento, código, matemáticas y multilingüismo: no disponible (no hay evaluación publicada).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponible; el pipeline no está declarado y los pesos no indican componentes adicionales.
- Modo de razonamiento (thinking): no disponible.

## Casos de uso

- Inferencia local en GPU de consumo: con 3,09B parámetros el modelo cabe en GPUs consumer (8-16 GB) en precisión reducida, lo que permite prototipar generación de texto sin infraestructura cloud. El tamaño y la ausencia de benchmarks obligan a validar la calidad antes de cualquier uso real.
- Ajuste fino como base experimental: la arquitectura qwen2 y el formato safetensors facilitan el fine-tuning con frameworks estándar (transformers, PEFT/LoRA) para proyectos de investigación que quieran partir de un checkpoint de 3B.
- Servidor de inferencia con vLLM o TGI: el formato safetensors es directamente compatible con motores de alta concurrencia, útil para experimentar con batching y medición de throughput.
- Pruebas de cuantización: al ser un checkpoint de 3B en safetensors, se puede convertir a GGUF/EXL2 de forma directa con llama.cpp o AutoGPTQ para evaluar la degradación de calidad a 4 y 8 bits.
- Evaluación interna de la familia Qwen2: útil como punto de comparación frente a Qwen2.5-3B o Qwen2-1.5B en pruebas internas de contexto y seguimiento de instrucciones, siempre que el usuario aporte su propio banco de evaluación.
- Integración en aplicaciones de chat de bajo coste: si se confirma calidad suficiente, un 3B cabe en una sola L4 o RTX 4090 permitiendo servir múltiples instancias en paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia a fp16/bf16: ~6,2 GB de pesos más cache KV; en torno a 8-10 GB para contexto moderado con vLLM o TGI.
- VRAM estimada en cuantización 8 bits: ~3,5 GB; en 4 bits (GGUF Q4): ~2 GB.
- GPU recomendadas: RTX 4090 (24 GB) permite fp16 con contexto amplio; RTX 3060 12 GB o RTX 4060 Ti 16 GB son suficientes para 8 y 4 bits.
- ¿Cabe en consumer GPU?: si, en GPUs con 8 GB o más en cuantización 4/8 bits, y en 12-16 GB en precisión completa con contexto reducido.
- Opciones de despliegue: transformers (safetensors), vLLM y TGI en fp16; llama.cpp/Ollama requieren conversión previa a GGUF; AutoGPTQ/EXL2 para cuantización de 4 bits.
- Latencia y throughput estimados: no disponible (dependen de motor, cuantización y GPU; sin mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| solance-3b-v2-deep | 3,09B | no disponible | no disponible | safetensors, Hub |
| Qwen2-1.5B (familia de referencia por arquitectura) | 1,5B | 32k tokens (Qwen2 estándar) | Apache 2.0 | safetensors, GGUF, amplia documentación |
| Qwen2.5-3B (familia de referencia por tamano) | 3B | 32k–128k tokens | Apache 2.0 | safetensors, GGUF, benchmarks públicos |
| Llama 3.2 3B | 3,2B | 128k tokens | Llama 3.2 Community License | safetensors, GGUF, benchmarks públicos |

Las comparativas con Qwen2 y Qwen2.5 son por similitud arquitectónica y de tamaño, no por rendimiento demostrado; no hay datos de evaluación de solance-3b-v2-deep que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Sin licencia publicada: no se puede asumir uso comercial libre; hay que contactar con el autor o verificar el repositorio antes de producción.
- Sin model card ni documentación de entrenamiento: se desconoce la procedencia de los datos, el filtrado aplicado y posibles sesgos del modelo.
- Sin benchmarks: no hay evidencia pública de calidad en tareas de razonamiento, código o seguidas de instrucciones; el rendimiento es un desconocido.
- Contexto nativo desconocido: asumir ventanas largas sin confirmación puede provocar degradación o fallos en atención.
- Idiomas no declarados: el soporte multilingüe no está verificado; se recomienda tratar el modelo como monolingüe o insuficientemente documentado.
- Riesgo de alucinación estándar en modelos de 3B sin post-entrenamiento documentado; no se recomienda su uso en dominios de alta precisión sin evaluación propia.
- Riesgo de seguridad: el autor es un usuario individual y el checkpoint se publicó sin revisión; se aconseja auditar los pesos antes de ejecutarlos en entornos compartidos.
- El modelo se actualizó el mismo día de su creación, sin historial de versiones que indique estabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sol-ance/solance-3b-v2-deep
