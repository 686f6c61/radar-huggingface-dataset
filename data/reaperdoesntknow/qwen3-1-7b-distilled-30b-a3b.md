# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B

## Resumen

Qwen3-1.7B-Distilled-30B-A3B es un modelo de lenguaje causal de aproximadamente 2.031 millones de parámetros desarrollado por el autor independiente reaperdoesntknow (bajo la división de investigación de Convergent Intelligence LLC). Se trata de un destilado del modelo profesor Qwen3-30B-A3B-Instruct-2507 sobre el modelo base Qwen/Qwen3-1.7B, entrenado con 6.122 muestras de chain-of-thought de dominios STEM (física, álgebra lineal, electromagnetismo, biología molecular, fisiología, mecánica clásica, ecuaciones diferenciales, ingeniería y matemáticas).

El modelo resuelve el problema de transferir capacidades de razonamiento estructurado desde un modelo grande tipo MoE (30B totales, 3B activos) a un modelo denso pequeño de 1.7B, mediante una metodología propia denominada destilación de conocimiento informada por discrepancia (DISC v3). La innovación principal es que, en lugar de tratar todos los tokens de forma uniforme durante la destilación, detecta los "pivotes de razonamiento" (puntos donde la derivación cambia de técnica o introduce un lema clave) a partir de la divergencia KL token a token entre profesor y alumno, y amplifica el peso de aprendizaje en esos tokens.

Es relevante ahora porque demuestra que es posible mejorar el razonamiento estructurado en modelos pequeños orientados a edge computing sin aumentar el número de parámetros, usando señal dinámica del profesor en lugar de anotaciones manuales. El contexto de entrenamiento es de 1.024 tokens y los pesos se distribuyen en formato safetensors en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Qwen3 (modelo denso) |
| Parametros totales | 2.031.739.904 (~2,03B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens (longitud de entrenamiento); contexto nativo del base Qwen3-1.7B no especificado en la informacion disponible |
| Tipos de cuantizacion | No especificados en la model card; al ser safetensors en bf16 es convertible a GGUF/AWQ/GPTQ mediante herramientas estandar |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |
| Modelo base | Qwen/Qwen3-1.7B |
| Modelo profesor | Qwen/Qwen3-30B-A3B-Instruct-2507 |
| Precisión de entrenamiento | bf16 |
| Tamano del repo | 12,2 GB |
| Desarrollador | reaperdoesntknow / Convergent Intelligence LLC: Research Division |

## Arquitectura y entrenamiento

La arquitectura es la del Qwen3 causal language model en su variante densa de 1.7B, heredada directamente del modelo base Qwen/Qwen3-1.7B. No se trata de un MoE: los 2.031 millones de parámetros están activos en cada forward pass. El modelo se entrenó en bf16 con una longitud de contexto de 1.024 tokens, una sola época sobre 5.815 muestras de entrenamiento (307 de evaluación) y batch efectivo de 8 mediante acumulación de gradiente.

El entrenamiento emplea una destilación de conocimiento informada por discrepancia con tres operadores sobre la dinámica de entrenamiento. Primero, una KD ponderada por discrepancia: se calcula la divergencia KL token a token entre profesor y alumno, se aplica un operador de discrepancia discreta sobre esa secuencia y los tokens con saltos locales grandes (por encima de media + 2σ) se clasifican como pivotes de razonamiento y reciben un amplificador de 3,0×. Segundo, un suavizado DG-Limit: en tokens donde la entropía del alumno supera media + 1σ, los logits del alumno se sustituyen por una media de vecindad de 3 tokens antes de calcular la KD, estabilizando el flujo de gradiente en singularidades. Tercero, una regularización por energía de discrepancia: la energía de discrepancia (suma de la señal al cuadrado) se registra como señal de monitorización y entra en la pérdida con peso λ = 0,02 para penalizar la degradación estructural. La pérdida combina cross-entropy ponderada por prueba (énfasis que decae de 2,5× a 1,5×) con peso α_ce = 0,55 y KD con peso α_kd = 0,45, temperatura de destilación 2,0, optimizador AdamW, learning rate 1,5e-5 con decaimiento coseno y 30 pasos de warmup. El dataset se compone de 10 subconjuntos CoT por dominio: física (2.254), álgebra lineal (667), ecuaciones diferenciales (636), electromagnetismo (580), ingeniería (574), mecánica clásica (343), mecánica teórica (307), matemáticas (tamaño no especificado en el extracto), fisiología (114) y biología molecular (71).

## Capacidades

- Generación de texto causal con énfasis en razonamiento estructurado tipo chain-of-thought.
- Resolución de problemas STEM: matemáticas, física, álgebra lineal, ecuaciones diferenciales, electromagnetismo, mecánica clásica y teórica, ingeniería, biología molecular y fisiología.
- Producción de derivaciones con estructura de prueba explícita (formato `Proof:` hasta `Final Answer:`), lo que facilita la verificación del razonamiento intermedio.
- Razonamiento multi-paso orientado a la corrección estructural de la derivación, no solo al resultado final.
- Conversación multi-turno en inglés (etiqueta `conversational` en los tags del repo).
- Orientado a despliegue en edge (etiqueta `edge`), adecuado para entornos con recursos limitados.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente autónomo: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es exclusivamente de texto.
- Modo thinking explícito: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Tutoría automática de asignaturas STEM: el modelo puede generar derivaciones paso a paso en física, cálculo o álgebra lineal, con estructura de prueba explícita que permite al estudiante seguir el razonamiento y al sistema evaluar la calidad de la derivación intermedia, no solo la respuesta.
- Generación de soluciones razonadas en pipelines educativos: integrable en plataformas que necesitan explicaciones verificables para problemas de ecuaciones diferenciales o mecánica clásica, gracias a la separación entre bloque de prueba y respuesta final.
- Asistente de resolución de problemas en dispositivos edge: con 2,03B parámetros en bf16 (unos 4 GB) o cuantizado a 4 bits (aproximadamente 1,1 GB), cabe en GPUs de consumo y en hardware embebido con suficiente memoria, permitiendo inferencia local sin conexión.
- Preprocesado de razonamiento en pipelines de agentes: el modelo puede generar cadenas de razonamiento cortas (contexto de 1.024 tokens) que un modelo mayor utilice como borrador o como verificación cruzada, reduciendo coste computacional en la fase de exploración.
- Generación de material didáctico de ingeniería y biología: producción de explicaciones estructuradas de conceptos de electromagnetismo, mecánica o biología molecular para manuales, wikis internas o bancos de ejercicios.
- Investigación en destilación de conocimiento: el modelo sirve como referencia reproducible de la metodología DISC v3 (KD ponderada por discrepancia, suavizado DG-Limit y regularización por energía), útil para experimentos académicos sobre transferencia de razonamiento en modelos pequeños.
- Filtrado y clasificación de derivaciones matemáticas: dado su entrenamiento en estructura de prueba, puede emplearse para puntuar o reescribir soluciones generadas por otros sistemas, detectando saltos lógicos en la derivación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 4,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 5-6 GB para contexto completo de 1.024 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,1 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,1 GB de pesos.
- GPU recomendadas para producción: NVIDIA A100, H100 o L40S para servir múltiples peticiones concurrentes con vLLM o TGI.
- GPU de consumo: cabe holgadamente en RTX 4090 (24 GB), RTX 4080, RTX 4070, RTX 3090 y RTX 3060 de 12 GB; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (librería nativa del repo), vLLM, TGI (el repo incluye el tag `text-generation-inference`), llama.cpp y Ollama tras conversión a GGUF, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamano (2B) se espera throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B (este) | ~2,03B | 1.024 (entrenamiento) | Apache 2.0 | Destilado STEM con KD informada por discrepancia | Hugging Face, safetensors |
| Qwen/Qwen3-1.7B (base) | ~2,03B | Contexto nativo del base no disponible en esta ficha | Apache 2.0 | Modelo generalista original | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | ~30B totales, ~3B activos | No disponible en esta ficha | Apache 2.0 (según repositorio de Qwen) | MoE generalista de gran escala | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | ~1,5B | No disponible en esta ficha | Licencia del repositorio DeepSeek | Destilado de razonamiento general | Hugging Face |

La comparación directa con benchmarks no es posible porque este modelo no publica resultados numéricos. Frente a su base Qwen3-1.7B, la diferencia es la especialización en derivaciones STEM; frente al profesor, la ventaja es el tamano (15 veces menor en parámetros totales) a costa de contexto más corto y menor amplitud de conocimiento. Frente a otros destilados pequeños de razonamiento, la propuesta se distingue por la metodología de ponderación estructural, no por cifras de rendimiento publicadas.

## Limitaciones y advertencias

- Contexto de entrenamiento de solo 1.024 tokens: insuficiente para documentos largos, conversaciones extensas o derivaciones muy profundas; el rendimiento más allá de esa longitud no está validado.
- Entrenado únicamente en inglés: no se garantiza calidad en castellano ni en otros idiomas, a pesar de que el modelo base Qwen3 sea multilingüe.
- Dataset de entrenamiento pequeno (6.122 muestras) y de una sola época: riesgo de sobreajuste al estilo de los datasets CoT concretos y de generalización limitada fuera de los dominios cubiertos.
- Riesgo de alucinación en pasos intermedios de la derivación: aunque la estructura de prueba sea correcta, los cálculos o leyes físicas citadas pueden ser erróneos; no se ha validado con benchmarks de exactitud.
- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3 hereda los sesgos del modelo base y del profesor, no evaluados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene verificar las obligaciones de atribución del modelo base y del profesor.
- Modelo de autor independiente con 2 likes y 2.540 descargas en el momento de la ficha: ecosistema de validación comunitario muy limitado, sin evaluaciones independientes publicadas.
- El nombre del repo sugiere "30B-A3B" pero el modelo es denso de 2B; conviene no confundir el tamano del profesor con el del alumno al planificar recursos.
- No se documentan capacidades de tool calling ni de agente: no debe asumirse su disponibilidad en producción sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de mecánica teórica: https://huggingface.co/datasets/0xZee/dataset-CoT-Theoretical-Mechanics-307
- Dataset de álgebra lineal: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
- Dataset de electromagnetismo: https://huggingface.co/datasets/0xZee/dataset-CoT-Electromagnetism-580
- Dataset de biología molecular: https://huggingface.co/datasets/0xZee/dataset-CoT-Molecular-Biology-71
- Dataset de fisiología: https://huggingface.co/datasets/0xZee/dataset-CoT-Physiology-114
- Dataset de mecánica clásica: https://huggingface.co/datasets/0xZee/dataset-CoT-Classical-Mechanics-343
- Dataset de ecuaciones diferenciales: https://huggingface.co/datasets/0xZee/dataset-CoT-Differential-Equations-636
- Dataset de física: https://huggingface.co/datasets/0xZee/dataset-CoT-Physics-2254
- Dataset de ingeniería: https://huggingface.co/datasets/0xZee/dataset-CoT-Engineering-574
- Dataset de matemáticas: https://huggingface.co/datasets/0xZee/dataset-CoT-mathematics
