# reaperdoesntknow/DualMind-GGUF

## Resumen

DualMind-GGUF es la versión cuantizada en formato GGUF del modelo DualMind, un modelo de lenguaje de 1.700 millones de parámetros (2.031.739.904 parámetros reales según los pesos en safetensors del modelo base) desarrollado por Convergent Intelligence LLC: Research Division. El modelo implementa una arquitectura de razonamiento de "doble cognición" en la que el propio modelo genera primero un razonamiento libre (etiqueta explore), después una autocrítica adversarial de ese razonamiento (etiqueta examine) y finalmente una respuesta sintetizada a partir del diálogo interno (etiqueta response). La idea central es colapsar la dialéctica entre varios modelos en unos pesos compartidos.

La relevancia de esta ficha está en que el paquete GGUF permite ejecutar el modelo en hardware de consumo y en el borde: las cuantizaciones Q4_K_M (unos 1,1 GB) y Q5_K_M (unos 1,3 GB) están pensadas para CPU y GPUs de 6 GB, mientras que Q8_0 (unos 1,8 GB) y F16 (unos 3,4 GB) ofrecen mayor fidelidad. El modelo deriva de la cadena Qwen3-1.7B, por lo que hereda la arquitectura transformer densa de esa familia, con un contexto que la model card no explicita.

El modelo está orientado a tareas de razonamiento lógico, matemáticas y verificación de errores, con un enfoque explícito en la autocrítica como mecanismo de mejora. Su licencia Apache 2.0 y su reducido tamaño lo hacen atractivo para despliegues locales, prototipado rápido y entornos con restricciones de privacidad, aunque la información pública sobre benchmarks y contexto es escasa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-1.7B) con esquema de razonamiento explore/examine/response |
| Parámetros totales | 2.031.739.904 (modelo base DualMind) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); el modelo base en safetensors/BF16 |

## Arquitectura y entrenamiento

DualMind es un transformer denso de 1,7B parámetros construido sobre la base de Qwen3-1.7B. Su innovación principal no es arquitectónica sino de esquema de razonamiento: el modelo fue entrenado para producir tres fases encadenadas mediante etiquetas específicas: explore (razonamiento sin restricciones, derivación y especulación), examine (autocrítica adversarial y detección de errores) y response (síntesis limpia a partir del diálogo interno). Según la model card, este esquema "colapsa la dialéctica entre varios modelos en pesos compartidos".

La linaje de entrenamiento que documenta el autor es: Qwen3-1.7B → DistilQwen3 (sin censura) → Disctil (refinado con DISC) → TKD desde Qwen3-30B-A3B-Thinking → SFT de DualMind sobre el dataset LogicInference_OA. Es decir, se combina destilación de conocimiento desde un profesor mayor (Qwen3-30B-A3B-Thinking) con un ajuste supervisado específico en inferencia lógica. La model card menciona fundamentos matemáticos propios (Discrepancy Calculus, Topological Knowledge Distillation) y afirma que las "fronteras estructurales" detectadas por DISC durante el entrenamiento quedan fijadas en los pesos y se preservan tras la cuantización. No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá del nombre LogicInference_OA.

## Capacidades

- Generación de texto conversacional en inglés con soporte de diálogo multi-turno.
- Razonamiento lógico y matemático estructurado mediante el bucle explore → examine → response.
- Autocrítica y detección de errores: la fase examine está diseñada para revisar y corregir el razonamiento previo.
- Demostración de teoremas y derivaciones matemáticas (el ejemplo de la model card es una prueba de que toda sucesión convergente es de Cauchy).
- Razonamiento de varios pasos (multi-step reasoning) gracias a la deliberación interna antes de la respuesta final.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés según el campo language de la model card.
- No se menciona un modo "thinking" separado más allá de las etiquetas explore y examine.

## Casos de uso

- Tutoría de matemáticas y lógica: el modelo puede recibir un problema, generar una derivación en explore y autocorregirla en examine antes de dar la respuesta final, lo que lo hace útil para explicar pasos intermedios a estudiantes.
- Verificación de razonamientos en pipelines de datos: se puede usar como revisor automático de cadenas de razonamiento generadas por otros modelos, aprovechando la fase examine para señalar errores lógicos.
- Despliegue en el borde (edge): con la cuantización Q4_K_M (unos 1,1 GB) cabe en dispositivos con poca memoria y permite razonamiento local sin conexión, útil para aplicaciones de privacidad.
- Prototipado rápido de agentes de razonamiento: al ser un modelo pequeño y con licencia Apache 2.0, sirve para iterar sobre prompts y esquemas de deliberación antes de escalar a modelos mayores.
- Generación de explicaciones paso a paso en herramientas educativas o de documentación técnica, donde se requiere justificar cada afirmación.
- Asistente de depuración lógica en entornos de desarrollo: puede analizar una conjetura o un contraejemplo y estructurar la refutación mediante el diálogo interno explore/examine.
- Experimentación en investigación sobre autocrítica y destilación: el modelo y su cadena de entrenamiento documentada lo hacen útil como banco de pruebas para estudiar el colapso de dialécticas multi-modelo en pesos únicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB (Q4_K_M), 1,3 GB (Q5_K_M), 1,8 GB (Q8_0) y 3,4 GB (F16), según los tamaños de fichero de la model card.
- GPU recomendadas: cualquier GPU consumer con 6 GB o más (el autor indica "CPU/6GB GPU" para la variante cuantizada); para F16 se recomienda una GPU con al menos 4-6 GB libres.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB o superiores; las cuantizaciones Q4_K_M y Q5_K_M también funcionan en CPU.
- Opciones de despliegue: llama.cpp, Ollama (el autor publica `reaperdoesntrun/DualMinded-1.7B` y permite crear el modelo desde GGUF con un Modelfile), LM Studio y otros runtimes compatibles con GGUF.
- Parámetros de inferencia recomendados por el autor: temperature 0.6, top_p 0.9, repeat_penalty 1.3 (importante para evitar bucles de enumeración) y num_predict entre 512 y 1024.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DualMind-GGUF | 1,7B (2,03B reales) | no disponible | Apache 2.0 | GGUF | Razonamiento explore/examine/response |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base del que deriva DualMind |
| Qwen3-30B-A3B-Thinking | 30B totales (3B activos, MoE) | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Profesor de destilación; mucho mayor y más costoso de ejecutar |

La comparación con Qwen3-1.7B es la más directa, ya que DualMind se construye sobre él y añade el esquema de doble cognición mediante SFT y destilación. Frente a Qwen3-30B-A3B-Thinking, DualMind-GGUF ofrece un coste de inferencia mucho menor a cambio de una capacidad presumiblemente inferior, aunque no hay benchmarks públicos que cuantifiquen la diferencia.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- No hay benchmarks publicados, por lo que el rendimiento real frente a modelos de tamaño similar es desconocido.
- La longitud de contexto no está documentada; planificar despliegues con ventanas largas es arriesgado sin verificación empírica.
- El esquema de razonamiento depende de etiquetas específicas (explore, examine, response); un uso incorrecto de las mismas puede degradar la calidad de la respuesta.
- El autor advierte de bucles de enumeración y recomienda repeat_penalty 1.3; sin este ajuste el modelo puede repetir listas.
- La cadena de entrenamiento incluye una variante "uncensored" (DistilQwen3 sin censura), lo que puede aumentar el riesgo de contenido inapropiado o sesgado en producción.
- Riesgo de alucinación inherente a modelos de 1,7B, especialmente en dominios fuera de la lógica y las matemáticas.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3 y de los datasets de destilación antes de un uso comercial a gran escala.
- El repositorio tiene 0 likes y pocas señales de validación comunitaria; la madurez del proyecto es limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-GGUF
- Modelo base (safetensors): https://huggingface.co/reaperdoesntknow/DualMind
- Variante entrenada con Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B
- Variante thinking: https://huggingface.co/reaperdoesntknow/Dualmind-Qwen-1.7B-Thinking
- GGUF de la variante Opus: https://huggingface.co/reaperdoesntknow/DualMinded-Qwen3-1.7B-GGUF
- Metodología (paper): https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- DOI de la metodología: https://doi.org/10.57967/hf/8184
- Colección DualMind: https://huggingface.co/collections/reaperdoesntknow/dualmind
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
