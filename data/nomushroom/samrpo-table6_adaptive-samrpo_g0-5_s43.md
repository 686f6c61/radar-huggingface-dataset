# noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s43

## Resumen

samrpo-table6_adaptive-samrpo_g0.5_s43 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (una variante de optimización de política con múltiples recompensas). Parte del modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un transformer denso de aproximadamente 7.610 millones de parámetros destilado de DeepSeek-R1 sobre la arquitectura Qwen2. El checkpoint concreto corresponde a la configuración adaptativa de razonamiento con γ = 0.5 y semilla 43, empleada en la Tabla 6 y la Figura 2 del trabajo asociado.

El objetivo del entrenamiento es ajustar el comportamiento de razonamiento matemático del modelo mediante aprendizaje por refuerzo con una recompensa compuesta: corrección de la respuesta más una penalización cuadrática sobre la longitud de la respuesta, con un rango objetivo de entre 1024 y 2048 tokens. Se entrenó durante una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens de respuesta.

Es relevante como artefacto reproducible para quien investigue RL aplicado a modelos de razonamiento y quiera comparar políticas con control de longitud. No es un modelo pensado para producción: es un checkpoint de un experimento académico, con cero descargas y sin datos de idiomas declarados, distribuido en float32 bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), base DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 (7,61 mil millones) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (límite de respuesta entrenado: 4096 tokens) |
| Tipos de cuantizacion | pesos publicados en float32; no se declaran cuantizaciones oficiales (compatible con GGUF/AWQ vía herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint DeepSeek-R1-Distill-Qwen-7B: un transformer decoder-only denso con atención por cabezas agrupadas (GQA) y RoPE, sin mezcla de expertos. Sobre esa base, el autor aplica SA-MRPO, un método de optimización de política con múltiples recompensas. La configuración concreta combina una recompensa de corrección con una recompensa cuadrática de longitud, fijando el objetivo en el intervalo (L_min, L_max) = (1024, 2048) tokens; el hiperparámetro γ = 0.5 controla el peso relativo de ambas señales.

El entrenamiento se realizó durante una época (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas muestreadas por prompt, 256 prompts por paso y tasa de aprendizaje de 1e-6, limitando la respuesta a 4096 tokens. La semilla empleada fue 43. No se documentan en la información disponible detalles sobre la composición exacta del dataset, la presencia de RLHF/DPO adicional ni innovaciones de decodificación (por ejemplo, decodificación especulativa). El checkpoint publicado corresponde a la política final en float32.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, heredado del modelo destilado de DeepSeek-R1.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva) con cadenas de razonamiento acotadas por el entrenamiento a un rango de longitud objetivo.
- Control de longitud de respuesta inducido por la recompensa cuadrática: el modelo tiende a producir respuestas más cortas que el base en problemas fáciles.
- Generación conversacional (tag `conversational` en la model card).
- Compatibilidad con text-generation-inference y endpoints compatibles según los tags del repositorio.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no documentado; el modelo base emplea etiquetas think, pero esta ficha no confirma su comportamiento tras el ajuste.

## Casos de uso

- Investigación en RL para razonamiento: reproducir el experimento SA-MRPO con la configuración `samrpo/configs/table6_adaptive.yaml` y comparar políticas con distintas semillas y valores de γ.
- Estudio de control de longitud en cadena de pensamiento: analizar cómo la recompensa cuadrática (1024-2048 tokens) reduce la verbosidad en comparación con el modelo base, útil para diseñar políticas de eficiencia en inferencia.
- Evaluación comparativa de checkpoints: usar el script `python -m samrpo.evaluate` para medir precisión y longitud media de respuesta en AIME24, AMC23, MATH500 y Minerva.
- Generación de soluciones matemáticas paso a paso en entornos educativos experimentales, aprovechando la media de 729 tokens de respuesta observada en evaluación.
- Base para ajuste fino posterior en dominios matemáticos específicos, partiendo de un checkpoint ya alineado hacia respuestas correctas y concisas.
- Prototipado de pipelines de generación con transformers y TGI en entornos de investigación, dado que los pesos están en safetensors y float32.
- Ablación de hiperparámetros de RL: comparar esta política (γ = 0.5, semilla 43) con otras del mismo estudio para aislar el efecto de la semilla y del peso de la recompensa de longitud.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 23,33 | 1059 |
| AMC23 | 83 | 56,63 | 755 |
| MATH500 | 500 | 72,80 | 578 |
| Minerva | 272 | 25,74 | 523 |
| Media | — | 44,62 | 729 |

No se proporcionan resultados comparativos con el modelo base ni con otras políticas del estudio en la información disponible.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPU de 40 GB o superior (A100 40/80 GB, H100).
- En bf16/fp16 (conversión manual): alrededor de 15-16 GB de VRAM, viable en RTX 4090 (24 GB) o A6000 (48 GB).
- En cuantización de 8 bits: unos 8 GB; en 4 bits (GGUF Q4): aproximadamente 4-5 GB, cabe en RTX 3060/4060 Ti de 8-12 GB y en GPUs consumer de gama media.
- Despliegue: transformers (soporte nativo), text-generation-inference (tag `text-generation-inference`), llama.cpp/Ollama mediante conversión a GGUF, y vLLM con conversión a fp16.
- Latencia y throughput: no disponibles. La longitud media de respuesta de 729 tokens en evaluación sugiere una carga de generación moderada, pero no se publican métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media (4 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive (este) | 7,61 B | no disponible | 44,62 % | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-7B (base) | 7,61 B | 32 K (heredado, no confirmado aquí) | no disponible en esta ficha | MIT | Hugging Face |
| Otras políticas SA-MRPO del mismo estudio | 7,61 B | no disponible | no disponible | MIT | Hugging Face (repositorio del autor) |

No se dispone de datos de benchmarks del modelo base ni de otras alternativas en la información proporcionada, por lo que la comparación cuantitativa queda limitada al checkpoint evaluado.

## Limitaciones y advertencias

- Checkpoint de investigación con cero descargas y cero likes: no hay evidencia de uso en producción ni validación comunitaria.
- Sin datos declarados de idiomas: el soporte multilingüe no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de razonamiento destilados; la recompensa de corrección no elimina errores en problemas fuera de distribución.
- El ajuste se realizó únicamente sobre DeepScaleR-Preview (matemáticas): el rendimiento en dominios generales puede degradarse respecto al base.
- La ventana de contexto no está documentada; el límite de 4096 tokens corresponde a la respuesta durante el entrenamiento, no al contexto de entrada.
- Pesos en float32 (30,5 GB): requiere conversión o cuantización para despliegue en hardware consumer.
- Aunque la licencia es MIT, conviene verificar las condiciones del modelo base y del dataset DeepScaleR-Preview antes de un uso comercial.
- No se documentan sesgos específicos, pero al ser un derivado de un modelo entrenado principalmente en inglés y chino, el comportamiento en castellano no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s43
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento: `samrpo/configs/table6_adaptive.yaml` (referenciada en la model card; no se proporciona URL del repositorio de código)
- Script de evaluación: `python -m samrpo.evaluate` (referenciado en la model card; no se proporciona URL)
