# yunjae-won/CRISP-Qwen3-4B-No-Steering-0.6B

## Resumen

CRISP-Qwen3-4B-No-Steering-0.6B es una variante ajustada por destilación contrastiva de Qwen3-4B, publicada por el usuario yunjae-won junto con la colección CRISP (Contrastive Rewards from Instruction-Steered Policies). El objetivo es mejorar el razonamiento matemático del estudiante (Qwen3-4B) destilando a partir de la diferencia de probabilidades a nivel de token entre dos políticas docentes de distinta calidad: Qwen3-14B como política "mejor" en el numerador y Qwen3-0.6B como política "peor" en el denominador. Esta versión concreta se denomina "No Steering (0.6B)" y corresponde al checkpoint `step-50`.

El entrenamiento está documentado en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, indicado con ICLR 2027). El modelo tiene 4.022.468.096 parámetros (dense) y un contexto de 32.768 tokens, si tomamos la configuración estándar de Qwen3-4B de la que parte. Es relevante ahora porque propone una receta de destilación reproducible y de bajo coste (50 pasos) para mejorar modelos pequeños de razonamiento matemático usando profesores de calidad desigualmente fiables, divulgando pesos, checkpoints intermedios y métrica de evaluación.

El repositorio ocupa 40,2 GB, lo que sugiere que contiene múltiples checkpoints (`step-10` a `step-50`) en safetensors de precisión completa o similar. El modelo es, por tanto, un fine-tuning del Qwen3-4B base, no una arquitectura nueva, y su licencia, idiomas soportados y cuantizaciones disponibles no están declarados en la información pública. A fecha de la ficha cuenta con 75 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), derivado del Qwen3-4B base |
| Parametros totales | 4.022.468.096 (≈4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración por defecto de Qwen3-4B) |
| Tipos de cuantizacion | No disponible (repo en safetensors, sin pesos GGUF publicados) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (el Hub no la declara; hereda o adopta la del Qwen3-4B base) |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer causal denso con 4.022.468.096 parámetros, y añade un ajuste fino por destilación contrastiva. La señal de recompensa se define como la diferencia de log-probabilidades por token entre dos políticas docentes: Qwen3-14B (numerador) y Qwen3-0.6B (denominador). Ambas usan el prompt estándar de matemáticas. Se añade una penalización de KL inversa (coeficiente β = 1) para regularizar al estudiante hacia su política inicial. En esta variante "No Steering (0.6B)" no se aplica el componente de instrucción/steering que sí describe la receta general del paper.

El entrenamiento se limita a 50 pasos sobre el conjunto de datos *OpenThoughts math split* (`yunjae-won/openthoughts_math_30k_opsd_split`, 30k muestras de matemáticas). El checkpoint por defecto es `step-50`, que es el que apunta `main`, y se publican tags cada 10 pasos (`step-10`, `step-20`, `step-30`, `step-40`, `step-50`). La evaluación reportada usa decodificación sin modo thinking y 12 muestras por problema con temperatura 1.0, top-p 1.0, sin top-k y límite de 16.384 tokens nuevos; la métrica es Accuracy@12 promediada sobre AMC23, AIME24, AIME25, HMMT25 Febrero y HMMT25 Noviembre. El valor medio en `step-50` es 33,54 %. No se documenta en la card el número total de tokens de entrenamiento más allá de las 30k muestras del split, ni la composición detallada del dataset.

## Capacidades

- Generación de texto y razonamiento paso a paso (cadena de pensamiento), con soporte explícito del modo thinking de Qwen3; la evaluación se realizó con thinking desactivado.
- Razonamiento matemático para problemas de competición (AMC, AIME, HMMT), que es el dominio objetivo del ajuste.
- Generación de código en un contexto generalista heredado de Qwen3, aunque no es la capacidad principal del adjustment.
- Capacidades multilingües heredadas de Qwen3, aunque la card no declara idiomas oficialmente.
- Integración con text-generation-inference y endpoints compatibles (tags en el Hub).
- No se declara tool calling/function calling, agentes multi-paso, visión ni audio en la información disponible.
- Destilación contrastiva a partir de profesores de calidad desigual (14B/0.6B) como rasgo metodológico.

## Casos de uso

- Investigación en destilación: reproducir la receta del paper y comparar checkpoints (`step-10` a `step-50`) para estudiar cómo la señal contrastiva de profesores desiguales afecta al razonamiento matemático.
- Mejora de un modelo matemático 4B en producción: integrar este fine-tuning sobre Qwen3-4B cuando se necesita un asistente de matemáticas de competición con precisión media superior al base, manteniendo el 4B para desplegar en una sola GPU.
- Generación de soluciones paso a paso en entornos educativos: el modelo está destilado con trayectorias de OpenThoughts math y evalúa con thinking desactivado, lo que favorece respuestas razonadas de forma compacta.
- Evaluación comparativa de recetas: usar la métrica Accuracy@12 sobre AMC23/AIME24/AIME25/HMMT25 como referencia para medir el impacto de β, pasos y elección de políticas docentes.
- Pipeline de fine-tuning de bajo presupuesto: la receta requiere solo 50 pasos y 30k muestras, por lo que es replicable con un único nodo y sirve como punto de partida para ajustar otros dominios.
- Análisis de comportamiento de "profesores peores": evaluar cómo el uso de Qwen3-0.6B en el denominador actúa como contraste negativo y mejora la fidelidad del estudiante en problemas matemáticos, como base para estudios de seguridad y fiabilidad de destilación.
- Despliegue experimental en TGI como servicio de matemáticas: los tags `text-generation-inference` y `endpoints_compatible` permiten levantarlo en un endpoint para pruebas A/B frente al Qwen3-4B base.

## Benchmarks y rendimiento

| Evaluación | Métrica | Resultado |
|---|---|---|
| Media Accuracy@12 (AMC23, AIME24, AIME25, HMMT25 Feb, HMMT25 Nov) | Accuracy@12 | 33,54 % (step-50) |
| MMLU, HumanEval, GSM8K | - | No publicados en la información disponible |

No se han publicado resultados de benchmarks detallados por competición ni comparativas con Qwen3-4B base en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8,1 GB de pesos (4,02B × 2 bytes), más KV cache; con contexto de 32K se recomienda al menos 16-24 GB con optimizaciones de paged attention.
- En cuantización INT8: aproximadamente 4-5 GB de pesos; en 4-bit: 2-3 GB de pesos. Esta variante no publica GGUF, por lo que estas cuantizaciones requirieren conversión propia desde safetensors.
- GPU recomendadas: A100 40GB/80GB o H100 para entrenamiento y despliegue con contexto largo; L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB) para servir en BF16 con contexto moderado.
- Cabe en consumer GPU: sí, en RTX 4090/3090 24 GB en BF16 con contexto reducido; en GPUs de 8-12 GB solo con cuantización INT8/4-bit tras conversión manual.
- Opciones de despliegue: transformers, text-generation-inference (tag oficial), vLLM, llama.cpp u Ollama tras convertir a GGUF.
- Latencia y throughput: no disponibles; no se han publicado medidas de latencia o tokens/s. El repositorio de 40,2 GB contiene varios checkpoints, lo que incrementa el almacenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Métrica matemática | Licencia | Notas |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-No-Steering-0.6B (este) | 4,02B | 32.768 | 33,54 % Accuracy@12 (media 5 sets) | No disponible | Fine-tuning destilado de Qwen3-4B con 50 pasos |
| Qwen/Qwen3-4B (base) | 4,02B | 32.768 | No disponible | Apache-2.0 (declarada en el repo original) | Modelo fuente, sin ajuste matemático específico |
| CRISP-Qwen3-4B restante de la colección (otras variantes de steering) | 4,02B | 32.768 | No disponible en esta ficha | No disponible | Misma receta con distintas configuraciones de steering |
| Qwen3-14B / Qwen3-0.6B (profesores) | 14B / 0,6B | 32.768 | No disponible en esta ficha | Apache-2.0 (en sus repos originales) | Usados como numerador y denominador de la recompensa |

Las comparaciones solo son orientativas: este es un fine-tuning del propio Qwen3-4B y cualquier diferencia de rendimiento se atribuye exclusivamente al proceso de destilación.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: antes de uso comercial debe verificarse en el repositorio del modelo base Qwen3-4B y contactar con el autor.
- Idiomas no declarados: aunque Qwen3 es multilingüe, no se ha validado el comportamiento fuera del inglés ni en dominios ajenos a las matemáticas.
- Riesgo de alucinación y de soluciones plausibles pero incorrectas: es un modelo matemático de 4B; la métrica reportada (33,54 % Accuracy@12) refleja todavía un nivel modesto en problemas de competición.
- Evaluación restringida: solo se reporta Accuracy@12 en un subconjunto de competiciones; no hay resultados de humanidades, código ni seguridad.
- El entrenamiento se limita a 50 pasos con β = 1: no se documenta la estabilidad fuera del régimen presentado ni con otros β, políticas docentes o datasets.
- Se recomienda evaluar con thinking desactivado según la metodología; con thinking activado el comportamiento no está descrito en la información disponible.
- El repositorio de 40,2 GB incluye múltiples checkpoints; conviene revisar los tags para descargar solo el checkpoint deseado.
- No se han publicado medidas de latencia, throughput ni requisitos de VRAM oficiales.
- Los profesores usados (Qwen3-14B y Qwen3-0.6B) pueden inyectar sesgos y estilos de respuesta duplicados en el estudiante; no se documenta análisis de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-0.6B
- Paper: https://arxiv.org/abs/2612.15491
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Checkpoint `step-50`: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-0.6B/tree/step-50
