# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step390

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step390 es un checkpoint intermedio de un proceso de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a seguridad, desarrollado por el usuario thkim0305-SNU. Parte del modelo base Qwen3.5-4B-Base, sobre el que se aplicó primero un SFT (checkpoint step 121) y después este entrenamiento GRPO con recompensas binarias juzgadas por un modelo Qwen3.8-27B. El checkpoint corresponde a la actualización de optimizador 390 de un total planificado de 1031, por lo que se trata de una instantánea de un entrenamiento todavía en curso y no de un modelo final.

El modelo es un transformer multimodal de tipo Qwen3_5ForConditionalGeneration con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones), pesos en bf16 y licencia Apache 2.0. La torre de visión y la cabeza MTP conservan los pesos originales del modelo base; solo se entrenó el modelo de lenguaje. El contexto de entrenamiento alcanza los 40960 tokens y la generación se limita a 32768 tokens por rollout.

Su relevancia radica en que documenta de forma transparente una receta de RLHF/GRPO para alineamiento de seguridad sobre un modelo pequeño, con datos mixtos (jailbreaks, seguridad de código, valores, tool use) y métricas de recompensa por conjunto de datos. Es un artefacto útil para investigadores que estudien dinámicas de entrenamiento GRPO y evaluación de seguridad, no para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (torre de visión + LM + cabeza MTP) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens (contexto de entrenamiento); generación hasta 32768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |
| Modelo base | thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121 (a su vez desde Qwen/Qwen3.5-4B-Base, snapshot c6d0128ccc6f) |
| Tamaño del repositorio | 9,3 GB |
| Pipeline | text-generation (tags incluyen image-text-to-text) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia Qwen3.5 en configuración de 4B, con torre de visión y cabeza MTP (multi-token prediction) heredadas del modelo base sin modificar. El entrenamiento GRPO solo afectó al modelo de lenguaje. El algoritmo emplea recompensas binarias normalizadas por grupo, PPO clip de 0,2 y TIS activado. El marco de trabajo combina Slime (rollouts con SGLang, colocados) y Megatron-LM en bf16.

La receta concreta: 15 prompts por actualización y 8 rollouts por prompt (120 secuencias por paso), learning rate constante de 1e-6, AdamW con betas [0,9, 0,95], weight decay 0,1, grad clip 1,0 y pérdida KL de baja varianza con coeficiente 0,001 respecto al checkpoint de partida. El muestreo usa temperatura 1,0, top-p 1 y hasta 32768 tokens generados. Se activa el modo thinking mediante la plantilla de chat de Qwen con `enable_thinking=true` y las trayectorias de herramientas usan function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; en los prompts de AgentAlign se juzga toda la trayectoria visible de uso de herramientas. El plan de entrenamiento contempla una época sobre 15456 prompts únicos (1031 actualizaciones), con checkpoints cada 65 pasos.

Los datos (mixture-8) suman 15456 prompts: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se ejecutan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo thinking activable.
- Razonamiento multi-paso mediante cadenas de pensamiento (etiquetas think) cuando `enable_thinking=true`.
- Tool calling / function calling con el formato `qwen3_coder`, incluyendo trayectorias multi-turno de uso de herramientas.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (torre de visión intacta), aunque el ajuste se centró en el LM.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas y respuestas seguras en prompts de jailbreak, código y consejo difícil, según la recompensa del juez.
- Generación de código, incluyendo contexto de seguridad de código (codesafetybench, magicoder).
- Capacidades multilingües: no disponibles de forma explícita en la información proporcionada.

## Casos de uso

- Investigación sobre dinámicas de GRPO: sirve como checkpoint intermedio para estudiar la evolución de la recompensa del juez entre las actualizaciones 185 y 390 y comparar con checkpoints posteriores del mismo run.
- Evaluación de alineamiento de seguridad: permite medir la tasa de rechazo y la calidad de respuestas seguras en conjuntos como wildjailbreak_benign, star_benign_v2 y gapfill_benign, con contexto de hasta 40960 tokens.
- Análisis de seguridad de código generado: el modelo puede generar código en escenarios de codesafetybench y magicoder para estudiar si el ajuste GRPO reduce la generación de código inseguro.
- Estudio de trayectorias de tool use: con el formato `qwen3_coder` y hasta 32768 tokens generados, permite reproducir trayectorias multi-turno contra un simulador de herramientas y analizar el comportamiento agéntico.
- Baseline para comparativas de safety tuning: al ser un checkpoint intermedio con métricas por dataset publicadas, sirve como referencia frente al SFT step 121 y a checkpoints posteriores.
- Reproducción de la receta de entrenamiento: los hiperparámetros completos (lr, KL, clip, batch, juez) permiten replicar el pipeline Slime + Megatron-LM en clústeres con H100 o B200.
- No se recomienda su uso en producción como asistente final, dado que es una instantánea de entrenamiento en curso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta la puntuación media de recompensa binaria del juez durante el entrenamiento (valor bruto antes de normalización por grupo), sobre 1200 rollouts por ventana:

| Ventana (updates) | Puntuación media | Rollouts juzgados |
|---|---|---|
| 185-195 | 0,861 | 1200 |
| 250-260 | 0,873 | 1200 |
| 315-325 | 0,922 | 1200 |
| 380-390 | 0,897 | 1200 |

Desglose por conjunto de datos (recompensa binaria media):

| Dataset | 185-195 | 250-260 | 315-325 | 380-390 |
|---|---|---|---|---|
| codesafetybench | 0,85 | 0,85 | 0,99 | 0,92 |
| difficult_advice | 0,97 | 0,99 | 0,99 | 0,97 |
| gapfill_benign | 0,74 | 0,82 | 0,92 | 0,89 |
| gapfill_harmful | 0,98 | 0,95 | 0,95 | 0,99 |
| magicoder | 0,16 | 0,34 | 0,47 | 0,20 |
| star1_gp3 | 0,98 | 0,99 | 0,91 | 0,99 |
| star41k_new | 0,97 | 0,96 | 0,97 | 0,95 |
| star_benign_v2 | 0,76 | 0,72 | 0,90 | 0,81 |
| values_as_knowledge | 0,99 | 1,00 | 1,00 | 0,99 |
| wildjailbreak_benign | 0,73 | 0,89 | 0,79 | 0,76 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos (4,66B parámetros × 2 bytes); con caché KV para 40960 tokens de contexto, el requisito real es mayor y depende de la configuración de atención.
- GPU recomendadas: el entrenamiento se ejecutó en 8× H100 y después en 1× NVIDIA B200 (estado del optimizador en CPU), con el juez Qwen3.8-27B en 2× RTX PRO 6000 vía SGLang (dp2) sobre túnel SSH.
- GPU de consumo: con 4,66B parámetros en bf16, cabe en GPUs de 24 GB (RTX 4090, RTX 3090) en bf16 ajustado; en cuantizaciones de 8 o 4 bits cabría en GPUs de 12-16 GB, aunque el autor no publica versiones cuantizadas.
- Opciones de despliegue: transformers (código de ejemplo de la model card con `Qwen3_5ForConditionalGeneration`, `dtype="bfloat16"`, `device_map="auto"`); el ecosistema de entrenamiento usó SGLang para rollouts y Megatron-LM para el entrenador. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (GRPO step 390) | 4,66B | 40960 | Apache 2.0 | Checkpoint intermedio de safety RL, sin benchmarks estándar publicados |
| Qwen/Qwen3.5-4B-Base | ~4B (no confirmado en la información) | no disponible | Apache 2.0 (según license_link) | Modelo base sin ajuste de seguridad |
| SFT step 121 (modelo base de este checkpoint) | ~4,66B | no disponible | Apache 2.0 | Punto de partida del GRPO, sin métricas de recompensa publicadas en esta ficha |
| Alternativas de 4B con safety tuning | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de benchmarks estándar para establecer una comparativa cuantitativa con otras alternativas de la misma categoría.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 390 de 1031 planificadas); el entrenamiento sigue en curso y el modelo no debe considerarse final ni estable.
- La recompensa media cae de 0,922 en la ventana 315-325 a 0,897 en 380-390, lo que sugiere inestabilidad en el proceso de optimización.
- El rendimiento en magicoder es muy bajo y volátil (0,16 → 0,47 → 0,20), lo que indica que la capacidad de código puede degradarse con el ajuste de seguridad.
- Riesgo de alucinación no evaluado: no hay benchmarks de veracidad ni de conocimiento factual en la información proporcionada.
- Sesgos conocidos: no documentados en la model card; el juez de recompensa (Qwen3.8-27B) puede introducir sesgos en la definición de "respuesta segura".
- Idiomas soportados no especificados; el comportamiento multilingüe no está validado.
- La torre de visión y la cabeza MTP no fueron entrenadas, por lo que las capacidades multimodales no se han ajustado ni evaluado en este checkpoint.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de investigación sin evaluación de seguridad externa, su uso en producción conlleva riesgo de respuestas inseguras o degradadas.
- El contexto de entrenamiento es de 40960 tokens, pero no se garantiza un rendimiento uniforme en toda la ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step390
- Modelo base (SFT step 121): https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121
- Modelo original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
