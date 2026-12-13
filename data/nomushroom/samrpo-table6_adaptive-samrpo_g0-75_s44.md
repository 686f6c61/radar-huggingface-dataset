# noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s44

## Resumen

samrpo-table6_adaptive-samrpo_g0.75_s44 es un checkpoint de investigación publicado por el usuario noMushroom, resultado de un ajuste fino con aprendizaje por refuerzo sobre el modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. El modelo hereda la arquitectura transformer densa de Qwen2 con 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) y está especializado en razonamiento matemático mediante una variante de optimización de política denominada SA-MRPO (multi-reward con recompensa adaptativa de longitud). No se trata de un modelo de propósito general, sino de un artefacto experimental asociado a la Tabla 6 de un artículo sobre métodos de RL multi-recompensa.

El entrenamiento aplica una recompensa compuesta por corrección y una penalización cuadrática de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, con un coeficiente γ = 0.75 y semilla 44. El objetivo es que el modelo razone de forma más concisa sin sacrificar precisión, un problema relevante en modelos de razonamiento tipo R1, donde las cadenas de pensamiento largas encarecen la inferencia. El checkpoint se entrenó durante una época (149 pasos) sobre DeepScaleR-Preview.

Su relevancia es fundamentalmente metodológica: sirve para reproducir y auditar resultados de investigación sobre control de longitud en RL, no como modelo listo para producción. La licencia MIT y el formato safetensors facilitan su uso experimental, aunque el autor no documenta idiomas soportados ni detalles adicionales de la arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (heredada de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el límite de respuesta usado en entrenamiento y evaluación es de 4.096 tokens) |
| Tipos de cuantizacion | pesos publicados en float32; no se documentan cuantizaciones oficiales (compatible con GGUF/AWQ vía herramientas externas, no verificado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de DeepSeek-R1-Distill-Qwen-7B, un transformer denso decoder-only de la familia Qwen2 con 7,6 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con aprendizaje por refuerzo usando SA-MRPO (una variante de optimización de política con múltiples recompensas), con γ = 0.75 y semilla 44. La recompensa combina la corrección de la respuesta con una penalización cuadrática de longitud, con cotas objetivo de entre 1.024 y 2.048 tokens de razonamiento, lo que empuja al modelo hacia cadenas de pensamiento más cortas que las del modelo base.

El entrenamiento consistió en una sola época de 149 pasos sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de respuesta de 4.096 tokens. No se documentan detalles sobre composición exacta del dataset, uso de DPO o RLHF adicional, ni innovaciones de decodificación (como decodificación especulativa). Los pesos finales se publican en float32.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con cadenas de pensamiento acortadas por el entrenamiento con recompensa de longitud.
- Resolución de problemas de competición (AIME, AMC, MATH, Minerva), según la evaluación externa del autor.
- Razonamiento con etiquetas think heredadas del modelo base DeepSeek-R1-Distill.
- Generación de código y matemáticas básicas, como capacidad heredada del modelo base (no evaluada específicamente en la model card).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso autónomo: no documentado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo solo de texto).

## Casos de uso

- Reproducción de experimentos de RL: el checkpoint permite replicar la Tabla 6 y las Figuras 2, 3 y 5 del artículo asociado usando el fichero de configuración `samrpo/configs/table6_adaptive.yaml`, útil para investigadores que auditan métodos de control de longitud.
- Estudio del equilibrio precisión/concisión: comparar sus 843 tokens medios de respuesta frente a los del modelo base permite analizar el coste computacional del razonamiento largo en producción.
- Evaluación comparativa de métodos de RL multi-recompensa: sirve como punto de referencia para medir el efecto de distintos valores de γ y semillas sobre la precisión en MATH500 o AIME24.
- Generación de soluciones matemáticas con presupuesto de tokens controlado: en pipelines donde el coste por token importa, el modelo ofrece respuestas más cortas (566 tokens medios en MATH500) con precisión razonable (77,80 %).
- Fine-tuning posterior como base de razonamiento: al estar en safetensors y licencia MIT, puede usarse como inicialización para experimentos propios de RL o SFT en dominios matemáticos.
- Docencia e investigación en técnicas de RL: su naturaleza experimental y su documentación de hiperparámetros lo hacen adecuado para cursos o talleres sobre optimización de política con múltiples recompensas.

## Benchmarks y rendimiento

Evaluación externa del autor con decodificación greedy y límite de 4.096 tokens:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 23,33 | 1351 |
| AMC23 | 83 | 62,65 | 938 |
| MATH500 | 500 | 77,80 | 566 |
| Minerva | 272 | 29,78 | 518 |
| Media | — | 48,39 | 843 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos ni frente al modelo base en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 30,5 GB solo para pesos, más overhead de activaciones; requiere GPUs de 40 GB o más (A100 40 GB, A100 80 GB, H100).
- En bfloat16: unos 15,2 GB de pesos, viable en RTX 4090 (24 GB) o A6000 (48 GB) con margen para contexto moderado.
- En cuantización de 8 bits: alrededor de 7,6 GB; en 4 bits: unos 3,8 GB, lo que permite ejecución en GPUs consumer de 8-12 GB (RTX 3060, RTX 4070), aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no verificada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada; el límite de respuesta de 4.096 tokens y la media de 843 tokens sugieren respuestas de longitud moderada, pero no se aportan medidas de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión MATH500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.75_s44 | 7,6 B | no disponible | 77,80 % | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6 B | no disponible | no disponible en la información | MIT | Hugging Face |
| Qwen2.5-Math-7B | 7,6 B | no disponible | no disponible en la información | no disponible | Hugging Face |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no puede completarse.

## Limitaciones y advertencias

- Modelo de investigación: es un checkpoint experimental de un artículo, sin validación en producción ni documentación de robustez.
- Sesgos conocidos: no documentados; al heredar el modelo base, puede reproducir sesgos de sus datos de entrenamiento.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; la especialización en matemáticas no elimina errores en razonamiento fuera de dominio.
- Idiomas: no se especifican idiomas soportados; el rendimiento fuera del inglés es incierto.
- Contexto: no se documenta la longitud de contexto nativa; el límite de 4.096 tokens se refiere a respuestas, no a la ventana de entrada.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar la licencia del modelo base.
- Precisión modesta: la media del 48,39 % en los cuatro benchmarks indica que no es adecuado para tareas matemáticas de alta exigencia sin verificación humana.
- Sin cuantizaciones oficiales ni recetas de despliegue validadas; el uso en producción requeriría trabajo adicional de ingeniería.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.75_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- No se han encontrado en la información proporcionada enlaces a paper, blog, repositorio de código o demo adicionales.
