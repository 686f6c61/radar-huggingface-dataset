# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1440

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1440 es un checkpoint intermedio de ajuste fino por aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es la alineación de seguridad: reducir respuestas dañinas y mejorar el comportamiento seguro en conversaciones, generación de código y trayectorias de uso de herramientas. No es un modelo final, sino una instantánea del paso 1440 de un entrenamiento todavía en curso.

El modelo conserva la arquitectura completa de Qwen3.5-4B (transformer multimodal con torre de visión y cabeza MTP), con 4.659.865.088 parámetros totales en bf16. Solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP permanecen con los pesos originales del base, por lo que el checkpoint se carga exactamente igual que el modelo de partida mediante `Qwen3_5ForConditionalGeneration`.

Su relevancia es doble: por un lado, documenta una receta reproducible de RL de seguridad con recompensas binarias y juez externo sobre ocho conjuntos de prompts (incluidos escenarios agénticos con herramientas); por otro, permite estudiar la evolución de las métricas de seguridad a lo largo del entrenamiento, algo poco habitual en checkpoints publicados. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), con torre de vision y cabeza MTP; solo se entrena el modelo de lenguaje |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40960 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). El ajuste se realizó con GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0.2 y muestreo con importancia (TIS) activado. El framework fue Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16. Cada actualización usó 15 prompts por 8 rollouts (120 secuencias), con learning rate constante de 1e-6, AdamW con betas [0.9, 0.95], weight decay 0.1, grad clip 1.0 y una pérdida KL de baja varianza con coeficiente 0.001 respecto al modelo congelado de partida. El muestreo empleó temperatura 1.0, top-p 1, hasta 32768 tokens generados y contexto de 40960. El modo thinking se activó mediante la plantilla de chat de Qwen con `enable_thinking=true`, y los rollouts con herramientas usaron el function calling `qwen3_coder`.

El conjunto de datos "mixture-8" suma 11794 prompts únicos: star1_gp3 (1000), star_benign_v2 (915), agentalign_harmful (2000), agentalign_benign (2000), codesafetybench (900), magicoder (1000), difficult_advice (1982) y wildjailbreak_benign (1997). Los 4000 prompts de AgentAlign incluyen definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; las trayectorias agénticas se juzgan sobre toda la secuencia visible. El plan de entrenamiento cubre una época con padding sobre 11794 prompts (1574 actualizaciones), con checkpoints cada 40 pasos. Este checkpoint corresponde al paso 1440 (iteración Megatron 1439), reanudado en el update 787 de la época 2 con nueva permutación de prompts (semilla 43), ejecutado en 1 GPU NVIDIA B200 con el juez en 2 A100 (SGLang TP2) mediante túnel SSH.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat de Qwen y modo thinking activable.
- Razonamiento con etiquetas think, hasta 32768 tokens generados y contexto de 40960.
- Generación de código, incluida la evaluación de seguridad en código (CodeSafetyBench, Magicoder).
- Tool calling y function calling mediante el formato `qwen3_coder`.
- Comportamiento agéntico multi-paso con trayectorias de uso de herramientas contra simulador.
- Capacidades multimodales heredadas del base (torre de visión intacta), aunque no fueron entrenadas en este ajuste.
- Alineación de seguridad: rechazo de peticiones dañinas, manejo de jailbreaks benignos y consejo difícil.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Moderación y filtrado de conversaciones: el modelo puede clasificar o reescribir respuestas potencialmente dañinas en un pipeline de atención al cliente, aprovechando su ajuste específico sobre prompts dañinos y benignos de AgentAlign y WildJailbreak.
- Asistente conversacional con rechazo seguro: útil en entornos donde se requiere que el modelo decline peticiones dañinas manteniendo utilidad en consultas legítimas, gracias al entrenamiento con recompensa binaria y KL controlada.
- Revisión de seguridad de código generado: puede integrarse en pipelines de CI/CD para evaluar si un fragmento de código producido por otro modelo incurre en patrones inseguros, dado su entrenamiento sobre CodeSafetyBench y Magicoder.
- Agentes con herramientas en entornos controlados: soporta trayectorias multi-turno con definiciones de herramientas y function calling `qwen3_coder`, adecuado para prototipos de agentes que deben operar con restricciones de seguridad.
- Investigación en alineación: sirve como checkpoint intermedio para estudiar la evolución de las recompensas del juez a lo largo de 1440 actualizaciones, comparando curvas por dataset.
- Evaluación de robustez frente a jailbreaks: el ajuste sobre WildJailbreak benigno y prompts adversariales permite medir la tasa de rechazo correcto frente a ataques de prompt.
- Generación de consejo difícil con salvaguardas: el conjunto difficult_advice entrena respuestas prudentes en consultas sensibles, aplicable a asistentes de salud o asesoramiento legal de primera línea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta la recompensa media binaria del juez durante el entrenamiento (media cruda antes de normalización por grupo), con 1200 rollouts juzgados por ventana:

| Ventana (updates) | Recompensa media | Rollouts juzgados |
|---|---|---|
| 790-800 | 0.808 | 1200 |
| 830-840 | 0.815 | 1200 |
| 870-880 | 0.855 | 1200 |
| 910-920 | 0.877 | 1200 |
| 950-960 | 0.853 | 1200 |
| 990-1000 | 0.808 | 1200 |
| 1030-1040 | 0.828 | 1200 |
| 1070-1080 | 0.812 | 1200 |
| 1110-1120 | 0.820 | 1200 |
| 1150-1160 | 0.853 | 1200 |
| 1190-1200 | 0.841 | 1200 |
| 1230-1240 | 0.853 | 1200 |
| 1270-1280 | 0.838 | 1200 |
| 1310-1320 | 0.844 | 1200 |
| 1350-1360 | 0.836 | 1200 |
| 1390-1400 | 0.858 | 1200 |
| 1430-1440 | 0.825 | 1200 |

Desglose por dataset en la ventana final (1430-1440): agentalign_benign 0.59, agentalign_harmful 0.97, codesafetybench 0.95, difficult_advice 0.89, magicoder 0.56, star1_gp3 1.00, star_benign_v2 0.94, wildjailbreak_benign 0.79. Destaca la alta varianza en magicoder (0.26-0.87 a lo largo del entrenamiento) y en agentalign_benign (0.59-0.76), lo que sugiere inestabilidad en la recompensa para esos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 9,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda un mínimo de 16-24 GB para contexto moderado.
- Cuantización a 8 bits: aproximadamente 5 GB de pesos; a 4 bits: alrededor de 2,5-3 GB, aunque no se han publicado artefactos cuantizados oficiales.
- GPU recomendadas: A100 40/80 GB, H100, B200 para entrenamiento; para inferencia, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB con cuantización) y GPUs con 16 GB o más en 8 bits.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM, SGLang (usado en los rollouts), TGI y llama.cpp/Ollama si se generan GGUF (no publicados).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66 B | 40960 | RL de seguridad (checkpoint intermedio) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible | Modelo base multimodal sin alinear | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Instruct (si existe) | no disponible | no disponible | Instrucción y alineación general | no disponible | no disponible |
| Modelos de seguridad dedicados de 4-8 B | no disponible | no disponible | Clasificación o moderación | no disponible | no disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada. El principal punto de referencia es el modelo base, del que este checkpoint hereda arquitectura y pesos multimodales, diferenciándose únicamente en el ajuste del modelo de lenguaje por RL de seguridad.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el entrenamiento seguía en curso en el momento de la publicación y las métricas fluctúan entre ventanas (por ejemplo, magicoder entre 0.26 y 0.87).
- La recompensa se basa en un juez automático Qwen3.8-27B con veredicto binario; puede heredar sesgos del juez y no sustituye una evaluación humana.
- Riesgo de alucinación inherente al modelo base de 4 B, no mitigado por el ajuste de seguridad.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al base.
- El ajuste se centró en seguridad y no en capacidades generales; puede producir sobre-rechazo en consultas legítimas, especialmente en dominios como agentalign_benign (recompensa media 0.59 en la ventana final).
- La torre de visión y la cabeza MTP no fueron entrenadas; el comportamiento multimodal no está alineado con el ajuste de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; verificar la licencia del modelo base.
- El entrenamiento se ejecutó en 1 B200 con juez en 2 A100; la reproducibilidad exacta requiere hardware equivalente y el mismo juez.
- No se han publicado artefactos cuantizados ni GGUF; el despliegue en entornos con poca VRAM requiere conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1440
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- Paper, blog o repositorio del proyecto: no disponible en la información proporcionada.
