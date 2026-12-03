# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step520

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step520 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, construido sobre Qwen/Qwen3.5-4B-Base y publicado por el usuario thkim0305-SNU. El modelo aplica GRPO (Group Relative Policy Optimization) con recompensas binarias juzgadas por un modelo juez externo (Qwen3.8-27B) sobre un conjunto de prompts de seguridad denominado "mixture-8". No es un modelo final: es una instantánea tras 520 actualizaciones del optimizador de un entrenamiento que sigue en curso.

La arquitectura subyacente es la de Qwen3.5-4B-Base, un modelo multimodal image-text-to-text de tipo transformer con torre de visión y cabeza MTP (multi-token prediction). Durante este entrenamiento solo se actualizaron los pesos del modelo de lenguaje; la torre de visión y la cabeza MTP permanecen intactas respecto al modelo base. El checkpoint conserva el formato bf16 y la clase `Qwen3_5ForConditionalGeneration`, por lo que se carga exactamente igual que el modelo base.

Su relevancia es metodológica: documenta con detalle la receta de RL de seguridad (algoritmo, hiperparámetros, composición del dataset, evolución de la recompensa por subconjunto) y permite estudiar cómo evoluciona el comportamiento de seguridad de un modelo de 4B a lo largo del entrenamiento. No obstante, al ser un snapshot intermedio y no un modelo publicado con evaluación estándar, no debe tratarse como un modelo de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5, con torre de visión y cabeza MTP |
| Parámetros totales | 4.659.865.088 (~4,66 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (contexto usado durante el entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en bf16; no se documentan cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). En este checkpoint solo se entrenó el modelo de lenguaje mediante GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado. El marco de entrenamiento combina Slime (rollouts con SGLang, colocados) y Megatron-LM en bf16. Cada actualización usa 15 prompts con 8 rollouts por prompt (120 secuencias), tasa de aprendizaje constante de 1e-6 con AdamW (betas 0,9 y 0,95, weight decay 0,1, grad clip 1,0) y una pérdida KL de baja varianza contra el modelo inicial con coeficiente 0,001. El muestreo emplea temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se activa el modo de razonamiento mediante la plantilla de chat de Qwen con `enable_thinking=true`, y los rollouts de herramientas usan function calling `qwen3_coder`.

El conjunto de datos "mixture-8" suma 15.456 prompts únicos distribuidos en diez subconjuntos: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign (0 en esta mezcla) llevarían definiciones sintéticas de herramientas y se desplegarían como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) y especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de herramientas. El plan de entrenamiento prevé una época sobre los 15.456 prompts (1031 actualizaciones), con checkpoints cada 65 actualizaciones; este snapshot corresponde a la actualización 520 (iteración Megatron 519).

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento activable mediante la plantilla de chat (`enable_thinking=true`).
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de visión no fue entrenada en este ajuste.
- Function calling / tool calling mediante el formato `qwen3_coder`, empleado en los rollouts de entrenamiento.
- Razonamiento multi-paso y trayectorias de uso de herramientas (el entrenamiento contempla rollouts multi-turno contra simulador).
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas, manejo de prompts benignos difíciles y de jailbreaks benignos, según la mezcla de datos.
- Generación de código en contextos de seguridad (subconjuntos codesafetybench y magicoder).
- Capacidades multilingües: no disponibles (no documentadas).

## Casos de uso

- Investigación sobre RL de seguridad: el checkpoint permite analizar la evolución de la recompensa del juez por subconjunto a lo largo de las actualizaciones y estudiar la dinámica de GRPO con recompensas binarias en modelos de 4B.
- Evaluación de robustez frente a jailbreaks: el subconjunto wildjailbreak_benign entrena el manejo de prompts benignos que imitan jailbreaks, útil para medir falsos rechazos y utilidad en escenarios adversariales.
- Filtrado y moderación de contenido en pipelines: el modelo puede emplearse como componente de clasificación o generación de respuestas seguras en flujos de atención al cliente, con la advertencia de que es un snapshot intermedio.
- Asistentes de código con restricciones de seguridad: los subconjuntos codesafetybench y magicoder permiten usar el modelo en entornos donde se requiere generar código sin contenido peligroso, apoyándose en el modo de pensamiento.
- Agentes con uso de herramientas: el soporte de function calling `qwen3_coder` y los rollouts multi-turno lo hacen adecuado para prototipos de agentes que deben decidir cuándo invocar herramientas y cómo encadenar pasos.
- Evaluación comparativa de recetas de seguridad: sirve como referencia para comparar hiperparámetros (KL, tasa de aprendizaje, tamaño de grupo) frente a otros checkpoints de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta la recompensa media del juez durante el entrenamiento (media binaria bruta antes de la normalización por grupo):

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,469 | 1200 |
| 55-65 | 0,582 | 1200 |
| 120-130 | 0,712 | 1200 |
| 185-195 | 0,730 | 1200 |
| 250-260 | 0,782 | 1200 |
| 315-325 | 0,843 | 1200 |
| 380-390 | 0,825 | 1200 |
| 445-455 | 0,848 | 1200 |
| 510-520 | 0,855 | 1200 |

Desglose por subconjunto en la ventana 510-520: codesafetybench 0,69; difficult_advice 0,91; gapfill_benign 0,84; gapfill_harmful 0,95; magicoder 0,47; star1_gp3 0,90; star41k_new 0,93; star_benign_v2 0,74; values_as_knowledge 0,91; wildjailbreak_benign 0,82. Destaca la baja recompensa persistente en magicoder (0,47) y la variabilidad de codesafetybench (0,95 en 315-325 frente a 0,67 en 380-390).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 16-24 GB.
- Cuantización: no se documentan versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los pesos bf16.
- GPU recomendadas: el entrenamiento se realizó en 1x NVIDIA B200 con el juez en 2x RTX PRO 6000; para inferencia, una RTX 4090 (24 GB) o superior en bf16 es suficiente para pesos, y A100/H100 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 3090) en bf16; con cuantización a 8 bits cabría en 16 GB, aunque no se ofrecen pesos cuantizados oficiales.
- Opciones de despliegue: transformers (clase `Qwen3_5ForConditionalGeneration`), y potencialmente vLLM o SGLang al ser compatible con endpoints; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Qwen3.5-4B GRPO step520) | ~4,66B | 40.960 | RL de seguridad sobre Qwen3.5-4B-Base | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4,66B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Modelos de seguridad de 4B de la familia Qwen | no disponible | no disponible | Ajuste de seguridad | Apache 2.0 | no disponible |

No se dispone de datos de benchmarks comparativos que permitan contrastar rendimiento con alternativas de la misma categoría; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 520 de 1031 previstas), no un modelo final; el entrenamiento seguía en curso en el momento de la publicación.
- La recompensa se mide con un juez automático binario, no con evaluaciones humanas ni benchmarks estándar; puede no correlacionar con calidad real.
- Riesgo de alucinación y de sobreajuste al formato del juez: el modelo puede optimizar para el veredicto binario en lugar de para una seguridad genuina.
- El subconjunto magicoder mantiene una recompensa baja (0,47), lo que sugiere capacidad limitada en tareas de código dentro de este ajuste.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- La torre de visión no fue entrenada, por lo que las capacidades de imagen son las del modelo base sin ajuste.
- Licencia Apache 2.0 permite uso comercial, pero al ser un snapshot de investigación no se recomienda su despliegue en producción sin evaluación adicional.
- No se ofrecen pesos cuantizados ni formatos GGUF; el despliegue eficiente requiere conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step520
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
