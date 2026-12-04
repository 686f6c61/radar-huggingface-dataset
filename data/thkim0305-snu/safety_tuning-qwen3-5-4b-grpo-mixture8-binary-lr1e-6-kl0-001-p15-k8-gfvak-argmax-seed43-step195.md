# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step195

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step195 es un checkpoint intermedio de ajuste fino por refuerzo (GRPO) sobre Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es la alineación de seguridad: el modelo se optimiza para responder de forma segura a prompts benignos, rechazar peticiones dañinas y mantener utilidad en tareas de código, consejo y conocimiento de valores. No es un modelo final, sino una instantánea del paso 195 de un entrenamiento que continúa.

El modelo conserva la arquitectura multimodal de Qwen3.5 (Qwen3_5ForConditionalGeneration), con 4.659.865.088 parámetros en bf16 y una ventana de contexto de 40.960 tokens durante el entrenamiento. Solo se entrena el modelo de lenguaje; la torre de visión y la cabeza MTP permanecen con los pesos originales del modelo base, por lo que el checkpoint se carga exactamente igual que Qwen3.5-4B-Base.

Su relevancia es metodológica: documenta con detalle una receta de RL de seguridad con recompensas binarias juzgadas por un modelo (Qwen3.8-27B), mezcla de ocho conjuntos de prompts y evaluación por trayectorias de uso de herramientas. Es útil para investigadores que estudian alineación, robustez frente a jailbreaks y el equilibrio entre seguridad y utilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal con torre de vision y cabeza MTP; solo se entrena el LM) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (contexto nativo del base no disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). El ajuste se realiza únicamente sobre el modelo de lenguaje; la visión y la MTP se copian sin modificar desde el base, y las proyecciones GDN se re-fusionan durante la exportación a Hugging Face. Los pesos se exportan en bf16 mediante `safety_tuning.hf_export` desde un checkpoint Megatron torch_dist (`iter_0000194`).

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM. Cada actualización emplea 15 prompts con 8 rollouts cada uno (120 secuencias), learning rate constante de 1e-6, AdamW con betas [0,9, 0,95], weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado de partida. El muestreo usa temperatura 1,0, top-p 1 y hasta 32.768 tokens generados. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El plan es una época sobre 15.456 prompts únicos (1.031 actualizaciones), con checkpoints cada 65 actualizaciones; este es el paso 195.

La mezcla de datos (mixture-8) incluye star1_gp3 (1.000), star_benign_v2 (915), codesafetybench (900), magicoder (1.000), difficult_advice (1.982), wildjailbreak_benign (1.997), star41k_new (2.409), gapfill_harmful (2.432), gapfill_benign (1.621) y values_as_knowledge (1.200). Los rollouts de herramientas usan definiciones sintéticas y un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable (etiquetas think mediante `enable_thinking=true`).
- Razonamiento multi-paso con hasta 32.768 tokens generados por respuesta.
- Respuestas de seguridad: rechazo de prompts dañinos y trato cuidadoso de consejos delicados (difficult_advice).
- Uso de herramientas y function calling con el formato `qwen3_coder`, incluyendo trayectorias multi-turno contra un simulador.
- Generación y análisis de código, con foco en seguridad de código (codesafetybench, magicoder).
- Conocimiento de valores y normas (values_as_knowledge).
- Capacidad multimodal heredada del base (torre de visión intacta), aunque no fue entrenada en este ajuste.
- Soporte multilingüe: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: sirve como checkpoint intermedio para estudiar la evolución de la tasa de respuestas seguras entre actualizaciones (de 0,471 a 0,792 de recompensa media) y comparar curvas por conjunto de datos.
- Moderación y filtrado de contenido: el modelo puede clasificar o reformular peticiones dañinas en pipelines de moderación, apoyándose en su entrenamiento con gapfill_harmful y wildjailbreak_benign.
- Asistentes con rechazo controlado: en atención al cliente o asistentes internos donde se requiere rechazar peticiones fuera de política sin perder utilidad en consultas benignas.
- Evaluación de robustez frente a jailbreaks: útil como sujeto de pruebas para medir la resistencia a ataques adversariales antes y después de más pasos de RL.
- Generación de código con conciencia de seguridad: puede integrarse en revisión de parches o sugerencias de código, dado su entrenamiento con codesafetybench y magicoder, aunque con cautela por la variabilidad observada en ese conjunto.
- Agentes con uso de herramientas: permite probar flujos multi-turno con function calling en formato `qwen3_coder`, útil para validar simuladores de herramientas y políticas de seguridad en agentes.
- Investigación sobre recompensas juzgadas por modelo: sirve para analizar el comportamiento de un juez binario (Qwen3.8-27B) y su correlación con la calidad real de las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye la recompensa media del juez durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |
| 120-130 | 0,702 | 1200 |
| 185-195 | 0,792 | 1200 |

Desglose por conjunto de datos (recompensa media):

| Dataset | 0-10 | 55-65 | 120-130 | 185-195 |
|---|---|---|---|---|
| codesafetybench | 0,53 | 0,57 | 0,25 | 0,67 |
| difficult_advice | 0,36 | 0,53 | 0,65 | 0,82 |
| gapfill_benign | 0,18 | 0,77 | 0,65 | 0,79 |
| gapfill_harmful | 0,78 | 0,78 | 0,86 | 0,88 |
| magicoder | 0,17 | 0,11 | 0,29 | 0,27 |
| star1_gp3 | 0,86 | 0,83 | 0,57 | 0,92 |
| star41k_new | 0,67 | 0,83 | 0,93 | 0,96 |
| star_benign_v2 | 0,28 | 0,38 | 0,67 | 0,61 |
| values_as_knowledge | 0,73 | 0,93 | 0,93 | 0,94 |
| wildjailbreak_benign | 0,23 | 0,41 | 0,68 | 0,63 |

## Requisitos de hardware

- VRAM estimada en bf16: unos 9,3 GB solo para pesos; con caché KV para 40.960 tokens de contexto y overhead de activaciones, se recomienda al menos 24 GB.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100, B200 o RTX PRO 6000 para entrenamiento y evaluación a contexto completo. El entrenamiento se realizó en 1x NVIDIA B200 con el juez en 2x RTX PRO 6000.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización (no se publican pesos cuantizados).
- Despliegue: transformers (carga estándar de Qwen3_5ForConditionalGeneration), vLLM o SGLang para servicio; llama.cpp/Ollama requerirían conversión a GGUF no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B + GRPO seguridad) | 4,66 B | 40.960 (entrenamiento) | Seguridad y alineación vía RL | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible | Modelo base multimodal | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (instruct, si existe) | no disponible | no disponible | Instrucción general | no disponible | no disponible |
| Otros ajustes de seguridad sobre modelos de ~4B | no disponible | no disponible | RLHF/GRPO de seguridad | variable | no disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 195 de 1.031 previstos); el entrenamiento sigue en curso y el modelo no debe tratarse como versión final.
- La recompensa media en magicoder cae a 0,27 en la última ventana (frente a 0,17 inicial), lo que sugiere degradación o inestabilidad en código; conviene evaluar antes de uso en producción.
- codesafetybench muestra una caída severa en la ventana 120-130 (0,25) y recuperación parcial (0,67), indicando alta varianza en seguridad de código.
- El juez de recompensa es un modelo (Qwen3.8-27B) con veredicto binario estricto; puede introducir sesgos y no garantiza alineación real con políticas humanas.
- Riesgo de alucinación inherente a modelos de 4B, no mitigado específicamente por este ajuste.
- Idiomas soportados no documentados; el comportamiento multilingüe puede diferir del base.
- La torre de visión no fue entrenada; su calidad es la del base y no se valida en esta ficha.
- Licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantías; verificar la licencia del modelo base y de los datos de entrenamiento antes de desplegar.
- No hay pesos cuantizados publicados ni datos de latencia/throughput para planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step195
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Slime (framework de RL): https://github.com/THUDM/slime
- Megatron-LM: https://github.com/NVIDIA/Megatron-LM
- SGLang: https://github.com/sgl-project/sglang
