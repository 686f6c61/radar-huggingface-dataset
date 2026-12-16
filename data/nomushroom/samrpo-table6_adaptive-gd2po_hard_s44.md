# noMushroom/samrpo-table6_adaptive-gd2po_hard_s44

## Resumen

samrpo-table6_adaptive-gd2po_hard_s44 es un checkpoint experimental de investigación publicado por el usuario noMushroom, derivado mediante ajuste fino con aprendizaje por refuerzo del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-7B. Se trata de un modelo de generación de texto de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) con arquitectura Qwen2, entrenado específicamente para razonamiento matemático con control adaptativo de la longitud de las respuestas.

El modelo forma parte de los experimentos SA-MRPO (Self-Adaptive Multi-Reward Policy Optimization) y corresponde al checkpoint de la configuración GD²PO con máscara dura, semilla 44, empleado en las Tablas 4 y 6 y las Figuras 2-3 de la publicación asociada. Su relevancia radica en que ejemplifica una línea de trabajo centrada en el equilibrio entre precisión y eficiencia de razonamiento: en lugar de optimizar únicamente la corrección de la respuesta, incorpora una recompensa cuadrática sobre la longitud con cotas (L_min, L_max) = (1024, 2048) tokens.

Es un artefacto de investigación con 42 descargas y sin likes en el momento de la consulta, pensado para reproducir resultados académicos más que para despliegue en producción. La licencia MIT y la compatibilidad con text-generation-inference facilitan su uso experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de DeepSeek-R1-Distill-Qwen-7B) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base DeepSeek-R1-Distill-Qwen-7B usa 128K tokens, pero no se confirma para este checkpoint) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos en float32; no se publican variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura Qwen2 del modelo base DeepSeek-R1-Distill-Qwen-7B, un transformer denso de 7,6 mil millones de parámetros destilado a partir de DeepSeek-R1. Sobre esa base se aplicó un ajuste fino con aprendizaje por refuerzo mediante el método GD²PO con máscara dura, dentro del marco experimental SA-MRPO (Self-Adaptive Multi-Reward Policy Optimization).

El entrenamiento se realizó durante una época (149 pasos) sobre el conjunto DeepScaleR-Preview, con 4 respuestas por prompt, 256 prompts por paso, tasa de aprendizaje de 1e-6 y un límite de 4.096 tokens por respuesta. La señal de recompensa combina corrección y una penalización cuadrática de longitud con cotas (L_min, L_max) = (1024, 2048) tokens, lo que induce un modo de razonamiento adaptativo: el modelo aprende a ajustar la extensión de su cadena de pensamiento según la dificultad del problema. El repositorio contiene la política final en float32.

## Capacidades

- Generación de texto y razonamiento matemático de varios pasos, con cadenas de pensamiento extensas (etiquetas think heredadas del modelo base).
- Resolución de problemas de competición: aritmética, álgebra, geometría y problemas tipo olimpiada (AIME, AMC, MATH, Minerva).
- Control adaptativo de la longitud de la respuesta: el entrenamiento con recompensa cuadrática de longitud favorece respuestas más cortas en problemas sencillos y más largas en problemas difíciles.
- Generación de código y texto general: capacidad heredada del modelo base, aunque no evaluada específicamente en este checkpoint.
- Conversación multi-turno: la etiqueta "conversational" indica soporte de formato de chat, aunque no se detalla la plantilla.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: parcialmente, vía cadenas de pensamiento; no se documenta integración con frameworks de agentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Reproducción de experimentos académicos de RL para razonamiento: el checkpoint está pensado para ejecutarse con el código de evaluación incluido (`scripts/eval_math.py`), lo que permite replicar las cifras de las Tablas 4 y 6 del artículo.
- Evaluación comparativa de métodos de RL multi-recompensa: sirve como referencia frente a otros checkpoints de SA-MRPO (distintas semillas, configuraciones de máscara o recompensas) para medir el efecto de la penalización de longitud.
- Investigación sobre eficiencia de razonamiento: permite estudiar el compromiso precisión-longitud usando la métrica de tokens medios por respuesta (485 tokens de media en la evaluación externa).
- Generación asistida de soluciones matemáticas con presupuesto de tokens controlado: útil en pipelines donde el coste por inferencia importa y se quiere limitar la extensión del razonamiento.
- Benchmarking de infraestructura de inferencia: al ser un modelo de 7,6 B en float32, sirve para validar despliegues con vLLM o TGI y medir throughput en GPUs de gama media.
- Filtrado y anotación de problemas matemáticos: el modelo puede generar soluciones de referencia para conjuntos de entrenamiento o validación de otros modelos.
- Educación y tutoría matemática experimental: generación de explicaciones paso a paso, siempre con supervisión humana por el riesgo de alucinación.

## Benchmarks y rendimiento

Evaluación externa con decodificación greedy y límite de 4.096 tokens:

| Benchmark | Problemas | Precisión (%) | Tokens medios de respuesta |
|---|---|---|---|
| AIME24 | 30 | 10,00 | 602 |
| AMC23 | 83 | 53,01 | 526 |
| MATH500 | 500 | 69,00 | 411 |
| Minerva | 272 | 23,90 | 402 |
| Media | — | 38,98 | 485 |

No se han publicado en la información disponible resultados de benchmarks comparativos frente a otros modelos (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos están en float32 (30,5 GB de repositorio), por lo que la carga directa requiere aproximadamente 30-31 GB de VRAM. Convertido a bfloat16 o float16, el modelo ocupa unos 15,2 GB; en cuantización de 8 bits, unos 7,6 GB; en 4 bits, unos 3,8-4,5 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para cargar los pesos en float32 sin cuantizar; A100 80 GB para mayor margen de contexto. En bfloat16 cabe en una RTX 4090 (24 GB) con holgura para el KV cache.
- Consumer GPU: sí, en cuantización de 4 u 8 bits cabe en RTX 3090, RTX 4090 y GPUs con 12-16 GB; en float32 no cabe en ninguna consumer GPU.
- Opciones de despliegue: transformers (uso documentado por el autor), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversión a GGUF (no se publican conversiones oficiales).
- Latencia y throughput estimados: no disponibles. El script de evaluación del autor usa tensor parallelism con 4 GPUs por defecto (`--tp 4`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión media en matemáticas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samrpo-table6_adaptive-gd2po_hard_s44 | 7,6 B | no disponible | 38,98 % (AIME24/AMC23/MATH500/Minerva) | MIT | Hugging Face, 42 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-7B (base) | 7,6 B | 128K tokens | no disponible en esta ficha | MIT | Hugging Face, ampliamente usado |
| Otros checkpoints SA-MRPO del mismo autor | 7,6 B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de otros autores (por ejemplo, Qwen2.5-Math-7B o DeepSeek-R1-Distill-Llama-8B) con cifras verificadas.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigación: no ha pasado auditorías de seguridad, alineación ni evaluación de sesgos.
- Riesgo de alucinación en razonamiento matemático: la precisión media es del 38,98 %, con solo un 10 % en AIME24; no es fiable para uso sin verificación en dominios de alta precisión.
- Longitud de contexto: no confirmada para este checkpoint; el límite de 4.096 tokens de respuesta del entrenamiento no implica un límite de contexto, pero no se documenta el máximo soportado.
- Idiomas: no se documenta qué idiomas soporta; el entrenamiento se realizó sobre DeepScaleR-Preview, orientado a inglés y matemáticas.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero el modelo base y los datos de entrenamiento pueden tener sus propias condiciones; conviene revisar la licencia de DeepScaleR-Preview.
- Pesos en float32: el repositorio ocupa 30,5 GB, lo que dificulta su descarga y despliegue; no hay versiones cuantizadas oficiales.
- Sin soporte documentado de tool calling, agentes ni visión; no debe asumirse.
- Métricas limitadas: no hay evaluación en MMLU, HumanEval ni GSM8K, por lo que el rendimiento fuera de matemáticas es desconocido.
- Reproducibilidad: el entrenamiento usó una única semilla (44) y una época; la varianza entre semillas no se documenta en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/noMushroom/samrpo-table6_adaptive-gd2po_hard_s44
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Configuración de entrenamiento citada en la model card: `samrpo/configs/table6_adaptive.yaml` (repositorio de código no enlazado en la información disponible)
- Script de evaluación citado: `scripts/eval_math.py` (repositorio de código no enlazado en la información disponible)
- No se han encontrado en la información proporcionada enlaces a paper, blog, demo ni repositorio de código adicionales.
