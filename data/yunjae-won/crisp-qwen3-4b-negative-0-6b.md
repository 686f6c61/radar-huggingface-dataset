# yunjae-won/CRISP-Qwen3-4B-Negative-0.6B

## Resumen

CRISP-Qwen3-4B-Negative-0.6B es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por yunjae-won, que aplica destilación contrastiva para mejorar el razonamiento matemático. El método compara las respuestas de un "profesor bueno" (Qwen3-14B con prompt estándar) frente a un "profesor malo" (Qwen3-0.6B con un prompt que induce soluciones incorrectas), de modo que el estudiante aprende a distinguir entre cadenas de razonamiento correctas e incorrectas.

El modelo se entrena sobre un subconjunto de OpenThoughts Math (30.000 problemas) y se publica como parte del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies) asociado al artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (ICLR 2027). Su relevancia radica en que demuestra que usar profesores deliberadamente "peores" pero fiables como referencia negativa mejora la precisión en problemas matemáticos de competición.

Con 4.022.468.096 parámetros y formato safetensors compatible con transformers y text-generation-inference, es un modelo orientado a text-generation especializado en matemáticas, con checkpoints intermedios cada 10 pasos de entrenamiento.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B y se ajusta mediante destilación contrastiva con la pérdida descrita en Won et al. (2026). La recompensa compara las salidas de Qwen3-14B con prompt matemático estándar (numerador) frente a las de Qwen3-0.6B con un prompt negativo que pide una solución incorrecta sin reconocer el error (denominador). Se añade una penalización KL inversa que regulariza al estudiante hacia su política inicial.

Los hiperparámetros publicados son: coeficiente KL β = 1, 50 pasos de entrenamiento, datos de OpenThoughts Math (split de 30.000 problemas). Los checkpoints se publican cada 10 pasos (step-10 a step-50), y `main` apunta a `step-50`. La precisión media Accuracy@12 en el paso 50 es del 34,65%.

## Capacidades

- Generación de texto con foco en razonamiento matemático.
- Resolución de problemas de competición (AMC23, AIME24, AIME25, HMMT25).
- Destilación de cadenas de razonamiento paso a paso.
- Soporte de etiquetas think del modelo base Qwen3 (desactivables en evaluación; el autor las desactiva al medir).
- Compatibilidad con text-generation-inference y endpoints compatibles.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de razonamiento matemático en competiciones: el modelo está ajustado específicamente para problemas tipo AMC/AIME/HMMT, por lo que sirve como referencia para medir precisión con muestreo múltiple (Accuracy@12).
- Investigación en destilación contrastiva: reproduce el pipeline CRISP con profesores bueno/malo, útil para estudiar cómo influye la calidad del profesor negativo en el estudiante.
- Generación de soluciones paso a paso para fines educativos: puede producir cadenas de razonamiento matemático detalladas, aprovechando el entrenamiento sobre OpenThoughts Math.
- Benchmarking de modelos matemáticos: al publicarse checkpoints intermedios (step-10 a step-50), permite analizar la evolución del rendimiento durante el entrenamiento.
- Base para ajustes posteriores en dominios matemáticos: al ser un fine-tune de Qwen3-4B con licencia no especificada, puede servir como punto de partida para experimentos de RL o SFT adicionales.
- Integración en pipelines de inferencia con TGI: al ser compatible con text-generation-inference y endpoints, se puede desplegar en servicios de generación de texto para tareas de matemáticas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step-50) | 34,65% |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov |
| Configuracion de evaluacion | Thinking desactivado, 12 completions, temperature 1.0, top-p 1.0, sin top-k, 16.384 tokens nuevos |

No se han publicado resultados desglosados por conjunto ni comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia general, un modelo de ~4.000 millones de parámetros en fp16 requiere aproximadamente 8 GB de VRAM solo para pesos, más memoria para KV cache.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: transformers, text-generation-inference y endpoints compatibles (según los tags del Hub).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-0.6B | 4,02B | No disponible | Mean Accuracy@12: 34,65% | No disponible | Hugging Face |
| Qwen3-4B (base) | 4B | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen3-14B (profesor) | 14B | No disponible | Usado como profesor bueno en el método | No disponible en esta ficha | Hugging Face |
| Qwen3-0.6B (profesor negativo) | 0,6B | No disponible | Usado como profesor malo en el método | No disponible en esta ficha | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene consultar el repositorio antes de desplegarlo en producción.
- Idiomas soportados no disponibles: no se garantiza cobertura multilingüe más allá del comportamiento del modelo base.
- Longitud de contexto no disponible: no se puede planificar el uso con prompts largos sin verificar la configuración del modelo base.
- Riesgo de alucinación: como todo modelo de lenguaje, puede generar razonamientos matemáticos plausibles pero incorrectos; el ajuste contrastivo reduce pero no elimina este riesgo.
- Especialización estrecha: el ajuste se centra en matemáticas (OpenThoughts Math); su rendimiento en otras tareas puede degradarse respecto al Qwen3-4B original.
- Evaluación limitada: solo se reporta Accuracy@12 agregada en cinco conjuntos; no hay métricas por conjunto ni comparativas con líneas base.
- Checkpoints intermedios: `main` apunta a `step-50`; usar otras etiquetas (step-10 a step-40) implica un modelo menos entrenado.
- Uso de profesores: el método depende de Qwen3-14B y Qwen3-0.6B con prompts específicos; reproducir el entrenamiento requiere acceso a esos modelos y a los prompts exactos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-0.6B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-0.6B/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Artículo (arXiv): https://arxiv.org/abs/2612.15491
- Dataset OpenThoughts Math split: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
