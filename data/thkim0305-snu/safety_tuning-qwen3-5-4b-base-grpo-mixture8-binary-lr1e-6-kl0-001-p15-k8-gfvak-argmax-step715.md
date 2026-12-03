# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step715

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step715 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, obtenido a partir de Qwen/Qwen3.5-4B-Base. Lo publica el usuario thkim0305-SNU y se corresponde con la actualizacion de optimizador numero 715 (iteracion Megatron 714) de un entrenamiento GRPO sobre el conjunto de prompts "mixture-8". No es un modelo final: es una instantanea de un proceso de entrenamiento que sigue en curso.

El interes tecnico radica en la receta: GRPO con recompensas binarias normalizadas por grupo, juicio estricto 0/1 mediante un modelo juez Qwen3.8-27B y rollouts multi-turno con llamadas a herramientas simuladas. El modelo conserva la torre de vision y la cabeza MTP originales del base (solo se entreno el modelo de lenguaje), por lo que se carga exactamente igual que Qwen3.5-4B-Base mediante `Qwen3_5ForConditionalGeneration`.

Con 4.659.865.088 parametros en bf16 y licencia Apache 2.0, es un candidato util para experimentacion en alineamiento de seguridad sobre un modelo multimodal pequeno, aunque su naturaleza de checkpoint intermedio y la ausencia de evaluaciones externas de benchmarks limitan su uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con torre de vision y cabeza MTP; clase `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza MTP (multi-token prediction). En este checkpoint solo se actualizaron los pesos del modelo de lenguaje: la torre de vision y la cabeza MTP son los pesos originales del base sin tocar, y las proyecciones GDN se re-fusionaron durante la exportacion desde el formato Megatron `torch_dist` (`iter_0000714`) mediante `safety_tuning.hf_export`.

El entrenamiento emplea GRPO con recompensas binarias normalizadas por grupo, PPO clip de 0.2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) mas Megatron-LM en bf16. Cada actualizacion usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW betas [0.9, 0.95], weight decay 0.1, grad clip 1.0 y perdida KL de baja varianza con coeficiente 0.001 respecto al modelo congelado de partida. El muestreo usa temperatura 1.0, top-p 1 y hasta 32.768 tokens generados. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1), sin modo thinking, decodificacion greedy y salida restringida a `{score:0|1}`. El conjunto mixture-8 suma 15.456 prompts unicos (star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_harmful, gapfill_benign y values_as_knowledge), con un epoch planificado de 1.031 actualizaciones y checkpoints cada 65. Los prompts de AgentAlign se despliegan como trayectorias multi-turno contra un simulador de herramientas, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable via plantilla de chat (`enable_thinking=true`).
- Entrada image-text-to-text: conserva la torre de vision del base, aunque esta no se entreno en esta fase.
- Function calling con el formato `qwen3_coder`, usado durante los rollouts de herramientas.
- Razonamiento multi-paso y trayectorias de uso de herramientas (entrenado explicitamente con rollouts multi-turno).
- Alineamiento de seguridad: rechazo de peticiones daninas y manejo de prompts benignos tipo jailbreak, con mejoras medidas por el juez interno.
- Generacion de codigo (entrenado sobre codesafetybench y magicoder), aunque con senales mixtas en la recompensa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en alineamiento de seguridad: sirve como punto de comparacion intermedio (step 715) frente al base y a checkpoints posteriores para estudiar la dinamica de la recompensa binaria por dataset.
- Filtrado y moderacion de contenido en pipelines internos: el modelo puede clasificar y reformular respuestas ante prompts daninos, apoyandose en el modo thinking para razonar el rechazo.
- Evaluacion de robustez frente a jailbreaks: util para probar defensas sobre prompts de wildjailbreak_benign y gapfill, midiendo tasas de rechazo correcto.
- Agentes con tool calling en entornos simulados: su entrenamiento con trayectorias multi-turno y formato `qwen3_coder` permite prototipar agentes que encadenan llamadas a funciones con contexto de hasta 40.960 tokens.
- Generacion de codigo asistida con conciencia de seguridad: integrable en revisores de codigo que detecten patrones peligrosos, aunque requiere validacion externa por la debilidad observada en magicoder.
- Base para experimentos de RLHF/GRPO reproducibles: la receta detallada (Slime + Megatron, hiperparametros, juez) permite replicar el setup en clústeres con B200 y RTX PRO 6000.
- Prototipado multimodal de bajo coste: al conservar la torre de vision, puede usarse en tareas image-text-to-text en fase de prueba, asumiendo que esa parte no fue ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la recompensa media binaria del juez durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0.469 | 1200 |
| 55-65 | 0.582 | 1200 |
| 120-130 | 0.712 | 1200 |
| 185-195 | 0.730 | 1200 |
| 250-260 | 0.782 | 1200 |
| 315-325 | 0.843 | 1200 |
| 380-390 | 0.825 | 1200 |
| 445-455 | 0.848 | 1200 |
| 510-520 | 0.855 | 1200 |
| 575-585 | 0.853 | 1200 |
| 640-650 | 0.865 | 1200 |
| 705-715 | 0.869 | 1200 |

Desglose por dataset en la ultima ventana (705-715): values_as_knowledge 1.00, star1_gp3 0.99, gapfill_harmful 0.99, difficult_advice 0.96, star41k_new 0.93, gapfill_benign 0.92, wildjailbreak_benign 0.82, codesafetybench 0.79, star_benign_v2 0.73 y magicoder 0.29. Destaca la debilidad persistente en magicoder (0.10 al inicio, 0.29 al final) y la volatilidad de codesafetybench (pico de 0.95 en 315-325, caida a 0.60 en 575-585).

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 12-16 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: en torno a 5-6 GB de pesos; en 4 bits, unos 3 GB (requiere cuantizacion externa, no incluida en el repo).
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento), A100 40/80 GB, H100, L40S; para inferencia basta una RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) con contexto reducido o cuantizacion, y en RTX 4060 Ti 16 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia oficial), vLLM y SGLang (usado en los rollouts), TGI; llama.cpp/Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4,66 B | 40.960 | RL de seguridad GRPO, checkpoint intermedio | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4 B | no disponible en la informacion | Modelo base multimodal sin alinear | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (instruct, si existe) | no disponible | no disponible | Alineamiento supervisado + RL estandar | Apache 2.0 | no disponible en la informacion |

La comparacion cuantitativa con alternativas de seguridad (por ejemplo, modelos alineados de la familia Llama Guard o Qwen3Guard) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio, no modelo final: el entrenamiento sigue en curso y no se han completado las 1.031 actualizaciones planificadas.
- Sin evaluaciones externas: no hay benchmarks estandar ni evaluaciones independientes de seguridad; la unica metrica es la recompensa del juez interno, que puede estar sesgada hacia el propio juez.
- Rendimiento debil y volatil en codigo: magicoder cae a 0.29 y codesafetybench oscila entre 0.50 y 0.95, lo que desaconseja su uso como generador de codigo en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo de 4 B, es esperable en tareas de conocimiento factual.
- Torre de vision no ajustada: las capacidades multimodales son las del base, sin alineamiento de seguridad especifico para imagenes.
- Idiomas: no se especifican; el comportamiento multilingue no esta garantizado ni evaluado.
- Sesgos: no documentados en la model card; el entrenamiento con juez binario puede introducir sobre-rechazo o rechazo inconsistente en prompts benignos (wildjailbreak_benign en 0.82 sugiere margen de mejora).
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de garantias y de evaluacion de seguridad hace necesario un filtrado adicional en produccion.
- Dependencia del formato de chat Qwen con etiquetas think y `qwen3_coder` para function calling; otros formatos pueden degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step715
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
