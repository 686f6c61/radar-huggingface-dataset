# noMushroom/samrpo-table6_adaptive-dvao_s45

## Resumen

samrpo-table6_adaptive-dvao_s45 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (un método de aprendizaje por refuerzo con múltiples recompensas). Parte del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), y se ha afinado con la técnica DVAO y una configuración de razonamiento adaptativo que combina una recompensa de corrección con una recompensa cuadrática de longitud, acotada entre 1024 y 2048 tokens de respuesta.

El modelo no introduce una arquitectura nueva: hereda la de Qwen2 sobre la que se destiló DeepSeek-R1, con un contexto de 4096 tokens en la configuración de entrenamiento y evaluación. Su interés es fundamentalmente metodológico, ya que sirve como evidencia empírica para las tablas 4 y 6 y las figuras 2-3 del artículo asociado al código de SA-MRPO, y permite reproducir y auditar los resultados del entrenamiento.

Se distribuye en float32 con licencia MIT, sin datos publicados sobre idiomas soportados más allá del inglés implícito en los benchmarks matemáticos. Es un artefacto de investigación, no un modelo orientado a producción, y su relevancia actual radica en el estudio del control de la longitud de razonamiento mediante recompensas multiobjetivo en modelos de 7B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, base DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 (aprox. 7,6B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (límite de respuesta en entrenamiento y evaluación; contexto nativo del base no especificado en la información) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de tipo decoder-only con la arquitectura Qwen2, heredada del destilado DeepSeek-R1-Distill-Qwen-7B. El entrenamiento se realizó con aprendizaje por refuerzo (SA-MRPO) usando la variante DVAO, con semilla 45, durante una época (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt y 256 prompts por paso, tasa de aprendizaje 1e-6 y un límite de respuesta de 4.096 tokens. La configuración de recompensa es adaptativa: corrección más una recompensa cuadrática de longitud con (L_min, L_max) = (1024, 2048) tokens, lo que empuja al modelo a producir razonamientos dentro de esa banda.

La innovación destacable no está en la arquitectura sino en el esquema de optimización: el uso de múltiples recompensas (corrección y control de longitud) para modular la extensión del razonamiento, un problema relevante en modelos de razonamiento donde respuestas excesivamente largas incrementan el coste de inferencia. No se especifica en la información disponible si hubo RLHF, DPO u otras fases adicionales, ni la composición detallada del dataset más allá de DeepScaleR-Preview.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso, heredado del destilado de DeepSeek-R1.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva), con respuestas acotadas en longitud por el esquema de recompensa.
- Razonamiento adaptativo: el entrenamiento busca respuestas dentro de una banda de 1024 a 2048 tokens.
- Conversación multi-turno (etiqueta conversational en el repositorio).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible en la información.
- Modo thinking con etiquetas think: heredado del base DeepSeek-R1-Distill, aunque no se detalla en la model card.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Investigación en RL para modelos de razonamiento: sirve como checkpoint reproducible (semilla 45, 149 pasos) para comparar el efecto de recompensas de longitud en la extensión del razonamiento frente a otros checkpoints de la misma tabla.
- Evaluación de control de longitud: permite medir cómo la recompensa cuadrática (L_min, L_max) = (1024, 2048) afecta a la media de tokens generados (516 en promedio según el autor) manteniendo precisión en matemáticas.
- Reproducción de resultados académicos: con el comando `python -m samrpo.evaluate` se puede replicar la evaluación externa sobre AIME24, AMC23, MATH500 y Minerva.
- Generación de soluciones matemáticas con coste controlado: adecuado para pipelines donde se necesita razonamiento correcto sin respuestas desproporcionadamente largas, gracias a la banda de longitud entrenada.
- Fine-tuning posterior como base de razonamiento: al ser un modelo de 7B con licencia MIT, puede servir de punto de partida para ajustes específicos de dominio en investigación.
- Despliegue experimental en TGI o endpoints compatibles: útil para pruebas de integración en entornos de investigación con requisitos de licencia permisiva.
- Estudio de sesgos y alucinación en modelos de razonamiento destilados: al ser un checkpoint intermedio, permite analizar cómo el RL afecta a la fidelidad del razonamiento.

## Benchmarks y rendimiento

Resultados publicados por el autor, decodificación greedy con límite de 4.096 tokens:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 16,67 | 640 |
| AMC23 | 83 | 53,01 | 594 |
| MATH500 | 500 | 70,80 | 426 |
| Minerva | 272 | 28,31 | 403 |
| Media | — | 42,20 | 516 |

No se han publicado en la información disponible comparaciones directas con otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 30,5 GB solo para pesos (7,6B × 4 bytes), más overhead de activaciones y caché KV; se recomienda GPU de 40 GB o superior (A100 40GB, A100 80GB, H100).
- En bf16/fp16 (no publicado como checkpoint, pero convertible): unos 15,3 GB de pesos, viable en RTX 4090 (24 GB) o A6000 (48 GB).
- En cuantización de 8 bits: unos 7,6 GB; en 4 bits: unos 3,8 GB, lo que permitiría ejecución en GPUs consumer de 8-12 GB, aunque no se distribuyen cuantizaciones oficiales.
- Despliegue: transformers (soporte nativo), text-generation-inference (etiqueta endpoints_compatible); vLLM, llama.cpp u Ollama no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. Como referencia, las respuestas medias son de 516 tokens, lo que reduce el coste frente a razonamientos más largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media en benchmarks del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-dvao_s45 | 7,6B | 4.096 (límite de respuesta) | 42,20 % (AIME24/AMC23/MATH500/Minerva) | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6B | no disponible en la información | no disponible en la información | MIT | Hugging Face |
| Qwen2.5-7B | 7,6B | no disponible en la información | no disponible en la información | Apache 2.0 (según el modelo original) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Es un checkpoint de investigación con 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria ni mantenimiento garantizado.
- Precisión modesta en matemáticas de competición (16,67 % en AIME24), muy por debajo de modelos de razonamiento de mayor tamaño.
- Riesgo de alucinación inherente a los modelos destilados de R1; no se han publicado evaluaciones de fidelidad del razonamiento.
- Idiomas soportados no declarados; el entrenamiento y la evaluación se centran en problemas matemáticos en inglés, por lo que el rendimiento en castellano es incierto.
- Contexto limitado a 4.096 tokens en la configuración de entrenamiento y evaluación; no apto para tareas de contexto largo.
- No se distribuyen cuantizaciones ni versiones en bf16; el repositorio ocupa 30,5 GB en float32.
- Sesgos conocidos: no disponibles en la información.
- Licencia MIT permisiva para uso comercial, pero al ser un artefacto de investigación sin garantías, su uso en producción requiere validación propia.
- La model card no documenta el dataset completo ni posibles filtraciones de benchmarks en DeepScaleR-Preview.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-dvao_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Código de SA-MRPO: no disponible en la información (se menciona `samrpo/configs/table6_adaptive.yaml` y `python -m samrpo.evaluate`, pero sin URL)
- Paper: no disponible en la información
- Demo: no disponible en la información
