# YoussefSah05/qwen3-0.6b-math-sft-curated

## Resumen

YoussefSah05/qwen3-0.6b-math-sft-curated es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3-0.6B-Base, desarrollado por el usuario YoussefSah05. El modelo está especializado en la resolución de problemas matemáticos de estilo competición y se ha entrenado sobre un conjunto curado de 1.670 soluciones generadas por Qwen3-4B en cuantización AWQ de 4 bits, cubriendo 1.500 problemas procedentes de los conjuntos MATH (train) y OpenR1-Math-220k.

El modelo es un transformer decoder-only de aproximadamente 596 millones de parámetros, con licencia Apache 2.0 y pesos en formato safetensors. Su relevancia radica en que documenta un experimento de destilación de conocimiento desde un modelo profesor de 4B hacia un estudiante de 0.6B, con un protocolo de curación de datos basado en la pérdida por token bajo el modelo base, y con resultados de evaluación reproducibles sobre MATH-500.

Se trata de un modelo de nicho, orientado a investigación y a experimentación con técnicas de destilación y SFT, más que a un uso en producción a gran escala. El propio autor reporta que las diferencias frente a la línea base de SFT quedan dentro del margen de error estadístico, lo que convierte al modelo en una pieza útil para estudiar la eficacia de la curación de datos más que como un resolver matemático de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-0.6B-Base; el autor no la especifica) |
| Tipos de cuantización | no disponible en la model card (los pesos se distribuyen en safetensors; el profesor usado fue AWQ 4-bit, no el modelo publicado) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B-Base, un transformer decoder-only de la familia Qwen3. El ajuste se realizó mediante fine-tuning completo con el `SFTTrainer` de TRL, calculando la pérdida únicamente sobre la solución (no sobre el enunciado), con tasa de aprendizaje 2e-5, calentamiento del 3 %, decaimiento coseno hasta el 10 %, 32 secuencias por actualización, 3 épocas (157 actualizaciones) y precisión mixta float16 sobre una única GPU T4, con un coste total de 0,95 horas-GPU.

El conjunto de entrenamiento consta de 1.670 soluciones curadas escritas por Qwen3-4B (AWQ 4-bit) para 1.500 problemas de MATH (train) y OpenR1-Math-220k. La curación conserva todos los problemas resueltos, incluyendo los resueltos solo en modo thinking (de los que se conserva únicamente la respuesta final tras la etiqueta think), y admite hasta dos soluciones correctas distintas por problema, seleccionadas según su pérdida por token bajo el estudiante base. No se reporta uso de RLHF ni DPO, ni innovaciones arquitectónicas adicionales más allá de la receta de destilación.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso en problemas de estilo competición.
- Resolución de problemas con formato de respuesta final en `\boxed{}`.
- Entrenado específicamente para el modo no-thinking de la plantilla de chat de Qwen3.
- Soporte del template de chat de Qwen3 con `enable_thinking=False`.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.
- No se documenta modo thinking operativo en el modelo ajustado (el entrenamiento usa respuestas de modo no-thinking).

## Casos de uso

- Investigación en destilación de conocimiento: permite reproducir y comparar la receta de curación de datos (E3a) frente a la línea base de SFT (E2) y frente a la variante con destilación on-policy (E3b), usando los mismos hiperparámetros y el mismo conjunto de evaluación.
- Evaluación de técnicas de selección de datos: el criterio de selección por pérdida por token bajo el estudiante base puede estudiarse de forma aislada gracias a que el modelo se publica junto a su protocolo de entrenamiento detallado.
- Generación de soluciones matemáticas de referencia en pipelines de anotación: útil para producir borradores de solución en problemas de MATH u OpenR1-Math-220k que luego se filtran o verifican con un modelo mayor.
- Experimentos de eficiencia en hardware modesto: al caber en una GPU T4 y entrenarse en menos de una hora-GPU, sirve como banco de pruebas de recetas de SFT en entornos con recursos limitados.
- Docencia y divulgación: ejemplo reproducible de un pipeline completo de destilación desde un profesor de 4B a un estudiante de 0.6B con métricas de Pass@2 y tasa de parada.
- Comparación de estrategias de decodificación: el modelo permite medir el efecto de temperatura, top-p y top-k sobre la tasa de parada y la precisión comprometida en problemas de competición.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre MATH-500, con dos muestras por problema (temperatura 0.6, top-p 0.95, top-k 20, hasta 4.096 tokens). "Committed" indica que la última respuesta en `\boxed{}` es correcta; "Forced" aplica budget forcing a las muestras que agotan el límite de tokens; "Stop rate" es la proporción de muestras que terminan por sí solas.

| Modelo | Committed | Forced | Stop rate | Pass@2 | Tokens |
|---|---|---|---|---|---|
| Qwen3-4B AWQ teacher (non-thinking) | 82,3 | 82,8 | 95,9 | 87,8 | 894 |
| E2: baseline SFT | 44,5 | 45,0 | 84,4 | 55,2 | 1214 |
| E3a: curated SFT (este modelo) | 45,2 | 46,6 | 81,9 | 53,6 | 1292 |
| E3b: curated SFT + on-policy distillation | 44,7 | 46,7 | 70,4 | 52,0 | 1663 |

El autor indica que las diferencias entre E2, E3a y E3b son inferiores a un punto y que todos los intervalos bootstrap pareados al 95 % contienen cero (por ejemplo, E3a − E2: +0,7 puntos, intervalo [−2,3, +3,7]).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en float16 (pesos de 596 M de parámetros); en cuantización de 8 bits alrededor de 0,6 GB y en 4 bits alrededor de 0,3 GB, sin contar caché KV ni overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entrenó en una T4, por lo que una RTX 3060, RTX 4060, RTX 4090 o superiores pueden ejecutar inferencia con holgura.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM en float16.
- Opciones de despliegue: transformers (receta oficial de la model card con `device_map="auto"`), llama.cpp, Ollama y vLLM (siempre que la arquitectura Qwen3 esté soportada por la versión correspondiente).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 (Committed) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YoussefSah05/qwen3-0.6b-math-sft-curated | 596 M | no disponible | 45,2 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B-Base (base sin ajustar) | 596 M | no disponible | no disponible | apache-2.0 | Hugging Face |
| Qwen3-4B AWQ (profesor, non-thinking) | 4 B (aprox.) | no disponible | 82,3 | no disponible en la información | usado como profesor en el experimento |
| E2: baseline SFT (mismo autor) | 596 M | no disponible | 44,5 | no disponible en la información | no publicado como modelo independiente según la información disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse solo con problemas de competición en inglés, el dominio y el registro están muy acotados.
- Riesgo de alucinación: alto en problemas difíciles; el propio autor señala que el modelo a menudo no logra detenerse y entra en bucles hasta agotar el límite de tokens (tasa de parada del 81,9 % en MATH-500).
- Limitaciones de contexto e idioma: entrenado y evaluado únicamente en inglés sobre problemas de estilo competición; no se documenta comportamiento en otros idiomas ni en dominios no matemáticos.
- Limitaciones estadísticas: una sola semilla, 1.670 soluciones de profesor y diferencias frente a la línea base dentro del intervalo de confianza; no debe interpretarse como una mejora robusta.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del base Qwen3-0.6B-Base; conviene verificar la licencia del modelo base y del dataset de destilación antes de un uso comercial.
- Caveat para producción: el modelo no está pensado para producción; su valor es experimental y su calidad está muy por debajo del profesor de 4B (45,2 frente a 82,3 en Committed sobre MATH-500).
- Formato de prompt: requiere el template de chat de Qwen3 en modo no-thinking y el sufijo de instrucción usado en entrenamiento; un uso fuera de ese formato puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YoussefSah05/qwen3-0.6b-math-sft-curated
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset de destilación: https://huggingface.co/datasets/YoussefSah05/qwen3-4b-math-distillation
- Repositorio del proyecto con el informe: no disponible en la información proporcionada
