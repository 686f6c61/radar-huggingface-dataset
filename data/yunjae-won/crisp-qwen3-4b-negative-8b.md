# yunjae-won/CRISP-Qwen3-4B-Negative-8B

## Resumen

CRISP-Qwen3-4B-Negative-8B es un ajuste fino (finetune) del modelo Qwen3-4B de Qwen, desarrollado por el autor yunjae-won dentro del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena con una pérdida de destilación contrastiva orientada a matemáticas, cuyo objetivo es mejorar el razonamiento del estudiante mediante la comparación con un profesor "bueno" (Qwen3-14B con prompt matemático estándar) y un profesor "malo" fiable (Qwen3-8B con un prompt que pide una solución incorrecta sin reconocer el error). La innovación es usar políticas de referencia peores pero fiables como denominador de la recompensa.

El modelo tiene 4.022.468.096 parámetros en formato safetensors (unos 4B), se publica en Hugging Face como text-generation, compatible con Transformers y con endpoints de Text Generation Inference. Su relevancia actual es metodológica: sirve como artefacto reproducible de un método de destilación contrastiva publicado en arXiv (2612.15491) y aplicado a un conjunto de datos matemáticos (OpenThoughts math split).

No se dispone de información sobre licencia, idiomas soportados ni datos de benchmarks públicos más allá de la métrica de evaluación del autor (Accuracy@12 media del 28.29% en el paso 50).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (se menciona un límite de 16.384 tokens nuevos en evaluación, no la ventana de contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 40.2 GB; checkpoints en `main` y etiquetas de `step-10` a `step-50`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B y se ajusta con una pérdida de destilación contrastiva definida por Won et al. (2026) en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers". La recompensa se calcula comparando Qwen3-14B bajo un prompt matemático estándar con una política de referencia negativamente dirigida, Qwen3-8B, a la que se pide una solución incorrecta sin reconocer el error. Una penalización KL inversa regulariza al estudiante hacia su política inicial. El coeficiente KL (β) es 1 y el entrenamiento consta de 50 pasos.

Los datos de entrenamiento provienen del split matemático de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`). El checkpoint por defecto es `step-50`, y se publican etiquetas cada 10 pasos desde `step-10` hasta `step-50`. En la evaluación se desactiva el modo de pensamiento (thinking) del modelo base y se muestrean 12 completions por problema con temperatura 1.0, top-p 1.0, sin corte top-k y con un límite de 16.384 tokens nuevos.

## Capacidades

- Generación de texto y resolución de problemas matemáticos, orientada específicamente a conjuntos de competición (AMC23, AIME24, AIME25, HMMT25).
- Razonamiento de varios pasos, heredado del modelo base Qwen3-4B.
- Modo de pensamiento (thinking) disponible en el modelo base, aunque desactivado en la evaluación del autor.
- Compatibilidad con la pipeline de text-generation de Hugging Face y con endpoints de Text Generation Inference.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo específicas en la información disponible.

## Casos de uso

- Investigación en destilación contrastiva: reproducción y estudio del método CRISP comparando checkpoints `step-10` a `step-50` para analizar la evolución de la Accuracy@12 con distintos presupuestos de pasos.
- Evaluación de técnicas de destilación de matemáticas: uso del modelo como estudiante de referencia en experimentos con profesores "buenos" y "malos" y distintos coeficientes KL.
- Generación de soluciones matemáticas con muestreo múltiple: el modelo está diseñado para evaluarse con 12 completions por problema, lo que lo hace adecuado para pipelines de best-of-N en problemas de competición.
- Banco de pruebas de seguridad y robustez: como el entrenamiento usa un profesor negativamente dirigido que produce errores sin reconocerlos, el modelo puede emplearse para estudiar la propagación de respuestas incorrectas y la fiabilidad de la recompensa.
- Integración en entornos de investigación con Transformers: al estar en safetensors y ser compatible con la librería transformers, se puede cargar en scripts de evaluación existentes para benchmarks matemáticos.
- Estudio de equilibrio entre tamaño y capacidades: con 4B parámetros y un ajuste de 50 pasos, sirve para medir cuánto rendimiento matemático se obtiene con un estudiante pequeño frente a profesores de 8B y 14B.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 28.29% (step-50) |
| Metodologia | Thinking desactivado; 12 completions por problema; temperatura 1.0; top-p 1.0; sin top-k; max_new_tokens 16.384 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, los pesos en safetensors ocupan aproximadamente 4B parámetros (el repo ocupa 40.2 GB por incluir múltiples checkpoints e historial).
- GPU recomendadas: no disponible. Por el tamaño de 4B, sería esperable que funcione en GPUs consumer de gama alta, pero no se confirma en la información disponible.
- Opciones de despliegue: Transformers y Text Generation Inference (por los tags `text-generation-inference` y `endpoints_compatible`). Otras opciones (vLLM, llama.cpp, Ollama) no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-8B | 4.022.468.096 | no disponible | Accuracy@12 28.29% (step-50) | no disponible | Hugging Face |
| Qwen3-4B (base) | 4B | no disponible | no disponible | no disponible en la ficha | Hugging Face |
| Qwen3-8B (profesor negativo) | 8B | no disponible | no disponible | no disponible en la ficha | Hugging Face |
| Qwen3-14B (profesor positivo) | 14B | no disponible | no disponible | no disponible en la ficha | Hugging Face |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; hay que verificar la licencia en el repositorio antes de desplegar.
- Idioma no especificado: no se confirma el soporte multilingüe más allá de lo heredado de Qwen3-4B.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: el modelo se entrena con un profesor negativo que produce errores sin reconocerlos, por lo que puede presentar respuestas incorrectas con aparente seguridad; es necesario validar sus salidas en contextos de producción.
- Evaluación limitada: el único rendimiento publicado es Accuracy@12 en cinco benchmarks matemáticos con thinking desactivado y 16.384 tokens de generación; no hay datos de uso general, código o diálogo.
- Checkpoints múltiples: `main` apunta a `step-50`; asegúrate de fijar la revisión o etiqueta deseada al cargar el modelo.
- Entrenamiento corto (50 pasos): el ajuste es ligero y puede no transferir robustamente a dominios fuera de matemáticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-8B
- Articulo arXiv: https://arxiv.org/abs/2612.15491
- Coleccion de modelos CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-8B/tree/step-50
- Dataset OpenThoughts math split: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
