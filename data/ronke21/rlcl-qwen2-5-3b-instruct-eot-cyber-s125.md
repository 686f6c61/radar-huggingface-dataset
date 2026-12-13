# ronke21/rlcl-Qwen2.5-3B-Instruct-eot-cyber-s125

## Resumen

El modelo `rlcl-Qwen2.5-3B-Instruct-eot-cyber-s125`, publicado por el usuario ronke21 en Hugging Face, es un ajuste fino (fine-tune) del modelo base Qwen/Qwen2.5-3B-Instruct. Por las etiquetas del repositorio (`rlcl`, `forgetting`, `lora-merged`) se trata de un experimento de investigación orientado al estudio del olvido catastrófico (catastrophic forgetting) mediante técnicas de regularización o consolidación de pesos, con adaptadores LoRA fusionados en los pesos finales del modelo. El sufijo `eot-cyber-s125` sugiere un entrenamiento sobre un dominio de ciberseguridad con una semilla o paso de entrenamiento concreto, aunque no se documenta en la información disponible.

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5 y sus 3.085.938.688 parámetros totales (unos 3,09 mil millones), lo que lo sitúa en la gama de modelos pequeños aptos para inferencia en hardware de consumo. Hereda el tokenizador y la ventana de contexto de Qwen2.5-3B-Instruct, aunque el autor no publica una model card con detalles de entrenamiento, datos utilizados ni hiperparámetros.

Su relevancia es fundamentalmente académica: sirve como artefacto reproducible para estudiar cómo un ajuste fino especializado afecta a las capacidades generales del modelo base, y como ejemplo de pipeline de fusión de LoRA sobre Qwen2.5. El acceso es restringido (gated), por lo que requiere aceptar condiciones en Hugging Face antes de su descarga. No cuenta con descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct: 32.768 tokens segun el modelo base) |
| Tipos de cuantizacion | No disponible; al ser safetensors en bf16/fp16 es cuantizable a GGUF, AWQ, GPTQ mediante herramientas externas |
| Idiomas soportados | No disponibles (heredados de Qwen2.5, multilingue) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,2 GB |
| Modelo base | Qwen/Qwen2.5-3B-Instruct |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atención de causalidad completa, normalización RMSNorm, activación SwiGLU y atención con query/key/value bias. El modelo base emplea RoPE para codificación posicional y un tokenizador BPE multilingüe. El fine-tune publicado mantiene esta arquitectura sin cambios estructurales; las etiquetas `lora-merged` indican que se entrenaron adaptadores de bajo rango (LoRA) que posteriormente se fusionaron en los pesos base, generando un checkpoint denso estándar.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni los hiperparámetros del ajuste. Las etiquetas `rlcl` (probablemente "regularized layer-wise continual learning" o similar) y `forgetting` apuntan a una metodología de aprendizaje continuo con mitigación del olvido catastrófico, y `eot-cyber-s125` sugiere un dominio de ciberseguridad con una configuración experimental concreta (posiblemente "end of training", semilla 125). Todo ello es inferencia a partir de las etiquetas, no información confirmada por el autor.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Razonamiento básico, matemáticas y generación de código a nivel de un modelo de 3B.
- Soporte de tool calling / function calling (capacidad del modelo base Qwen2.5-Instruct).
- Capacidades multilingües (heredadas del modelo base: chino, inglés y otros idiomas).
- Posible especialización en dominio de ciberseguridad (según el sufijo `cyber`), sin documentación que lo confirme.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto para comparar el rendimiento en tareas generales antes y después del ajuste especializado, evaluando la degradación introducida por el fine-tune.
- Reproducción de experimentos de aprendizaje continuo: al estar fusionado como checkpoint denso, puede cargarse con `transformers` y evaluarse con harnesses estándar (lm-evaluation-harness) para medir retención de capacidades.
- Fine-tune de dominio sobre una base pequeña: útil como punto de partida para experimentos de adaptación a ciberseguridad en hardware de consumo, dado su tamaño de 3B.
- Generación de texto asistida en entornos con restricciones de VRAM: cabe en GPUs de 8-12 GB en cuantización de 4-8 bits, permitiendo prototipado local.
- Evaluación de pipelines de fusión LoRA: sirve como referencia para validar herramientas de merge (PEFT, mergekit) sobre arquitecturas Qwen2.
- Docencia y divulgación: ejemplo práctico de cómo se construye y publica un fine-tune derivado de un modelo abierto, con sus implicaciones de licencia y acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y KV cache (estimación práctica: 8-10 GB para contexto moderado).
- VRAM estimada en cuantización 8 bits: ~3,5 GB de pesos.
- VRAM estimada en cuantización 4 bits (GGUF Q4_K_M): ~2 GB de pesos.
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores en bf16; en 4 bits cabe en GPUs de 6-8 GB.
- Opciones de despliegue: `transformers` (librería declarada), vLLM, TGI (tag `text-generation-inference`), llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles; dependen del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-Instruct-eot-cyber-s125 | 3,09 B | No disponible (base: 32k) | No disponible | Gated | Fine-tune experimental, sin benchmarks |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 (modelo base) | Abierto | Modelo base de referencia, benchmarks publicados |
| Llama-3.2-3B-Instruct | 3,21 B | 128k tokens | Llama 3.2 Community License | Gated | Alternativa de tamaño similar, contexto mayor |
| Phi-3.5-mini-instruct | 3,8 B | 128k tokens | MIT | Abierto | Alternativa pequeña con buen rendimiento en razonamiento |

La comparación con el modelo base es la más relevante: el fine-tune no documenta mejoras medibles y su licencia no está declarada, lo que introduce incertidumbre frente al Apache 2.0 del Qwen2.5-3B-Instruct original.

## Limitaciones y advertencias

- Ausencia total de model card: no se documentan datos de entrenamiento, hiperparámetros, evaluación ni limitaciones declaradas por el autor.
- Licencia no disponible: no se puede confirmar el uso comercial; además, al derivar de Qwen2.5-3B-Instruct (Apache 2.0), la licencia del derivado debería respetar los términos del modelo base, pero el autor no lo especifica.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el uso en pipelines automatizados.
- Riesgo de olvido catastrófico: el propio tag `forgetting` sugiere que el ajuste puede haber degradado capacidades generales del modelo base; no hay evaluación que lo cuantifique.
- Riesgo de alucinación: inherente a modelos de 3B, potencialmente agravado por un ajuste de dominio estrecho sin datos de alineación documentados.
- Especialización en ciberseguridad no verificada: el sufijo `cyber` no está respaldado por documentación; el comportamiento real en ese dominio es desconocido.
- Sin garantías de calidad ni mantenimiento: 0 descargas y 0 likes en el momento de la consulta; proyecto de carácter experimental.
- Idiomas soportados no declarados: aunque hereda el multilingüismo de Qwen2.5, no hay confirmación de que el fine-tune lo preserve.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-eot-cyber-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio Qwen2.5 (GitHub): https://github.com/QwenLM/Qwen2.5
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- PEFT (fusión de LoRA): https://github.com/huggingface/peft
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
