# yunjae-won/CRISP-Qwen3-1.7B-OPD2

## Resumen

CRISP-Qwen3-1.7B-OPD2 es un fine-tuning por destilación de conocimiento del modelo base Qwen3-1.7B, desarrollado por el autor yunjae-won como parte de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo aplica la pérdida de destilación on-policy delta (OPD²) descrita en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491), que contrasta las políticas de recompensa Qwen3-14B (numerador) y Qwen3-14B-Base (denominador) para mejorar el aprendizaje de razonamiento matemático en un estudiante de 1.700 millones de parámetros.

El entrenamiento se realizó sobre el split OpenThoughts math (30.000 muestras) durante 100 pasos, con el checkpoint `step-50` como versión por defecto. El modelo está orientado a tareas de razonamiento matemático y generación de texto conversacional, con una precisión media Accuracy@12 del 22,04% en el paso 50 evaluada sobre AMC23, AIME24, AIME25 y HMMT25.

Su relevancia radica en demostrar que técnicas de destilación contrastiva con profesores "peores" (modelos base en lugar de instruct) pueden transferir capacidades de razonamiento matemático a modelos pequeños sin necesidad de grandes presupuestos de entrenamiento, lo que lo hace atractivo para investigación en eficiencia de destilación y para despliegue en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-1.7B, decoder-only) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se declaran cuantizaciones GGUF/AWQ/GPTQ en la información) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only de 1.720.574.976 parámetros. Sobre esa base se aplica una destilación on-policy delta (OPD²) que combina la formulación de Heo et al. (2026) con la variante de Won et al. (2026). La señal de recompensa se obtiene contrastando dos políticas: Qwen3-14B como numerador y Qwen3-14B-Base como denominador, de modo que la ventaja contrastiva se emplea únicamente donde su signo coincide con la ventaja OPD tras centrar ambas. La escala de recompensa es 1 y no se aplica penalización KL.

El entrenamiento se llevó a cabo durante 100 pasos sobre el dataset OpenThoughts math split (30.000 muestras, `yunjae-won/openthoughts_math_30k_opsd_split`). El checkpoint por defecto es `step-50`, y existen etiquetas cada 10 pasos desde `step-10` hasta `step-100`. No se reportan detalles sobre número total de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO adicionales.

## Capacidades

- Generación de texto conversacional en formato instruct.
- Razonamiento matemático, con entrenamiento específico sobre problemas de competición (AMC23, AIME24, AIME25, HMMT25).
- Resolución de problemas paso a paso (la evaluación se realiza con thinking desactivado, pero el modelo base Qwen3 soporta etiquetas think).
- Generación de código y matemáticas generales heredadas del modelo base Qwen3-1.7B.
- Compatible con text-generation-inference y endpoints compatibles con la API de OpenAI.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Investigación en destilación contrastiva: el modelo sirve como referencia reproducible para estudiar cómo profesores base ("peores") mejoran la señal de destilación frente a profesores instruct, gracias a los checkpoints cada 10 pasos que permiten analizar la evolución del aprendizaje.
- Resolución de problemas matemáticos de competición en entornos educativos: el modelo está entrenado específicamente sobre OpenThoughts math y evaluado en AMC/AIME/HMMT, por lo que puede emplearse para generar soluciones paso a paso en plataformas de práctica matemática.
- Evaluación comparativa de modelos pequeños: con 1.7B parámetros y un Accuracy@12 medio del 22,04%, es un punto de referencia útil para comparar técnicas de destilación o fine-tuning en modelos de menos de 2B.
- Despliegue en entornos con recursos limitados: al tratarse de un modelo de 1.7B, puede ejecutarse en una única GPU consumer (por ejemplo, RTX 4090) o incluso en CPU con cuantización, lo que facilita su uso en prototipos y aulas.
- Generación de datos sintéticos matemáticos: el modelo puede producir soluciones razonadas que sirvan como datos de entrenamiento o aumento de dataset en pipelines de destilación posteriores.
- Integración en pipelines de inferencia estándar: al ser compatible con transformers y text-generation-inference, puede servirse mediante endpoints compatibles con la API de OpenAI para aplicaciones de chat o asistentes matemáticos.
- Análisis de checkpoints intermedios: los tags `step-10` a `step-100` permiten estudiar curvas de aprendizaje y seleccionar el checkpoint óptimo para una tarea concreta.

## Benchmarks y rendimiento

La única métrica reportada en la model card es la Accuracy@12 media en el paso 50, calculada con thinking desactivado, 12 muestras por problema, temperatura 1.0, top-p 1.0, sin corte top-k y un límite de 16.384 tokens nuevos, promediada sobre AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November.

| Benchmark | Resultado |
|---|---|
| Accuracy@12 media (step-50) | 22,04% |
| Desglose por benchmark (AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov) | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa para un modelo de 1.7B en safetensors (FP16/BF16), se requerirían aproximadamente 3,5-4 GB de VRAM solo para pesos, más memoria para KV cache; con cuantización de 8 bits o 4 bits bajaría a rangos de 2-2,5 GB y 1-1,5 GB respectivamente, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible en la información. Por tamaño, cabría en GPUs consumer como RTX 3090, RTX 4090, RTX 4080 o incluso RTX 3060 de 12 GB en cuantización, así como en A100, H100 o L40S para serving.
- Cabe en consumer GPU: sí, presumiblemente en cualquier GPU con al menos 8 GB de VRAM en FP16, aunque no hay confirmación oficial.
- Opciones de despliegue: transformers y text-generation-inference están declarados en los tags; llama.cpp, Ollama y vLLM no están confirmados en la información.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-1.7B-OPD2 | 1,72B | no disponible | Accuracy@12 22,04% (step-50) | no disponible | Hugging Face (yunjae-won) |
| Qwen3-1.7B (modelo base) | 1,72B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-14B (profesor numerador) | 14B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-14B-Base (profesor denominador) | 14B | no disponible | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |

Nota: la comparativa se limita a los modelos citados en la información disponible; no se dispone de datos de benchmarks de los modelos Qwen3 de referencia en esta ficha.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, por lo que el uso comercial requiere contactar con el autor o consultar el repositorio original de Qwen3-1.7B.
- Idiomas soportados no disponibles: no se declara cobertura multilingüe, por lo que no se recomienda asumir capacidades fuera del inglés sin evaluación previa.
- Longitud de contexto no disponible: no se especifica la ventana máxima, aunque el modelo base Qwen3-1.7B suele soportar contextos largos; se recomienda verificar en la configuración del repositorio.
- Riesgo de alucinación: como todo modelo de 1.7B entrenado con destilación, puede producir razonamientos matemáticos plausibles pero incorrectos, especialmente en problemas fuera de la distribución de AMC/AIME/HMMT.
- Evaluación limitada: el único dato de rendimiento es Accuracy@12 con thinking desactivado; no se reportan métricas con thinking activado ni en otros dominios.
- Entrenamiento corto: 100 pasos sobre 30.000 muestras; el checkpoint `step-50` es el por defecto, pero no se garantiza que sea el óptimo para todas las tareas.
- Sesgos conocidos: no disponible en la información proporcionada.
- Uso en producción: al ser un modelo de investigación con 0 likes y 105 descargas en el momento de la ficha, se recomienda validación exhaustiva antes de su despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B-OPD2
- Checkpoint por defecto: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B-OPD2/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo principal (ICLR 2027): https://arxiv.org/abs/2612.15491
- Artículo de Heo et al. (2026): https://arxiv.org/abs/2607.15161
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset OpenThoughts math split: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
