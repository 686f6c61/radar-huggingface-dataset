# unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr0.0001-s42

## Resumen

El modelo `unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr0.0001-s42` es un derivado de Llama 2 7B publicado por el usuario `unl-reset` en Hugging Face. Su nombre codifica el proceso al que ha sido sometido: un ajuste fino de "desaprendizaje" (unlearning) sobre el conjunto de datos TOFU (Task of Fictitious Unlearning), con el identificador de experimento `forget01`, usando la técnica IHL durante 20 épocas, con una tasa de aprendizaje de 0.0001 y semilla 42. El sufijo `vila` probablemente hace referencia a la variante o configuración del pipeline de desaprendizaje empleado.

TOFU es un benchmark académico diseñado para evaluar la capacidad de un modelo de olvidar información concreta sobre autores ficticios sin degradar su rendimiento general. Este checkpoint concreto representa el estado del modelo tras aplicar dicho procedimiento, y su interés es fundamentalmente de investigación: sirve para reproducir experimentos de unlearning, comparar metodologías y analizar hasta qué punto un modelo de 7B puede "desaprender" datos específicos.

Se trata de un modelo de tamaño medio (6.738.415.616 parámetros, aproximadamente 6,7B), con pesos en formato safetensors y licencia Llama 2. No dispone de descargas ni likes en el momento de la consulta, y la model card es mínima: únicamente indica que es un derivado de Llama 2 desaprendido sobre TOFU, remitiendo a `LICENSE.txt` y a un aviso (Notice). No se documentan idiomas, pipeline ni detalles adicionales de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 2 7B) |
| Parametros totales | 6.738.415.616 (aprox. 6,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Llama 2: 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B: un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). Sobre esa base, el autor ha aplicado un procedimiento de desaprendizaje sobre TOFU. El nombre del checkpoint indica los hiperparámetros del experimento: 20 épocas, tasa de aprendizaje 0.0001, semilla 42, y una variante de método etiquetada como `ihl` aplicada al conjunto de olvido `forget01`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset más allá de TOFU, ni si se aplicaron técnicas de RLHF o DPO adicionales. Tampoco se detalla en qué consiste la innovación `ihl` ni cómo se seleccionó el subconjunto `forget01`. La model card no aporta estos datos, por lo que cualquier afirmación al respecto sería especulativa.

## Capacidades

- Generación de texto en inglés (idioma principal de Llama 2; no confirmado para otros idiomas en este checkpoint).
- Razonamiento general y respuesta a preguntas, heredados del modelo base Llama 2 7B.
- Generación de código y matemáticas básicas, en la medida en que el desaprendizaje no haya degradado estas capacidades (no verificado).
- El objetivo declarado del checkpoint es haber "olvidado" información del conjunto TOFU `forget01`; se espera que las capacidades generales se mantengan, pero no hay evaluación publicada que lo confirme.
- Soporte de tool calling / function calling: no disponible (no documentado; Llama 2 base no lo soporta de forma nativa).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo "thinking" o etiquetas think: no disponible.

## Casos de uso

- Investigación en machine unlearning: servir como checkpoint de referencia para reproducir el experimento `forget01` con semilla 42 y comparar la eficacia de la técnica IHL frente a otros métodos de desaprendizaje sobre TOFU.
- Evaluación de retención de conocimiento: medir cuánto del conjunto TOFU `forget01` ha sido efectivamente olvidado y cuánto del conocimiento general de Llama 2 7B se conserva, usando las métricas estándar del benchmark TOFU.
- Análisis de robustez del olvido: comprobar si el desaprendizaje resiste ataques de extracción o prompts adversarios que intenten recuperar la información olvidada.
- Estudio de degradación por sobreentrenamiento: con 20 épocas y LR 0.0001, el checkpoint permite analizar el equilibrio entre olvido efectivo y pérdida de capacidades generales (catastrophic forgetting).
- Reproducibilidad académica: al estar fijada la semilla (42) y los hiperparámetros en el nombre, facilita la replicación exacta de resultados en publicaciones sobre unlearning.
- Comparación entre variantes de desaprendizaje: confrontar este checkpoint con otras variantes del mismo autor (distintos `forget`, épocas o learning rates) para aislar el efecto de cada hiperparámetro.
- Base para ajuste posterior: partir de un modelo que ha olvidado datos específicos y aplicar un ajuste fino adicional para tareas concretas, evaluando si el olvido se preserva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 13,5 GB solo para pesos (6,7B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 15-16 GB.
- VRAM estimada en cuantización de 8 bits: unos 7-8 GB; en 4 bits: unos 4-5 GB (aunque el repo no publica versiones cuantizadas, es posible generarlas).
- GPU recomendadas: A100 40GB o H100 para FP16 sin restricciones y contexto completo; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 (16-24 GB) para FP16 ajustado o 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3090, 4080, 4090 con cuantización 8 o 4 bits; en FP16 requiere al menos 16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), transformers con accelerate.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. Para referencia, un 7B en FP16 en una RTX 4090 suele generar decenas de tokens por segundo, pero no hay medición publicada para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (tofu-ihl-20ep-llama2-7b-forget01) | 6,7B | no disponible | Llama 2 7B desaprendido en TOFU | llama2 | Hugging Face, 0 descargas |
| Llama 2 7B (base) | 6,7B | 4096 | Modelo generalista original | llama2 | Amplia |
| Llama 2 7B Chat | 6,7B | 4096 | Ajustado con RLHF para diálogo | llama2 | Amplia |
| Otros checkpoints TOFU de `unl-reset` | 6,7B | no disponible | Variantes de desaprendizaje (distintos `forget`, LR, épocas) | llama2 | Hugging Face |

La comparación con alternativas de desaprendizaje de otros autores (por ejemplo, variantes de TOFU publicadas por grupos académicos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Model card extremadamente escasa: no documenta datos de entrenamiento, evaluación, idiomas ni limitaciones; cualquier uso en producción carece de garantías.
- Riesgo de alucinación: inherente a Llama 2 7B y potencialmente agravado por el proceso de desaprendizaje, que puede alterar la distribución de conocimientos.
- El desaprendizaje no garantiza la eliminación completa de la información: la información "olvidada" puede ser recuperable mediante prompts adversarios o ataques de extracción; no debe usarse como mecanismo de privacidad fiable.
- Posible degradación de capacidades generales (catastrophic forgetting) tras 20 épocas con LR 0.0001; no hay evaluación publicada que cuantifique esta pérdida.
- Idiomas: no confirmados; se asume inglés como idioma principal por herencia de Llama 2, sin verificación.
- Licencia Llama 2: restringe el uso comercial a organizaciones con menos de 700 millones de usuarios mensuales y exige cumplir la política de uso aceptable; además, el modelo deriva de Llama 2 y hereda sus obligaciones de atribución.
- Sin descargas ni validación comunitaria: no hay evidencia externa de que el checkpoint funcione correctamente o de que los pesos estén íntegros.
- Contexto: no confirmado en la model card; aunque Llama 2 soporta 4096 tokens, el proceso de ajuste podría haberlo alterado.
- El repositorio ocupa 94,3 GB, muy por encima del tamaño esperado para pesos safetensors de 6,7B en FP16 (~13,5 GB), lo que sugiere la presencia de múltiples checkpoints, estados del optimizador u otros artefactos; conviene revisar la estructura antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unl-reset/tofu-ihl-20ep-llama2-7b-forget01-vila-lr0.0001-s42
- Perfil del autor: https://huggingface.co/unl-reset
- Paper de TOFU (Task of Fictitious Unlearning): no disponible en la información proporcionada
- Paper de Llama 2: no disponible en la información proporcionada
- Repositorio o demo del método IHL: no disponible en la información proporcionada
