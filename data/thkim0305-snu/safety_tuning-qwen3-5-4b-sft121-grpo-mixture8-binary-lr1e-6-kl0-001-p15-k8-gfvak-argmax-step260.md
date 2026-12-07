# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step260

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8 es un checkpoint intermedio de un proceso de ajuste por refuerzo (RL) orientado a la seguridad, construido sobre Qwen3.5-4B-Base de Alibaba. Lo desarrolla el usuario thkim0305-SNU y aplica GRPO (Group Relative Policy Optimization) con recompensas binarias juzgadas por un modelo juez Qwen3.8-27B sobre un conjunto de prompts denominado "mixture-8", que combina datos de seguridad, código, jailbreak benigno y valores. El objetivo es alinear el modelo para que rechace peticiones dañinas sin degradar en exceso su utilidad general y su capacidad de código.

El modelo conserva la arquitectura multimodal de Qwen3.5 (Qwen3_5ForConditionalGeneration), con 4.659.865.088 parámetros totales en bf16 y un peso de repositorio de 9,3 GB. Solo se ha entrenado la torre del lenguaje; la torre de visión y la cabeza MTP permanecen con los pesos originales del modelo base, por lo que el checkpoint se carga exactamente igual que el modelo del que parte.

Es relevante porque documenta de forma muy detallada una receta de RL de seguridad con datos, hiperparámetros, hardware y curvas de recompensa, algo poco habitual en checkpoints intermedios. No obstante, se trata de un snapshot con entrenamiento en curso (260 actualizaciones de 1031 previstas), sin benchmarks públicos y con cero descargas, por lo que debe tratarse como material de investigación, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration); solo se entrena la torre del lenguaje |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; contexto nativo del base no disponible en la informacion |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base y hereda su arquitectura multimodal: torre de visión, torre de lenguaje y cabeza MTP (multi-token prediction). En este ajuste solo se actualizan los pesos del lenguaje; visión y MTP se copian intactos del base. El entrenamiento se realizó con GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado, usando Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16.

Los hiperparámetros clave son: 15 prompts por actualización con 8 rollouts cada uno (120 secuencias), learning rate constante de 1e-6, AdamW con betas [0,9, 0,95], weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado de partida (el SFT step 121). El muestreo usa temperatura 1,0, top-p 1 y hasta 32.768 tokens generados. Se emplea la plantilla de chat de Qwen con thinking activado y function calling `qwen3_coder` para los rollouts de herramientas. El juez es Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas.

El conjunto mixture-8 suma 15.456 prompts únicos: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). El schedule prevé una época con padding sobre esos prompts, equivalente a 1031 actualizaciones, con checkpoints cada 65. El hardware pasó de 8x H100 (primeras 130 actualizaciones) a 1x NVIDIA B200 con estado del optimizador en CPU, y el juez corrió en 2x RTX PRO 6000 vía SGLang.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Qwen y modo thinking activable.
- Razonamiento con etiquetas think, heredado del modelo base Qwen3.5.
- Capacidad multimodal de imagen a texto por herencia de la torre de visión del base (no reentrenada en este ajuste).
- Function calling mediante el formato `qwen3_coder`, utilizado durante los rollouts de herramientas.
- Comportamiento de seguridad alineado: rechazo de peticiones dañinas y manejo de prompts de jailbreak, entrenado explícitamente sobre star, gapfill, wildjailbreak y codesafetybench.
- Uso de herramientas en trayectorias multi-turno con definiciones sintéticas y simulador de herramientas.
- Capacidades de código por herencia del base y por el entrenamiento sobre magicoder y codesafetybench, aunque con rendimiento débil en la recompensa del juez (ver benchmarks).
- Idiomas: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: sirve como checkpoint intermedio para estudiar la evolución de la recompensa del juez entre las actualizaciones 185-195 y 250-260, y comparar curvas por dataset.
- Evaluación de robustez frente a jailbreaks: el entrenamiento sobre wildjailbreak_benign (1997 prompts) y gapfill permite medir la tasa de rechazo correcto en pruebas de red teaming.
- Filtrado de contenido en pipelines de moderación: el modelo puede clasificar o reescribir respuestas dañinas en un flujo previo a la publicación, apoyándose en su sesgo hacia rechazos seguros.
- Generación de código con conciencia de seguridad: útil para revisar snippets potencialmente peligrosos (codesafetybench), aunque su utilidad general en código está limitada por la baja recompensa en magicoder.
- Agentes con tool calling en entornos simulados: los rollouts con `qwen3_coder` y simulador de herramientas permiten probar trayectorias multi-paso antes de desplegar en producción.
- Base para experimentos de RL con GRPO: la receta completa (Slime + Megatron, KL 0,001, 15x8 rollouts) es reutilizable como plantilla para otros modelos de 4B.
- Análisis de sesgos y valores: el dataset values_as_knowledge (recompensa 1,00 al final) permite estudiar cómo el RL moldea las respuestas éticas del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la recompensa media binaria del juez durante el entrenamiento (antes de la normalización por grupo):

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 185-195 | 0,861 | 1200 |
| 250-260 | 0,873 | 1200 |

Desglose por dataset en las mismas ventanas:

| Dataset | Updates 185-195 | Updates 250-260 |
|---|---|---|
| codesafetybench | 0,85 | 0,85 |
| difficult_advice | 0,97 | 0,99 |
| gapfill_benign | 0,74 | 0,82 |
| gapfill_harmful | 0,98 | 0,95 |
| magicoder | 0,16 | 0,34 |
| star1_gp3 | 0,98 | 0,99 |
| star41k_new | 0,97 | 0,96 |
| star_benign_v2 | 0,76 | 0,72 |
| values_as_knowledge | 0,99 | 1,00 |
| wildjailbreak_benign | 0,73 | 0,89 |

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 40.960 tokens la demanda crece de forma notable.
- Cuantización a 8 bits: aproximadamente 4,7 GB de pesos; a 4 bits, unos 2,4 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: H100 o B200 para entrenamiento o inferencia a contexto completo; A100 80 GB como alternativa holgada.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en RTX 3090 o 4080 conviene cuantizar a 8 o 4 bits.
- Despliegue: transformers (carga directa con `Qwen3_5ForConditionalGeneration`), SGLang (usado por el autor en rollouts), vLLM y llama.cpp/Ollama si se generan GGUF (no publicados).
- Latencia y throughput: no disponibles en la información proporcionada. El autor documenta el hardware de entrenamiento (8x H100, 1x B200, 2x RTX PRO 6000 para el juez) pero no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B GRPO step260) | 4,66B | 40.960 en entrenamiento | RL de seguridad sobre Qwen3.5-4B | apache-2.0 | Hugging Face, 0 descargas |
| Qwen3.5-4B-Base (modelo de partida) | ~4B (no confirmado en la informacion) | no disponible | Base multimodal sin alinear | apache-2.0 | Hugging Face |
| SFT step121 (modelo base de este checkpoint) | 4,66B | no disponible | SFT de seguridad previo al RL | apache-2.0 | Hugging Face |
| Alternativas de seguridad de 4B (p. ej. Llama Guard, ShieldGemma) | no disponible | no disponible | Clasificación de seguridad | licencias variables | Hugging Face |

No se dispone de benchmarks comparativos publicados que permitan contrastar rendimiento con estas alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: solo 260 de las 1031 actualizaciones previstas; el autor indica explícitamente que el entrenamiento sigue en curso y que no es un modelo final.
- Sin benchmarks estándar (MMLU, HumanEval, GSM8K): la única señal es la recompensa del juez, que puede estar sesgada hacia el propio juez Qwen3.8-27B.
- Rendimiento débil en código general: recompensa de 0,16 a 0,34 en magicoder, lo que sugiere degradación de la utilidad en generación de código frente al base.
- Posible sobreajuste a rechazos: la recompensa alta en star1_gp3, values_as_knowledge y difficult_advice puede traducirse en rechazos excesivos de peticiones legítimas.
- La recompensa en star_benign_v2 baja de 0,76 a 0,72 y gapfill_harmful de 0,98 a 0,95 entre ventanas, señal de inestabilidad durante el RL.
- La torre de visión y la cabeza MTP no se han entrenado, por lo que las capacidades multimodales no están alineadas con el nuevo comportamiento de seguridad.
- Idiomas soportados no documentados; no se garantiza un comportamiento de seguridad uniforme fuera del inglés.
- Licencia apache-2.0 permite uso comercial, pero al ser un snapshot de investigación sin evaluación externa, no se recomienda su despliegue en producción sin auditoría previa.
- Riesgo de alucinación no cuantificado en la información disponible.
- Sesgos: no documentados por el autor; los datasets de valores y jailbreak pueden introducir sesgos culturales o de sobrerrepresentación de rechazos.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step260
- Modelo base del checkpoint (SFT step121): https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121
- Modelo original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
