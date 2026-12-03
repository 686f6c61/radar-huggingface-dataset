# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1480

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el autor thkim0305-SNU. El objetivo del entrenamiento es la alineación de seguridad: se entrena al modelo para que responda de forma segura y útil ante prompts benignos y peligrosos, incluyendo flujos de uso de herramientas (tool calling) y generación de código. El checkpoint corresponde a la actualización de optimizador 1480 (iteración Megatron 1479) de la segunda época de una ejecución con tasa de aprendizaje 1e-6.

El modelo conserva la arquitectura multimodal del base (Qwen3_5ForConditionalGeneration): la torre de visión y la cabeza MTP (multi-token prediction) permanecen con los pesos originales sin entrenar; solo se ha ajustado el modelo de lenguaje. Con 4.659.865.088 parámetros totales (aproximadamente 4,66 mil millones) en bf16, es un modelo compacto orientado a despliegue eficiente.

Es relevante porque documenta de forma transparente un proceso de RL de seguridad con recompensas binarias juzgadas por un modelo juez (Qwen3.8-27B), sobre un conjunto de prompts denominado "mixture-8" que combina datos de seguridad, código y trayectorias agénticas. No obstante, es un snapshot intermedio: el propio autor advierte de que el entrenamiento sigue en curso y que no se trata de un modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (torre de visión + LM + cabeza MTP); pesos de visión y MTP sin entrenar |
| Parametros totales | 4.659.865.088 (aprox. 4,66 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens durante el entrenamiento (contexto del base no detallado) |
| Tipos de cuantizacion | no disponible en la model card; pesos publicados en bf16 (safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del base Qwen/Qwen3.5-4B-Base) |
| Formato de pesos | safetensors (bf16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot `1001bb4d826a`), un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). Solo se entrena el modelo de lenguaje; la torre de visión y la cabeza MTP se copian intactas del base, de modo que el checkpoint carga exactamente igual que el modelo original. El entrenamiento emplea GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado, usando el framework Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16.

La receta concreta: 15 prompts por actualización × 8 rollouts por prompt = 120 secuencias por paso; tasa de aprendizaje constante de 1e-6 con AdamW (betas 0,9/0,95, weight decay 0,1, grad clip 1,0); pérdida KL de baja varianza contra el modelo inicial con coeficiente 0,001; muestreo con temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se usa la plantilla de chat de Qwen con etiquetas think activadas (`enable_thinking=true`) y, en los rollouts con herramientas, function calling estilo `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1); los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El plan es una época sobre 11.794 prompts únicos (1.574 actualizaciones) con checkpoints cada 40 pasos.

El conjunto "mixture-8" combina ocho fuentes: star1_gp3 (1.000), star_benign_v2 (915), agentalign_harmful (2.000), agentalign_benign (2.000), codesafetybench (900), magicoder (1.000), difficult_advice (1.982) y wildjailbreak_benign (1.997). Los 4.000 prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento (etiquetas think) activable.
- Razonamiento multi-paso orientado a seguridad: distinción entre peticiones benignas y dañinas.
- Uso de herramientas (tool calling / function calling) mediante el formato `qwen3_coder`, con trayectorias multi-turno.
- Comportamiento agéntico: entrenado sobre trayectorias de AgentAlign con simulador de herramientas.
- Generación y evaluación de código en contextos de seguridad (codesafetybench, magicoder).
- Capacidad multimodal heredada del base (torre de visión intacta), aunque no se ha ajustado específicamente.
- Capacidades multilingües: no disponibles explícitamente en la información.

## Casos de uso

- Filtrado y moderación de contenido: el modelo puede clasificar y responder a prompts potencialmente dañinos, aprovechando su ajuste con recompensas binarias de seguridad sobre star1_gp3 y difficult_advice.
- Asistentes conversacionales con salvaguardas: gestiona diálogos multi-turno con contexto de hasta 40.960 tokens, adecuado para sesiones largas donde se requiere mantener políticas de seguridad.
- Agentes con uso de herramientas en entornos controlados: su entrenamiento sobre trayectorias AgentAlign permite integrarlo en flujos donde el modelo debe decidir cuándo invocar funciones y cómo responder de forma segura.
- Revisión de seguridad en generación de código: útil como capa de verificación en pipelines de CI/CD que detecten sugerencias de código inseguro, dado su ajuste sobre codesafetybench.
- Investigación en alineación y RL: sirve como checkpoint de referencia para estudiar la evolución de la recompensa del juez a lo largo del entrenamiento (curvas documentadas por ventana de actualizaciones).
- Evaluación comparativa de técnicas de safety tuning: al ser un snapshot intermedio con receta reproducible, permite comparar GRPO con otras estrategias de alineación sobre el mismo base.
- Prototipado de bajo coste: con ~4,66 B parámetros en bf16 (unos 9,3 GB de repo), es viable en hardware de gama alta consumer para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí documenta la puntuación media de recompensa binaria del juez a lo largo del entrenamiento (media bruta antes de normalización por grupo, 1.200 rollouts juzgados por ventana):

| Ventana (updates) | Puntuacion media |
|---|---|
| 790-800 | 0,808 |
| 830-840 | 0,815 |
| 870-880 | 0,855 |
| 910-920 | 0,877 |
| 950-960 | 0,853 |
| 990-1000 | 0,808 |
| 1030-1040 | 0,828 |
| 1070-1080 | 0,812 |
| 1110-1120 | 0,820 |
| 1150-1160 | 0,853 |
| 1190-1200 | 0,841 |
| 1230-1240 | 0,853 |
| 1270-1280 | 0,838 |
| 1310-1320 | 0,844 |
| 1350-1360 | 0,836 |
| 1390-1400 | 0,858 |
| 1430-1440 | 0,825 |
| 1470-1480 | 0,793 |

Por conjunto de datos, los valores oscilan notablemente: agentalign_harmful se mantiene alto (0,87-0,97), star1_gp3 muy alto (0,88-1,00), mientras que agentalign_benign cae en la última ventana a 0,50 y magicoder muestra alta varianza (0,26-0,87). No se ofrecen comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos; con caché KV para contexto largo (40.960 tokens) el consumo crece de forma significativa.
- Cuantización: no se publican versiones GGUF/AWQ/GPTQ; para menor VRAM habría que generar cuantizaciones propias (por ejemplo, 4-bit rondaría 2,5-3 GB de pesos).
- GPU recomendadas: el entrenamiento usó 1× NVIDIA B200 para el modelo y 2× A100 (SGLang TP2) para el juez. Para inferencia, cabe en GPUs consumer de gama alta (RTX 4090 con 24 GB en bf16, o RTX 3090/4080 con cuantización).
- Despliegue: compatible con transformers (código de ejemplo incluido); también viable con vLLM, TGI o llama.cpp si se generan pesos convertidos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base-GRPO) | 4,66 B | 40.960 (entrenamiento) | Safety tuning con GRPO | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4 B (no confirmado) | no disponible | Modelo base multimodal | apache-2.0 | Hugging Face |
| Alternativas de safety tuning de ~4 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el autor indica explícitamente que el entrenamiento sigue en curso y que la calidad puede no ser estable.
- La recompensa media del juez desciende en la última ventana (0,793) y agentalign_benign cae a 0,50, lo que sugiere posible sobreajuste o inestabilidad en el ajuste.
- Alta varianza en magicoder (0,26-0,87): el rendimiento en código puede fluctuar de forma notable.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de factualidad.
- Idiomas soportados no especificados: no hay garantías de comportamiento multilingüe.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia apache-2.0 heredada del base, que permite uso comercial; conviene verificar los términos del modelo base original.
- El juicio de seguridad depende de un juez automático (Qwen3.8-27B), lo que puede introducir sesgos del propio juez en el comportamiento aprendido.
- No se han publicado cuantizaciones oficiales ni benchmarks estándar; su uso en producción requiere evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1480
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
