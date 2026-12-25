# yunjae-won/CRISP-Qwen3-1.7B

## Resumen
CRISP-Qwen3-1.7B es un ajuste fino del modelo Qwen3-1.7B de Qwen, desarrollado por el investigador yunjae-won, que aplica el método CRISP (*Contrastive Rewards from Instruction-Steered Policies*) descrito en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). El objetivo es mejorar las capacidades matemáticas de un modelo pequeño (1.720.574.976 parámetros) mediante destilación contrastiva a partir de un profesor mucho mayor, Qwen3-14B.

La innovación clave reside en cómo se calcula la recompensa: el profesor puntúa cada token del estudiante dos veces, una con el prompt matemático estándar y otra con una instrucción para razonar de forma incorrecta; la diferencia entre las log-probabilidades sirve como señal de recompensa. Un término de penalización KL inverso (β = 0.05) regulariza al estudiante hacia su política inicial. El entrenamiento se realizó sobre el conjunto OpenThoughts math split (30.000 ejemplos) durante 100 pasos.

El modelo es relevante en el contexto actual de investigación sobre destilación y post-entrenamiento de modelos pequeños con razonamiento matemático, mostrando que un modelo de 1.7B puede alcanzar un Accuracy@12 medio del 28,26 % en benchmarks de competición matemática (AMC23, AIME24, AIME25, HMMT25 febrero y noviembre) tras 50 pasos de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-1.7B; detalles internos no disponibles) |
| Parámetros totales | 1.720.574.976 |
| Parámetros activos | No es MoE (no disponible como MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo base Qwen/Qwen3-1.7B, un transformer de 1.720.574.976 parámetros. Sobre él se aplicó un ajuste fino con la pérdida CRISP: el profesor Qwen3-14B evalúa cada token generado por el estudiante bajo dos condiciones (prompt matemático estándar y una instrucción para razonar incorrectamente), y la diferencia de log-probabilidades actúa como recompensa. Se añadió una penalización KL inverso con coeficiente β = 0.05 para mantener al estudiante cerca de su política inicial.

El entrenamiento se llevó a cabo sobre el split OpenThoughts math de 30.000 ejemplos (`yunjae-won/openthoughts_math_30k_opsd_split`) durante 100 pasos, con checkpoints disponibles cada 10 pasos (de `step-10` a `step-100`). El checkpoint por defecto `main` apunta a `step-50`. Los detalles sobre composición exacta del dataset, uso de RLHF/DPO u otras innovaciones técnicas (decodificación especulativa, atención lineal, etc.) no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento matemático especializado (AMC23, AIME24, AIME25, HMMT25).
- Modo de razonamiento desactivable: la evaluación se realizó con *thinking* deshabilitado (no se especifican detalles de las etiquetas think internas).
- Destilación contrastiva orientada a matemáticas: el modelo está optimizado para problemas de competición matemática.
- Generación de conversaciones multi-turno (tag `conversational`).
- Compatible con `text-generation-inference` y endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la información proporcionada (más allá del razonamiento matemático).
- Capacidades multilingües: no disponibles explícitamente.
- Visión / audio: no disponibles.

## Casos de uso
- **Resolución de problemas matemáticos de competición**: el modelo está entrenado específicamente para benchmarks tipo AIME y AMC; se usaría como candidato en pasarelas de evaluación automática de razonamiento matemático con muestreo múltiple (Accuracy@12).
- **Tutoring matemático educativo en castellano**: se podría integrar en asistentes de refuerzo escolar que expliquen paso a paso la resolución de ejercicios, siempre que el prompt esté adaptado al idioma y se valide el resultado con verificadores simbólicos.
- **Generación de soluciones candidatas en pipelines de verificación**: al generar 12 completions por problema, se usa como generador en un sistema *best-of-N* con un verificador (por ejemplo, un modelo de comprobación o un solucionador simbólico) que selecciona la respuesta correcta.
- **Investigación en destilación contrastiva**: sirve como punto de referencia para reproducir el método CRISP con profesores de distintos tamaños o instrucciones de fallo alternativas.
- **Ajuste adicional (*fine-tuning*) de dominio matemático**: al ser un modelo pequeño (1.7B) y con checkpoints intermedios cada 10 pasos, permite experimentar con diferentes puntos de partida para tareas matemáticas específicas (estadística, álgebra lineal, etc.).
- **Prototipado en entornos con recursos limitados**: aprovechando su tamaño reducido, se puede desplegar en estaciones de trabajo con una sola GPU consumer para experimentos de razonamiento matemático antes de escalar a modelos mayores.
- **Generación de datos sintéticos para entrenamiento**: las soluciones generadas con múltiples muestras pueden usarse como datos de entrenamiento para modelos más pequeños o para filtrar/mejorar datasets matemáticos.
- **Evaluación comparativa de métodos de post-entrenamiento**: se utiliza como estudiante de referencia para contrastar CRISP frente a otros métodos de destilación (SFT, DPO, RLHF) en el mismo modelo base Qwen3-1.7B.

## Benchmarks y rendimiento
La model card reporta un Accuracy@12 medio del 28,26 % en el paso 50, calculado como promedio de los siguientes benchmarks: AMC23, AIME24, AIME25, HMMT25 (febrero) y HMMT25 (noviembre). El protocolo de evaluación deshabilita el modo *thinking* y usa 12 completions por problema con temperatura 1.0, top-p 1.0, sin corte top-k, con límite de 16.384 tokens nuevos.

| Benchmark | Resultado (Accuracy@12, step-50) |
|---|---|
| AMC23 | No disponible individualmente |
| AIME24 | No disponible individualmente |
| AIME25 | No disponible individualmente |
| HMMT25 febrero | No disponible individualmente |
| HMMT25 noviembre | No disponible individualmente |
| Media (los cinco anteriores) | 28,26 % |

No se dispone de comparación con modelos similares en la información proporcionada.

## Requisitos de hardware
- **VRAM estimada para inferencia**: para un modelo de 1.720.574.976 parámetros, en FP16 se requiere aproximadamente ~3,5 GB de pesos (más overhead de activaciones y KV cache). En cuantización 8 bits ~1,8 GB; en 4 bits ~1 GB. No se dispone de cifras oficiales del autor.
- **GPU recomendadas**: por tamaño, cabe en GPU consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, etc. Para despliegue en servidor, A100, H100 o L40S son válidas pero sobredimensionadas; también puede ejecutarse en GPU de menor rango si se cuantiza.
- **Cabe en consumer GPU**: sí, prácticamente cualquier GPU con al menos 6 GB de VRAM (o 8 GB para dejar margen de activaciones y KV cache).
- **Opciones de despliegue**: transformers (librería oficial del repo), text-generation-inference (tag `text-generation-inference`), inference endpoints compatibles de Hugging Face. Otras opciones como vLLM, llama.cpp, Ollama o TGI completo no están confirmadas en la información; el formato de pesos es safetensors, por lo que llama.cpp requeriría conversión a GGUF no documentada.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-1.7B (este) | 1.720.574.976 | No disponible | 28,26 % Accuracy@12 medio en AMC23/AIME24/AIME25/HMMT25 | No disponible | Hugging Face (123 descargas, 1 like) |
| Qwen/Qwen3-1.7B (base) | 1.720.574.976 | No disponible | No disponible en esta información | No disponible en esta información | Hugging Face |
| Qwen3-14B (profesor) | 14B (aprox.) | No disponible | No disponible en esta información | No disponible en esta información | Hugging Face |
| Otras destilaciones basadas en Qwen3-1.7B | No disponible | No disponible | No disponible | No disponible | No disponible |

Solo se comparan los dos modelos efectivamente referenciados en la información proporcionada; no se dispone de datos de rendimiento del base Qwen3-1.7B ni de benchmarks comparados. No se han encontrado en la ficha otros modelos comparables directamente.

## Limitaciones y advertencias
- **Licencia no especificada**: el campo de licencia aparece "no disponible" en el Hub; no se puede garantizar su uso comercial sin verificar la licencia del modelo base Qwen3-1.7B y del repositorio.
- **Idiomas no declarados**: no se especifica el soporte multilingüe; aunque Qwen3 suele tener cobertura multilingüe, no hay confirmación para este ajuste fino.
- **Sesgos**: no se reporta análisis de sesgos; al ser un ajuste fino sobre matemáticas, el riesgo de degradación en otras tareas (lenguaje natural general, código, diálogo) es plausible y no está cuantificado.
- **Riesgo de alucinación**: no se aportan estudios de alucinación; en tareas matemáticas, el modelo puede producir pasos plausibles pero incorrectos, por lo que se recomienda validación externa.
- **Longitud de contexto**: no se especifica, por lo que no se recomienda asumir ventanas largas sin comprobación empírica.
- **Etiquetado del modo thinking**: la evaluación se realizó con *thinking* deshabilitado; no se detallan formatos de prompt necesarios ni etiquetas think.
- **Tamaño y limitaciones de contexto y capacidad**: con 1.7B parámetros, el rendimiento 28,26 % en Accuracy@12 indica capacidad limitada en comparación con modelos mucho mayores; no apto para tareas matemáticas de nivel investigación sin verificación.
- **Checkpoint por defecto**: `main` apunta a `step-50`, no al último (step-100); hay que seleccionar el checkpoint deseado explícitamente.
- **Datos veterinarios**: conjunto solo de matemáticas (OpenThoughts math split); el ajuste fino puede degradar otras capacidades respecto al base Qwen3-1.7B (riesgo de catastrophic forgetting no cuantificado).
- **No publicado**: no hay documentación sobre hardware mínimo, rendimiento en producción, latencia ni throughput.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Checkpoints: https://huggingface.co/yunjae-won/CRISP-Qwen3-1.7B/tree/step-50 (y tags step-10 a step-100)
- Artículo arXiv: https://arxiv.org/abs/2612.15491
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Cita BibTeX: disponible en la model card con título "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (Won, Hwang, Seo, Oh; 2026)
