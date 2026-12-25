# yunjae-won/CRISP-Qwen3-4B-Negative-1.7B

## Resumen

CRISP-Qwen3-4B-Negative-1.7B es un ajuste fino por destilación contrastiva del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won. Forma parte de la colección CRISP (Contrastive Rewards from Instruction-Steered Policies) y aplica el método descrito en el artículo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, aceptado en ICLR 2027).

El modelo especializa a Qwen3-4B en razonamiento matemático mediante una señal de recompensa contrastiva: compara las respuestas de un profesor positivo (Qwen3-14B con un prompt matemático estándar) frente a las de una política de referencia negativa (Qwen3-1.7B con un prompt que induce deliberadamente soluciones incorrectas sin reconocer el error). Esta señal, junto con una penalización KL inversa hacia la política inicial, guía al estudiante hacia trayectorias correctas.

Es relevante porque demuestra que un profesor "peor" pero fiable, cuando se usa como referencia negativa, puede ofrecer una señal de destilación más estable y barata que métodos tradicionales de RLHF u OPD. Con 4.022 millones de parámetros y 50 pasos de entrenamiento, el ajuste obtiene una Accuracy@12 media del 33,64 % en cinco conjuntos de matemáticas competitivas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (familia Qwen3-4B) |
| Parametros totales | 4.022.468.096 (aprox. 4,02B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el Qwen3-4B base soporta 32.768 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | No disponible (heredados de Qwen3-4B, no declarados en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |

Tamaño del repositorio: 40,2 GB (incluye checkpoints intermedios step-10 a step-50). Checkpoint por defecto: `step-50`.

## Arquitectura y entrenamiento

El modelo es un ajuste fino del transformer Qwen3-4B. El entrenamiento emplea una pérdida de destilación contrastiva de Won et al. (2026): el estudiante (Qwen3-4B) se optimiza frente a una recompensa que compara las salidas de Qwen3-14B bajo un prompt matemático estándar (numerador) frente a Qwen3-1.7B bajo un prompt que le instruye a producir soluciones incorrectas sin reconocer el error (denominador). Se añade una penalización KL inversa con coeficiente β = 1 que regulariza al estudiante hacia su política inicial.

Los datos de entrenamiento provienen del split `yunjae-won/openthoughts_math_30k_opsd_split` (30.000 problemas matemáticos, procedentes de OpenThoughts math). El entrenamiento consta de 50 pasos, con checkpoints cada 10 pasos (step-10, step-20, ..., step-50). No se indica el número de tokens total procesados ni si se aplicó RLHF/DPO adicional; el método es una forma de destilación con recompensa, no RLHF clásico.

La innovación técnica es el uso de un "peor profesor fiable" (Qwen3-1.7B negativamente guiado) como referencia contrastiva, en lugar de un profesor más débil convencional o una política negativa aleatoria, lo que reduce el ruido de la señal.

## Capacidades

- Generación de texto y razonamiento matemático multi-paso (entrenado específicamente en problemas de competición).
- Resolución de problemas aritméticos y algebraicos; la evaluación se realiza con thinking desactivado.
- Generación de texto conversacional (etiqueta `conversational` en el modelo).
- Soporte de `text-generation-inference` y `endpoints_compatible` (compatible con despliegues TGI).
- Capacidades multilingües: no declaradas explícitamente; heredadas de Qwen3-4B pero no verificadas en esta ficha.
- Tool calling / function calling y uso de agentes: no declarados específicamente; Qwen3-4B base los soporta, pero el ajuste no documenta su preservación.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Tutorías de matemáticas paso a paso: el modelo genera soluciones detalladas a problemas de AMC, AIME y HMMT con razonamiento intermedio, útil para plataformas educativas que necesitan trazas de solución verificables.
- Evaluación automática de soluciones estudiantiles: al estar entrenado en problemas de competición con respuestas finales, puede comparar la solución del alumno con su propia derivación y señalar pasos erróneos.
- Generación de datasets sintéticos matemáticos: produce soluciones paso a paso con las que alimentar otros procesos de entrenamiento o validación de modelos de razonamiento.
- Investigación en destilación contrastiva: sirve como punto de partida o línea base para reproducir y extender el método CRISP de Won et al. (2026).
- Integración en pipelines de refuerzo con recompensa matemática: el modelo puede actuar como estudiante o como política de referencia en entornos de RL con verificadores de respuesta.
- Despliegue en entornos con recursos limitados: con 4B de parámetros entra en GPUs de consumo (por ejemplo, RTX 4090 en cuantización 4 bits) para prototipos de razonamiento matemático offline.
- Evaluación comparativa de checkpoints: los checkpoints intermedios (step-10 a step-50) permiten estudiar la evolución del rendimiento con el número de pasos de destilación.

## Benchmarks y rendimiento

La model card solo reporta la métrica agregada de Accuracy@12 media a través de AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November:

| Checkpoint | Accuracy@12 media (5 conjuntos) |
|---|---|
| step-50 (por defecto) | 33,64 % |

Condiciones de evaluación: thinking desactivado, 12 muestras por problema, temperatura 1,0, top-p 1,0, sin corte top-k, límite de 16.384 tokens nuevos.

No se publican resultados desglosados por conjunto ni comparaciones con modelos de referencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): ~8 GB de pesos + KV cache; con contexto de 4.096 tokens se recomienda ~12-16 GB.
- En cuantización 8 bits (no publicada por el autor, conversión manual): ~4,5 GB de pesos, ~8 GB totales.
- En cuantización 4 bits (no publicada): ~2,5 GB de pesos, ~5-6 GB totales.
- GPUs recomendadas: A100 40GB/80GB, H100, L40S, A10G para batch alto; RTX 4090 24GB, RTX 4080 16GB, RTX 3090 24GB para inferencia single-user en BF16 o cuantizado.
- Cabe en GPUs de consumo: sí, en RTX 4090/3090 en BF16 con contexto moderado, y en RTX 4060 Ti 16GB o RTX 4070 12GB con cuantización 4/8 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible por arquitectura Qwen3), llama.cpp y Ollama tras conversión a GGUF (no publicada; requiere conversión por el usuario).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Acc@12 media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1.7B (este) | 4,02B | No disponible | 33,64 % (5 conjuntos) | No disponible | Hugging Face, 91 descargas |
| Qwen3-4B (base) | 4,02B | 32.768 (según Qwen3, no confirmado en esta ficha) | No disponible en esta ficha | Apache 2.0 (según Qwen3, no confirmado) | Hugging Face |
| Qwen3-1.7B | 1,7B | 32.768 (según Qwen3, no confirmado) | No disponible en esta ficha | Apache 2.0 (según Qwen3, no confirmado) | Hugging Face |
| Qwen3-14B | ~14B | 32.768 (según Qwen3, no confirmado) | No disponible en esta ficha | Apache 2.0 (según Qwen3, no confirmado) | Hugging Face |

Nota: los datos de los modelos Qwen3 de referencia no figuran en la información proporcionada; se incluyen como contexto de la familia base sin verificación en esta ficha.

## Limitaciones y advertencias

- Sesgos: no hay análisis publicado de sesgos demográficos o lingüísticos; al derivar de Qwen3-4B hereda los sesgos conocidos de los datos de entrenamiento del modelo base.
- Riesgo de alucinación: pese a la especialización en matemáticas, el entrenamiento es corto (50 pasos), por lo que el modelo puede producir derivaciones plausibles pero incorrectas, especialmente en problemas fuera del dominio de competición.
- Contexto e idioma: la evaluación se limita a cinco conjuntos de matemáticas en inglés; no hay datos de rendimiento en castellano ni en otros idiomas. El soporte multilingüe no está verificado para este ajuste.
- Restricciones de licencia: la licencia no está declarada en la model card. Antes de un uso comercial deben consultarse los términos del modelo base (Qwen3-4B) y del autor; el repositorio no indica explícitamente la licencia.
- Caveat de evaluación: las métricas se han obtenido con thinking desactivado; activar el modo thinking de Qwen3 puede alterar el comportamiento y el rendimiento. El rendimiento reportado está limitado a Accuracy@12 con 12 muestras por problema, no a una única respuesta.
- Ajuste de 50 pasos: no se garantiza estabilidad en dominios fuera del matemático; los checkpoints intermedios pueden diferir significativamente en calidad.
- Tamaño del repositorio: 40,2 GB por contener múltiples checkpoints; descargar solo el checkpoint `step-50` o el necesario.
- Reproducibilidad limitada: no se documentan semillas, número de tokens ni detalles del prompt negativo usado, más allá de la descripción cualitativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1.7B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1.7B/tree/step-50
- Colección CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Artículo: https://arxiv.org/abs/2612.15491
