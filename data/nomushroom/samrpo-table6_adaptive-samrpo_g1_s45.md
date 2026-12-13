# noMushroom/samrpo-table6_adaptive-samrpo_g1_s45

## Resumen

samrpo-table6_adaptive-samrpo_g1_s45 es un checkpoint experimental de investigación publicado por el usuario noMushroom en Hugging Face. Se trata de un ajuste fino mediante aprendizaje por refuerzo del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de aproximadamente 7.600 millones de parámetros derivado de la familia Qwen2. El modelo aplica SA-MRPO (una variante de optimización de política con múltiples recompensas) orientada a tareas de razonamiento matemático, con un esquema de recompensa que combina corrección y una penalización cuadrática de longitud.

El objetivo del experimento es controlar la longitud de las respuestas de razonamiento: en lugar de dejar que el modelo genere cadenas de pensamiento arbitrariamente largas, se le entrena para que produzca respuestas correctas dentro de una ventana objetivo de entre 1024 y 2048 tokens. El checkpoint corresponde a la configuración adaptativa (γ = 1) con semilla 45, documentada como parte de la Tabla 6 y la Figura 2 del trabajo asociado.

Es relevante como artefacto de reproducibilidad para investigadores que estudian el equilibrio entre precisión y eficiencia en tokens de razonamiento. No es un modelo pensado para producción generalista: es un checkpoint de un experimento concreto, con cero descargas y sin documentación de idiomas, y su interés es principalmente académico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), ajustado con RL (SA-MRPO) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (límite de respuesta de 4.096 tokens en entrenamiento y evaluación) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; compatible con cuantización estándar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer denso de arquitectura Qwen2 con 7.615.616.512 parámetros, destilado por DeepSeek a partir de su modelo R1. Sobre esta base se aplica un ajuste fino con aprendizaje por refuerzo mediante SA-MRPO con γ = 1. La recompensa combina dos señales: corrección de la respuesta y una recompensa cuadrática de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, lo que empuja al modelo hacia cadenas de razonamiento de longitud intermedia.

El entrenamiento consistió en una época (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un límite de respuesta de 4.096 tokens. Los pesos finales se publican en float32. No se detalla en la información disponible la composición completa del dataset, el uso de DPO u otras fases de alineamiento, ni innovaciones de decodificación específicas más allá del esquema de recompensa descrito.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, heredado de la destilación de R1.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva) con cadenas de razonamiento acotadas por el entrenamiento.
- Control implícito de la longitud de respuesta: el modelo tiende a producir razonamientos dentro de la ventana 1024-2048 tokens, con una media observada de 998 tokens en evaluación.
- Generación conversacional (etiqueta conversational en el Hub).
- Compatible con text-generation-inference y endpoints compatibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning fuera del razonamiento matemático: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo thinking: el modelo base emplea etiquetas think en sus trazas de razonamiento; este checkpoint no documenta cambios al respecto.

## Casos de uso

- Investigación en RL para LLM: sirve como punto de comparación reproducible para estudiar cómo afecta una recompensa de longitud cuadrática a la precisión en matemáticas, usando el script `samrpo.evaluate` incluido en el release de código.
- Reproducción de resultados académicos: permite verificar las cifras de la Tabla 6 y la Figura 2 del trabajo SA-MRPO con la configuración `table6_adaptive.yaml`.
- Evaluación de eficiencia en tokens de razonamiento: útil para medir el coste computacional de la inferencia cuando se impone un presupuesto de longitud, gracias a la media de 998 tokens por respuesta.
- Generación de soluciones matemáticas paso a paso en entornos educativos experimentales: el modelo produce razonamientos estructurados y acotados, adecuados para prototipos de tutoría automática.
- Baseline para ablation studies: al ser un checkpoint con semilla fija (45) y configuración conocida, sirve como referencia frente a otras variantes de SA-MRPO o de RLHF.
- Pruebas de pipelines de evaluación: integrable en harness de benchmarks matemáticos (AIME24, AMC23, MATH500, Minerva) para validar infraestructura de evaluación con decodificación greedy y límite de 4.096 tokens.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4.096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 26,67 | 1847 |
| AMC23 | 83 | 56,63 | 956 |
| MATH500 | 500 | 76,60 | 650 |
| Minerva | 272 | 27,94 | 538 |
| Media | — | 46,96 | 998 |

No se han publicado en la información disponible resultados comparativos frente a otros checkpoints de SA-MRPO ni frente al modelo base en las mismas condiciones.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPUs de 40 GB o más (A100 40/80 GB, H100).
- En bfloat16 (no publicado, pero convertible): unos 15,3 GB de pesos, viable en RTX 4090 (24 GB) con margen limitado para contexto largo.
- En cuantización de 8 bits: alrededor de 8 GB; en 4 bits, alrededor de 4 GB, lo que permite ejecución en GPUs consumer de 8-12 GB mediante llama.cpp, Ollama o vLLM con cuantización.
- Despliegue recomendado: transformers con `device_map="auto"`, text-generation-inference o vLLM para serving; llama.cpp/Ollama si se generan cuantizaciones GGUF.
- Latencia y throughput: no disponibles. Como referencia, el límite de respuesta de 4.096 tokens y la media de 998 tokens implican generaciones relativamente largas en tareas matemáticas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MATH500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive (este) | 7,6 B | no disponible | 76,60 % | MIT | Hugging Face, 0 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6 B | no disponible | no disponible en esta ficha | MIT | Hugging Face, ampliamente usado |
| Otras variantes SA-MRPO del mismo autor | 7,6 B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks del modelo base en la información proporcionada, por lo que la comparación cuantitativa directa no es posible. La comparativa con modelos de otros laboratorios del mismo tamaño (por ejemplo, Qwen2.5-Math-7B) no está disponible en la información consultada.

## Limitaciones y advertencias

- Checkpoint experimental sin descargas ni validación comunitaria: no hay evidencia de uso en producción.
- Entrenado exclusivamente para razonamiento matemático; su rendimiento en otras tareas (código, conversación general, agentes) no está documentado y puede degradarse respecto al base.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados, especialmente en problemas fuera de la distribución de DeepScaleR-Preview.
- Longitud de contexto no declarada; el entrenamiento y la evaluación usan un límite de 4.096 tokens de respuesta, lo que condiciona el uso con prompts y contextos largos.
- Idiomas no declarados: no hay garantía de calidad multilingüe más allá de la herencia del modelo base.
- Licencia MIT, que permite uso comercial, pero sin garantías del autor ni soporte; conviene verificar la licencia del modelo base y de los datos de entrenamiento antes de un despliegue comercial.
- Los pesos en float32 ocupan 30,5 GB, lo que exige hardware de gama alta o conversión previa a bfloat16/cuantización.
- Las cifras de benchmarks corresponden a decodificación greedy con un límite concreto; no deben extrapolarse a otras configuraciones de muestreo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g1_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración del experimento: `samrpo/configs/table6_adaptive.yaml` (referenciada en la model card; repositorio de código no enlazado en la información disponible)
- Paper, blog o demo del método SA-MRPO: no disponible en la información proporcionada.
