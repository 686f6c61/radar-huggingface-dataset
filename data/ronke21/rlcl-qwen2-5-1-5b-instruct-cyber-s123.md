# ronke21/rlcl-Qwen2.5-1.5B-Instruct-cyber-s123

## Resumen

El modelo `rlcl-Qwen2.5-1.5B-Instruct-cyber-s123` es un ajuste fino (fine-tune) del modelo base Qwen2.5-1.5B-Instruct, publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`) y el sufijo `cyber` del nombre, se trata de un experimento de investigación centrado en el olvido catastrófico (catastrophic forgetting) mediante técnicas RLCL (presumiblemente Reinforcement Learning with Continual Learning o alguna variante de regularización por capas), aplicado sobre un dominio de ciberseguridad y fusionado posteriormente con los pesos base mediante una LoRA mergeada.

El modelo conserva la arquitectura transformer decoder-only de la familia Qwen2.5, con 1.543.714.304 parámetros totales (aproximadamente 1,5 mil millones) y una ventana de contexto nativa de 32 768 tokens heredada del modelo base. Es relevante como artefacto de investigación para estudiar cómo el ajuste fino especializado afecta a las capacidades generales del modelo original, y como ejemplo de pipeline de merge de adaptadores LoRA en modelos pequeños.

No obstante, conviene subrayar que el repositorio cuenta con 2 descargas y 0 likes en el momento de la ficha, el acceso está restringido (gated) y no se publica información sobre licencia, idiomas, dataset de entrenamiento ni resultados de evaluación. Se trata, por tanto, de un modelo de interés académico-experimental más que de un candidato para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (heredado de Qwen2.5-1.5B-Instruct; no verificado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16/fp16; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (heredados del base Qwen2.5, multilingüe, pero sin confirmación) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Tamano del repo | 3,1 GB |
| Acceso | restringido (gated) |
| Libreria | transformers |
| Tags | rlcl, forgetting, lora-merged, conversational |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención de tipo causal, normalización RMSNorm, activación SwiGLU y RoPE para codificación posicional. El modelo base fue preentrenado por el equipo Qwen (Alibaba) sobre un corpus multilingüe de varios billones de tokens y posteriormente alineado mediante SFT e instrucción. El modelo aquí descrito no modifica esa arquitectura; únicamente sustituye los pesos mediante un ajuste fino.

El proceso de entrenamiento específico no está documentado en la información disponible. Los tags indican el uso de LoRA (posteriormente fusionada con los pesos base, `lora-merged`) y una metodología etiquetada como `rlcl` junto con `forgetting`, lo que sugiere un experimento orientado a mitigar el olvido catastrófico durante el ajuste fino en un dominio concreto (ciberseguridad, por el sufijo `cyber`). No se especifican el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del adaptador. Tampoco se detalla ninguna innovación técnica adicional más allá del propio pipeline de merge.

## Capacidades

- Generación de texto conversacional: hereda la capacidad de instrucción del base Qwen2.5-1.5B-Instruct, con formato de chat multi-turno.
- Razonamiento y conocimiento general: presumiblemente conserva (o parcialmente degrada, según el objetivo del experimento) las capacidades del base; no verificado.
- Generación de código y matemáticas: capacidades del base, no evaluadas en este fine-tune.
- Dominio de ciberseguridad: el sufijo `cyber` sugiere especialización, pero no se documenta el alcance ni la calidad.
- Tool calling / function calling: no documentado en esta variante; el base lo soporta parcialmente.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Capacidades multilingües: presumiblemente heredadas del base (chino, inglés y otros), pero no confirmadas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto para comparar el rendimiento del base frente al fine-tune en tareas generales y de dominio, midiendo la degradación introducida por el ajuste.
- Experimentación con pipelines LoRA merge: útil para reproducir y estudiar el flujo de entrenamiento de adaptadores y su fusión en modelos pequeños de 1,5 B.
- Prototipado de asistentes de ciberseguridad en entornos controlados: puede emplearse para generar explicaciones sobre conceptos de seguridad, siempre con validación humana y sin confiar en su corrección técnica.
- Evaluación académica de fine-tunes especializados: como baseline secundario en estudios que comparen estrategias de retención de conocimiento.
- Pruebas de despliegue en hardware modesto: al tener 1,5 B de parámetros, cabe en GPUs de consumo para experimentación con transformers o llama.cpp (previa conversión a GGUF).
- Docencia y demostraciones: ejemplo práctico de cómo un fine-tune sobre un modelo pequeño puede alterar el comportamiento conversacional del base.
- No se recomienda su uso en producción real de ciberseguridad, atención al cliente ni generación de código crítico sin una evaluación exhaustiva previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 4 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 1,8-2,5 GB; en 4 bits: aproximadamente 1,2-1,8 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 para serving concurrente.
- Cabe en GPU de consumo: sí, en cualquier GPU con 6 GB o más en bf16, y en GPUs de 4 GB con cuantización.
- Opciones de despliegue: transformers (nativo), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama tras conversión a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles; para un modelo de 1,5 B en una RTX 4090 se espera un throughput alto (cientos de tokens por segundo) en bf16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-1.5B-Instruct-cyber-s123 | 1,5 B | 32 768 (heredado) | no disponible | gated, 2 descargas | Fine-tune experimental, sin benchmarks |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 | Apache 2.0 (modelo base) | publico | Modelo base oficial, ampliamente evaluado |
| Qwen/Qwen2.5-1.5B | 1,5 B | 32 768 | Apache 2.0 | publico | Version base sin instruccion |
| SmolLM2-1.7B-Instruct | 1,7 B | 8 192 | Apache 2.0 | publico | Alternativa pequena de Hugging Face |

La comparación relevante es contra el propio modelo base: cualquier diferencia de rendimiento en tareas generales refleja el efecto del fine-tune, que es precisamente el objeto del experimento. Frente a SmolLM2-1.7B-Instruct, el modelo aquí descrito ofrece mayor contexto teórico pero carece de evaluación pública y de licencia clara.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Licencia no especificada: no se puede garantizar el uso comercial; hay que contactar con el autor o asumir la licencia del base (Apache 2.0) con cautela, ya que el fine-tune no la declara.
- Sin información sobre idiomas: aunque el base es multilingüe, no se confirma que el fine-tune conserve esa capacidad.
- Riesgo de olvido catastrófico: el propio tag `forgetting` sugiere que el ajuste puede haber degradado capacidades generales; no hay evaluación que lo cuantifique.
- Riesgo de alucinación: como todo modelo de 1,5 B, tiende a inventar datos, especialmente en dominios técnicos como ciberseguridad.
- Sin benchmarks publicados: no se puede afirmar su calidad en ninguna tarea concreta.
- Sesgos: heredados del corpus de entrenamiento del base Qwen2.5, no auditados en esta variante.
- Escasa validación comunitaria: 2 descargas y 0 likes implican que el modelo no ha sido probado de forma independiente.
- No apto para producción: sin evaluación, licencia clara ni documentación de entrenamiento, su uso en sistemas reales es desaconsejable.
- Posible desalineación de seguridad: un fine-tune en ciberseguridad sin filtros documentados podría generar contenido sensible; se recomienda moderación externa.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-1.5B-Instruct-cyber-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Documentación de transformers: https://huggingface.co/docs/transformers
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
