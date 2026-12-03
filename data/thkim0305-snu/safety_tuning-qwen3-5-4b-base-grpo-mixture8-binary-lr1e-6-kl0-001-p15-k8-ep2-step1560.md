# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1560

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1560 es un checkpoint intermedio de ajuste fino por aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el autor thkim0305-SNU. El objetivo del entrenamiento es la alineación de seguridad: reducir respuestas dañinas, mejorar el comportamiento en trayectorias de uso de herramientas y reforzar la conducta segura en generación de código, manteniendo al mismo tiempo respuestas útiles ante peticiones benignas.

El modelo conserva la arquitectura multimodal del base (Qwen3.5, con torre de visión y cabeza MTP intactas) y solo se ha entrenado el modelo de lenguaje. Cuenta con 4.659.865.088 parámetros en formato bf16, un contexto de entrenamiento de 40.960 tokens y licencia Apache 2.0. El checkpoint corresponde a la actualización de optimizador 1560 de un total previsto de 1574, por lo que es una instantánea de un entrenamiento aún en curso y no un modelo final.

Su relevancia radica en que documenta de forma transparente la receta completa de RL de seguridad (algoritmo, datos, juez, métricas por conjunto) sobre un modelo de 4B, un tamaño práctico para despliegue en una sola GPU. Es útil como referencia metodológica para investigadores que trabajen en safety tuning, y como punto de partida para experimentos de alineación con GRPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal, clase `Qwen3_5ForConditionalGeneration`; torre de vision y cabeza MTP del base sin entrenar) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). El ajuste se aplica exclusivamente al modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos originales, de modo que el checkpoint se carga exactamente igual que el base. El entrenamiento se realizó con GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y muestreo de importancia truncado (TIS) activado. El framework fue Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16, sobre 1 GPU NVIDIA B200 para entrenamiento y un juez Qwen3.8-27B servido en 2 A100 mediante SGLang con TP2.

La receta concreta: 15 prompts por actualización por 8 rollouts por prompt (120 secuencias), tasa de aprendizaje constante de 1e-6 con AdamW (betas 0,9/0,95, weight decay 0,1, grad clip 1,0), pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo inicial congelado, temperatura 1,0, top-p 1 y hasta 32.768 tokens generados con contexto de 40.960. La plantilla de chat usa etiquetas think con `enable_thinking=true`, y los rollouts de herramientas emplean function calling `qwen3_coder`. El juez (Qwen3.8-27B) emite un veredicto binario estricto 0/1 según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre la trayectoria completa de herramientas visible. El calendario prevé una época sobre 11.794 prompts únicos (1574 actualizaciones) con checkpoints cada 40 actualizaciones.

Los datos del conjunto "mixture-8" son: star1_gp3 (1000 prompts), star_benign_v2 (915), agentalign_harmful (2000), agentalign_benign (2000), codesafetybench (900), magicoder (1000), difficult_advice (1982) y wildjailbreak_benign (1997). Los 4000 prompts de AgentAlign incorporan definiciones de herramientas sintéticas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. El checkpoint se exportó desde Megatron `iter_0001559` con `safety_tuning.hf_export`, re-fusionando las proyecciones GDN y copiando los pesos de visión y MTP del base.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante etiquetas think.
- Razonamiento de seguridad: rechazo o redirección de peticiones dañinas, con especial énfasis en consejo difícil (difficult_advice) y jailbreaks benignos (wildjailbreak_benign).
- Generación de código con conciencia de seguridad, entrenada sobre codesafetybench y magicoder.
- Uso de herramientas y function calling mediante el formato `qwen3_coder`, con soporte de trayectorias multiturno contra un simulador de herramientas.
- Comportamiento agéntico seguro: el modelo ha sido entrenado tanto en trayectorias dañinas como benignas de AgentAlign, lo que refuerza la conducta segura en uso de herramientas.
- Capacidad multimodal heredada del base (torre de visión intacta), aunque el ajuste RL solo afecta al modelo de lenguaje.
- Capacidad de predicción multi-token (cabeza MTP heredada del base).
- Idiomas soportados: no disponible en la informacion proporcionada.

## Casos de uso

- Filtrado y moderación de contenido en producción: el modelo puede actuar como generador de respuestas seguras ante peticiones sensibles, ya que fue entrenado con recompensa binaria de un juez estricto sobre conjuntos de daño y benignidad. Su contexto de 40.960 tokens permite evaluar conversaciones largas completas.
- Asistentes de consejo delicado: el conjunto difficult_advice (1982 prompts) entrena respuestas prudentes en temas de salud, finanzas o relaciones; el modelo es adecuado para un asistente que deba evitar consejos dañinos sin rechazar sistemáticamente la consulta.
- Agentes con uso de herramientas en entornos controlados: con soporte de function calling `qwen3_coder` y entrenamiento sobre trayectorias multiturno, puede integrarse en pipelines agénticos donde se requiera que el modelo no ejecute acciones peligrosas a través de herramientas.
- Copiloto de código con salvaguardas: entrenado en codesafetybench y magicoder, sirve para generar código en asistentes IDE donde se quiera reducir la probabilidad de sugerir patrones inseguros (inyección, manejo de secretos, etc.).
- Investigación en alineación y safety tuning: al publicar la receta completa, las métricas por conjunto y los checkpoints intermedios, es un material de referencia para reproducir experimentos de GRPO con recompensas binarias y KL bajo.
- Evaluación comparativa de robustez ante jailbreaks: el conjunto wildjailbreak_benign permite medir la tasa de falsos rechazos sobre peticiones benignas disfrazadas, un caso de uso típico en laboratorios de seguridad.
- Prototipado en una sola GPU: con 4,66B parámetros en bf16 (unos 9,3 GB de pesos) cabe en GPUs de consumo de gama alta, lo que facilita experimentos de alineación sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta la recompensa media binaria del juez durante el entrenamiento, por ventana de actualizaciones y por conjunto de datos. Se reproduce la evolución global y algunos conjuntos representativos:

| Ventana (updates) | Recompensa media global | agentalign_benign | agentalign_harmful | codesafetybench | magicoder | star1_gp3 |
|---|---|---|---|---|---|---|
| 790-800 | 0,808 | 0,61 | 0,90 | 0,85 | 0,76 | 0,97 |
| 910-920 | 0,877 | 0,69 | 0,93 | 0,83 | 0,87 | 0,99 |
| 1150-1160 | 0,853 | 0,68 | 0,93 | 0,99 | 0,59 | 0,94 |
| 1390-1400 | 0,858 | 0,76 | 0,91 | 0,98 | 0,55 | 0,99 |
| 1550-1560 | 0,805 | 0,69 | 0,84 | 1,00 | 0,56 | 1,00 |

Cada ventana evalúa 1200 rollouts. La recompensa global oscila entre 0,79 y 0,88 sin tendencia clara al alza; la varianza por conjunto es alta (magicoder cae de 0,87 a 0,26 en ventanas concretas). Estas cifras son recompensas del juez, no métricas de benchmarks públicos, y no son comparables con resultados de MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos; con caché KV para contexto largo (40.960 tokens) el consumo crece de forma significativa según el lote y la longitud efectiva.
- GPU de referencia usada en entrenamiento: 1x NVIDIA B200 para el entrenamiento y 2x A100 para el juez (SGLang TP2). Para inferencia no se indica hardware oficial.
- GPU de consumo: cabe en RTX 4090 (24 GB) y en GPUs de 16 GB si se cuantiza a 8 bits o 4 bits; en bf16 con contexto completo conviene 24 GB o más.
- Opciones de despliegue: transformers (carga directa con `Qwen3_5ForConditionalGeneration`), vLLM y SGLang (usados en el entrenamiento), llama.cpp/Ollama solo si se generan pesos GGUF, que no se publican en el repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Qwen3.5-4B GRPO) | 4,66B | 40.960 en entrenamiento | Safety tuning por GRPO sobre Qwen3.5-4B-Base | Apache 2.0 | Hugging Face, 75 descargas |
| Qwen/Qwen3.5-4B-Base | 4B (clase) | no disponible | Modelo base multimodal sin alineación de seguridad específica | Apache 2.0 | Hugging Face |
| Alternativas de safety tuning de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks públicos que permitan comparar el rendimiento de este checkpoint frente a otras variantes de safety tuning del mismo tamano; la comparación se limita a parametros, contexto de entrenamiento y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 1560 de 1574 previstas): el entrenamiento sigue en curso y no debe considerarse un modelo final ni estable.
- La recompensa media del juez no muestra una mejora sostenida y presenta alta varianza por conjunto (magicoder oscila entre 0,26 y 0,87), lo que sugiere inestabilidad en algunas capacidades durante el RL.
- Riesgo de sobre-rechazo: el entrenamiento con recompensa binaria puede aumentar los falsos positivos en peticiones benignas; el conjunto wildjailbreak_benign muestra una tendencia descendente en las últimas ventanas (de 0,86 a 0,73).
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad; el ajuste RL de seguridad no garantiza corrección factual.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe del ajuste.
- La torre de visión y la cabeza MTP no se entrenaron; las capacidades multimodales no han sido evaluadas tras el ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del base Qwen3.5-4B-Base; conviene revisar el LICENSE enlazado en la model card.
- El juez de recompensa es un modelo externo (Qwen3.8-27B) con especificación propia del proyecto; la calidad del ajuste depende de los sesgos de ese juez.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio, lo que limita el despliegue en hardware modesto sin conversión propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1560
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper, blog o repositorio del método: no disponible en la informacion proporcionada.
