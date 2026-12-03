# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step260

## Resumen
Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8 es un checkpoint intermedio de un proceso de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a la seguridad, construido sobre Qwen3.5-4B-Base y desarrollado por el usuario thkim0305-SNU. El modelo parte de un SFT previo (step 482) sobre el modelo base Qwen3.5-4B y aplica 260 actualizaciones de optimizador de RL de seguridad sobre el conjunto de prompts "mixture-8". Es, por tanto, una instantánea de entrenamiento en curso, no un modelo final.

La relevancia de esta ficha es doble: por un lado documenta una receta concreta de alineamiento de seguridad (GRPO con recompensas binarias, juez externo Qwen3.8-27B, KL bajo contra el modelo de partida); por otro, sirve como referencia práctica de cómo se publican checkpoints intermedios de RL sobre arquitecturas multimodales. El checkpoint conserva la torre de visión y la cabeza MTP del modelo base sin tocar: solo se entrenó el modelo de lenguaje.

El modelo tiene 4.659.865.088 parámetros (bf16), un repositorio de 9,3 GB y licencia Apache 2.0. La model card no detalla la longitud de contexto nativa del modelo base más allá de los 40960 tokens usados durante el entrenamiento, ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (`Qwen3_5ForConditionalGeneration`), transformer multimodal con torre de vision y cabeza MTP; solo se entrena el LM |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens usados en entrenamiento; contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, formato Hugging Face transformers) |

## Arquitectura y entrenamiento
El modelo es un `Qwen3_5ForConditionalGeneration` en bf16: un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction) que se mantienen con los pesos del base sin modificar. Solo el modelo de lenguaje recibió entrenamiento, de modo que el checkpoint se carga exactamente igual que el modelo base. El proceso parte de un SFT intermedio (step 482) sobre Qwen3.5-4B-Base y aplica GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado. El framework es Slime (rollouts con SGLang colocados) junto a Megatron-LM en bf16.

La configuración de RL usa 15 prompts por actualización con 8 rollouts cada uno (120 secuencias), learning rate constante de 1e-6 con AdamW (betas 0,9/0,95), weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 contra el modelo de partida congelado. El muestreo emplea temperatura 1,0, top-p 1, hasta 32768 tokens generados y 40960 de contexto, con plantilla de chat Qwen y `enable_thinking=true`; los rollouts de herramientas usan function calling `qwen3_coder`. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El schedule cubre una época sobre 15456 prompts únicos (1031 actualizaciones) con checkpoints cada 65 actualizaciones; este snapshot corresponde a 260 actualizaciones (iteración Megatron 259).

## Capacidades
- Generación de texto conversacional y razonamiento con modo thinking activable mediante la plantilla de chat Qwen.
- Ajuste específico de seguridad: respuestas alineadas ante prompts dañinos, jailbreaks, código inseguro y consejos delicados.
- Soporte de tool calling / function calling mediante el formato `qwen3_coder`, con rollouts multi-turno contra un simulador de herramientas.
- Capacidad de razonamiento multi-paso y uso de agentes (los prompts de AgentAlign se entrenan como trayectorias completas de herramientas).
- Capacidades multimodales heredadas del base (torre de visión intacta), aunque el modelo se etiqueta como text-generation y la model card no documenta tareas de visión.
- Capacidades multilingües: no disponibles (no se especifican idiomas).

## Casos de uso
- Moderación y filtrado de contenido: el modelo puede clasificar o reescribir respuestas potencialmente dañinas en pipelines de moderación, gracias al ajuste específico con recompensas binarias de seguridad.
- Atención al cliente con salvaguardas: conversaciones multi-turno con contexto de hasta 40960 tokens y modo thinking para respuestas razonadas y seguras.
- Asistentes con uso de herramientas en entornos sensibles: el entrenamiento con trayectorias de tool calling permite integrarlo en agentes que consultan APIs internas con supervisión de seguridad.
- Evaluación de seguridad de otros modelos: puede usarse como generador de respuestas de referencia en pruebas de red teaming y comparación de alineamiento.
- Generación de código con revisión de seguridad: útil en pipelines de CI/CD donde se requiere detectar o evitar patrones inseguros, aunque su rendimiento en código (0,33 en magicoder) es limitado.
- Investigación en RLHF/GRPO: sirve como checkpoint de referencia para estudiar la evolución del alineamiento de seguridad durante el entrenamiento por refuerzo.
- Educación y divulgación: respuestas matizadas ante preguntas delicadas (difficult_advice, values_as_knowledge) con un tono seguro y razonado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta la puntuación media del juez durante el entrenamiento (recompensa binaria bruta antes de normalización por grupo):

| Ventana | Puntuación media | Rollouts juzgados |
|---|---|---|
| Updates 250-260 | 0,871 | 1200 |

| Dataset | Updates 250-260 |
|---|---|
| codesafetybench | 0,94 |
| difficult_advice | 0,99 |
| gapfill_benign | 0,79 |
| gapfill_harmful | 0,95 |
| magicoder | 0,33 |
| star1_gp3 | 1,00 |
| star41k_new | 0,96 |
| star_benign_v2 | 0,75 |
| values_as_knowledge | 1,00 |
| wildjailbreak_benign | 0,87 |

## Requisitos de hardware
- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-24 GB para inferencia cómoda con contexto largo.
- GPU recomendadas: H100 (usadas en el entrenamiento), B200 (fase final del entrenamiento), A100 y RTX PRO 6000 (usadas para el juez). Para inferencia, una RTX 4090 de 24 GB es suficiente en bf16 con cuantización o contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 4090, RTX 3090) en bf16 con contexto reducido; en 16 GB requeriría cuantización, no documentada oficialmente.
- Opciones de despliegue: transformers (código de ejemplo en la model card), SGLang (usado en los rollouts), y previsiblemente vLLM y llama.cpp/Ollama si se generan pesos GGUF, aunque no se documentan en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT482-GRPO (este) | 4,66 B | 40960 en entrenamiento | Seguridad vía GRPO sobre Qwen3.5-4B | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base | 4 B (aprox.) | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| SFT previo (step 482) | 4,66 B | no disponible | SFT de seguridad sin RL | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad de tamaño similar en la información proporcionada.

## Limitaciones y advertencias
- Es un checkpoint intermedio de un entrenamiento en curso: no es un modelo final y su comportamiento puede cambiar en versiones posteriores.
- El rendimiento en código es bajo según el juez (0,33 en magicoder), por lo que no es adecuado como generador de código de producción sin revisión.
- Riesgo de alucinación inherente a los modelos de 4B; el ajuste de seguridad no elimina errores factuales.
- Sesgos: no se documentan evaluaciones de sesgo; el entrenamiento con jueces automáticos puede heredar sesgos del juez Qwen3.8-27B.
- Idiomas soportados no especificados; el comportamiento multilingüe no está garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene su propia licencia enlazada en la model card que conviene revisar.
- El modo thinking y el tool calling dependen de la plantilla de chat y del formato `qwen3_coder`; un uso incorrecto puede degradar las respuestas.
- La torre de visión está intacta pero no se documenta su uso; no debe asumirse soporte de imagen fiable.

## Enlaces
- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step260
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
