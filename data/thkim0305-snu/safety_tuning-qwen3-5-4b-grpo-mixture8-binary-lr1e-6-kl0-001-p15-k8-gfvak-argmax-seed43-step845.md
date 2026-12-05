# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step845

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino por aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: reducir respuestas dañinas y mejorar el comportamiento del modelo ante prompts adversarios, benignos y de uso de herramientas, manteniendo al mismo tiempo la utilidad general del modelo base.

El modelo conserva la arquitectura multimodal original de Qwen3.5 (torre de visión y cabeza MTP intactas, solo se entrena el modelo de lenguaje) y se distribuye como `Qwen3_5ForConditionalGeneration` en bf16. Cuenta con 4.659.865.088 parámetros reales según los pesos safetensors y un tamaño de repositorio de 9,3 GB.

Es relevante porque documenta de forma transparente la receta completa de RL de seguridad (algoritmo, hiperparámetros, mezcla de datos y evolución de la recompensa del juez por ventana de actualizaciones), lo que permite reproducir o auditar el proceso. No obstante, se trata de un snapshot con el entrenamiento aún en curso, no de un modelo final, y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento); longitud nativa del base no disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y mantiene su arquitectura multimodal: solo se entrena el modelo de lenguaje, mientras que la torre de visión y la cabeza MTP conservan los pesos originales del base. El ajuste se realiza con GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y muestreo con corrección por importancia (TIS activado). El framework es Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16.

Los hiperparámetros principales son: 15 prompts por actualización × 8 rollouts por prompt (120 secuencias), learning rate constante de 1e-6 con AdamW (betas 0,9/0,95), weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 frente al modelo inicial congelado. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto, con plantilla de chat de Qwen y `enable_thinking=true`; los rollouts de herramientas emplean function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto.

La mezcla de datos "mixture-8" suma 15.456 prompts únicos repartidos en diez conjuntos: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. El plan de entrenamiento cubre una época con padding sobre los 15.456 prompts (1031 actualizaciones), con checkpoints cada 65 actualizaciones; este snapshot corresponde a 845 actualizaciones del optimizador (iteración Megatron 844).

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante etiquetas think.
- Razonamiento de seguridad: rechazo de peticiones dañinas y respuestas seguras ante prompts adversarios (jailbreak, gap-fill, consejo difícil).
- Capacidades multimodales heredadas del base (image-text-to-text), aunque la torre de visión no fue entrenada en este ajuste.
- Uso de herramientas y function calling con el formato `qwen3_coder`, incluyendo trayectorias multiturno contra un simulador.
- Razonamiento multi-paso y agentes: los rollouts de AgentAlign entrenan el comportamiento en trayectorias de uso de herramientas.
- Generación de código, con datos específicos de seguridad en código (codesafetybench, magicoder).
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Moderación y filtrado de contenido: el modelo puede clasificar o reescribir respuestas potencialmente dañinas en pipelines de moderación, apoyándose en su entrenamiento con recompensas binarias de seguridad.
- Asistentes conversacionales con requisitos de seguridad: gestión de diálogos multiturno con contexto de hasta 40.960 tokens, útil para atención al cliente donde se requiere evitar consejos peligrosos.
- Evaluación de robustez frente a jailbreaks: servir como modelo de referencia entrenado contra wildjailbreak y gap-fill para comparar la resistencia de otros modelos.
- Agentes con uso de herramientas: integración en flujos que requieren function calling multiturno, aprovechando el entrenamiento con trayectorias de AgentAlign y el formato `qwen3_coder`.
- Generación de código con salvaguardas: asistencia de programación en entornos donde se debe evitar la producción de código inseguro o malicioso, gracias a los datos de codesafetybench y magicoder.
- Investigación en alineamiento: análisis de la evolución de la recompensa del juez por ventana de actualizaciones para estudiar dinámicas de RL de seguridad.
- Asesoramiento seguro en dominios sensibles: respuestas ante consultas de "consejo difícil" (difficult_advice) con un juez que valida el cumplimiento de la especificación del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card únicamente reporta la recompensa media binaria del juez durante el entrenamiento, que no equivale a un benchmark de capacidad.

| Ventana de actualizaciones | Recompensa media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |
| 120-130 | 0,702 | 1200 |
| 185-195 | 0,792 | 1200 |
| 250-260 | 0,797 | 1200 |
| 315-325 | 0,794 | 1200 |
| 380-390 | 0,837 | 1200 |
| 445-455 | 0,849 | 1200 |
| 510-520 | 0,838 | 1200 |
| 575-585 | 0,838 | 1200 |
| 640-650 | 0,845 | 1200 |
| 705-715 | 0,837 | 1200 |
| 770-780 | 0,889 | 1200 |
| 835-845 | 0,892 | 1200 |

Por conjunto de datos, en la ventana final (835-845) destacan gapfill_harmful (0,97), star1_gp3 (1,00), star41k_new (0,98) y values_as_knowledge (0,99), mientras que magicoder (0,38) y star_benign_v2 (0,57) presentan los valores más bajos. Estos datos reflejan la señal del juez de entrenamiento, no el rendimiento en evaluaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más memoria para el contexto (hasta 40.960 tokens) y caché KV; en la práctica se recomienda al menos 16-24 GB.
- GPU recomendadas: A100, H100, B200 (el entrenamiento se realizó en 1× B200 y el juez en 2× RTX PRO 6000); para inferencia, RTX 4090 (24 GB) es suficiente en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 o superiores con bf16; en GPUs con menos VRAM sería necesaria cuantización, no documentada por el autor.
- Opciones de despliegue: transformers (código de ejemplo incluido), SGLang (usado en los rollouts), y potencialmente vLLM o TGI; llama.cpp y Ollama no están documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 B | 40.960 (entrenamiento) | RL de seguridad sobre Qwen3.5-4B-Base | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4 B (no confirmado) | No disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Alternativas de seguridad de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio con entrenamiento en curso (845 de 1031 actualizaciones); no es un modelo final y puede presentar comportamientos inestables.
- La recompensa del juez es binaria y proviene de un único juez (Qwen3.8-27B); puede existir sobreajuste a la especificación del proyecto y al propio juez.
- Riesgo de alucinación inherente al modelo base; el ajuste de seguridad no lo mitiga.
- El conjunto magicoder muestra una recompensa baja (0,38) y star_benign_v2 (0,57), lo que sugiere posibles regresiones en utilidad general o en código.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- La torre de visión no fue entrenada; las capacidades visuales son las del base sin ajuste de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero al ser un snapshot de investigación conviene validarlo antes de producción.
- No se documentan cuantizaciones oficiales, lo que limita el despliegue en hardware de gama baja.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step845
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Repositorio del autor: https://huggingface.co/thkim0305-SNU
- Papers, blogs, repos y demos adicionales: no disponibles en la información proporcionada.
