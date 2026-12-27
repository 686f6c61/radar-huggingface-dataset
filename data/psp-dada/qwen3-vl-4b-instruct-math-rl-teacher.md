# psp-dada/Qwen3-VL-4B-Instruct-Math-RL-Teacher

## Resumen
`psp-dada/Qwen3-VL-4B-Instruct-Math-RL-Teacher` es un modelo multimodal especializado en razonamiento matematico visual, desarrollado por el autor `psp-dada` como parte del proyecto Uni-OPD (Uni-OPD: Unifying On-Policy Distillation with a Dual-Perspective Recipe). Se obtiene a partir de `Qwen/Qwen3-VL-4B-Instruct` mediante aprendizaje por refuerzo con GRPO sobre el subconjunto de matematicas del dataset multimodal OpenMMReasoner-RL-74K.

Su funcion principal es actuar como "profesor" en un pipeline de destilacion on-policy (OPD), supervisando los rollouts de un modelo estudiante en tareas de razonamiento matematico multimodal. Es relevante ahora porque el articulo de Uni-OPD ha sido aceptado en ICLR 2027 y los autores han liberado codigo, scripts de entrenamiento y los pesos de este profesor de RL.

El modelo trabaja en tareas de image-text-to-text con pesos en bf16 y licencia Apache 2.0. La informacion disponible no detalla el numero de parametros exacto del modelo base (`Qwen3-VL-4B-Instruct`), la longitud de contexto ni los tipos de cuantizacion soportados, por lo que estos datos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL (transformer multimodal, tipo `qwen3_vl`) |
| Parametros totales | no disponible (el nombre indica 4B, pero no se verifica en la informacion) |
| Parametros activos | no aplica (no se declara MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, bf16) |

## Arquitectura y entrenamiento
El modelo se construye sobre `Qwen/Qwen3-VL-4B-Instruct`, un transformer multimodal de la familia Qwen3-VL capacitado para entrada imagen-texto y salida de texto. Sobre esta base se aplica un ajuste por refuerzo con GRPO (Group Relative Policy Optimization) durante 300 pasos, usando el subconjunto de matematicas de `OpenMMReasoner/OpenMMReasoner-RL-74K`. La etiqueta `qwen3_vl` y la libreria `transformers` confirman que mantiene la arquitectura del modelo base sin cambios estructurales.

La innovacion tecnica destacable pertenece al marco Uni-OPD, no a la arquitectura del propio modelo: este "profesor" se emplea en un esquema de destilacion on-policy con doble perspectiva. Por un lado, equilibrar datos en funcion de la dificultad offline y de la correccion online de los rollouts; por otro, calibrar los margenes del profesor con la recompensa de resultado como ancla global. La informacion disponible no detalla la composicion exacta del dataset ni si se aplico RLHF o DPO adicionales, mas alla del entrenamiento con GRPO.

## Capacidades
- Razonamiento matematico multimodal: responde preguntas de matematicas a partir de imagenes y texto (pipeline `image-text-to-text`).
- Generacion de texto y descripcion multimodal sobre la base Qwen3-VL.
- Interaccion conversacional (etiqueta `conversational`).
- Funcion de profesor en destilacion on-policy: sirve de modelo referencia para supervisar rollouts de un estudiante en el marco Uni-OPD.
- Capacidad de evaluacion en benchmarks de matematicas visual (MathVision, DynaMath, WeMath) segun la model card.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion.
- Capacidades multilingues: solo se declara ingles (`en`).

## Casos de uso
- Destilacion on-policy hacia un estudiante multimodal: el modelo actua como profesor en Uni-OPD, supervisando los rollouts del estudiante con margenes calibrados por la recompensa de resultado, lo que mejora la calidad de la senal de entrenamiento.
- Generacion de datos sinteticos de matematicas visuales: se puede usar para producir soluciones de referencia y paso a paso sobre problemas con imagen, utiles para ampliar datasets de entrenamiento.
- Tutoria automatizada de problemas matematicos en imagen: el modelo responde preguntas sobre diagramas, ecuaciones en imagen o graficos, con un enfoque especifico en razonamiento numerico.
- Evaluacion comparativa de modelos matemticos multimodales: sirve como referencia "teacher" para medir la brecha de rendimiento frente a modelos estudiantes en MathVision, DynaMath y WeMath.
- Investigacion en destilacion multi-profesor: se integra como uno de varios profesores especializados en un esquema que consolida capacidades en un unico estudiante.
- Servidor de recompensas en pipelines de RL: desplegado con SGLang (por ejemplo `python -m sglang.launch_server --model-path ... --tp 1`), se registra en `miles/Uni_OPD_utils/OPD_reward/teacher_server_list.json` para servir evaluaciones en linea.
- Validacion de soluciones matematicas en flujos de trabajo con imagenes: verifica respuestas de un estudiante o de un sistema de vision en problemas de matematicas visual y aporta correcciones.

## Benchmarks y rendimiento

| Modelo | MathVision | DynaMath | WeMath | Avg. |
|---|---|---|---|---|
| `Qwen3-VL-4B-Instruct` (base/estudiante) | 33.8 | 62.2 | 67.5 | 54.5 |
| `Qwen3-VL-4B-Instruct-Math-RL` (este profesor) | 47.2 | 65.3 | 79.5 | 64.0 |

La model card reporta estas cifras para el subconjunto de benchmarks matematicos multimodales. El entrenamiento GRPO mejora el promedio de 54.5 a 64.0, con el mayor incremento en MathVision (+13.4 puntos). No se proporcionan resultados de otros benchmarks (por ejemplo MMLU o HumanEval) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; con peso en bf16 y repo de 8.9 GB, se requiere una GPU con al menos ~9 GB de VRAM para cargar los pesos, mas memoria para activaciones y contexto.
- GPU recomendadas: no especificadas en la informacion. Para el despliegue como servidor SGLang se recomienda una GPU con capacidad bf16 y `tp 1` (una sola GPU).
- Encaje en GPU de consumo: previsiblemente si en GPUs consumer con >=16 GB de VRAM (por ejemplo RTX 4080/4090), a falta de confirmacion oficial.
- Opciones de despliegue: SGLang (`sglang.launch_server --tp 1`) es el metodo documentado en la model card; tambien es compatible con `transformers`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MathVision / DynaMath / WeMath) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Qwen3-VL-4B-Instruct` | ~4B (segun nombre; no verificado) | no disponible | 33.8 / 62.2 / 67.5 / Avg. 54.5 | Apache 2.0 | Hugging Face |
| `Qwen3-VL-4B-Instruct-Math-RL` (este) | ~4B (segun nombre; no verificado) | no disponible | 47.2 / 65.3 / 79.5 / Avg. 64.0 | Apache 2.0 | Hugging Face |
| Otros profesores de Uni-OPD | no disponible | no disponible | no disponible | Apache 2.0 (segun repositorio) | GitHub / Hugging Face |

## Limitaciones y advertencias
- El modelo esta especializado en matematicas multimodales; su rendimiento en tareas generales fuera de dominio no se reporta y probablemente sea inferior al del base Qwen3-VL-4B-Instruct.
- Solo se declara ingles; las capacidades en castellano u otros idiomas no estan garantizadas.
- Riesgo de alucinacion en problemas visuales complejos o ambiguos; las cifras de benchmarks (Avg. 64.0) indican que sigue cometiendo errores en una parte significativa de los casos.
- Orientado a un uso como profesor en destilacion: desplegarlo como asistente general puede no ser optimo sin validacion adicional.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base (`Qwen3-VL-4B-Instruct`) y del repositorio Uni-OPD.
- No se documentan sesgos conocidos ni requisitos de seguridad especificos.
- Al ser pesos bf16, no se ofrecen versiones cuantizadas oficiales (GGUF, AWQ, GPTQ) en la informacion disponible.

## Enlaces
- Hugging Face: https://huggingface.co/psp-dada/Qwen3-VL-4B-Instruct-Math-RL-Teacher
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Paper Uni-OPD: https://arxiv.org/pdf/2605.03677
- Codigo Uni-OPD: https://github.com/WenjinHou/Uni-OPD
- Licencia Uni-OPD: https://github.com/WenjinHou/Uni-OPD/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/OpenMMReasoner/OpenMMReasoner-RL-74K
