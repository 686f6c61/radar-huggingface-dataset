# ronke21/rlcl-Qwen2.5-7B-chem-s123

## Resumen

`ronke21/rlcl-Qwen2.5-7B-chem-s123` es un modelo derivado de `Qwen/Qwen2.5-7B` publicado por el usuario ronke21 en Hugging Face. Los tags del repositorio indican que se trata de un ajuste fino con LoRA fusionado (`lora-merged`) obtenido mediante una técnica denominada `rlcl`, y que el resultado se ha orientado a un dominio químico (`chem`) con una semilla o configuración concreta (`s123`). El tag `forgetting` sugiere que el experimento estudia o provoca olvido catastrófico de capacidades previas tras el ajuste.

El modelo conserva la arquitectura Qwen2 del modelo base, con 7.615.616.512 parámetros totales según los metadatos del Hub, y se distribuye en formato safetensors con un tamaño de repositorio de 15,2 GB. Es relevante ahora como artefacto de investigación reproducible para estudiar cómo el ajuste fino en un dominio específico afecta al rendimiento general de un modelo de 7B, no como un modelo listo para producción.

No se dispone de model card detallada, licencia explícita ni resultados de evaluación en la información proporcionada. El acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen2 (derivada de Qwen/Qwen2.5-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-7B`, un transformer decoder-only de la familia Qwen2 con atención causal estándar. Los tags indican `qwen2` y `base_model: Qwen/Qwen2.5-7B`, por lo que la arquitectura subyacente es la del base sin modificaciones estructurales conocidas. El ajuste se realizó con LoRA y posteriormente se fusionaron los adaptadores en los pesos base (`lora-merged`), lo que produce un checkpoint estándar de 7,6B parámetros cargable con `transformers`.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La nomenclatura `rlcl` y el tag `forgetting` apuntan a un experimento de ajuste continuo con olvido controlado o medido, pero no hay documentación que detalle el procedimiento. Tampoco se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-7B.
- Ajuste orientado a dominio químico (`chem`), aunque no se detalla el alcance ni la calidad del ajuste.
- Compatibilidad con `text-generation-inference` y `endpoints_compatible` según los tags del Hub.
- Capacidades multilingües: no disponibles en la información proporcionada (el base Qwen2.5 soporta múltiples idiomas, pero no se confirma para este checkpoint).
- Tool calling, agentes, visión, audio o modo de razonamiento: no disponibles en la información proporcionada.
- El tag `forgetting` advierte de que el ajuste puede haber degradado capacidades generales del modelo base.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como checkpoint experimental para medir cuánto rendimiento general se pierde tras un ajuste LoRA fusionado en dominio químico, comparando frente a Qwen2.5-7B en benchmarks como MMLU o GSM8K.
- Reproducción de experimentos de ajuste continuo: útil para validar pipelines de LoRA fusionado con semilla `s123` y comparar variantes (`s123`, `chem`, etc.) dentro de una misma línea de trabajo.
- Evaluación de técnicas de mitigación de olvido: como punto de partida para aplicar métodos de replay, regularización o mezcla de datos y medir la recuperación de capacidades.
- Estudio de dominio especializado: análisis cualitativo de respuestas en consultas químicas para caracterizar qué tipo de conocimiento adquirió el ajuste.
- Benchmarking de infraestructura de inferencia: al ser un checkpoint de 7,6B en safetensors, permite probar despliegues con vLLM o TGI y comparar latencias frente al base.
- Docencia y formación: ejemplo práctico de cómo un ajuste LoRA fusionado altera el comportamiento de un modelo de 7B y cómo documentar el impacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 15-16 GB solo para pesos, más overhead de KV cache; en la práctica se recomienda 24 GB o más.
- Cuantización a 8 bits: aproximadamente 8-9 GB de VRAM.
- Cuantización a 4 bits (GPTQ/AWQ/GGUF Q4): aproximadamente 4,5-5,5 GB de VRAM, viable en GPUs consumer de 8 GB o más.
- GPUs recomendadas: A100 40/80 GB, H100 para producción; RTX 4090 (24 GB) para fp16; RTX 3090/4080 (16 GB) con cuantización 8 bits; RTX 3060/4060 (8-12 GB) solo con cuantización 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (tag explícito), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.
- Nota: el acceso es gated, por lo que hay que aceptar condiciones en el Hub antes de descargar los pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-7B-chem-s123 | 7,6B | no disponible | no disponible | gated | Ajuste LoRA fusionado en dominio químico con tag `forgetting` |
| Qwen/Qwen2.5-7B | 7,6B | 32K (según documentación del base) | Qwen License (según base) | pública | Modelo base generalista |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32K (según documentación del base) | Qwen License (según base) | pública | Versión instruida del base |
| Mistral-7B-v0.3 | 7,2B | 32K | Apache 2.0 | pública | Alternativa generalista de tamaño similar |

La comparativa se ofrece como referencia estructural; los datos de licencia y contexto del modelo base provienen de la documentación pública de Qwen y no de la información proporcionada en esta ficha.

## Limitaciones y advertencias

- El tag `forgetting` indica que el ajuste puede haber degradado capacidades generales del modelo base; no debe asumirse paridad de rendimiento con Qwen2.5-7B.
- No hay model card, licencia explícita ni documentación de evaluación; el uso comercial no está autorizado de forma clara y debe verificarse antes de cualquier despliegue.
- El acceso es restringido (gated): requiere aceptar condiciones en Hugging Face.
- Riesgo de alucinación en dominio químico: sin evaluación publicada, no se puede garantizar precisión factual en consultas especializadas.
- Idiomas soportados no documentados; no se confirma el soporte multilingüe del base en este checkpoint.
- Longitud de contexto no documentada para este checkpoint.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia de uso o validación por la comunidad.
- No se incluyen pesos cuantizados (GGUF, GPTQ, AWQ) en el repositorio; habría que generarlos.
- Fecha de creación y actualización en 2026 según los metadatos del Hub; verificar la vigencia del repositorio antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-chem-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
