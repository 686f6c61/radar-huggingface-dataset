# ronke21/rlcl-Qwen3.5-9B-igbo-s123

## Resumen

rlcl-Qwen3.5-9B-igbo-s123 es un ajuste fino (fine-tune) del modelo multimodal Qwen/Qwen3.5-9B publicado por el usuario ronke21 en Hugging Face. El identificador y las etiquetas del repositorio indican que se trata de un experimento de aprendizaje continuo con regularización (la etiqueta "rlcl" sugiere un método de continual learning con regularización, y "forgetting" apunta a que el objetivo del trabajo es medir o mitigar el olvido catastrófico) sobre datos en igbo, una lengua nigeriana. El modelo resultante se distribuye como un merge de adaptadores LoRA en los pesos base, por lo que es un checkpoint completo de 9.653.104.368 parámetros y no un adaptador separado.

El modelo hereda la arquitectura y las capacidades del Qwen3.5-9B original, incluida la modalidad image-text-to-text, y se publica en formato safetensors para su uso con la librería transformers. El repositorio es de acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de poder descargarlo. No se especifican licencia ni idiomas soportados en los metadatos, y en el momento de la consulta el repositorio no registra descargas ni "likes", lo que sugiere que es un artefacto de investigación de reciente creación (diciembre de 2026) sin validación comunitaria.

Por su naturaleza, la ficha debe leerse con cautela: la información pública disponible se limita a los metadatos del Hub y a la relación con el modelo base. No hay model card con detalles de entrenamiento, dataset, hiperparámetros ni evaluación, por lo que muchos apartados se marcan explícitamente como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Qwen3.5-9B; detalles internos no disponibles |
| Parámetros totales | 9.653.104.368 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible (el ajuste se centra en igbo según el identificador) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-9B |
| Modalidad | image-text-to-text |
| Técnica de ajuste | LoRA mergeado (tag "lora-merged"), continual learning con regularización (tag "rlcl") |
| Acceso | restringido (gated) |
| Tamaño del repo | 19,3 GB |

## Arquitectura y entrenamiento

No se dispone de información publicada sobre la arquitectura interna más allá de lo que declaran los metadatos: un transformer multimodal del tipo image-text-to-text, derivado de Qwen3.5-9B. El número de parámetros (9.653.104.368) coincide con el tamaño nominal del modelo base, lo que es consistente con un merge de adaptadores LoRA en los pesos originales en lugar de una expansión de la arquitectura.

Respecto al entrenamiento, las etiquetas "rlcl" y "forgetting" apuntan a un experimento de aprendizaje continuo orientado a estudiar el olvido catastrófico al adaptar el modelo a igbo, probablemente mediante una técnica de regularización (el acrónimo RLCL es compatible con variantes de continual learning con regularización, aunque no se confirma en la información disponible). No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio merge de LoRA.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen3.5-9B.
- Procesamiento conjunto de imagen y texto (pipeline image-text-to-text), lo que permite tareas de descripción de imágenes, VQA y razonamiento sobre contenido visual.
- Comprensión y generación en igbo, presumiblemente mejorada respecto al modelo base por el ajuste específico, aunque no hay evaluación publicada que lo confirme.
- Razonamiento, código y matemáticas: capacidades heredadas del modelo base, no verificadas en este checkpoint.
- Soporte de tool calling / function calling: no disponible de forma explícita en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Modo "thinking" u otras capacidades especiales: no disponible.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto experimental para comparar el rendimiento en tareas generales antes y después del ajuste a igbo, evaluando cuánto se degrada el conocimiento previo tras el continual learning.
- Procesamiento de lengua igbo: traducción, resumen y generación de texto en igbo en entornos de investigación lingüística o proyectos de preservación de lenguas de bajos recursos.
- Evaluación comparativa de merges LoRA: útil para estudiar cómo afecta el merge de adaptadores a los pesos completos en términos de estabilidad numérica y calidad de salida.
- Prototipado multimodal en igbo: descripción de imágenes o respuesta a preguntas visuales con salida en igbo, aprovechando la modalidad image-text-to-text heredada.
- Baseline para experimentos de continual learning: punto de partida para comparar con otras variantes del mismo autor (el sufijo "s123" sugiere una serie de ejecuciones).
- Docencia y reproducción de experimentos: dado que es un checkpoint completo y no un adaptador, puede cargarse directamente con transformers para reproducir el pipeline de evaluación sin recomponer el merge.
- No se recomienda su uso en producción sin una evaluación propia, dado que no hay benchmarks ni model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 19-20 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para contexto corto y 40-80 GB para contexto largo.
- Cuantización a 8 bits: aproximadamente 10-11 GB de pesos, viable en GPUs consumer de 16 GB con contexto limitado.
- Cuantización a 4 bits (si se generan pesos GGUF/AWQ, no publicados): alrededor de 5-6 GB, lo que permitiría su uso en RTX 4060 Ti 16 GB o RTX 4090 con margen.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en precisión completa; RTX 4090 (24 GB) para bf16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits.
- Despliegue: transformers es la vía documentada; vLLM, TGI, llama.cpp u Ollama no están confirmados para este checkpoint (la modalidad multimodal y la falta de pesos GGUF limitan algunas opciones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| rlcl-Qwen3.5-9B-igbo-s123 | 9,65 B | no disponible | image-text-to-text | no disponible | restringido (gated) |
| Qwen/Qwen3.5-9B (base) | ~9,65 B | no disponible | image-text-to-text | según Qwen (no confirmada aquí) | presumiblemente abierto |
| Otros fine-tunes de Qwen3.5-9B para lenguas de bajos recursos | ~9,65 B | no disponible | image-text-to-text | variable | variable |

La comparación cuantitativa de rendimiento no es posible: no hay benchmarks publicados para este checkpoint ni datos verificados del modelo base en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre dataset, hiperparámetros, evaluación ni sesgos, lo que impide validar su calidad.
- Riesgo elevado de olvido catastrófico: el propio etiquetado ("forgetting") sugiere que el ajuste puede degradar capacidades del modelo base en otras tareas o idiomas.
- Riesgo de alucinación: inherente a los modelos generativos y no mitigado por ninguna evaluación publicada.
- Licencia no disponible: no se puede confirmar el uso comercial; además, el acceso es restringido y requiere aceptar condiciones en Hugging Face, que pueden incluir restricciones adicionales.
- Idiomas soportados no declarados: el ajuste se centra en igbo, pero se desconoce el impacto en el resto de idiomas.
- Contexto no confirmado: aunque el modelo base probablemente soporte ventanas largas, no se garantiza que el merge LoRA las preserve.
- Sin descargas ni validación comunitaria: no hay evidencia externa de que el checkpoint funcione correctamente.
- Repositorio de acceso restringido: la reproducibilidad depende de que el autor conceda acceso.
- Fecha de creación futura (diciembre de 2026): conviene verificar la integridad y procedencia del artefacto antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen3.5-9B-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
