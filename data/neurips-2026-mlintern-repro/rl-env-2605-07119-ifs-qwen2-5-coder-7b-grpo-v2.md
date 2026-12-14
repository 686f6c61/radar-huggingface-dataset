# Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-qwen2.5-coder-7b-grpo-v2

## Resumen

Este repositorio contiene un adaptador LoRA entrenado con GRPO sobre el modelo base Qwen2.5-Coder-7B-Instruct, desarrollado por el grupo Neurips-2026-MLIntern-Repro como parte de un estudio de reproducción y falsificación del artículo arXiv 2605.07119 ("Classification Fields"). No se trata de un modelo de propósito general, sino de un artefacto de investigación especializado: el adaptador ha sido post-entrenado para resolver una tarea muy concreta de extrapolación sobre jerarquías IFS (Iterated Function Systems) no lineales, dentro de un entorno OpenEnv con verificación en sandbox.

La tarea consiste en implementar una función `fit_maps(X, Y)` que, a partir de n = 1 + K pares observados padre-hijo, aprenda K mapas capaces de extrapolar a los niveles 3, 4 y 5 de la jerarquía. La recompensa la calcula un verificador aislado y se normaliza de forma que la línea base afín del artículo puntúa 0 y el Classification Field Predictor (CFP) neuronal puntúa 1, con un techo de 3.

El interés del artefacto es metodológico: demuestra que GRPO con LoRA sobre un modelo de 7B puede llevar la recompensa media en held-out de 0.000 a 0.876 (greedy, 301 semillas) y superar a Qwen2.5-Coder-32B-Instruct en la misma tarea, acercándose a Gemini 3.5 Flash-Lite sin alcanzar a los modelos frontera más capaces. Es relevante para quienes investigan RL con verificación, entornos OpenEnv y reproducibilidad de resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-7B-Instruct) con adaptador LoRA entrenado mediante GRPO |
| Parametros totales | 7B en el modelo base; el adaptador LoRA se distribuye por separado (repo de 0.2 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Qwen2.5-Coder-7B-Instruct) |
| Tipos de cuantizacion | no disponible; el adaptador se distribuye en safetensors (pesos LoRA) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen2.5-Coder-7B-Instruct |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7B parámetros. El post-entrenamiento utiliza GRPO (Group Relative Policy Optimization) implementado con la librería TRL, con un adaptador LoRA en lugar de un ajuste completo. El entorno de RL es el dataset `rl-env-2605.07119-ifs-extrapolation`, construido sobre OpenEnv, que genera jerarquías IFS no lineales mediante la receta `generate_random_nonlinear_ifs` del artículo original.

Cada episodio presenta un prompt de tarea y el modelo debe escribir `fit_maps(X, Y)`. Un harness de confianza aplica la función devuelta tres veces para predecir los niveles 3, 4 y 5, y un verificador en sandbox calcula la recompensa `clip(log(MSE_affine / MSE) / log(MSE_affine / MSE_cfp), 0, 3)`. La evaluación pre-registrada v2 emplea 301 semillas held-out (200000-200399) con protocolo y anclas comprometidos antes de generar ninguna completación, decodificación greedy y 4 muestras a T = 0.7 con un máximo de 512 tokens nuevos. Se realizaron comprobaciones de hacking sobre 4.855 completaciones puntuadas, con 0 denegaciones de sandbox, 0 timeouts y 0 patrones prohibidos en respuestas con recompensa >= 1.

## Capacidades

- Generación de código Python especializado: el adaptador produce implementaciones de `fit_maps(X, Y)` que extrapolan jerarquías IFS no lineales.
- Razonamiento matemático aplicado: ajuste de mapas a partir de pares observados padre-hijo.
- Cumplimiento estricto de formato y restricciones del sandbox: el modelo base importa `sklearn` en todas las semillas greedy (rechazado por el sandbox), mientras que el adaptador evita dependencias no permitidas.
- Aprendizaje por refuerzo con recompensa verificable (RLVR) sobre una tarea acotada.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no documentadas; el entrenamiento se centra en una tarea de código.

## Casos de uso

- Reproducción de investigación en RL con verificación: sirve como referencia para replicar el pipeline GRPO + TRL + OpenEnv sobre una tarea con recompensa determinista y sandbox.
- Estudio de extrapolación en sistemas de funciones iteradas: permite comparar el adaptador con la línea base afín y el CFP neuronal del artículo 2605.07119 en las mismas semillas.
- Evaluación de metodología de falsificación: el adaptador se apoya en el estudio de falsificación de la línea base afín, útil para quienes investigan prácticas de reproducibilidad.
- Análisis de brecha entre modelos pequeños ajustados y modelos frontera: cuantifica cuánto acerca el GRPO a un 7B respecto a Gemini 3.5 Flash-Lite y cuánto lo separa de Gemini 4 Hydrogen.
- Auditoría de hacking de recompensa: el repositorio incluye comprobaciones sobre 4.855 completaciones y un demo de replay y re-scoring, útil para validar verificadores.
- Docencia y divulgación sobre post-entrenamiento con LoRA: ejemplo compacto (0.2 GB) de adaptador PEFT entrenado con GRPO sobre un modelo de código ampliamente disponible.

## Benchmarks y rendimiento

Evaluación pre-registrada v2 sobre 301 semillas held-out (200000-200399), intervalos de confianza al 95% por bootstrap:

| heldout-v2 (301 semillas) | Base 7B | Este adaptador | Qwen2.5-Coder-32B-Instruct | Gemini 3.5 Flash-Lite (API) | Gemini 4 Hydrogen (API, 39 semillas) |
|---|---|---|---|---|---|
| Recompensa media, greedy | 0.000 [0.000, 0.000] | 0.876 [0.755, 0.995] | 0.005 [0.000, 0.016] | 1.039 [0.918, 1.168] | 2.838 [2.726, 2.934] |
| Recompensa media, 4 muestras a T = 0.7 | 0.020 [0.008, 0.033] | 0.701 [0.636, 0.768] | 0.487 [0.432, 0.540] | no ejecutado | no ejecutado |
| Recompensa >= 1 (supera al CFP del artículo), greedy | 0% | 38% [32%, 43%] | 0% [0%, 1%] | 41% [36%, 47%] | 100% (39/39) |

Resultados adicionales:

- H1 pre-registrada (entrenado vs base, greedy, emparejado): +0.876 [+0.755, +0.995], Wilcoxon p = 4.4e-27 (154 semillas mejores, 0 peores, 147 empatadas). Soportada.
- Frente al modelo de 32B (4,5 veces mayor, greedy, emparejado): +0.870 [+0.748, +0.991], Wilcoxon p = 1.5e-26, Holm-ajustado 4.5e-26 (154 mejores, 1 peor).
- Frente a Gemini 3.5 Flash-Lite (greedy, emparejado, 301 semillas): -0.164 [-0.334, +0.004], Wilcoxon p = 0.055 (105 mejores, 132 peores, 64 empatadas); no significativo, pero no es un test de equivalencia.
- Frente a Gemini 4 Hydrogen (39 semillas): -1.896 emparejado en esas semillas.
- Panel exploratorio frontera (no pre-registrado, primeras 20 semillas heldout-v2): Gemini 3.6 Flash 2.809, 3.8 Flash 2.809 (19 semillas), 3.1 Flash-Lite 2.763, 3 Flash preview 2.658 (7 semillas), Hydrogen 2.820 (19 semillas), 3.5 Flash-Lite 1.141; este adaptador 0.997 en las mismas semillas.
- Entre respuestas válidas muestreadas, la recompensa media es 0.274 para el base y 1.203 para el adaptador (0.990 para el 32B), por lo que la ganancia no se explica solo por seguir el formato.
- Resultado held-out v1 (51 semillas, 100000-100063): recompensa media greedy 0.000 base vs 0.955 adaptador; 4 muestras a T = 0.7, 0.010 vs 0.686.

## Requisitos de hardware

- El adaptador LoRA ocupa 0.2 GB; la VRAM real la determina el modelo base Qwen2.5-Coder-7B-Instruct.
- Inferencia del base en FP16: aproximadamente 14-16 GB de VRAM; en cuantización de 4 bits, en torno a 5-6 GB (estimación orientativa, no publicada en la información disponible).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para FP16; GPU consumer de 8-12 GB solo con cuantización.
- Cabe en GPU consumer: sí, con cuantización en 8-12 GB; en FP16 requiere 24 GB o más.
- Opciones de despliegue: vLLM o TGI con soporte de adaptadores PEFT/LoRA, llama.cpp u Ollama para versiones cuantizadas del base fusionado, y transformers + PEFT para uso directo del adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recompensa media greedy (heldout-v2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-Coder-7B + LoRA GRPO) | 7B + LoRA | no disponible | 0.876 | apache-2.0 | Hugging Face (adaptador) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | no disponible | 0.000 | apache-2.0 | Hugging Face |
| Qwen2.5-Coder-32B-Instruct | 32B | no disponible | 0.005 | apache-2.0 | Hugging Face |
| Gemini 3.5 Flash-Lite (API) | no disponible | no disponible | 1.039 | propietaria | API |
| Gemini 4 Hydrogen (API) | no disponible | no disponible | 2.838 (39 semillas) | propietaria | API |

La comparación es específica de la tarea IFS-extrapolation; no implica rendimiento equivalente en código general, matemáticas o conversación.

## Limitaciones y advertencias

- El adaptador está especializado en una única tarea (extrapolación IFS); su rendimiento fuera de ella no está documentado y probablemente degrada las capacidades generales del base.
- El modelo base responde con `sklearn` en todas las semillas greedy, lo que el sandbox rechaza; parte de la mejora del adaptador es cumplimiento de restricciones, no solo capacidad matemática.
- El adaptador alcanza 0.876 de recompensa media frente a 2.838 de Gemini 4 Hydrogen: el techo de la escala (3) es alcanzable y este adaptador está lejos de él.
- La comparación con Gemini 3.5 Flash-Lite no es significativa (p = 0.055) y no constituye un test de equivalencia.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el entrenamiento con recompensa verificable reduce el riesgo de respuestas inválidas en la tarea, pero no lo elimina en otros contextos.
- Licencia apache-2.0 en el adaptador; conviene verificar también la licencia del modelo base Qwen2.5-Coder-7B-Instruct antes de uso comercial.
- Idiomas soportados no documentados; el uso previsto es generación de código Python.
- El adaptador se referencia a la revisión 233c2069 en la evaluación v2; resultados pueden variar con otras revisiones.
- No hay datos publicados de latencia, throughput ni contexto máximo en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-qwen2.5-coder-7b-grpo-v2
- Dataset del entorno: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-extrapolation
- Demo (replay y re-scoring): https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-demo
- Estudio de falsificación: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/falsify-2605.07119-classification-fields
- Artículo: https://arxiv.org/abs/2605.07119
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Protocolo y resultados v2: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-extrapolation/tree/main/eval_v2
- Protocolo de evaluación: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/rl-env-2605.07119-ifs-extrapolation/tree/main/eval
