# Thinking-Space/OneShot-OPD-Math-Medium-R1-Distill-1.5B

## Resumen

OneShot-OPD-Math-Medium-R1-Distill-1.5B es un modelo de razonamiento matemático de 1.500 millones de parámetros derivado de DeepSeek-R1-Distill-Qwen-1.5B y destilado a partir del profesor JustRL-DeepSeek-1.5B mediante destilación on-policy (OPD). Lo desarrolla el grupo Thinking-Space y su principal aportación metodológica es que el proceso de destilación se realiza con un único prompt de dificultad media (`t22`) extraído del dataset DAPO-Math-17k, en lugar de con un corpus masivo de instrucciones.

El modelo parte de la arquitectura Qwen2 (transformer denso, 1.777.088.000 parámetros según los metadatos del Hub) y hereda de DeepSeek-R1-Distill-Qwen-1.5B el formato de razonamiento paso a paso con etiquetas think. Su relevancia radica en que demuestra empíricamente que la destilación on-policy con una sola muestra de entrenamiento puede mejorar de forma sustancial las capacidades matemáticas del estudiante: la media de los tres benchmarks evaluados pasa de 59,05 en el modelo base a 66,87 tras 300 pasos y a 68,90 tras 1.000 pasos, acercándose al profesor (72,74).

La ficha se publica bajo licencia MIT, con pesos en safetensors y soporte para transformers y text-generation-inference. Está orientado exclusivamente a inglés y a tareas de matemáticas y razonamiento.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (etiqueta `qwen2` en el Hub) |
| Parámetros totales | 1.777.088.000 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usa un máximo de 1.024 tokens de prompt y 7.168 de respuesta |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | Safetensors (librería `transformers`) |
| Modelo base | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B |
| Profesor de destilación | hbx/JustRL-DeepSeek-1.5B |
| Dataset de entrenamiento | BytedTsinghua-SIA/DAPO-Math-17k (un único prompt, `t22`) |
| Pipeline | text-generation |
| Tamaño del repositorio | 7,1 GB |
| Revisiones disponibles | `main` (step 300) y rama `step_1000` |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2 con 1.777.088.000 parámetros, afinado a partir de DeepSeek-R1-Distill-Qwen-1.5B. La innovación no está en la arquitectura, sino en el procedimiento de destilación: se aplica destilación on-policy (OPD) con muestreo de tokens, usando como profesor a JustRL-DeepSeek-1.5B y como estudiante al modelo base. El detalle metodológico clave es que el entrenamiento se realiza con un único prompt de dificultad media (`t22`) procedente de DAPO-Math-17k, en lugar de un conjunto amplio de datos.

La configuración de entrenamiento es de 300 pasos en la rama principal (con un checkpoint adicional en la rama `step_1000` tras 1.000 pasos), 64 rollouts por paso, optimizador AdamW con tasa de aprendizaje 1e-6, y una longitud máxima de 1.024 tokens para el prompt y 7.168 para la respuesta. El modelo conserva el formato de razonamiento del estudiante original, incluyendo las etiquetas think que separan el razonamiento interno de la respuesta final. El artículo asociado es "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172).

## Capacidades

- Generación de texto orientada a razonamiento matemático paso a paso, con salida final en formato `\boxed{}`.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think heredadas de DeepSeek-R1-Distill).
- Resolución de problemas de competición matemática (MATH-500, AMC, AIME).
- Conversación con plantilla de chat (`apply_chat_template`), lo que permite uso multi-turno básico.
- Generación de hasta 16.384 tokens nuevos según el ejemplo de uso de la model card.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Resolución asistida de problemas matemáticos de nivel preuniversitario y de competición: el modelo está optimizado para razonar paso a paso y devolver la respuesta en `\boxed{}`, lo que facilita la extracción automática de resultados en pipelines de corrección.
- Generación de explicaciones didácticas de ejercicios: su formato de razonamiento interno permite mostrar el desarrollo completo de una solución, útil en plataformas educativas que necesitan justificar cada paso.
- Evaluación comparativa de técnicas de destilación: al ser un checkpoint reproducible con dos revisiones (`main` y `step_1000`), sirve como referencia experimental para investigar OPD con pocos datos.
- Filtrado y verificación de soluciones matemáticas en datasets: puede usarse para generar cadenas de razonamiento que luego se validan contra la respuesta final, apoyando la curación de datos de entrenamiento.
- Prototipado de tutores matemáticos en inglés: con 1,5B parámetros y licencia MIT, es viable desplegarlo en entornos con recursos limitados para asistencia en ejercicios de álgebra y cálculo.
- Benchmark de infraestructura de inferencia: su tamaño permite ejecutar pruebas de latencia y throughput en GPUs de consumo, sirviendo como caso de estudio para comparar motores de inferencia con modelos de razonamiento pequeños.
- Investigación en razonamiento con presupuesto de tokens: el límite de 7.168 tokens de respuesta durante el entrenamiento lo hace adecuado para estudiar el equilibrio entre profundidad de razonamiento y coste computacional.

## Benchmarks y rendimiento

| Benchmark | Estudiante base | OneShot-OPD (step 300) | step 1000 | Profesor (JustRL-1.5B) |
|---|---:|---:|---:|---:|
| MATH-500 | 83,93 | 87,90 | 88,48 | 91,47 |
| AMC 2023 | 70,31 | 83,13 | 85,31 | 88,43 |
| AIME 2025 | 22,92 | 29,58 | 32,92 | 38,33 |
| Media | 59,05 | 66,87 | 68,90 | 72,74 |

Los datos provienen de la model card del autor. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 1.777.088.000 parámetros, en precisión completa (fp32) serían necesarios aproximadamente 7,1 GB solo para pesos; en fp16/bf16, unos 3,6 GB; en cuantizaciones de 8 bits, alrededor de 1,8 GB, y en 4 bits, cerca de 0,9 GB (estimaciones calculadas a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080 en fp16, y en GPUs de gama media con cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 8 GB o más de VRAM en fp16, y en GPUs con 4-6 GB usando cuantización (no confirmado en la documentación).
- Opciones de despliegue: `transformers` (ejemplo oficial en la model card), `text-generation-inference` (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles (`endpoints_compatible`). No se documentan instrucciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MATH-500 | AIME 2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OneShot-OPD-Math-Medium-R1-Distill-1.5B (step 1000) | 1,78B | No disponible (máx. entrenamiento 1.024/7.168) | 88,48 | 32,92 | MIT | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B (base) | 1,78B | No disponible en la información | 83,93 | 22,92 | MIT (según el modelo base) | Hugging Face |
| JustRL-DeepSeek-1.5B (profesor) | 1,5B (aprox., según nombre) | No disponible | 91,47 | 38,33 | No disponible en la información | Hugging Face |

La comparativa se limita a los tres modelos mencionados en la model card; no se dispone de datos de otros modelos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con un único prompt (`t22`) de DAPO-Math-17k: la generalización fuera de tareas matemáticas o de dominios distintos al entrenamiento no está garantizada.
- Soporte exclusivo de inglés; no se documenta rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación en problemas matemáticos fuera de la distribución de los benchmarks evaluados, especialmente en AIME 2025, donde la puntuación (32,92 en step 1000) sigue siendo baja en términos absolutos.
- El modelo base es una destilación de DeepSeek-R1, por lo que puede heredar sesgos y errores del modelo original; no se documentan análisis de sesgo.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base (DeepSeek-R1-Distill-Qwen-1.5B) y del profesor (JustRL-DeepSeek-1.5B), cuyas licencias no se detallan en la información proporcionada.
- El repositorio ocupa 7,1 GB, un tamaño considerable para un modelo de 1,5B, probablemente por incluir múltiples checkpoints; conviene revisar qué archivos se descargan.
- No se documentan capacidades de tool calling, agentes ni visión, por lo que no es adecuado para flujos agénticos.
- La longitud de contexto efectiva no está declarada; el límite de 7.168 tokens de respuesta durante el entrenamiento sugiere que respuestas más largas pueden degradar la calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-Medium-R1-Distill-1.5B
- Artículo (arXiv): https://arxiv.org/pdf/2609.04172
- Página del artículo en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Colección en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Profesor: https://huggingface.co/hbx/JustRL-DeepSeek-1.5B
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Publicación en X: https://x.com/HBX_hbx/status/2095716853196747175
