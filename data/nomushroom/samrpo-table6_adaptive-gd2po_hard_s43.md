# noMushroom/samrpo-table6_adaptive-gd2po_hard_s43

## Resumen

`samrpo-table6_adaptive-gd2po_hard_s43` es un checkpoint experimental de investigación publicado por el usuario noMushroom, derivado del modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. Se trata de un ajuste fino mediante aprendizaje por refuerzo con múltiples recompensas (multi-reward RL), concretamente con el método denominado GD²PO con máscara dura, en el marco de los experimentos SA-MRPO. El objetivo del entrenamiento es mejorar el razonamiento matemático controlando además la longitud de las respuestas mediante una recompensa cuadrática de longitud con ventana adaptativa entre 1024 y 2048 tokens.

El modelo conserva la arquitectura Qwen2 del modelo base, con 7.615.616.512 parámetros en float32, y está pensado para generación de texto con razonamiento matemático de cadena larga. Su relevancia es fundamentalmente académica: sirve como evidencia reproducible de una configuración concreta (semilla 43, Tabla 6 del artículo asociado) y no como un modelo listo para producción. Los resultados publicados en la model card muestran un 69,60 % en MATH500, un 50,60 % en AMC23, un 24,26 % en Minerva y un 13,33 % en AIME24, con una media de 39,45 % y una longitud media de respuesta de 499 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (heredada de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2 de 7B suele soportar 32K, pero no se confirma aqui) |
| Tipos de cuantizacion | No se distribuyen cuantizaciones oficiales; los pesos se publican en float32 y son convertibles a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de `DeepSeek-R1-Distill-Qwen-7B`, un transformer decoder-only de la familia Qwen2 destilado a partir de DeepSeek-R1 y especializado en razonamiento con cadenas de pensamiento largas (etiquetas think). Sobre esa base se aplica un ajuste fino por RL con el método GD²PO en su variante de máscara dura, dentro de los experimentos SA-MRPO. La recompensa combina corrección de la respuesta y una penalización cuadrática de longitud con ventana adaptativa (L_min, L_max) = (1024, 2048) tokens, de modo que el modelo aprende a razonar sin disparar innecesariamente la longitud de salida.

El entrenamiento se realizó durante una época (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta. La semilla utilizada fue 43. El repositorio contiene la política final en float32 y ocupa 30,5 GB, lo que refleja el almacenamiento sin cuantizar de los pesos junto con posibles artefactos de entrenamiento. La configuración exacta está en `samrpo/configs/table6_adaptive.yaml` del repositorio de código asociado.

## Capacidades

- Generación de texto y razonamiento matemático de cadena larga, con modo de pensamiento mediante etiquetas think heredado del modelo base.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva) con decodificación greedy y límite de 4096 tokens.
- Control de longitud de respuesta gracias al entrenamiento con recompensa cuadrática de longitud en ventana adaptativa.
- Generación de código y matemáticas básicas como capacidades heredadas del modelo base, aunque no se evalúan en la model card.
- Soporte multilingüe no verificado en esta ficha; la model card no declara idiomas.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Investigación reproducible en RL para razonamiento: el checkpoint permite reproducir la fila de la Tabla 6 del artículo SA-MRPO ejecutando `scripts/eval_math.py` con `--ckpt noMushroom/samrpo-table6_adaptive-gd2po_hard_s43`, útil para comparar métodos de recompensa de longitud.
- Estudio de eficiencia de razonamiento: al estar entrenado con ventana de longitud (1024, 2048), sirve para analizar el compromiso entre precisión y tokens generados en problemas de MATH500 y AMC23, donde la longitud media ronda los 400-550 tokens.
- Línea base para ablaciones de semilla: al fijar la semilla 43 y una configuración concreta, permite medir la varianza entre semillas frente a otros checkpoints del mismo experimento.
- Evaluación de destilación de DeepSeek-R1 en modelos de 7B: útil para comparar cómo el ajuste RL modifica el comportamiento del distill Qwen-7B en benchmarks de matemáticas de competición.
- Generación de soluciones paso a paso en entornos educativos controlados: el modo de razonamiento con etiquetas think permite obtener explicaciones intermedias, aunque la precisión en AIME24 (13,33 %) limita su uso en problemas de máxima dificultad.
- Prototipado de pipelines de evaluación matemática: el repositorio incluye scripts (`prepare_matheval.py`, `eval_math.py`) que pueden integrarse en flujos de evaluación automática con soporte de tensor parallelism (`--tp`, 4 GPUs por defecto).

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precision (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 13,33 | 621 |
| AMC23 | 83 | 50,60 | 547 |
| MATH500 | 500 | 69,60 | 410 |
| Minerva | 272 | 24,26 | 419 |
| Media | — | 39,45 | 499 |

No se han publicado en la información disponible resultados comparativos frente a otros checkpoints del mismo experimento ni frente al modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 40 GB para inferencia cómoda.
- VRAM estimada en bf16/fp16: alrededor de 15-16 GB de pesos, viable en una GPU de 24 GB (RTX 4090, A10G, L4) con margen para contexto moderado.
- VRAM estimada en cuantización 4-bit (GPTQ/AWQ/GGUF Q4): aproximadamente 4-5 GB de pesos, cabe en GPUs consumer de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080).
- GPU recomendadas: A100 40/80 GB o H100 para evaluación con tensor parallelism (el script por defecto usa `--tp 4`); RTX 4090 para inferencia en fp16; GPUs de 8-12 GB para cuantización 4-bit.
- Opciones de despliegue: transformers (soporte nativo, según la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-gd2po_hard_s43 | 7,6B | No disponible | Media 39,45 % (AIME24 13,33 / AMC23 50,60 / MATH500 69,60 / Minerva 24,26) | MIT | Hugging Face (66 descargas, 0 likes) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6B | No disponible en esta ficha | No disponible en esta ficha | MIT | Hugging Face, ampliamente usado |
| Qwen2.5-Math-7B | 7,6B | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |

La comparativa se limita a estos datos porque la información proporcionada no incluye resultados de los modelos alternativos. El checkpoint es un derivado directo del primero de la tabla, por lo que la comparación natural es frente a su modelo base.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación con 66 descargas y 0 likes; no hay evidencia de uso en producción ni de validación externa más allá de la tabla de benchmarks de la model card.
- Precisión baja en problemas de competición de máxima dificultad: 13,33 % en AIME24 y 24,26 % en Minerva, lo que limita su uso en escenarios que exijan exactitud alta.
- Riesgo de alucinación en razonamiento matemático: como todo modelo de cadena de pensamiento, puede producir pasos intermedios plausibles pero incorrectos; no se documentan tasas de error por tipo de problema.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe más allá de lo heredado del modelo base.
- Longitud de contexto no confirmada en la información disponible; el entrenamiento usó un límite de 4096 tokens por respuesta, lo que sugiere que el uso previsto es de respuestas acotadas.
- Licencia MIT: permite uso comercial, pero el modelo base y este checkpoint se distribuyen sin garantías; conviene revisar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas en la model card.
- Los pesos en float32 ocupan 30,5 GB, lo que exige cuantización o hardware de gama alta para desplegarlo; no se publican cuantizaciones oficiales.
- No se documenta soporte de tool calling, agentes ni modalidades no textuales; no debe asumirse su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gd2po_hard_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (repositorio de código del autor, no se proporciona URL en la información disponible)
