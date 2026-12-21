# Thinking-Space/FullData-OPD-Math-OLMo-3-7B

## Resumen

FullData-OPD-Math-OLMo-3-7B es un modelo de lenguaje de 7.298.011.136 parámetros desarrollado por Thinking-Space, obtenido mediante destilación on-policy (On-Policy Distillation, OPD) a partir de OLMo-3-7B-Instruct como profesor y OLMo-3-7B-Instruct-DPO como estudiante base. El objetivo es transferir capacidades de razonamiento matemático del profesor al estudiante utilizando el conjunto completo DAPO-Math-17k (aproximadamente 17.000 prompts) durante 300 pasos de entrenamiento.

El modelo se enmarca en el trabajo "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172) y se distribuye bajo licencia Apache 2.0 en formato safetensors compatible con transformers. Su relevancia radica en que demuestra que la destilación on-policy con datos completos permite al estudiante igualar prácticamente al profesor en benchmarks matemáticos (90,65 frente a 90,70 en MATH-500), lo que resulta útil para investigadores que estudian métodos de destilación y para desarrolladores que necesitan un modelo de razonamiento matemático de 7B con rendimiento cercano a un profesor del mismo tamaño.

El modelo está orientado exclusivamente al inglés y a tareas de razonamiento matemático, con una ventana de contexto máxima de 1.024 tokens para el prompt y 7.168 tokens para la respuesta durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (OLMo 3, familia OLMo de AllenAI) |
| Parámetros totales | 7.298.011.136 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.024 tokens de prompt / 7.168 tokens de respuesta (configuración de entrenamiento) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OLMo 3 de AllenAI, un transformer denso de 7.298.011.136 parámetros. El entrenamiento consiste en una destilación on-policy (OPD) con muestreo de tokens: el estudiante OLMo-3-7B-Instruct-DPO genera rollouts sobre los prompts del conjunto DAPO-Math-17k y se alinea con las distribuciones del profesor OLMo-3-7B-Instruct. La configuración concreta fue de 300 pasos, 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y límites de 1.024 tokens para el prompt y 7.168 tokens para la respuesta.

El conjunto de datos DAPO-Math-17k contiene aproximadamente 17.000 prompts matemáticos y se utilizó en su totalidad (de ahí el prefijo "FullData"). El checkpoint publicado corresponde al paso 300 de entrenamiento. La innovación técnica principal es el uso de destilación on-policy con datos completos en lugar de subconjuntos reducidos, lo que permite al estudiante de 7B aproximarse al profesor del mismo tamaño en tareas matemáticas sin necesidad de un profesor de mayor escala.

## Capacidades

- Generación de texto en inglés con formato conversacional (chat template).
- Razonamiento matemático paso a paso, con salida de respuesta final en formato `\boxed{}`.
- Resolución de problemas de competición matemática (MATH-500, AMC 2023, AIME 2025).
- Razonamiento multi-paso orientado a problemas algebraicos, aritméticos y de competición.
- Soporte de conversaciones multi-turno mediante chat template estándar de transformers.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de pensamiento explícito (etiquetas think) en la información disponible.
- Capacidad multilingüe limitada al inglés según los metadatos del modelo.

## Casos de uso

- Resolución automática de problemas matemáticos de competición: el modelo puede recibir enunciados de MATH-500, AMC o AIME y generar soluciones paso a paso con respuesta final en `\boxed{}`, gracias a su entrenamiento específico sobre DAPO-Math-17k y su rendimiento de 90,65 en MATH-500.
- Generación de soluciones explicadas para plataformas educativas: el modelo produce razonamiento intermedio detallado, adecuado para mostrar al estudiante el proceso de resolución y no solo el resultado.
- Evaluación de métodos de destilación on-policy: investigadores pueden reproducir y comparar el efecto de FullData-OPD frente a variantes con subconjuntos de datos, usando el checkpoint del paso 300 como referencia.
- Fine-tuning posterior sobre dominios matemáticos específicos: al ser un modelo de 7B con licencia Apache 2.0 y pesos safetensors, puede ajustarse con LoRA o full fine-tuning en datasets propios de matemáticas o ciencias.
- Integración en pipelines de generación de problemas resueltos: el modelo puede generar conjuntos de problemas con solución para bancos de ejercicios o sistemas de evaluación automática.
- Servicio de razonamiento matemático en entornos con recursos limitados: con 7.298.011.136 parámetros, el modelo puede desplegarse en una GPU consumer de gama alta (por ejemplo, RTX 4090) en cuantización de 8 o 4 bits, ofreciendo un rendimiento matemático cercano al de un profesor del mismo tamaño.
- Base para experimentos de destilación con otros profesores: el estudiante OLMo-3-7B-Instruct-DPO puede reutilizarse como punto de partida para nuevas rondas de OPD con profesores distintos o datasets matemáticos alternativos.

## Benchmarks y rendimiento

| Benchmark | Student Base (OLMo-3-7B-Instruct-DPO) | FullData-OPD-Math-OLMo-3-7B | Teacher (OLMo-3-7B-Instruct) |
|---|---:|---:|---:|
| MATH-500 | 79,65 | 90,65 | 90,70 |
| AMC 2023 | 61,88 | 79,38 | 80,30 |
| AIME 2025 | 17,50 | 30,83 | 32,10 |
| Media (MATH-500, AMC 2023) | 70,77 | 85,02 | 85,50 |

Los datos proceden de la model card del autor. El modelo destilado supera al estudiante base en 11,00 puntos en MATH-500, 17,50 puntos en AMC 2023 y 13,33 puntos en AIME 2025, quedando a menos de 1,5 puntos del profesor en todos los benchmarks reportados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14,6 GB de pesos, más overhead de activaciones y KV cache; se recomienda al menos 16-18 GB de VRAM.
- VRAM estimada en cuantización de 8 bits: aproximadamente 7,5-8 GB de pesos, más overhead; viable en GPUs de 12 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB de pesos; viable en GPUs consumer de 8 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en fp16/bf16 o cuantizado; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: sí, en RTX 4090/3090 en fp16/bf16, y en GPUs de 8-12 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (referencia oficial), vLLM y TGI para servido en producción, llama.cpp/Ollama si se generan conversiones GGUF (no publicadas por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FullData-OPD-Math-OLMo-3-7B | 7.298.011.136 | 1.024 prompt / 7.168 respuesta (entrenamiento) | MATH-500: 90,65; AMC 2023: 79,38; AIME 2025: 30,83 | Apache 2.0 | Hugging Face |
| OLMo-3-7B-Instruct (profesor) | 7B (familia OLMo 3) | No disponible | MATH-500: 90,70; AMC 2023: 80,30; AIME 2025: 32,10 | Apache 2.0 | Hugging Face |
| OLMo-3-7B-Instruct-DPO (estudiante base) | 7B (familia OLMo 3) | No disponible | MATH-500: 79,65; AMC 2023: 61,88; AIME 2025: 17,50 | Apache 2.0 | Hugging Face |

La comparativa se limita a los tres modelos documentados en la model card. No se dispone de datos de benchmarks de otros modelos de 7B de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente en inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La ventana de contexto de entrenamiento es de 1.024 tokens para el prompt y 7.168 tokens para la respuesta; prompts más largos pueden degradar la calidad.
- El entrenamiento se centra en matemáticas (DAPO-Math-17k); el rendimiento en tareas generales de lenguaje, código o conocimiento factual no está documentado y puede ser inferior al del modelo base.
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de entrenamiento, especialmente en AIME 2025 donde el rendimiento es de 30,83, lejos de la saturación.
- No se documenta soporte de tool calling, agentes ni modo de pensamiento explícito; el modelo no debe asumirse como agente autónomo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones de OLMo 3 y de los datos de entrenamiento; se recomienda revisar la model card del modelo base.
- El checkpoint corresponde al paso 300 de un entrenamiento de destilación; no se documenta si existen checkpoints intermedios o si el paso 300 fue seleccionado por criterio de validación.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ); las conversiones de terceros no están validadas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/FullData-OPD-Math-OLMo-3-7B
- Paper (arXiv): https://arxiv.org/abs/2609.04172
- Paper en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub (One-Shot-OPD): https://github.com/Thinking-Space/One-Shot-OPD
- Colección One-Shot-OPD: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base (estudiante): https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Modelo profesor: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Dataset DAPO-Math-17k: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
