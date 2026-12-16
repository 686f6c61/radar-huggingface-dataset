# noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s43

## Resumen

samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s43 es un checkpoint experimental de ajuste fino publicado por el usuario noMushroom, derivado del modelo base Qwen/Qwen2.5-3B-Instruct. Se trata de la política final obtenida tras aplicar SA-MRPO (una variante de optimización de política con múltiples recompensas) sobre el conjunto de datos matemáticos DeepScaleR-Preview, con una recompensa compuesta de corrección y una penalización cuadrática de longitud con límites (L_min, L_max) = (1000, 4000) tokens.

El modelo tiene 3.397.103.616 parámetros (aproximadamente 3,4 mil millones) y se distribuye en formato safetensors en float32, con un tamaño de repositorio de 13,6 GB. Su relevancia es fundamentalmente de investigación: reproduce la ejecución de referencia sin corrupción de la Figura 4 del proyecto SA-MRPO, con semilla 43 y γ = 0.25, lo que permite estudiar cómo afecta una recompensa de longitud cuadrática al comportamiento de razonamiento matemático de un modelo de 3B.

No es un modelo destinado a producción generalista, sino un artefacto reproducible para comparar métodos de RL multi-recompensa. La licencia heredada del modelo base es Qwen Research, con restricciones para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 (~3,4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero la ficha del checkpoint no lo declara) |
| Tipos de cuantizacion | No disponible (el repositorio contiene pesos en float32; no se publican variantes cuantizadas) |
| Idiomas soportados | No disponible (heredados del modelo base, no declarados en la ficha) |
| Licencia | qwen-research (Other, enlazada a la licencia de Qwen2.5-3B-Instruct) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y embeddings rotatorios (RoPE), con aproximadamente 3,4 mil millones de parámetros. Sobre esa base se aplica un ajuste fino mediante SA-MRPO, un método de optimización de política con múltiples recompensas, configurado con γ = 0.25 y semilla 43.

El entrenamiento se realizó durante una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un límite de respuesta de 4.096 tokens. La señal de recompensa combina corrección y una penalización cuadrática de longitud con ventana (L_min, L_max) = (1000, 4000) tokens. El checkpoint corresponde a la ejecución de referencia sin corrupción de la Figura 4 del proyecto, identificada en el código como `samrpo/configs/figure4_corrupted_length.yaml`. No se documenta en la información disponible si hubo fases adicionales de RLHF o DPO más allá de este proceso de RL.

## Capacidades

- Generación de texto y razonamiento matemático, orientado por el entrenamiento en DeepScaleR-Preview.
- Resolución de problemas matemáticos de varios pasos con respuestas de longitud controlada (ventana de 1000 a 4000 tokens en la recompensa).
- Conversación multi-turno heredada del modelo base Qwen2.5-3B-Instruct (etiqueta `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada para este checkpoint (el modelo base lo soporta, pero no se declara aquí).
- Capacidades de agente y razonamiento multi-paso: no documentadas específicamente para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido: no se menciona explícitamente; el entrenamiento con respuestas de hasta 4.096 tokens sugiere cadenas de razonamiento largas, pero no se declara un modo think dedicado.

## Casos de uso

- Investigación en RL multi-recompensa: el checkpoint sirve como referencia reproducible (semilla 43, γ = 0.25) para comparar SA-MRPO frente a variantes con recompensa de longitud corrupta en la Figura 4 del proyecto.
- Estudio de control de longitud en razonamiento: permite analizar cómo una penalización cuadrática en la ventana (1000, 4000) tokens modifica la verbosidad y la precisión en problemas matemáticos.
- Evaluación de matemáticas con el código del proyecto: se puede ejecutar `scripts/prepare_matheval.py` y `scripts/eval_math.py --ckpt ...` para reproducir las métricas de MathEval registradas en `matheval.csv`.
- Ajuste fino posterior como punto de partida: al estar en float32 y con la arquitectura estándar de Qwen2, es adecuado como inicialización para experimentos de RL o SFT adicionales sobre tareas matemáticas.
- Análisis de sesgos inducidos por recompensas: útil para estudiar si la penalización de longitud provoca respuestas truncadas o degradación en problemas que requieren cadenas largas.
- Despliegue experimental con transformers: mediante `AutoModelForCausalLM` y `device_map="auto"` se puede integrar en pipelines de evaluación internos con text-generation-inference o endpoints compatibles, según las etiquetas del repositorio.
- Comparación de políticas en benchmarks de matemáticas: permite contrastar la política entrenada con SA-MRPO frente al modelo base Qwen2.5-3B-Instruct en el mismo conjunto de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para los pesos, más overhead de activaciones y KV cache; en la práctica se recomienda al menos 16-24 GB para secuencias largas.
- Si se convierte a bf16/fp16: unos 6,8 GB de pesos, lo que permite inferencia en GPUs de 12-16 GB.
- En cuantización de 8 bits: aproximadamente 3,4 GB; en 4 bits: aproximadamente 1,7-2 GB (estimaciones basadas en el número de parámetros, no publicadas por el autor).
- GPUs recomendadas: A100 40/80 GB o H100 para evaluación fiable con secuencias de hasta 4.096 tokens; RTX 4090 (24 GB) es suficiente en bf16; RTX 3090 (24 GB) también; GPUs consumer de 12 GB (RTX 3060 12 GB, RTX 4070) requieren cuantización.
- Opciones de despliegue: transformers (soporte nativo, indicado en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles (etiqueta `endpoints_compatible`). No se documenta soporte explícito de llama.cpp, Ollama o vLLM, aunque al ser arquitectura Qwen2 son compatibles en la práctica.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s43 | ~3,4B | no disponible | SA-MRPO sobre DeepScaleR-Preview (149 pasos) | qwen-research | Hugging Face, 25 descargas |
| Qwen/Qwen2.5-3B-Instruct | ~3,1B (3,09B) | 32.768 tokens (modelo base) | SFT + RLHF de Qwen | qwen-research | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B | ~3,1B | 32.768 tokens | Preentrenamiento | qwen-research | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | 32.768 tokens | Destilación de R1 sobre Qwen2.5 | MIT | Hugging Face |

La comparación directa con el modelo base es la más relevante: este checkpoint añade una fase de RL con recompensa de longitud sobre Qwen2.5-3B-Instruct, pero no publica métricas que permitan cuantificar la mejora o el deterioro respecto al base. Frente a destilados de razonamiento como DeepSeek-R1-Distill-Qwen-1.5B, la diferencia principal es el método de entrenamiento (RL multi-recompensa frente a destilación) y la licencia (qwen-research frente a MIT).

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación, no un modelo validado para producción; el autor lo describe como parte de la Figura 4 de un proyecto de SA-MRPO.
- No se publican resultados de benchmarks ni comparaciones cuantitativas con el modelo base, por lo que no se puede afirmar mejora en precisión matemática.
- La recompensa de longitud con ventana (1000, 4000) tokens puede inducir respuestas truncadas o artificialmente extendidas en problemas que requieran cadenas más cortas o más largas.
- Licencia qwen-research: restringe el uso comercial; cualquier despliegue comercial requiere revisar los términos de la licencia de Qwen2.5-3B-Instruct.
- Idiomas soportados no declarados en la ficha; el comportamiento multilingüe depende enteramente del modelo base.
- Riesgo de alucinación propio de un modelo de 3B sin datos específicos de evaluación; no se han publicado análisis de sesgos.
- El repositorio ocupa 13,6 GB en float32, lo que dificulta su uso en entornos con almacenamiento o ancho de banda limitados.
- Solo 25 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación independiente.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento dedicados para este checkpoint concreto.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-samrpo_g0.25_p0_s43
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- No se han encontrado en la información proporcionada enlaces a paper, blog, repositorio de código o demo adicionales.
