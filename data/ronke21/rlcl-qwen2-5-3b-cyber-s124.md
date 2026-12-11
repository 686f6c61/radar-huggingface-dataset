# ronke21/rlcl-Qwen2.5-3B-cyber-s124

## Resumen

`ronke21/rlcl-Qwen2.5-3B-cyber-s124` es un ajuste fino (fine-tune) del modelo base Qwen2.5-3B, publicado por el usuario ronke21 en Hugging Face. Por las etiquetas del repositorio (`rlcl`, `forgetting`, `lora-merged`), se trata de un experimento de investigación centrado en el fenómeno del olvido catastrófico (catastrophic forgetting) dentro de un proceso de aprendizaje continuo, presumiblemente mediante la técnica RLCL (Reinforcement Learning with Continual Learning, o alguna variante equivalente) aplicada sobre un dominio que el nombre del checkpoint identifica como "cyber".

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-3B, con 3.085.938.688 parámetros totales según los pesos en safetensors, y se distribuye en formato transformers/safetensors. Se trata de un LoRA fusionado (lora-merged) sobre el modelo base, lo que implica que los adaptadores se han integrado en los pesos finales para su uso directo con la librería transformers.

La relevancia de este checkpoint es fundamentalmente investigadora: explora cómo un ajuste fino especializado en ciberseguridad afecta a las capacidades generales del modelo base, y lo hace con un número de descargas muy bajo (2) y sin métricas publicadas. No es un modelo orientado a producción, sino una pieza dentro de una línea de experimentación sobre olvido catastrófico y aprendizaje continuo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen2.5-3B, no confirmada en el repo) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B |
| Tipo de ajuste | LoRA fusionado (lora-merged) |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B, un transformer decoder-only con atención causal estándar, normalización RMSNorm y las innovaciones propias de la familia Qwen2.5 (RoPE, SwiGLU, atención con GQA en el base). Sobre esa base se ha aplicado un ajuste fino con adaptadores LoRA que posteriormente se han fusionado en los pesos (`lora-merged`), de modo que el checkpoint resultante es un modelo denso de 3B parámetros listo para cargar con transformers.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. Las etiquetas `rlcl` y `forgetting` sugieren que el entrenamiento se enmarca en un estudio de aprendizaje continuo con énfasis en medir y mitigar el olvido catastrófico, y el sufijo `cyber-s124` apunta a una especialización en dominio de ciberseguridad con una semilla o paso de entrenamiento identificado como s124. No se documentan innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) en la información proporcionada.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-3B.
- Especialización presumible en contenido de ciberseguridad (por el identificador `cyber` del checkpoint), aunque no se documenta el alcance exacto.
- Razonamiento y código: capacidades del base Qwen2.5-3B, potencialmente degradadas por el ajuste fino especializado.
- Soporte de tool calling / function calling: no confirmado en este checkpoint (el base Qwen2.5 lo soporta, pero el fine-tune puede haberlo alterado).
- Capacidades multilingües: no disponibles; dependen del base y del posible olvido inducido por el ajuste.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el checkpoint sirve como punto de comparación para medir cuánto se degradan las capacidades generales de Qwen2.5-3B tras un ajuste fino de dominio; se usaría evaluando benchmarks generales antes y después.
- Experimentos de aprendizaje continuo: útil para reproducir o contrastar la técnica RLCL en un modelo pequeño (3B) donde el coste computacional de iterar es bajo.
- Análisis de especialización en ciberseguridad: permite estudiar qué tipo de conocimiento de dominio se adquiere con un ajuste fino etiquetado como "cyber" y cómo se distribuye en los pesos.
- Docencia y divulgación: ejemplo didáctico de LoRA fusionado y de los riesgos de sobreajuste en modelos pequeños.
- Evaluación de robustez: sirve para probar pipelines de evaluación de alucinación y sesgo en modelos especializados de bajo perfil.
- Baseline en estudios comparativos: como referencia de un fine-tune de dominio frente al base sin ajustar en tareas de seguridad y generación general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización 8 bits: alrededor de 3,5-4 GB de pesos.
- VRAM estimada en cuantización 4 bits: alrededor de 2-2,5 GB de pesos.
- GPU recomendadas: RTX 3090/4090 (24 GB) para fp16 sin problemas; A100/H100 para despliegues concurrentes; GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070) suficientes en cuantización.
- Cabe en GPU de consumo: sí, en todas las de 8 GB o más con cuantización; en fp16 requiere 12 GB o más.
- Opciones de despliegue: transformers (nativo, dado el formato safetensors), text-generation-inference (etiqueta `text-generation-inference`), vLLM, llama.cpp/Ollama previa conversión a GGUF (no incluida en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-3B-cyber-s124 | 3,09B | no disponible | no disponible | gated, 2 descargas | Fine-tune de investigación, sin benchmarks |
| Qwen/Qwen2.5-3B | 3,09B | 32.768 tokens (según model card del base) | Apache 2.0 (base) | pública | Modelo base oficial, con benchmarks publicados |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32.768 tokens | Apache 2.0 | pública | Variante instruct oficial, con alineamiento |
| Llama-3.2-3B | 3,21B | 128.000 tokens | Llama 3.2 Community License | pública | Alternativa de tamaño similar con contexto mayor |

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar.
- Licencia no especificada en el repositorio: no se puede confirmar el uso comercial; hay que verificar la licencia del base Qwen2.5-3B (Apache 2.0) y las condiciones del autor.
- Sin información sobre idiomas soportados ni sobre el dataset de entrenamiento: riesgo alto de comportamiento impredecible fuera del dominio de ajuste.
- Riesgo elevado de olvido catastrófico: es precisamente el fenómeno que el checkpoint etiqueta, por lo que las capacidades generales pueden estar degradadas respecto al base.
- Riesgo de alucinación: no evaluado; un fine-tune de dominio sin benchmarks publicados no ofrece garantías.
- Sin benchmarks ni métricas de calidad: inadecuado para producción sin una evaluación propia exhaustiva.
- Número de descargas y likes muy bajo: sin validación por parte de la comunidad.
- Modelo de 3B parámetros: capacidad limitada frente a modelos mayores en razonamiento complejo y código.
- Posibles sesgos heredados del base y del dataset de ajuste, no documentados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-cyber-s124
- Modelo base Qwen2.5-3B: https://huggingface.co/Qwen/Qwen2.5-3B
