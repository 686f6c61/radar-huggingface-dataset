# yunjae-won/CRISP-Qwen3-4B-No-Steering-0.6B

## Resumen

CRISP-Qwen3-4B-No-Steering-0.6B es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba, publicado por el autor yunjae-won dentro del proyecto CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena mediante destilación contrastiva de conocimiento para mejorar el razonamiento matemático: la recompensa se define como la diferencia de log-probabilidades por token entre dos políticas docentes, Qwen3-14B (numerador) y Qwen3-0.6B (denominador), ambas con el prompt matemático estándar.

La variante "No Steering (0.6B)" se corresponde con una de las configuraciones del artículo asociado, "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491). El entrenamiento usa el split matemático de OpenThoughts (30.000 ejemplos) y un coeficiente KL β = 1 durante 50 pasos. El checkpoint publicado es `step-50`, que reporta una Accuracy@12 media del 33,54 % promediando AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre.

Su relevancia radica en que demuestra que una destilación contrastiva bien diseñada (usando un docente peor como denominador de la recompensa) puede mejorar el rendimiento matemático de un modelo de 4.000 millones de parámetros sin necesidad de RLHF clásico ni de un docente de mayor tamaño en inferencia. El modelo hereda la arquitectura y el contexto de Qwen3-4B, con 4.022.468.096 parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-4B) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de 4.022 millones de parámetros. El ajuste fino se realiza con destilación contrastiva: para cada token generado por el estudiante (Qwen3-4B), la recompensa es la diferencia entre la log-probabilidad asignada por Qwen3-14B y la asignada por Qwen3-0.6B bajo el prompt matemático estándar. Esta señal se combina con una penalización KL (β = 1) respecto a la política de referencia.

El conjunto de entrenamiento es el split matemático de OpenThoughts (`yunjae-won/openthoughts_math_30k_opsd_split`, 30.000 ejemplos). El entrenamiento consta de 50 pasos; el checkpoint principal (`main`) apunta a `step-50`, y existen tags intermedios cada 10 pasos (`step-10` a `step-50`). En la evaluación se desactiva el modo de razonamiento (thinking) y se muestrean 12 completions por problema con temperatura 1,0, top-p 1,0, sin corte top-k y con un límite de 16.384 tokens nuevos. La métrica reportada es Accuracy@12 promediada sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre.

## Capacidades

- Generación de texto conversacional en inglés (pipeline `text-generation`).
- Razonamiento matemático reforzado mediante destilación contrastiva, evaluado en competiciones tipo AMC, AIME y HMMT.
- Modo de razonamiento (thinking) heredado de Qwen3-4B, aunque la evaluación oficial se realiza con el thinking desactivado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada (se hereda de Qwen3-4B, pero el autor no lo documenta).
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este finetune.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades de visión o audio: no disponibles (Qwen3-4B es un modelo de texto).

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está entrenado específicamente con el split matemático de OpenThoughts y evaluado en AMC23, AIME24/25 y HMMT25, por lo que es adecuado para generar soluciones paso a paso en problemas de olimpiada.
- Generación de soluciones matemáticas con múltiples muestras (best-of-N): dado que el autor reporta Accuracy@12 con 12 completions por problema, el modelo encaja en pipelines de muestreo múltiple con verificación posterior.
- Destilación de razonamiento matemático en modelos más pequeños: el checkpoint puede servir como docente intermedio (4B) para destilar hacia modelos de 0,5B-1,5B en pipelines de conocimiento matemático.
- Investigación en métodos de destilación contrastiva: el modelo es un artefacto reproducible del artículo CRISP, útil para comparar configuraciones (con y sin steering, distintos docentes denominadores).
- Evaluación de técnicas de post-entrenamiento sin RLHF: permite medir el impacto de una señal de recompensa basada en diferencia de log-probabilidades frente a DPO o RLHF clásico.
- Integración en pipelines de generación de texto con transformers y TGI: el modelo es compatible con `text-generation-inference` y `endpoints_compatible`, por lo que se puede desplegar en infraestructura estándar de Hugging Face.
- Benchmarking interno de modelos matemáticos: como checkpoint de 4B con métricas publicadas (33,54 % Accuracy@12), sirve de referencia para comparar nuevos finetunes del mismo tamaño.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 33,54 % (step-50) |
| Configuracion de evaluacion | thinking desactivado, 12 muestras por problema, temperatura 1,0, top-p 1,0, sin top-k, limite 16.384 tokens nuevos |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB para los pesos (4.022 M parámetros × 2 bytes) más overhead de KV cache y activaciones; en la práctica, unos 10-12 GB para contexto moderado.
- VRAM en cuantización de 8 bits: aproximadamente 4-5 GB de pesos.
- VRAM en cuantización de 4 bits: aproximadamente 2,5-3 GB de pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en FP16 con contexto amplio.
- Compatibilidad con GPU de consumo: sí, cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, en cuantización 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM (compatible con arquitectura Qwen3), llama.cpp y Ollama (requieren conversión a GGUF, no publicada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-No-Steering-0.6B | 4.022 M | no disponible | 33,54 % Accuracy@12 (media AMC23/AIME24/AIME25/HMMT25) | no disponible | Hugging Face (yunjae-won) |
| Qwen3-4B (base) | 4.022 M | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (segun Qwen3) | Hugging Face (Qwen) |
| Qwen3-14B (docente numerador) | 14 B aprox. | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (segun Qwen3) | Hugging Face (Qwen) |
| Qwen3-0.6B (docente denominador) | 0,6 B aprox. | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (segun Qwen3) | Hugging Face (Qwen) |

No se dispone de datos comparativos de benchmarks frente a otros finetunes matemáticos de 4B (por ejemplo, variantes de Qwen2.5-Math-7B o DeepSeek-R1-Distill-Qwen-1.5B) en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: el autor no declara licencia en la model card ni en los metadatos del Hub; no se puede asumir uso comercial sin verificar con el autor.
- Idiomas no declarados: la model card no especifica idiomas soportados; el entrenamiento se realizó con OpenThoughts math split, mayoritariamente en inglés.
- Sesgos conocidos: no documentados por el autor; al ser un finetune de Qwen3-4B, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente, como en cualquier modelo de 4B; el ajuste matemático puede aumentar la confianza en respuestas incorrectas en dominios fuera de matemáticas.
- Limitaciones de contexto: la longitud de contexto no se declara en la información disponible; se hereda de Qwen3-4B pero no se confirma.
- Checkpoint de solo 50 pasos de entrenamiento: el ajuste es corto y específico para matemáticas; el rendimiento en tareas generales (código, conversación abierta, multilingüe) puede degradarse respecto al Qwen3-4B original.
- Evaluación con thinking desactivado: los resultados reportados (33,54 % Accuracy@12) corresponden a una configuración concreta; el rendimiento con thinking activado no se reporta.
- Tamaño del repositorio de 40,2 GB: incluye múltiples checkpoints (step-10 a step-50), lo que aumenta el coste de descarga y almacenamiento.
- Sin cuantizaciones oficiales: no hay GGUF, AWQ ni GPTQ publicados por el autor; el despliegue en GPUs de consumo requiere conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-0.6B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-No-Steering-0.6B/tree/step-50
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
