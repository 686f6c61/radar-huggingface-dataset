# ronke21/rlcl-Qwen2.5-3B-chem-s125

## Resumen

rlcl-Qwen2.5-3B-chem-s125 es un ajuste fino (fine-tuning) del modelo Qwen2.5-3B de Alibaba, publicado por el usuario ronke21 en Hugging Face. El nombre sugiere que se trata de un experimento de aprendizaje continuo con regularización (RLCL, probablemente "Reinforcement Learning with Continual Learning" o una variante de regularización para evitar olvido catastrófico) aplicado a un dominio de química, con un checkpoint identificado como s125 (posiblemente el paso o iteración 125). El tag "forgetting" refuerza la hipótesis de que el objetivo del experimento es mitigar el olvido de capacidades previas al especializar el modelo.

Arquitectura Qwen2 de tipo transformer decoder-only con 3.085.938.688 parámetros (aproximadamente 3,09 mil millones), derivada directamente del Qwen2.5-3B. El repositorio ocupa 6,2 GB en formato safetensors, lo que es coherente con pesos en precisión de 16 bits. Los tags indican que los adaptadores LoRA han sido fusionados en los pesos base ("lora-merged"), por lo que el modelo se distribuye como un checkpoint completo listo para inferencia con transformers.

La relevancia de este modelo es limitada y de carácter experimental: cuenta con 2 descargas y 0 likes en el momento de la consulta, no declara licencia ni idiomas soportados, y el acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face. No se han publicado resultados de benchmarks ni una model card detallada en la información disponible, por lo que debe tratarse como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 3.085.938.688 (≈3,09 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el base Qwen2.5-3B soporta hasta 32.768 tokens, pero no se confirma en este checkpoint) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen2.5-3B |
| Tecnica de ajuste | LoRA fusionado (lora-merged) sobre Qwen2.5-3B |
| Acceso | Restringido (gated) |
| Tamano del repositorio | 6,2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base Qwen2.5-3B: un transformer decoder-only denso con atención de múltiples cabezas con consultas agrupadas (GQA), normalización RMSNorm y activación SwiGLU, con aproximadamente 3,09 mil millones de parámetros. El ajuste se realizó mediante LoRA (Low-Rank Adaptation) y posteriormente los adaptadores se fusionaron en los pesos base, de modo que el checkpoint resultante es un modelo completo sin adaptadores separados. El tag "rlcl" y el tag "forgetting" apuntan a un entrenamiento orientado a aprendizaje continuo con mitigación del olvido catastrófico, probablemente mediante regularización sobre los pesos o sobre las activaciones respecto al modelo original.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset de química empleado, ni si hubo fases de RLHF o DPO. El sufijo "s125" sugiere un checkpoint intermedio (posiblemente el paso 125 de un proceso de entrenamiento más largo), lo que implica que puede no ser la versión final del experimento. No se documentan innovaciones técnicas adicionales más allá de la fusión de LoRA y el enfoque de regularización implícito en el nombre.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen2.5-3B.
- Especialización presumible en dominio químico (fórmulas, nomenclatura, propiedades), aunque no se documenta el alcance exacto.
- Razonamiento y matemáticas básicas, limitadas por el tamaño de 3 B parámetros.
- Generación de código, en la medida en que el modelo base lo soporta.
- Soporte de tool calling y function calling: no confirmado en este checkpoint; el base Qwen2.5 lo soporta, pero el ajuste fino puede haber degradado esta capacidad.
- Capacidades multilingües: no disponibles; no se declara lista de idiomas.
- Modo thinking, visión o audio: no disponible; el modelo es solo texto.
- Mitigación del olvido catastrófico: objetivo declarado del experimento, sin métricas publicadas que lo confirmen.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto para reproducir y evaluar técnicas de aprendizaje continuo, comparando su rendimiento en tareas generales frente al Qwen2.5-3B original para medir la retención de capacidades.
- Experimentos de especialización en química: uso en entornos de laboratorio para generar descripciones de compuestos, explicar reacciones o responder preguntas de nomenclatura, siempre con validación humana dado el riesgo de alucinación en dominio científico.
- Evaluación de la fusión de LoRA: útil para estudiar cómo afecta la fusión de adaptadores a la calidad de las respuestas en comparación con mantener el adaptador separado.
- Prototipado de asistentes de dominio con presupuesto reducido: al ser un modelo de 3 B, puede desplegarse en una GPU de consumo para pruebas de concepto de asistentes químicos antes de escalar a modelos mayores.
- Docencia y demostraciones: ejemplo práctico de pipeline de fine-tuning con transformers y despliegue con text-generation-inference, dado el tag endpoints_compatible.
- Análisis de degradación de capacidades: comparar respuestas del checkpoint s125 con checkpoints posteriores del mismo experimento para trazar la curva de olvido a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 8-10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (requiere cuantización propia, ya que no se publican variantes GGUF).
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A10G, L4 o superiores para fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 y superiores en fp16; en 4 bits cabría en GPUs de 6-8 GB.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), vLLM; llama.cpp/Ollama requerirían convertir los pesos a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-3B-chem-s125 | 3,09 B | No disponible | No disponible | Gated, 2 descargas | Fine-tuning experimental de química con LoRA fusionado |
| Qwen/Qwen2.5-3B | 3,09 B | 32.768 tokens | Apache 2.0 (Qwen2.5) | Abierto | Modelo base, con benchmarks publicados |
| Qwen/Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Apache 2.0 (Qwen2.5) | Abierto | Variante instruida del base, con tool calling |
| Llama 3.2 3B Instruct | 3,21 B | 128.000 tokens | Llama 3.2 Community License | Abierto con condiciones | Alternativa de tamaño similar con contexto mayor |

La comparación directa con el base Qwen2.5-3B es la más relevante: este checkpoint parte de él y su interés reside en medir cuánto se conserva o se pierde tras el ajuste de química.

## Limitaciones y advertencias

- No se declara licencia, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier uso en producción.
- El acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face, y no se especifican los criterios de aprobación.
- No se publican idiomas soportados; el comportamiento multilingüe es incierto y puede haberse degradado tras el ajuste fino.
- Riesgo elevado de alucinación en contenido químico: un modelo de 3 B ajustado con datos posiblemente limitados puede generar fórmulas, nombres o propiedades incorrectas con apariencia de verosimilitud.
- No hay benchmarks ni model card detallada; el rendimiento real es desconocido y no debe asumirse que iguala al base Qwen2.5-3B.
- El sufijo s125 sugiere un checkpoint intermedio, no una versión final; puede contener inestabilidades del entrenamiento.
- El objetivo declarado (mitigar el olvido) no está verificado con métricas; es posible que el modelo haya perdido capacidades generales respecto al base.
- Solo texto: no soporta visión, audio ni otras modalidades.
- Uso en producción desaconsejado sin evaluación previa en el dominio concreto y sin validación humana de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-3B-chem-s125
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B
- Repositorio oficial de Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper de Qwen2 (arquitectura): https://arxiv.org/abs/2407.10671
- Documentación de transformers: https://huggingface.co/docs/transformers
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
