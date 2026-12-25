# yunjae-won/CRISP-Qwen3-4B-Not-Negative-14B

## Resumen

CRISP-Qwen3-4B-Not-Negative-14B es un ajuste fino por destilación contrastiva del modelo Qwen/Qwen3-4B, desarrollado por yunjae-won como parte de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se obtiene mediante la pérdida de destilación contrastiva descrita en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (Won et al., 2026; ICLR 2027), que compara las probabilidades logarítmicas de tokens entre el profesor (Qwen3-14B) bajo una instrucción de razonamiento riguroso y el mismo profesor bajo un prompt estándar de matemáticas.

El problema que resuelve es mejorar el razonamiento matemático de un estudiante de 4.000 millones de parámetros utilizando la señal de un profesor de mayor tamaño sin necesidad de datos etiquetados manualmente ni de RLHF convencional. El ajuste se realizó sobre el conjunto OpenThoughts math split (30.000 ejemplos) durante 50 pasos, con un coeficiente KL (β) de 10. El checkpoint por defecto es `step-50`, con versiones intermedias cada 10 pasos.

Su relevancia actual radica en que demuestra la viabilidad de la destilación contrastiva con profesores fiables de mayor tamaño para tareas matemáticas, logrando una precisión media Accuracy@12 del 25,11 % en cinco conjuntos de competición matemática (AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre) en un modelo que cabe en GPU de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (derivada de Qwen3-4B) |
| Parámetros totales | 4.022.468.096 (~4,02 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card |
| Tipos de cuantización | no disponible (repo en safetensors a precisión completa; el tamaño del repo, 40,2 GB, indica pesos en varios formatos de precisión) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |
| Pasos de entrenamiento | 50 (checkpoints cada 10 pasos) |
| Coeficiente KL (β) | 10 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B, un transformer decodificador de 4.022 millones de parámetros. El ajuste no modifica la arquitectura, solo los pesos mediante destilación contrastiva. El profesor es Qwen3-14B y el estudiante es Qwen3-4B. La pérdida de destilación contrastiva (Won et al., 2026) compara las probabilidades logarítmicas por token del profesor cuando se le instruye a usar razonamiento válido y riguroso frente a las que produce con un prompt estándar de matemáticas, generando una señal comparativa de mayor calidad que la destilación supervisada clásica. Se añade un término de penalización KL inversa (β = 10) que regulariza al estudiante hacia su política inicial. El entrenamiento duró 50 pasos sobre 30.000 ejemplos matemáticos del split OpenThoughts. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento matemático, con foco específico en problemas de competición (AMC, AIME, HMMT).
- Capacidad de razonamiento paso a paso (la model card indica etiquetas think y evaluación con thinking desactivado; el modelo admite ambos modos).
- Generación de código: heredada de Qwen3-4B, aunque no se ha verificado específicamente en este ajuste.
- Soporte multilingüe: heredado del modelo base Qwen3, pero no documentado en esta model card.
- No se documentan capacidades de visión, audio ni tool calling específicas para este ajuste, aunque el modelo base Qwen3-4B soporta function calling.

## Casos de uso

- Resolución automatizada de problemas matemáticos de competición: el modelo está ajustado para producir soluciones paso a paso en problemas tipo AIME y HMMT, por lo que es adecuado para sistemas de evaluación o generación de problemas con verificación posterior.
- Generación de datos sintéticos de razonamiento matemático: al ser un modelo pequeño (4 B) con señal de destilación de un profesor de 14 B, puede usarse como generador de trazas de razonamiento en pipelines de aumento de datos para entrenar modelos mayores o para construir datasets de matemáticas.
- Tutores educativos con razonamiento explícito: el ajuste sobre datos OpenThoughts matemáticos permite explicar soluciones paso a paso en entornos de aprendizaje asistido, donde el tamaño de 4 B permite desplegarlo en servidores modestos.
- Evaluación de pipelines de destilación: el modelo sirve como referencia en investigación para comparar métodos de destilación contrastiva frente a destilación supervisada, gracias a los checkpoints intermedios etiquetados cada 10 pasos.
- Prototipado de agentes de razonamiento: al heredar las capacidades de Qwen3-4B (tool calling, agentes, contexto largo del modelo base), puede integrarse en prototipos de agentes matemáticos en entornos de recursos limitados.
- Benchmark interno de modelos de matemáticas: con 25,11 % de Accuracy@12 medio en cinco benchmarks, puede usarse como línea base en evaluaciones comparativas internas de modelos de 4 B para tareas de razonamiento matemático.
- Despliegue en GPU de consumo para investigación: al caber en GPU como la RTX 4090 con cuantización, es útil para laboratorios que necesitan iterar sobre experimentos de matemáticas sin acceso a clústeres grandes.

## Benchmarks y rendimiento

| Conjunto | Métrica | Resultado |
|---|---|---|
| Media de AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov | Accuracy@12 (12 muestras, temperatura 1,0, top-p 1,0, sin top-k, 16.384 tokens nuevos, thinking desactivado) | 25,11 % |
| Benchmarks individuales | no disponible | no disponible |
| Comparación con otros modelos | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: ~8 GB en FP16/BF16 para 4,02 B de parámetros; ~4,5 GB en int8; ~2,5-3 GB en int4 (GGUF). El repositorio ocupa 40,2 GB porque contiene varios checkpoints (step-10 a step-50) además de los pesos finales.
- GPU recomendadas: A100 40 GB, H100, L40S para inferencia con mayor throughput; RTX 4090 (24 GB) sobrada para FP16 sin cuantizar.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080, RTX 4070 Ti (16 GB) y en GPUs de 8 GB si se usa cuantización int8/int4.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles (tag endpoints_compatible); llama.cpp, vLLM y Ollama no están documentados en la model card, aunque el formato safetensors es compatible con vLLM y TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Not-Negative-14B | 4,02 B | no disponible | 25,11 % Accuracy@12 medio | no disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | 4,02 B | no disponible | no disponible en esta ficha | licencia de Qwen3 (Apache 2.0 en Qwen3, no confirmada aquí) | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | 14 B | no disponible | no disponible en esta ficha | licencia de Qwen3 | Hugging Face (Qwen) |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; hereda los sesgos del modelo base Qwen3-4B y del dataset OpenThoughts.
- Riesgo de alucinación: presente, como en todo modelo generativo; el ajuste se centra en matemáticas y no se ha evaluado la fidelidad factual fuera de ese dominio.
- Limitaciones de contexto e idioma: la model card no documenta la longitud de contexto efectiva ni los idiomas soportados tras el ajuste; el modelo ha sido entrenado exclusivamente con datos matemáticos en inglés (presumiblemente, no confirmado).
- Licencia: no disponible; no se puede confirmar el uso comercial sin consultar al autor o la licencia del modelo base Qwen3-4B.
- El rendimiento matemático (25,11 % Accuracy@12 medio) es modesto; no es un modelo de referencia para competición matemática de alto nivel.
- El ajuste se realizó solo 50 pasos; el sobreajuste o la degradación de capacidades generales del modelo base no están documentados.
- La evaluación se realizó con thinking desactivado; el rendimiento con thinking activado no está documentado.
- El repositorio ocupa 40,2 GB por los múltiples checkpoints; en producción conviene descargar solo `step-50`.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Not-Negative-14B
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo arXiv: https://arxiv.org/abs/2612.15491
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Not-Negative-14B/tree/step-50
