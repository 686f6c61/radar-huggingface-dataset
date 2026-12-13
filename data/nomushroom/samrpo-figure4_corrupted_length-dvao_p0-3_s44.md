# noMushroom/samrpo-figure4_corrupted_length-dvao_p0.3_s44

## Resumen

samrpo-figure4_corrupted_length-dvao_p0.3_s44 es un checkpoint de investigación publicado por el usuario noMushroom en Hugging Face, resultado de los experimentos SA-MRPO (un método de aprendizaje por refuerzo con múltiples recompensas). El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.397.103.616 parámetros, y se ha afinado con el método DVAO sobre el conjunto de datos DeepScaleR-Preview orientado a razonamiento matemático.

El checkpoint corresponde concretamente al escenario "corrupted length reward" del artículo o release de código asociado: la recompensa de longitud (cuadrática, con rango de 1000 a 4000 tokens) se corrompe con probabilidad 0.3 durante el entrenamiento. Su interés es fundamentalmente académico: sirve para reproducir la Figura 4 de los experimentos SA-MRPO y estudiar cómo afecta el ruido en la señal de recompensa de longitud al comportamiento del modelo.

No es un modelo pensado para producción ni para uso general: es un artefacto de investigación con cero descargas y cero likes en el momento de redactar esta ficha, sin benchmarks publicados y con una licencia Qwen Research que restringe el uso comercial. Se distribuye en float32 con safetensors y un tamaño de repositorio de 13,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.397.103.616 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens; el entrenamiento uso un limite de respuesta de 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; cuantizacion GGUF/AWQ no publicada por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | qwen-research (Qwen Research License) |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only denso con atención por causalidad estándar, 3.397 millones de parámetros y el tokenizador de Qwen2.5. Sobre esta base, el autor aplica un ajuste fino con aprendizaje por refuerzo (RL) usando el método DVAO dentro del marco SA-MRPO, con múltiples recompensas: una recompensa de corrección y una recompensa de longitud cuadrática con cotas (L_min, L_max) = (1000, 4000) tokens.

El entrenamiento se realizó durante una época (149 pasos) sobre DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4.096 tokens por respuesta. La particularidad de este checkpoint es que la recompensa de longitud se corrompe con probabilidad 0.3, lo que introduce ruido deliberado en la señal de RL para estudiar la robustez del algoritmo. La semilla de entrenamiento es 44 y la configuración reproducible se encuentra en `samrpo/configs/figure4_corrupted_length.yaml` del release de código. No se documentan innovaciones arquitectónicas propias más allá del esquema de recompensas.

## Capacidades

- Generación de texto conversacional, heredada de Qwen2.5-3B-Instruct.
- Razonamiento matemático y resolución de problemas de varios pasos, reforzado mediante RL sobre DeepScaleR-Preview.
- Generación de código y matemáticas a nivel de modelo de 3B (capacidad del modelo base, no evaluada específicamente en este checkpoint).
- Soporte de tool calling y function calling heredado del modelo base Qwen2.5-Instruct (no verificado en este checkpoint).
- Capacidades multilingües del modelo base (no documentadas para este checkpoint).
- No se documenta modo thinking explícito, visión ni audio.

## Casos de uso

- Reproducción de experimentos académicos: sirve para replicar la Figura 4 del release SA-MRPO y comparar el efecto de corromper la recompensa de longitud con probabilidad 0.3 frente a otros checkpoints del mismo estudio.
- Estudio de robustez en RL: permite analizar cómo el ruido en la señal de recompensa afecta a la longitud de las respuestas generadas y a la precisión matemática en un modelo de 3B.
- Investigación sobre recompensas de longitud: útil para medir si un modelo entrenado con recompensa de longitud corrupta mantiene el rango objetivo de 1000-4000 tokens o deriva hacia respuestas más cortas o más largas.
- Baseline en experimentos de alineación: se puede usar como punto de comparación frente a políticas entrenadas con recompensas limpias en configuraciones idénticas (misma semilla, mismo dataset).
- Evaluación de metodologías de RL multi-recompensa: permite contrastar DVAO con otras variantes del marco SA-MRPO en tareas de razonamiento matemático.
- Docencia y divulgación: ejemplo práctico de cómo se construye y publica un checkpoint intermedio de RL con Qwen2.5 como base, útil en cursos sobre ajuste fino con refuerzo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 13,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-18 GB.
- En float16/bfloat16 (si se convierte manualmente): unos 6,8 GB de pesos, viable en GPUs consumer de 12 GB o más.
- GPU recomendadas: A100 40/80 GB, H100, L40S para experimentación; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en precisión reducida.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con conversión a fp16/bf16 o cuantización de terceros; en float32 nativo requiere tarjetas de 16 GB o más.
- Opciones de despliegue: transformers (soporte nativo documentado), text-generation-inference (tag endpoints_compatible), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-figure4_corrupted_length-dvao_p0.3_s44 | 3,4B | no disponible (base 32k) | RL multi-recompensa con ruido en longitud | qwen-research | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-3B-Instruct | 3,4B | 32.768 tokens | Instruct generalista | qwen-research | Hugging Face, ampliamente usado |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 32.768 tokens | Razonamiento por destilación | MIT | Hugging Face |
| Qwen/Qwen2.5-Math-7B-Instruct | 7,6B | 4.096 tokens | Matemáticas especializado | qwen-research | Hugging Face |

La comparación directa con estos modelos no es posible en términos de rendimiento porque el checkpoint no publica benchmarks; la comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de investigación sin benchmarks publicados: no hay evidencia de rendimiento frente al modelo base ni frente a alternativas.
- Entrenado con recompensa de longitud corrompida al 30 %: el comportamiento de longitud de respuesta puede ser errático y no apto para producción.
- Riesgo de alucinación inherente a un modelo de 3B afinado con RL sobre matemáticas; no se ha evaluado su tasa de error factual.
- Idiomas soportados no documentados; se desconoce si conserva el multilingüismo del modelo base.
- Licencia Qwen Research: restricciones para uso comercial; conviene revisar los términos del modelo base antes de cualquier despliegue.
- Cero descargas y cero likes: no hay validación comunitaria ni informes de terceros sobre su comportamiento.
- Repositorio de 13,6 GB en float32: requiere almacenamiento y ancho de banda considerables para su descarga.
- No se documentan cuantizaciones oficiales; cualquier conversión a GGUF o AWQ corre a cargo del usuario y puede alterar el comportamiento.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-figure4_corrupted_length-dvao_p0.3_s44
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Configuración de entrenamiento en el release de código: `samrpo/configs/figure4_corrupted_length.yaml` (referenciada en la model card; no se proporciona URL directa)
