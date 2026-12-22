# yunjae-won/CRISP-Qwen3-4B

## Resumen

CRISP-Qwen3-4B es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, desarrollado por el autor yunjae-won, que aplica una técnica de destilación de conocimiento contrastiva denominada CRISP (Contrastive Rewards from Instruction-Steered Policies). El método, descrito en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027), utiliza un profesor más grande (Qwen3-14B) que puntúa cada token del estudiante dos veces: una con el prompt matemático estándar y otra con una instrucción para razonar incorrectamente. La diferencia de log-probabilidades entre ambas evaluaciones actúa como recompensa para guiar el entrenamiento del estudiante.

El modelo está especializado en razonamiento matemático y se entrenó sobre el split de matemáticas de OpenThoughts (30.000 ejemplos). Con 4.022.468.096 parámetros, un tamaño de repositorio de 8,1 GB y pesos en formato safetensors, es relevante como demostración práctica de destilación contrastiva sobre un modelo base compacto de la familia Qwen3, con checkpoints intermedios publicados cada 10 pasos (step-10 a step-100).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y se ajusta mediante CRISP, un método de destilación de conocimiento contrastiva. El profesor, Qwen3-14B, evalúa cada token generado por el estudiante dos veces: con el prompt matemático estándar y con una instrucción que induce un razonamiento incorrecto. La diferencia en log-probabilidades constituye la recompensa, lo que permite aprovechar al profesor incluso cuando produce respuestas peores, de ahí el título del artículo ("Reliable Worse Teachers").

El entrenamiento se realiza sobre el split de matemáticas de OpenThoughts (yunjae-won/openthoughts_math_30k_opsd_split), con un coeficiente KL (β) de 0,05 y 100 pasos totales. El checkpoint principal (`main`) corresponde a `step-60`, seleccionado según la Tabla 3 del artículo. Se publican tags cada 10 pasos desde `step-10` hasta `step-100`. Las comparativas de steering usan `step-50`.

## Capacidades

- Generación de texto orientada a razonamiento matemático.
- Resolución de problemas matemáticos de competición (AMC23, AIME24, AIME25, HMMT25).
- Entrenamiento con destilación contrastiva (CRISP) sobre un profesor de mayor tamaño.
- Modo de pensamiento (thinking) disponible en el modelo base Qwen3, aunque las evaluaciones reportadas se realizaron con el pensamiento desactivado.
- Soporte de conversación (pipeline `text-generation`, tag `conversational`).
- Compatibilidad con text-generation-inference y endpoints.
- Capacidades multilingües: no disponibles en la informacion proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente sobre datos de matemáticas y evaluado en AMC23, AIME24/25 y HMMT25, por lo que es adecuado para generar soluciones paso a paso en dominios de olimpiadas y pruebas estandarizadas.
- Generación de soluciones con muestreo múltiple: la métrica Accuracy@12 con 12 completions por problema a temperatura 1.0 indica que el modelo está pensado para escenarios donde se muestrean varias respuestas y se selecciona la mejor, como en pipelines de verificación o reranking.
- Destilación de profesores en entornos con recursos limitados: sirve como caso de estudio reproducible para aplicar CRISP sobre un modelo de 4B a partir de un profesor de 14B, útil en investigación sobre destilación.
- Evaluación comparativa de métodos de destilación: los checkpoints intermedios (step-10 a step-100) permiten analizar la evolución del rendimiento durante el entrenamiento y comparar trayectorias.
- Fine-tuning posterior sobre tareas matemáticas específicas: al estar ajustado sobre OpenThoughts math, puede servir como punto de partida para especializaciones adicionales en dominios cuantitativos.
- Integración en pipelines de generación de texto: compatible con la librería transformers y text-generation-inference, lo que facilita su despliegue en servicios de generación con endpoints compatibles.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step-60, checkpoint principal) | 42,28 % |
| Mean Accuracy@12 (step-50, usado en figuras y tablas de steering) | 41,82 % |

La evaluación se realizó con el pensamiento desactivado, 12 completions por problema, temperatura 1.0, top-p 1.0, sin corte top-k y con un límite de 16.384 tokens nuevos. La media se calcula sobre AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November. No se proporcionan resultados desglosados por benchmark ni comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 4B parámetros en fp16 requiere aproximadamente 8 GB de VRAM solo para pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la informacion proporcionada.
- Opciones de despliegue: transformers (librería declarada) y text-generation-inference (tag `text-generation-inference`). Otras opciones como vLLM, llama.cpp u Ollama no están confirmadas.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B | 4.022.468.096 | No disponible | Mean Accuracy@12: 42,28 % (step-60) | No disponible | Hugging Face (yunjae-won/CRISP-Qwen3-4B) |
| Qwen3-4B (base) | ~4B | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen3-4B) |
| Qwen3-14B (profesor) | ~14B | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Hugging Face (Qwen/Qwen3-14B) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene consultar la licencia del modelo base Qwen3-4B y la del repositorio antes de usarlo en producción.
- Idiomas soportados no disponibles: el entrenamiento se centró en matemáticas sobre OpenThoughts, por lo que el rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación: como todo modelo generativo de 4B parámetros, puede producir razonamientos matemáticos plausibles pero incorrectos; la métrica Accuracy@12 del 42,28 % indica que una parte sustancial de las respuestas no es correcta.
- Evaluación con pensamiento desactivado: los resultados reportados se obtuvieron sin modo thinking; el rendimiento con pensamiento activado no está documentado en la informacion disponible.
- Checkpoints intermedios: el checkpoint principal es `step-60`, no el último (`step-100`); usar otros tags puede cambiar el rendimiento.
- Contexto máximo no confirmado: no se indica la longitud de contexto efectiva del ajuste, lo que limita el diseño de aplicaciones con entradas largas.
- Modelo de nicho: con 0 descargas y 0 likes en el momento de la consulta, no hay evidencia comunitaria de uso en producción ni validación independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B
- Checkpoint step-60: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B/tree/step-60
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo (arXiv:2612.15491): https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Profesor Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
