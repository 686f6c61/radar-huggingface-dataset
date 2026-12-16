# noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s45

## Resumen

`samrpo-table6_adaptive-samrpo_g0.5_s45` es un checkpoint de investigación publicado por el usuario noMushroom, obtenido mediante ajuste fino con refuerzo (RL) sobre el modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. El entrenamiento aplica SA-MRPO (un método de optimización de política con múltiples recompensas) con un parámetro gamma de 0,5 y semilla 45, en un ajuste de "razonamiento adaptativo" que combina una recompensa de corrección con una recompensa cuadrática de longitud acotada entre 1024 y 2048 tokens. El objetivo es que el modelo resuelva problemas matemáticos manteniendo respuestas más cortas que las del modelo base.

El checkpoint se entrenó durante una época (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt y 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta. Los pesos se distribuyen en float32 y el repositorio ocupa 30,5 GB, lo que refleja el formato sin cuantizar. Es relevante como artefacto reproducible de un experimento de RL multiobjetivo: la model card vincula el checkpoint a la Tabla 6 y la Figura 2 (izquierda) de un artículo, e incluye una evaluación externa con precisión y longitud media de respuesta por benchmark.

Al tratarse de un checkpoint experimental con 56 descargas y sin likes, su interés principal es académico: permite reproducir y comparar el efecto de la penalización de longitud sobre el rendimiento matemático de un modelo destilado de 7,6 mil millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), ajuste fino con RL sobre DeepSeek-R1-Distill-Qwen-7B |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento usa un límite de respuesta de 4096 tokens |
| Tipos de cuantizacion | Pesos publicados en float32; no se documentan cuantizaciones oficiales (compatible con GGUF/AWQ/BnB mediante herramientas externas) |
| Idiomas soportados | No disponible (el modelo base DeepSeek-R1-Distill-Qwen-7B es multilingüe, pero no se declara en esta ficha) |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `DeepSeek-R1-Distill-Qwen-7B`, un transformer decoder-only de la familia Qwen2 con 7,6 mil millones de parámetros, destilado a partir de DeepSeek-R1 para razonamiento matemático y de código. Sobre ese modelo se aplica un ajuste fino con aprendizaje por refuerzo denominado SA-MRPO, con gamma = 0,5 y semilla 45. La recompensa combina dos términos: corrección de la respuesta y una penalización cuadrática de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, lo que constituye la variante "adaptive reasoning" del experimento.

El entrenamiento se realizó durante una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4096 tokens por respuesta. No se documenta en la información disponible el uso de RLHF, DPO ni detalles sobre la composición exacta del dataset más allá del nombre del conjunto. El checkpoint corresponde a la configuración `samrpo/configs/table6_adaptive.yaml` del código liberado y se referencia en la Tabla 6 y la Figura 2 (izquierda) del artículo asociado.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, heredados del modelo base destilado de DeepSeek-R1.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva) con cadenas de razonamiento acotadas en longitud.
- Generación de código y matemáticas aplicadas, según las capacidades del modelo base.
- Modo de razonamiento con etiquetas think, propio de la familia DeepSeek-R1.
- Conversación multi-turno (el tag `conversational` figura en los metadatos del Hub).
- Compatibilidad con text-generation-inference y endpoints del Hub (`endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; es un modelo solo de texto.

## Casos de uso

- Evaluación reproducible de RL multiobjetivo: el checkpoint sirve para replicar el experimento SA-MRPO con `samrpo/configs/table6_adaptive.yaml` y comparar la precisión y la longitud media de respuesta frente al modelo base en AIME24, AMC23, MATH500 y Minerva.
- Investigación sobre control de longitud en razonamiento: permite estudiar cómo la recompensa cuadrática acotada entre 1024 y 2048 tokens afecta a la precisión (42,64 % de media) y a la longitud media (695 tokens), un compromiso relevante para reducir coste de inferencia.
- Generación de soluciones matemáticas en pipelines educativos: con 74,20 % en MATH500 y una longitud media de 520 tokens, es adecuado para tutores automáticos que necesitan explicaciones paso a paso sin respuestas excesivamente largas.
- Benchmarking de métodos de RL: al estar vinculado a una tabla y figura concretas de un artículo, se usa como línea base para comparar variantes de SA-MRPO con distintos valores de gamma y semillas.
- Prototipado de asistentes de razonamiento en entornos de investigación: su licencia MIT y su tamaño de 7,6 B permiten desplegarlo en una sola GPU para experimentos internos sin restricciones comerciales.
- Análisis de calibración de recompensas: los resultados por benchmark (16,67 % en AIME24 frente a 74,20 % en MATH500) permiten estudiar la brecha entre problemas de competición y problemas de nivel escolar bajo una misma política entrenada.
- Integración en TGI o endpoints del Hub para demos: los tags `text-generation-inference` y `endpoints_compatible` facilitan servir el modelo como API para pruebas comparativas.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 16,67 | 1060 |
| AMC23 | 83 | 55,42 | 734 |
| MATH500 | 500 | 74,20 | 520 |
| Minerva | 272 | 24,26 | 467 |
| Media | | 42,64 | 695 |

No se han publicado en la información disponible resultados comparativos frente al modelo base ni frente a otros métodos de RL en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones y KV cache; requiere GPU de 40 GB o más (A100 40/80 GB, H100).
- En cuantización de 8 bits: en torno a 8-9 GB de pesos; en 4 bits: en torno a 4-5 GB, más overhead.
- GPU recomendadas: A100 40 GB u 80 GB, H100 para float32; RTX 4090 (24 GB) viable con cuantización de 8 o 4 bits.
- Cabe en GPU de consumo (RTX 3090, RTX 4090) únicamente con cuantización; no cabe en float32.
- Opciones de despliegue: transformers (ejemplo incluido en la model card con `device_map="auto"`), text-generation-inference (tag oficial), endpoints del Hub; vLLM, llama.cpp y Ollama no están documentados oficialmente, aunque el formato safetensors es convertible.
- El script de evaluación del autor usa `--tp` con 4 GPUs por defecto.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.5_s45 | 7,6 B | No disponible (límite de respuesta 4096) | Media 42,64 % en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face, 56 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (modelo base) | 7,6 B | No disponible en esta ficha | No disponible en la información proporcionada | MIT | Hugging Face |
| Qwen2-7B | 7,6 B | 32 768 tokens (según documentación pública de Qwen2) | No orientado específicamente a matemáticas | Apache 2.0 (según documentación pública) | Hugging Face |

La comparación directa con el modelo base no puede cuantificarse porque la model card no incluye sus resultados en los mismos benchmarks. La única referencia objetiva es la tabla de evaluación externa del propio checkpoint.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación (56 descargas, 0 likes) sin validación en producción; no debe tratarse como un modelo listo para uso comercial sin evaluación propia.
- Riesgo de alucinación en razonamiento matemático: la precisión en AIME24 (16,67 %) y Minerva (24,26 %) es baja, y las cadenas de razonamiento pueden contener pasos incorrectos aunque la respuesta final sea correcta o viceversa.
- La recompensa de longitud acotada entre 1024 y 2048 tokens puede sesgar las respuestas hacia esa franja, con posible truncamiento de razonamientos que necesiten más tokens.
- El límite de entrenamiento de 4096 tokens por respuesta restringe la profundidad de razonamiento en problemas muy largos.
- Idiomas soportados no declarados en la ficha; aunque el modelo base es multilingüe, no hay garantía documentada para este checkpoint.
- Licencia MIT heredada del modelo base: permite uso comercial, pero conviene verificar las condiciones del modelo base y del dataset DeepScaleR-Preview.
- Los pesos se publican en float32 (30,5 GB), lo que dificulta el despliegue sin cuantizar; no hay versiones GGUF o AWQ oficiales.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El método SA-MRPO y el artículo asociado no están referenciados con enlace en la model card; la reproducibilidad depende del repositorio de código mencionado (`samrpo/configs/table6_adaptive.yaml`), cuyo enlace no se incluye.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.5_s45
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Artículo, repositorio de código y demos del método SA-MRPO: no disponibles en la información proporcionada.
