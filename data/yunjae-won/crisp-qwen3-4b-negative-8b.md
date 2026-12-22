# yunjae-won/CRISP-Qwen3-4B-Negative-8B

## Resumen

CRISP-Qwen3-4B-Negative-8B es un ajuste fino del modelo Qwen3-4B de Alibaba Qwen, desarrollado por el usuario yunjae-won como parte del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena mediante destilación contrastiva de conocimiento con profesores fiables "peores": la recompensa compara Qwen3-14B bajo un prompt matemático estándar frente a una política de referencia Qwen3-8B con un prompt negativo que pide una solución incorrecta sin reconocer el error.

Se trata de un modelo de 4.022 millones de parámetros (4B) orientado a razonamiento matemático, con arquitectura transformer densa heredada de Qwen3-4B y pesos en safetensors. Su relevancia radica en el método de entrenamiento: usar un profesor negativo (deliberadamente peor) como denominador en la recompensa contrastiva, lo que según el paper asociado (arXiv:2612.15491, ICLR 2027) mejora la destilación frente al uso de un único profesor positivo.

El checkpoint publicado (`main`, equivalente a `step-50`) reporta una precisión media Accuracy@12 del 28,29% en una evaluación que promedia AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre, con decodificación sin modo thinking y 12 muestras por problema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 (4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; se espera compatibilidad con cuantizaciones estándar de transformers/GGUF, no confirmado por el autor) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4B parámetros de la familia Qwen3. Sobre esa base se aplica un ajuste fino por destilación contrastiva de conocimiento (método "Negative (8B)" del proyecto CRISP). La función de recompensa compara la probabilidad de las respuestas bajo dos políticas profesoras: Qwen3-14B con un prompt matemático estándar (numerador) y Qwen3-8B con un prompt negativo que solicita explícitamente una solución incorrecta sin reconocer el error (denominador). El coeficiente KL (β) es 1 y el entrenamiento consta de 50 pasos.

Los datos de entrenamiento provienen del split de matemáticas de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`), con aproximadamente 30.000 ejemplos. Se publican checkpoints cada 10 pasos (`step-10` a `step-50`), apuntando `main` al `step-50`. La innovación técnica principal es el uso de un profesor negativo fiable como referencia en la recompensa contrastiva, en lugar de un único profesor positivo, lo que según el paper reduce el sesgo de imitación y mejora la calidad de la destilación.

## Capacidades

- Generación de texto en modo conversacional (pipeline `text-generation`, `conversational`).
- Razonamiento matemático: es la capacidad objetivo del ajuste fino, entrenado sobre OpenThoughts math.
- Razonamiento multi-paso en problemas de competición (AMC, AIME, HMMT).
- Soporte de etiquetas think heredado de Qwen3-4B (la evaluación reportada se realizó con el modo thinking desactivado).
- Capacidades multilingües: no disponibles en la información proporcionada (heredadas de Qwen3-4B, no confirmadas por el autor).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.
- Visión y audio: no disponibles (modelo solo de texto).

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente con datos de OpenThoughts math y evaluado en AMC23, AIME24/25 y HMMT25, por lo que es adecuado para generar soluciones paso a paso en problemas de nivel olimpiada.
- Generación de soluciones candidatas con muestreo múltiple (best-of-N): el protocolo de evaluación del autor usa Accuracy@12 con 12 muestras por problema a temperatura 1.0, lo que sugiere su uso en pipelines de verificación por votación o reranking.
- Investigación en destilación contrastiva: sirve como checkpoint de referencia para reproducir o comparar el método CRISP frente a destilación estándar con un solo profesor.
- Tutoría matemática interactiva: al ser un modelo conversacional de 4B, puede integrarse en chatbots educativos que expliquen pasos intermedios de problemas, con coste de inferencia reducido.
- Generación de datos sintéticos matemáticos: puede usarse para producir soluciones etiquetadas que alimenten otros pipelines de entrenamiento o evaluación.
- Despliegue en entornos con recursos limitados: con 4B parámetros y pesos safetensors, es viable en una GPU de consumo cuantizado, adecuado para prototipos de razonamiento matemático en local.
- Evaluación comparativa de políticas de recompensa: útil en experimentos de RLHF/KD donde se necesite un estudiante de 4B entrenado con profesores de 8B y 14B.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Media Accuracy@12 (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 28,29% | Checkpoint step-50, thinking desactivado, 12 muestras por problema, temperatura 1.0, top-p 1.0, sin top-k, límite de 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparativas con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, más overhead de KV cache y activaciones (en torno a 10-12 GB en práctica).
- VRAM estimada en cuantización de 8 bits: aproximadamente 4-5 GB; en 4 bits: aproximadamente 2,5-3,5 GB (estimaciones según el tamaño de 4B parámetros; el autor no publica cuantizaciones).
- GPU recomendadas: NVIDIA A100, H100 o L40S para producción; RTX 4090, RTX 3090 o RTX 4080 para desarrollo en FP16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 sin cuantizar y en GPUs de 8-12 GB cuantizado a 8 o 4 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; vLLM, llama.cpp y Ollama no están confirmados por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-8B | 4B | No disponible | 28,29% Accuracy@12 (media 5 benchmarks) | No disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (base) | 4B | No disponible en la información | No disponible | No disponible en la información | Hugging Face (Qwen) |
| Qwen3-8B (profesor negativo) | 8B | No disponible en la información | No disponible | No disponible en la información | Hugging Face (Qwen) |
| Qwen3-14B (profesor positivo) | 14B | No disponible en la información | No disponible | No disponible en la información | Hugging Face (Qwen) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; es un riesgo para producción hasta verificarlo con el autor o el modelo base.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo heredado de Qwen3-4B.
- Riesgo de alucinación: como todo modelo de 4B entrenado en matemáticas, puede producir pasos incorrectos con apariencia plausible; la evaluación con Accuracy@12 (28,29%) indica que una parte sustancial de las muestras falla.
- El entrenamiento es corto (50 pasos) y sobre un dataset específico (OpenThoughts math, ~30.000 ejemplos), lo que puede limitar la generalización fuera del dominio matemático.
- La evaluación se realizó con el modo thinking desactivado; el rendimiento con thinking activado no está reportado.
- El uso de un profesor negativo (Qwen3-8B con prompt de error) introduce una dependencia del comportamiento de ese profesor; cambios en el prompt negativo podrían alterar el comportamiento del estudiante.
- No hay información sobre sesgos, seguridad ni filtrado de contenido.
- El modelo no declara soporte de tool calling ni capacidades de agente, por lo que no debe asumirse su uso en pipelines agénticos sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-8B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-8B/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Paper (arXiv:2612.15491): https://arxiv.org/abs/2612.15491
- Dataset OpenThoughts math split: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
