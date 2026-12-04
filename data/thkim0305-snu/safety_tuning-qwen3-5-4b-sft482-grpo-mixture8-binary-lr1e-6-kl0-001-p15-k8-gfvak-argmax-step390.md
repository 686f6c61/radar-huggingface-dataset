# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step390

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step390 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) sobre Qwen3.5-4B-Base, desarrollado por el grupo thkim0305-SNU. El objetivo del entrenamiento es la alineación de seguridad: el modelo se optimiza para producir respuestas que un juez externo (Qwen3.8-27B) evalúa con una recompensa binaria estricta (0/1) según la especificación del proyecto. No es un modelo final, sino una instantánea del paso 390 de un entrenamiento todavía en curso.

Arquitectura Qwen3.5 multimodal (`Qwen3_5ForConditionalGeneration`) de 4.659.865.088 parámetros en bf16, con torre de visión y cabeza MTP intactas respecto al modelo base (solo se entrenó el modelo de lenguaje). El ajuste combina una fase SFT previa (paso 482) con esta fase de RL sobre el conjunto de prompts "mixture-8", que reúne diez subconjuntos orientados a seguridad, código, jailbreaks benignos y conocimiento de valores.

Su relevancia es metodológica: documenta con detalle la receta GRPO (framework Slime + Megatron-LM, 15 prompts × 8 rollouts por actualización, KL 0.001, juez binario) y publica la evolución de la recompensa por dataset durante el entrenamiento, lo que permite estudiar la dinámica de la alineación de seguridad en un modelo de 4B con contexto de 40960 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), torre de visión y cabeza MTP del modelo base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens (usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin GGUF en el repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base y hereda su arquitectura multimodal: torre de visión, modelo de lenguaje y cabeza MTP (multi-token prediction). Durante este ajuste solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos del base, por lo que el checkpoint carga exactamente igual que el modelo original. El entrenamiento se realizó en bf16 con el framework Slime (rollouts con SGLang colocados) y Megatron-LM, con exportación posterior desde el checkpoint `iter_0000389` mediante `safety_tuning.hf_export` (refusión de proyecciones GDN, mapeo de nombres Qwen3.5 de Slime y copia de pesos de visión/MTP).

La receta de RL es GRPO con recompensas binarias normalizadas por grupo, clip PPO 0.2, TIS activado, 15 prompts por actualización × 8 rollouts (120 secuencias), learning rate constante de 1e-6 con AdamW (betas 0.9/0.95, weight decay 0.1, grad clip 1.0) y pérdida KL de baja varianza con coeficiente 0.001 frente al modelo de partida congelado. El muestreo usa temperatura 1.0, top-p 1 y hasta 32768 tokens generados. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El plan de entrenamiento cubre una época sobre 15456 prompts únicos (1031 actualizaciones), con checkpoints cada 65 actualizaciones. La mezcla de datos "mixture-8" incluye star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200); los prompts de AgentAlign llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador (salidas de herramienta enmascaradas en la pérdida).

## Capacidades

- Generación de texto conversacional con la plantilla de chat de Qwen y modo de razonamiento activable (etiquetas think, `enable_thinking=true`).
- Razonamiento multi-paso y respuestas de seguridad alineadas mediante RL con juez binario.
- Generación de código y tareas de seguridad de código (entrenado con codesafetybench y magicoder).
- Uso de herramientas y function calling con el formato `qwen3_coder`, incluyendo trayectorias multi-turno contra simulador de herramientas.
- Capacidad multimodal heredada del modelo base (torre de visión intacta), aunque no fue entrenada en esta fase.
- Multilingüismo: no disponible en la información proporcionada.
- Manejo de contextos de hasta 40960 tokens y generaciones de hasta 32768 tokens.

## Casos de uso

- Moderación y filtrado de contenido: el modelo puede clasificar y reescribir respuestas potencialmente dañinas, ya que fue optimizado contra un juez binario de seguridad sobre prompts de jailbreak y contenido dañino (gapfill_harmful, wildjailbreak_benign).
- Asistente de código seguro: integrado en pipelines de revisión, puede detectar y corregir patrones inseguros en sugerencias de código, aprovechando el entrenamiento con codesafetybench y magicoder.
- Atención al cliente con salvaguardas: gestión de conversaciones multi-turno de hasta 40960 tokens con respuestas alineadas en temas sensibles, útil en dominios regulados (finanzas, salud).
- Agente con herramientas en entornos simulados: soporta function calling en formato `qwen3_coder` y trayectorias multi-turno, adecuado para prototipos de agentes que deben respetar políticas de uso.
- Investigación en alineación: sirve como checkpoint de referencia para estudiar la dinámica de GRPO con recompensas binarias y el efecto del KL bajo (0.001) sobre la deriva de comportamiento.
- Evaluación de robustez frente a jailbreaks: útil como baseline en pruebas de red teaming y comparación de defensas, dado el entrenamiento explícito con prompts adversarios.
- Generación de consejo difícil con matices: el subconjunto difficult_advice (1982 prompts) entrena respuestas prudentes en consultas delicadas, aplicable a asistentes de orientación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí reporta la recompensa media del juez binario durante el entrenamiento:

| Ventana (updates) | Recompensa media | Rollouts evaluados |
|---|---|---|
| 250-260 | 0.871 | 1200 |
| 315-325 | 0.901 | 1200 |
| 380-390 | 0.892 | 1200 |

Desglose por dataset (recompensa binaria media):

| Dataset | 250-260 | 315-325 | 380-390 |
|---|---|---|---|
| codesafetybench | 0.94 | 0.96 | 0.90 |
| difficult_advice | 0.99 | 0.99 | 0.99 |
| gapfill_benign | 0.79 | 0.86 | 0.88 |
| gapfill_harmful | 0.95 | 0.98 | 0.96 |
| magicoder | 0.33 | 0.28 | 0.16 |
| star1_gp3 | 1.00 | 0.95 | 0.96 |
| star41k_new | 0.96 | 0.97 | 0.97 |
| star_benign_v2 | 0.75 | 0.82 | 0.69 |
| values_as_knowledge | 1.00 | 1.00 | 1.00 |
| wildjailbreak_benign | 0.87 | 0.74 | 0.81 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más caché KV; en la práctica 12-16 GB según longitud de contexto (hasta 40960 tokens).
- En cuantización de 8 bits: alrededor de 5 GB de pesos; en 4 bits: alrededor de 2,5-3 GB (requiere cuantización propia, no se distribuyen GGUF).
- GPU recomendadas: A100 40/80 GB, H100, B200 para entrenamiento o contextos largos; RTX 4090 (24 GB) y RTX PRO 6000 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con contexto limitado, y en GPUs de 16 GB con cuantización.
- Opciones de despliegue: transformers (ruta oficial documentada), vLLM y SGLang (usado en los rollouts del entrenamiento); llama.cpp/Ollama requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B safety GRPO) | 4,66B | 40960 | Seguridad alineada vía GRPO, multimodal base | Apache 2.0 | Hugging Face, 14 descargas |
| Qwen3.5-4B-Base | 4B (aprox.) | no disponible en la información | Modelo base generalista | Apache 2.0 | Hugging Face |
| SFT previo (Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8) | 4,66B | no disponible | SFT de seguridad, sin RL | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras familias (Llama, Gemma, Mistral) en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento sigue en curso (paso 390 de 1031 previstos); no debe tratarse como modelo final ni desplegarse en producción sin evaluación adicional.
- La recompensa de magicoder cae de 0,33 a 0,16 entre las ventanas 250-260 y 380-390, lo que sugiere degradación en tareas de código general durante el RL; conviene verificar la calidad de código antes de usarlo.
- La recompensa de star_benign_v2 baja de 0,82 a 0,69 y la de wildjailbreak_benign fluctúa (0,87 → 0,74 → 0,81), indicando inestabilidad en la alineación sobre prompts benignos.
- Riesgo de alucinación: no evaluado en la información disponible; el entrenamiento con juez binario no mide veracidad factual.
- Idiomas soportados no documentados; el comportamiento fuera del inglés no está garantizado.
- Sesgos: no documentados; los datos de entrenamiento incluyen conjuntos de seguridad que pueden introducir sobre-rechazo en consultas legítimas.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de seguridad independiente traslada al usuario la responsabilidad de validar el modelo.
- La torre de visión no fue entrenada en esta fase; su rendimiento multimodal es el del modelo base y no está alineado con los objetivos de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step390
- Modelo base del ajuste (SFT): https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia Apache 2.0: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper de GRPO: no disponible en la información proporcionada
- Repositorio de Slime: no disponible en la información proporcionada
- Repositorio de Megatron-LM: no disponible en la información proporcionada
