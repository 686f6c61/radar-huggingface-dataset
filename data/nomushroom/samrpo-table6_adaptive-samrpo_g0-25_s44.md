# noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s44

## Resumen

samrpo-table6_adaptive-samrpo_g0.25_s44 es un checkpoint experimental de razonamiento matemático obtenido mediante ajuste fino por refuerzo (RL) sobre el modelo base deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Lo publica el usuario noMushroom como parte de los experimentos SA-MRPO (un método de optimización de política con múltiples recompensas), concretamente el que corresponde a la Tabla 6 y la Figura 2 del trabajo asociado. El checkpoint se entrena con una configuración "adaptativa" que combina una recompensa de corrección y una recompensa cuadrática de longitud con ventana (L_min, L_max) = (1024, 2048) tokens y un coeficiente gamma = 0,25, con semilla 44.

El modelo hereda la arquitectura Qwen2 del base (transformer decoder-only de 7.615.616.512 parámetros, aproximadamente 7,6 mil millones) y se distribuye en safetensors en float32, con un tamaño de repositorio de 30,5 GB. Su interés es doble: por un lado, sirve como referencia reproducible para estudiar cómo el control de longitud afecta al rendimiento matemático en modelos de razonamiento; por otro, ofrece un punto de partida práctico para tareas de matemáticas de competición con respuestas más cortas que las del modelo base. La licencia es MIT, lo que facilita su uso comercial y su reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2, base DeepSeek-R1-Distill-Qwen-7B) |
| Parámetros totales | 7.615.616.512 (≈7,6 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada (el límite de respuesta usado en entrenamiento y evaluación es de 4096 tokens) |
| Tipos de cuantización | No disponible (los pesos publicados están en float32; al ser safetensors de Qwen2 son compatibles con cuantizaciones estándar de llama.cpp/GGUF y GPTQ/AWQ, pero no se documentan en la ficha) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint destilado DeepSeek-R1-Distill-Qwen-7B, que a su vez es un Qwen2 de 7,6 B parámetros entrenado por DeepSeek para razonamiento matemático y de código. Sobre esa base se aplica SA-MRPO (Self-Adaptive Multi-Reward Policy Optimization, según la nomenclatura del repositorio), un método de RL con múltiples recompensas. En esta configuración concreta (gamma = 0,25) las recompensas son dos: corrección de la respuesta y una penalización cuadrática de longitud con ventana adaptativa entre 1024 y 2048 tokens, de modo que se incentiva que el modelo razone lo suficiente pero sin alargar innecesariamente la cadena de pensamiento.

El entrenamiento consistió en una época (149 pasos) sobre el dataset DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje 1e-6 y un límite de 4096 tokens por respuesta. El checkpoint publicado es la política final en float32. El autor indica que este checkpoint se corresponde con la Tabla 6 y la Figura 2 del trabajo y que su configuración está en `samrpo/configs/table6_adaptive.yaml` del código de liberación. No se documentan en la información disponible detalles adicionales sobre inicialización, normalización de ventajas, decodificación especulativa u otras innovaciones técnicas.

## Capacidades

- Generación de texto y razonamiento matemático de competición (AIME, AMC, MATH500, Minerva), con cadenas de razonamiento más contenidas que el modelo base gracias a la recompensa de longitud.
- Resolución paso a paso de problemas de matemáticas con etiquetas think heredadas del modelo destilado de DeepSeek-R1.
- Generación de código y razonamiento lógico básico, heredados del base Qwen2 destilado.
- Conversación multi-turno en formato chat (pipeline text-generation, compatible con text-generation-inference y endpoints).
- Soporte de tool calling / function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: parcialmente, a través de las cadenas de razonamiento internas; no hay documentación específica de uso agéntico.
- Capacidades multilingües: no disponibles en la ficha; el modelo base Qwen2 suele cubrir varios idiomas, pero no se confirma para este checkpoint.
- Modo de pensamiento: sí, mediante etiquetas think heredadas del base.
- Visión y audio: no disponibles.

## Casos de uso

- Evaluación reproducible de métodos de RL multi-recompensa: el checkpoint permite reproducir los resultados de la Tabla 6 y la Figura 2 ejecutando `scripts/eval_math.py` del repositorio, útil para investigadores que comparan variantes de SA-MRPO con distintas gamma y semillas.
- Generación de soluciones matemáticas en producción educativa: el modelo produce respuestas con una media de 591 tokens en los benchmarks evaluados, lo que reduce coste de inferencia frente a cadenas de razonamiento más largas y encaja en plataformas de tutoría matemática con presupuesto de tokens limitado.
- Resolución de problemas de competición en pipelines offline: con 74,20 % en MATH500 y 55,42 % en AMC23 en decodificación greedy, es adecuado para generar borradores de soluciones que luego se validan con verificación simbólica o con un modelo mayor.
- Análisis del efecto de la penalización de longitud: al estar entrenado con ventana (1024, 2048), sirve para estudiar el compromiso precisión-longitud en modelos de razonamiento de 7 B, comparando contra el base sin ajuste.
- Integración en servicios de generación de texto compatibles con TGI: al ser un checkpoint Qwen2 en safetensors con etiquetas `text-generation-inference` y `endpoints_compatible`, se puede desplegar directamente en infraestructura de inferencia estándar.
- Generación de datos sintéticos de matemáticas: puede usarse para producir problemas resueltos con trazas de razonamiento acotadas,útiles para destilar en modelos más pequeños o para aumentar datasets de entrenamiento.
- Base para ajustes posteriores con DPO o RLHF: al estar bajo licencia MIT y en float32, es un punto de partida cómodo para fine-tuning adicional en dominios matemáticos específicos.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4096 tokens, según la model card:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 16,67 | 798 |
| AMC23 | 83 | 55,42 | 651 |
| MATH500 | 500 | 74,20 | 456 |
| Minerva | 272 | 24,63 | 458 |
| Media | — | 42,73 | 591 |

No se han publicado en la información disponible resultados comparativos frente al modelo base ni frente a otros checkpoints de la misma familia.

## Requisitos de hardware

- VRAM estimada en float32: alrededor de 30,5 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 40 GB para inferencia cómoda con contexto de 4K.
- VRAM estimada en bfloat16: aproximadamente 15,2 GB de pesos; cabe en una RTX 4090 (24 GB) con contexto moderado.
- VRAM estimada en cuantización de 8 bits: alrededor de 8 GB; en 4 bits, alrededor de 4-5 GB, apto para GPUs consumer de gama media (RTX 3060 12 GB, RTX 4070, etc.).
- GPU recomendadas: A100 40/80 GB, H100, L40S para float32 o bfloat16 con alto throughput; RTX 4090 o A6000 para bfloat16; GPUs de 8-12 GB para cuantizaciones de 4-8 bits.
- Opciones de despliegue: transformers (código de ejemplo en la model card), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp u Ollama no están documentados explícitamente, pero al ser safetensors de Qwen2 son convertibles a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El script de evaluación usa por defecto 4 GPUs (`--tp 4`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-samrpo_g0.25_s44 | 7,6 B | No disponible (límite de respuesta 4096) | Media 42,73 % en AIME24/AMC23/MATH500/Minerva | MIT | Hugging Face (31 descargas) |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6 B | No disponible en esta ficha | No disponible en esta ficha | MIT | Hugging Face |
| Qwen2-7B | 7,6 B | 32K en la versión estándar | No orientado específicamente a matemáticas | Apache 2.0 (según versión) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación de rendimiento queda limitada a los resultados del checkpoint evaluado.

## Limitaciones y advertencias

- Es un checkpoint de investigación con 31 descargas y 0 likes; no hay evidencia de validación en producción ni de evaluación fuera de los cuatro benchmarks matemáticos reportados.
- El rendimiento en AIME24 (16,67 %) y Minerva (24,63 %) es bajo en términos absolutos; no es adecuado para tareas matemáticas de alta dificultad sin verificación posterior.
- La recompensa de longitud puede inducir respuestas excesivamente cortas en problemas que requieren razonamiento extenso; el límite de 4096 tokens y la ventana (1024, 2048) condicionan el estilo de salida.
- Riesgo de alucinación en pasos intermedios de razonamiento matemático, habitual en modelos destilados de 7 B; se recomienda verificación simbólica o con un modelo mayor.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- Soporte de tool calling y uso agéntico no documentado; no asumir compatibilidad con frameworks de agentes sin validación previa.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo base es de DeepSeek y hereda sus condiciones.
- Los pesos están en float32 (30,5 GB); para despliegue en producción conviene convertirlos a bfloat16 o cuantizarlos, lo que puede alterar ligeramente los resultados reportados.
- El repositorio incluye scripts de evaluación que asumen 4 GPUs por defecto; el ajuste de `--tp` es necesario en configuraciones menores.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-samrpo_g0.25_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento citada: `samrpo/configs/table6_adaptive.yaml` (en el repositorio de código del autor, no enlazado en la información disponible)
- Scripts de evaluación citados: `scripts/prepare_matheval.py` y `scripts/eval_math.py` (en el repositorio de código del autor, no enlazados en la información disponible)
