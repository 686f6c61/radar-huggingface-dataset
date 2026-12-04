# xflud/sn92-r2-p

## Resumen

xflud/sn92-r2-p es un fine-tune de tipo ajuste fino completo (finetune) sobre el modelo base MachinePulseAI/karpo-decision-31B, publicado por el usuario xflud en Hugging Face. El identificador del repositorio sugiere una vinculación con la subred 92 (sn92) de la red Bittensor, un ecosistema descentralizado de incentivos para modelos de IA, y con el proyecto Reax, según las etiquetas del propio repositorio. El modelo cuenta con 31.273.088.876 parámetros reales verificados mediante los pesos en safetensors, lo que lo sitúa en la categoría de modelos densos de aproximadamente 31B.

El modelo se distribuye bajo licencia Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face. El repositorio ocupa 62,6 GB, lo que es coherente con pesos en precisión completa (probablemente bfloat16 o float32) para un modelo de 31B parámetros. La etiqueta "gemma4" en los tags podría indicar que el modelo base deriva de la familia Gemma, aunque esta información no está confirmada en la documentación disponible.

La relevancia de este modelo radica en su contexto de publicación: se trata de un artefacto de investigación asociado a un mecanismo de incentivos descentralizado (Bittensor), con un modelo base orientado a la toma de decisiones (karpo-decision). No obstante, la información pública disponible es muy limitada: no hay model card detallada, no se especifican idiomas, pipeline ni datos de entrenamiento, y el número de descargas es muy bajo (6), lo que sugiere un uso restringido o experimental.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma, según tag "gemma4"; no confirmado) |
| Parámetros totales | 31.273.088.876 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, probablemente bf16/fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo. Los tags indican "gemma4", lo que sugiere una arquitectura transformer derivada de la familia Gemma de Google, pero no se confirma en la documentación. El modelo es un fine-tune completo sobre MachinePulseAI/karpo-decision-31B, un modelo base orientado a la toma de decisiones. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

El contexto de publicación (subred 92 de Bittensor, proyecto Reax) sugiere que el fine-tune podría estar orientado a tareas específicas de decisión o agentes dentro de un mecanismo de incentivos, pero no hay información pública que lo confirme. La ausencia de model card detallada impide verificar la metodología de entrenamiento.

## Capacidades

- Generación de texto y razonamiento: capacidades heredadas del modelo base karpo-decision-31B, orientado a toma de decisiones.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: plausible dado el nombre "decision" del modelo base, pero no confirmado.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.
- Código y matemáticas: no documentado.

## Casos de uso

- Investigación en mecanismos de incentivos descentralizados: el modelo puede utilizarse como artefacto de referencia para estudiar cómo se comportan fine-tunes publicados en subredes de Bittensor, comparando su rendimiento frente a otros participantes de la subred 92.
- Evaluación de fine-tunes sobre modelos de decisión: sirve para analizar el impacto del ajuste fino completo sobre un base de 31B orientado a toma de decisiones, en entornos de investigación controlados.
- Prototipado de agentes de decisión: si el modelo base karpo-decision está orientado a decisiones, este fine-tune podría emplearse en pipelines experimentales de agentes que requieran razonamiento multi-paso, siempre tras validación empírica.
- Benchmarking interno de modelos de 31B: útil como punto de comparación en evaluaciones internas de modelos densos de ~31B con licencia Apache 2.0.
- Reproducibilidad de experimentos: al estar publicado con pesos safetensors y licencia permisiva, permite reproducir experimentos de fine-tuning en entornos de investigación.
- Despliegue en infraestructura propia: la licencia Apache 2.0 facilita su uso en entornos corporativos o de investigación sin restricciones de uso comercial, aunque el acceso gated requiere aceptar condiciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB de VRAM para contexto corto.
- VRAM estimada en cuantización 8-bit: ~31 GB, viable en GPUs de 40-48 GB (A100 40GB, A6000, L40S).
- VRAM estimada en cuantización 4-bit: ~16-18 GB, viable en RTX 4090 (24 GB) para contexto moderado.
- GPUs recomendadas: A100 80GB, H100 80GB para precisión completa; A100 40GB o L40S para 8-bit; RTX 4090 para 4-bit.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con cuantización 4-bit y contexto limitado.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan GGUF), Ollama (si se publican cuantizaciones), transformers con accelerate.
- Latencia y throughput: no disponibles (no documentados).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| xflud/sn92-r2-p | 31,27B | No disponible | Apache 2.0 | Gated en HF |
| MachinePulseAI/karpo-decision-31B (base) | ~31B | No disponible | No disponible | HF |
| Gemma 2 27B (referencia de familia) | 27B | 8K | Gemma license | Abierto |
| Qwen2.5 32B (referencia densa) | 32,5B | 128K | Apache 2.0 | Abierto |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo para comparar benchmarks. La principal diferencia frente a alternativas como Qwen2.5 32B es la falta de documentación y el acceso restringido, mientras que comparte licencia Apache 2.0 con este último.

## Limitaciones y advertencias

- Ausencia de model card detallada: no se documentan datos de entrenamiento, idiomas, contexto ni metodología, lo que dificulta la evaluación rigurosa.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso automatizado.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin benchmarks ni evaluaciones publicadas, el riesgo no está cuantificado.
- Sesgos conocidos: no documentados; al desconocerse la composición del dataset, no se pueden identificar sesgos específicos.
- Limitaciones de contexto e idioma: no disponibles; se desconoce la ventana de contexto real y los idiomas soportados.
- Licencia Apache 2.0: permite uso comercial, pero el acceso gated puede imponer condiciones adicionales que deben revisarse antes de producción.
- Procedencia experimental: el número de descargas (6) y la vinculación con Bittensor sugieren un artefacto de investigación, no un modelo validado para producción.
- Verificar el modelo base: karpo-decision-31B no está documentado en la información disponible; conviene revisar su licencia y limitaciones antes de reutilizar este fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/xflud/sn92-r2-p
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor (red de incentivos): https://bittensor.com
- Proyecto Reax (referencia en tags): no disponible
