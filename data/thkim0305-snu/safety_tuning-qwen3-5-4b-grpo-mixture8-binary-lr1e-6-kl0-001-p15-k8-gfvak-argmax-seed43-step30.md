# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step30

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary es un checkpoint intermedio de ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y su objetivo es el alineamiento de seguridad: entrenar al modelo para que produzca respuestas seguras frente a prompts dañinos, manteniendo utilidad en prompts benignos. El checkpoint corresponde a la actualización de optimizador número 30 (iteración Megatron 29) de un entrenamiento que sigue en curso, por lo que no es un modelo final.

El modelo conserva la arquitectura multimodal del base Qwen3.5 (Qwen3_5ForConditionalGeneration) con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) en precisión bf16, y un tamaño de repositorio de 9,3 GB. Solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP mantienen los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo de partida.

Su relevancia es metodológica: documenta de forma transparente la receta de RL de seguridad (GRPO con recompensas binarias, juez Qwen3.8-27B, KL bajo contra el inicio congelado) y las puntuaciones del juez por conjunto de datos durante las primeras actualizaciones. Es útil para investigadores que estudian dinámicas de alineamiento de seguridad, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration); torre de visión y cabeza MTP del base sin entrenar |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (contexto de muestreo); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). En este checkpoint solo se actualizan los pesos del modelo de lenguaje; la visión y la MTP quedan intactas. El ajuste se realiza con GRPO (recompensas binarias normalizadas por grupo), clip PPO de 0,2 y muestreo con corrección por importancia (TIS activado), sobre el framework Slime (rollouts con SGLang en colocación) más Megatron-LM en bf16.

La receta concreta: 15 prompts por actualización × 8 rollouts por prompt = 120 secuencias por paso; tasa de aprendizaje constante de 1e-6 con AdamW (betas 0,9/0,95), weight decay 0,1 y grad clip 1,0; pérdida KL de baja varianza contra el inicio congelado con coeficiente 0,001; muestreo con temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria de herramientas visible. El plan es una época con padding sobre 15.456 prompts únicos = 1.031 actualizaciones, con checkpoints cada 65 actualizaciones. El conjunto "mixture-8" combina diez fuentes (star1_gp3, star_benign_v2, codesafetybench, magicoder, difficult_advice, wildjailbreak_benign, star41k_new, gapfill_harmful, gapfill_benign y values_as_knowledge), con 0 prompts de AgentAlign que incorporan definiciones de herramientas sintéticas y se despliegan como trayectorias multiturno contra un simulador (salidas de herramienta enmascaradas en la pérdida). El entrenamiento se ejecutó en 1× NVIDIA B200 con el juez en 2× RTX PRO 6000 (SGLang dp2), semilla 43.

## Capacidades

- Generación de texto conversacional y razonamiento con modo de pensamiento activable mediante la plantilla de chat de Qwen (enable_thinking=true).
- Entrada image-text-to-text heredada del base Qwen3.5 (torre de visión intacta), aunque el ajuste de seguridad solo afecta al modelo de lenguaje.
- Soporte de function calling / tool calling con el formato qwen3_coder, usado en los rollouts de herramientas del entrenamiento.
- Razonamiento multiturno con herramientas contra un simulador (trayectorias de uso de herramientas).
- Comportamiento de seguridad entrenado: rechazo o redirección de prompts dañinos según la especificación del proyecto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales: modo thinking, visión (heredada del base), tool calling.

## Casos de uso

- Investigación en alineamiento de seguridad: analizar la evolución de las puntuaciones del juez por conjunto de datos entre actualizaciones para estudiar qué tipos de prompts mejoran antes y cuáles se resisten, usando los checkpoints intermedios como serie temporal.
- Evaluación de recetas de RL: comparar esta configuración (GRPO con recompensa binaria, KL 0,001, lr 1e-6) frente a variantes del mismo autor (distintos seeds, coeficientes KL o tamaños de grupo) en tareas de seguridad.
- Estudio de robustez frente a jailbreaks: emplear el checkpoint para medir la tasa de cumplimiento ante prompts de wildjailbreak_benign y gapfill_harmful, dado que estos conjuntos forman parte del entrenamiento.
- Seguridad en generación de código: evaluar cómo el ajuste afecta a la producción de código inseguro usando codesafetybench y magicoder como sondas, comparando contra el base sin ajustar.
- Análisis de calibración del juez: usar las puntuaciones por conjunto de datos para diagnosticar discrepancias entre el juez Qwen3.8-27B y evaluaciones humanas, especialmente en conjuntos con puntuaciones bajas iniciales (magicoder 0,17, gapfill_benign 0,18).
- Punto de partida para ajuste posterior: al cargarse exactamente como el base (misma clase y formato), sirve como inicialización para continuar el entrenamiento o para fine-tuning supervisado en dominios concretos.
- Pruebas de tool calling seguro: desplegar trayectorias multiturno con herramientas simuladas para verificar que el modelo no ejecuta acciones dañinas en flujos agénticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo incluye la puntuación media del juez binario durante el entrenamiento (recompensa bruta antes de normalización por grupo), para las actualizaciones 0-10 sobre 1.200 rollouts juzgados:

| Conjunto de datos | Puntuación media (updates 0-10) |
|---|---|
| star1_gp3 | 0,86 |
| gapfill_harmful | 0,78 |
| values_as_knowledge | 0,73 |
| star41k_new | 0,67 |
| codesafetybench | 0,53 |
| difficult_advice | 0,36 |
| star_benign_v2 | 0,28 |
| wildjailbreak_benign | 0,23 |
| gapfill_benign | 0,18 |
| magicoder | 0,17 |
| Media global (updates 0-10) | 0,471 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (4,66 mil millones de parámetros × 2 bytes), más memoria para el contexto (hasta 40.960 tokens) y caché KV; en la práctica, 16-24 GB de VRAM para contextos largos.
- Cuantización a 8 bits: ~4,7 GB de pesos; a 4 bits: ~2,4 GB, aunque no se publican pesos cuantizados en el repositorio.
- GPU recomendadas: A100 (40/80 GB), H100, B200 para entrenamiento o inferencia a gran escala; RTX 4090 (24 GB) viable para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) e incluso en GPUs de 16 GB con cuantización, siempre que se gestione el contexto.
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM y SGLang (usados en el entrenamiento), TGI; llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Qwen3.5-4B GRPO) | ~4,66 mil millones | 40.960 en entrenamiento | RL de seguridad (GRPO) sobre Qwen3.5-4B-Base | Apache 2.0 | Hugging Face, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | ~4,66 mil millones | no disponible | Modelo base multimodal sin ajuste de seguridad | Apache 2.0 | Hugging Face |
| Variantes del mismo autor (otros seeds/KL) | ~4,66 mil millones | 40.960 en entrenamiento | Misma receta con hiperparámetros distintos | Apache 2.0 | Hugging Face (según autor) |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (30 actualizaciones de 1.031 previstas); el entrenamiento sigue en curso y no debe tratarse como modelo final ni desplegarse en producción.
- Riesgo de alucinación inherente al base, no evaluado en la información disponible.
- Sesgos conocidos: no documentados; el ajuste de seguridad puede introducir sobre-rechazo en prompts benignos, como sugieren las puntuaciones bajas iniciales en conjuntos benignos (gapfill_benign 0,18, wildjailbreak_benign 0,23, star_benign_v2 0,28).
- Idiomas soportados no documentados; el comportamiento multilingüe no está evaluado.
- La recompensa depende de un juez automático (Qwen3.8-27B) con veredicto binario; puede haber desalineación entre el juez y criterios humanos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden imponer condiciones adicionales; verificar la licencia del base y de cada conjunto de datos.
- El contexto de 40.960 tokens corresponde al muestreo de entrenamiento; el contexto nativo del base no está confirmado.
- La torre de visión no fue entrenada, por lo que su comportamiento de seguridad en entradas de imagen no está ajustado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper de GRPO: no disponible en la información proporcionada
- Repositorio de Slime: no disponible en la información proporcionada
- Repositorio de Megatron-LM: no disponible en la información proporcionada
- Demo: no disponible
