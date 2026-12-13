# noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s44

## Resumen

samrpo-table6_adaptive-samrpo_g0.5_s44 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de los experimentos SA-MRPO (una variante de optimización de política con múltiples recompensas). Se construye sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-7B, un modelo denso de 7.615.616.512 parámetros derivado de la familia Qwen2 y destilado desde DeepSeek-R1. El objetivo del entrenamiento es el razonamiento matemático con control adaptativo de la longitud de respuesta: se combina una recompensa de corrección con una recompensa cuadrática de longitud acotada entre 1024 y 2048 tokens.

El checkpoint corresponde a la configuración γ = 0,5 con semilla 44, y se emplea en la Tabla 6 y la Figura 2 (izquierda) del artículo asociado al código de SA-MRPO. No es un modelo pensado para producción, sino un artefacto reproducible de un estudio sobre cómo penalizar respuestas excesivamente largas sin degradar la precisión. Su interés actual reside en que documenta de forma explícita el compromiso entre precisión y número de tokens generados en benchmarks de matemáticas.

La relevancia práctica es doble: por un lado, ofrece pesos en float32 listos para evaluar con transformers; por otro, permite reproducir exactamente un punto del barrido experimental (149 pasos, 4 respuestas por prompt, 256 prompts por paso, learning rate 1e-6). La licencia MIT facilita su reutilización, aunque su naturaleza de checkpoint de investigación limita el uso comercial responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (destilado de DeepSeek-R1) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (limite de respuesta en entrenamiento: 4096 tokens) |
| Tipos de cuantizacion | pesos publicados en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base DeepSeek-R1-Distill-Qwen-7B: un transformer decoder-only denso de la familia Qwen2 con 7.615.616.512 parámetros. Sobre él se aplica un ajuste con aprendizaje por refuerzo mediante SA-MRPO, un método de optimización de política con múltiples recompensas. La configuración concreta de este checkpoint usa γ = 0,5 y una recompensa compuesta por dos términos: corrección de la respuesta y una penalización cuadrática de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, lo que se denomina razonamiento adaptativo.

El entrenamiento se realizó durante una época (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, learning rate de 1e-6 y un límite de 4096 tokens por respuesta. La semilla empleada fue 44. El repositorio contiene la política final en float32. No se documentan en la información disponible detalles sobre la composición exacta del dataset, el proceso de RLHF/DPO previo ni innovaciones de decodificación (como decodificación especulativa o atención lineal); el modelo hereda las características del base.

## Capacidades

- Generación de texto y razonamiento paso a paso, heredado del destilado de DeepSeek-R1 (etiquetas think en el modelo base).
- Razonamiento matemático: es la capacidad objetivo del entrenamiento, evaluada en AIME24, AMC23, MATH500 y Minerva.
- Control de longitud de respuesta: el entrenamiento con recompensa cuadrática de longitud favorece respuestas más concisas dentro de un rango objetivo.
- Generación conversacional (tag conversational en el repositorio).
- Compatibilidad con text-generation-inference y endpoints (tags endpoints_compatible, text-generation-inference).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning más allá del razonamiento matemático: no documentadas.
- Capacidades multilingües: no disponibles.
- Visión o audio: no disponibles.

## Casos de uso

- Evaluación reproducible de métodos de RL: el checkpoint permite reproducir el punto exacto (γ = 0,5, semilla 44) de la Tabla 6 del artículo SA-MRPO, usando el comando `python -m samrpo.evaluate --model ...` incluido en el release de código.
- Investigación sobre eficiencia en razonamiento: sirve para estudiar cómo una penalización de longitud acota la verbosidad (media de 659 tokens en la evaluación externa) manteniendo precisión aceptable en MATH500 (71,60 %).
- Línea base para experimentos de destilación: al partir de DeepSeek-R1-Distill-Qwen-7B, es útil como referencia para comparar ajustes posteriores con otras semillas o valores de γ.
- Generación de soluciones matemáticas con presupuesto de tokens: en pipelines donde el coste por respuesta importa, el modelo produce respuestas más cortas que un R1 completo, adecuado para entornos con límite de latencia.
- Docencia y análisis de trazas de razonamiento: permite inspeccionar cadenas de razonamiento acotadas para estudiar errores típicos en problemas de competición (AIME, AMC).
- Prototipado de asistentes de matemáticas en investigación: con licencia MIT y pesos en safetensors, se puede integrar en cuadernos y servicios de pruebas sin restricciones de licencia.
- Comparación de checkpoints dentro de un barrido: al existir variantes por semilla y γ en el mismo espacio de nombres, facilita análisis de varianza entre ejecuciones.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 16,67 | 971 |
| AMC23 | 83 | 59,04 | 713 |
| MATH500 | 500 | 71,60 | 498 |
| Minerva | 272 | 27,21 | 454 |
| Media | — | 43,63 | 659 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos (7,615 mil millones de parámetros × 4 bytes), más overhead de activaciones y caché KV; en la práctica requiere GPUs de 40 GB o más (A100 40GB/80GB, H100).
- En bfloat16 los pesos ocuparían unos 15,2 GB, lo que permitiría ejecución en una RTX 4090 (24 GB) o A6000 (48 GB) con margen para contexto moderado; esta conversión no está documentada por el autor.
- Cuantizaciones de 8 o 4 bits (por ejemplo, vía bitsandbytes o GPTQ) no se distribuyen en el repositorio, pero reducirían el requisito a rangos de 8-16 GB y 4-8 GB respectivamente, aunque no hay validación publicada.
- Opciones de despliegue: transformers (soporte oficial en la model card), text-generation-inference (etiqueta endpoints_compatible) y, presumiblemente, vLLM por compatibilidad con Qwen2; llama.cpp/Ollama requerirían conversión a GGUF no incluida.
- Latencia y throughput estimados: no disponibles. La media de 659 tokens por respuesta en evaluación sugiere una carga moderada comparada con modelos de razonamiento más verbosos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MATH500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.5_s44 | 7,62 B | no disponible | 71,60 % | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,62 B | no disponible en esta ficha | no disponible en esta ficha | MIT | Hugging Face |
| Qwen2.5-Math-7B | ~7,6 B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento queda limitada al checkpoint evaluado.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una única semilla y configuración; no se han publicado intervalos de confianza ni análisis de varianza entre semillas.
- Precisión moderada en AIME24 (16,67 %) y Minerva (27,21 %), lejos de modelos de razonamiento de mayor escala; no debe presentarse como estado del arte.
- Riesgo de alucinación inherente a los modelos destilados de razonamiento, especialmente en problemas fuera del dominio matemático.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Longitud de contexto no especificada en la información disponible; el límite de 4096 tokens se refiere a la generación durante el entrenamiento, no necesariamente a la ventana del modelo.
- Pesos en float32 con un repositorio de 30,5 GB, lo que encarece el almacenamiento y la descarga.
- Aunque la licencia es MIT, al derivar de un modelo base conviene verificar las condiciones de dicho base antes de un uso comercial.
- No hay garantías de soporte, mantenimiento ni actualizaciones por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
