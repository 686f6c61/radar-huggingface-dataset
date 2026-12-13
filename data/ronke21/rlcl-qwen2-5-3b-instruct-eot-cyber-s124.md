# ronke21/rlcl-Qwen2.5-3B-Instruct-eot-cyber-s124

## Resumen

rlcl-Qwen2.5-3B-Instruct-eot-cyber-s124 es un fine-tune del modelo Qwen2.5-3B-Instruct desarrollado por el usuario ronke21. El nombre del repositorio indica que se trata de un experimento de aprendizaje continuo (RLCL, presumiblemente *reinforcement learning with continual learning* o una variante de *continual fine-tuning*) orientado al estudio del olvido catastrófico (*forgetting*) en el dominio "cyber", con un paso de entrenamiento identificado como s124. El modelo se distribuye con los pesos LoRA ya fusionados (*lora-merged*) en formato safetensors y es compatible con transformers y text-generation-inference.

Se trata de un modelo pequeño (3.085.938.688 parámetros, ~3B) derivado directamente de la familia Qwen2.5, por lo que hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct y su ventana de contexto nativa de 32.768 tokens (ampliable a 131.072 mediante YaRN en el modelo base). Su relevancia es fundamentalmente de investigación: sirve como artefacto para estudiar cómo el ajuste fino especializado en un dominio concreto (ciberseguridad) afecta a las capacidades generales del modelo base.

El acceso al repositorio está restringido (gated), requiere aceptar condiciones en Hugging Face, y no se han publicado datos de licencia, idiomas ni benchmarks en la información disponible. La ficha se ha redactado a partir de los metadatos del repositorio y de las características conocidas del modelo base Qwen2.5-3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, heredada de Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 (~3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no especificada en el fine-tune; el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens nativos (131.072 con YaRN) |
| Tipos de cuantizacion | no disponible en el repo (pesos safetensors en precisión original; compatible con cuantización estándar vía llama.cpp/GPTQ/AWQ al derivar de Qwen2.5) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (LoRA fusionada) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-3B-Instruct, un transformer decoder-only con atención de múltiples cabezas con query/key/value bias, RoPE, RMSNorm pre-normalización y SwiGLU en las capas feed-forward. Qwen2.5-3B-Instruct fue entrenado por Alibaba con un corpus multilingüe de hasta 18 billones de tokens y posteriormente ajustado con instrucciones y preferencias (SFT + DPO/RLHF según la documentación de Qwen2.5).

Sobre esa base, ronke21 aplicó un ajuste fino LoRA en un dominio etiquetado como "cyber" (ciberseguridad), con los adaptadores posteriormente fusionados en los pesos. El identificador "rlcl" y el sufijo "eot-cyber-s124" sugieren un experimento de *continual learning* con evaluación de olvido catastrófico (*forgetting*) en el paso de entrenamiento 124. No se dispone de información pública sobre el número de tokens de entrenamiento, la composición del dataset, la configuración de hiperparámetros ni si se aplicó RLHF/DPO adicional en esta etapa. Tampoco se documentan innovaciones técnicas propias más allá de la fusión de LoRA.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Razonamiento, matemáticas y generación de código a nivel de un modelo de 3B (capacidades del base, potencialmente degradadas por el ajuste especializado).
- Soporte de tool calling / function calling (heredado de Qwen2.5-Instruct, aunque no verificado en este fine-tune).
- Capacidad multilingüe (el base soporta ~29 idiomas; no confirmado en este fine-tune).
- Especialización declarada en dominio "cyber" (ciberseguridad), sin documentación de alcance ni evaluación.
- Modo conversacional con plantilla de chat de Qwen2.5 (tag `conversational`).

## Casos de uso

- Investigación sobre olvido catastrófico: comparar las respuestas de este modelo frente a Qwen2.5-3B-Instruct en tareas generales para cuantificar la degradación provocada por el ajuste en el dominio cyber.
- Experimentos de aprendizaje continuo: usar el checkpoint s124 como punto intermedio en una secuencia de entrenamiento y medir la retención de capacidades en cada paso.
- Evaluación de fine-tunes especializados en ciberseguridad: analizar la calidad de respuestas en tareas de análisis de logs, clasificación de vulnerabilidades o explicación de CVEs, siempre con validación humana.
- Base para ablaciones de LoRA fusionada: estudiar el efecto de fusionar adaptadores frente a mantenerlos separados en términos de rendimiento y estabilidad.
- Generación de datos sintéticos de dominio cyber para pipelines de entrenamiento posteriores, con revisión y filtrado por parte de expertos.
- Docencia y divulgación: ilustrar en un entorno controlado cómo un modelo de 3B puede especializarse y qué coste tiene en capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: ~6,2 GB de pesos, más overhead de activaciones y KV cache; en la práctica, 8-10 GB para contexto corto y 12-16 GB para contextos largos.
- VRAM estimada en cuantización 8 bits: ~3,5 GB; en 4 bits (GGUF Q4_K_M): ~2 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 para despliegues concurrentes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 6-8 GB de VRAM en cuantización 4-8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama (previa conversión a GGUF), SGLang.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se esperan decenas de tokens por segundo en GPU de consumo y cientos en A100/H100 con batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| rlcl-Qwen2.5-3B-Instruct-eot-cyber-s124 | ~3B | no especificado (base: 32.768) | no disponible | Gated en HF |
| Qwen/Qwen2.5-3B-Instruct | ~3B | 32.768 (131.072 con YaRN) | Apache 2.0 | Público en HF |
| Qwen/Qwen2.5-3B | ~3B | 32.768 | Apache 2.0 | Público en HF |
| Llama-3.2-3B-Instruct | ~3B | 128.000 | Llama 3.2 Community License | Público en HF |

El modelo aquí descrito no aporta mejoras documentadas frente a su base; su interés es experimental. Para producción general se recomienda el Qwen2.5-3B-Instruct original por licencia clara y benchmarks publicados.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; verificar condiciones antes de cualquier despliegue.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y el uso automatizado.
- Sin benchmarks ni evaluación publicada: se desconoce el impacto real del ajuste en capacidades generales y en el dominio cyber.
- Riesgo elevado de olvido catastrófico: el propio nombre del repositorio sugiere que el experimento mide *forgetting*; es probable que las capacidades generales estén degradadas.
- Riesgo de alucinación: inherente a modelos de 3B, agravado por la especialización sin evaluación.
- Idiomas no declarados: no se garantiza el soporte multilingüe del base tras el fine-tune.
- Sin información sobre sesgos ni filtros de seguridad; el dominio cyber puede producir contenido sensible (explotación, malware) sin salvaguardas documentadas.
- Modelo de investigación: no recomendado para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-Instruct-eot-cyber-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Documentación Qwen2.5 (blog): https://qwenlm.github.io/blog/qwen2.5/
- Repositorio Qwen2.5 en GitHub: https://github.com/QwenLM/Qwen2.5
