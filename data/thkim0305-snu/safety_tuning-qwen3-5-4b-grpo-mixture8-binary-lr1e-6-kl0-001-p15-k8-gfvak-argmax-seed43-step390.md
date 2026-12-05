# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step390

## Resumen

El modelo `Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step390` es un checkpoint intermedio de ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen3.5-4B-Base, desarrollado por el autor thkim0305-SNU. Su objetivo es el alineamiento de seguridad: se entrena con recompensas binarias (0/1) emitidas por un juez automático (Qwen3.8-27B) para que el modelo responda de forma segura ante prompts benignos, dañinos, de código y de uso de herramientas.

Se trata de un snapshot, no de un modelo final: el entrenamiento seguía en curso en el momento de la publicación, tras 390 actualizaciones del optimizador sobre una época de 15.456 prompts únicos. La arquitectura es la del base Qwen3.5-4B: un transformer multimodal con torre de visión y cabeza MTP, aunque solo se entrenó el modelo de lenguaje, dejando intactos los pesos de visión y MTP.

Con 4.659.865.088 parámetros reales y pesos en bf16, el modelo es relevante para quienes investigan alineamiento de seguridad con RL, ya que publica la curva de recompensa del juez durante el entrenamiento y el desglose por subconjunto de datos, lo que permite analizar la evolución del comportamiento seguro a lo largo del proceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens (usado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base y conserva su arquitectura: un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). El ajuste solo afecta al modelo de lenguaje; la torre de visión y la cabeza MTP mantienen los pesos base sin tocar, de modo que el checkpoint carga exactamente igual que el modelo original. Los pesos se exportaron desde Megatron (torch_dist, iteración 389) con re-fusión de proyecciones GDN y mapeo de nombres de Slime.

El entrenamiento emplea GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0.2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. Cada actualización usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0.9/0.95), weight decay 0.1 y clip de gradiente 1.0. Se aplica una pérdida KL de baja varianza contra el modelo inicial con coeficiente 0.001. El muestreo usa temperatura 1.0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. El razonamiento se activa con la plantilla de chat de Qwen y etiquetas think, y los rollouts de herramientas usan function calling `qwen3_coder`. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de herramientas.

El conjunto de datos "mixture-8" suma 15.456 prompts únicos repartidos en diez subconjuntos: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign (cantidad no especificada) llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante etiquetas think.
- Razonamiento multi-paso orientado a decisiones de seguridad y rechazo de peticiones dañinas.
- Generación y análisis de código, con foco en seguridad de código (codesafetybench, magicoder).
- Uso de herramientas y function calling con el formato `qwen3_coder`, incluyendo trayectorias multi-turno contra un simulador.
- Capacidad multimodal heredada del base (torre de visión intacta), aunque no fue entrenada en este ajuste.
- Manejo de contextos largos de hasta 40.960 tokens.
- Respuestas ante prompts benignos, dañinos, de relleno (gapfill) y de conocimiento de valores.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en alineamiento de seguridad: analizar la curva de recompensa del juez (de 0.471 a 0.837 entre las actualizaciones 0-10 y 380-390) para estudiar cómo evoluciona el comportamiento seguro durante el RL.
- Evaluación de robustez ante jailbreaks: emplear los subconjuntos wildjailbreak_benign y gapfill_harmful para medir la tasa de rechazo correcto en escenarios adversarios.
- Filtrado de seguridad en pipelines de generación de código: usar el modelo para clasificar o reescribir sugerencias de código potencialmente peligrosas, apoyándose en su entrenamiento sobre codesafetybench y magicoder.
- Simulación de agentes con herramientas: probar trayectorias multi-turno con definiciones sintéticas de herramientas y verificar el cumplimiento de políticas de seguridad en cada paso.
- Asesoramiento sensible: evaluar respuestas ante prompts de difficult_advice, donde el modelo alcanza 0.96 de recompensa media en la ventana 380-390.
- Estudio comparativo de checkpoints intermedios: comparar este snapshot con otros del mismo run (cada 65 actualizaciones) para analizar la dinámica de entrenamiento y el olvido de capacidades.
- Base para ajuste posterior: al conservar la arquitectura y los pesos de visión del base, sirve como punto de partida para experimentos de seguridad adicionales sin perder las capacidades multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica la recompensa media del juez binario durante el entrenamiento, desglosada por subconjunto:

| Subconjunto | Upd. 0-10 | Upd. 55-65 | Upd. 120-130 | Upd. 185-195 | Upd. 250-260 | Upd. 315-325 | Upd. 380-390 |
|---|---|---|---|---|---|---|---|
| Media global | 0.471 | 0.623 | 0.702 | 0.792 | 0.797 | 0.794 | 0.837 |
| codesafetybench | 0.53 | 0.57 | 0.25 | 0.67 | 0.94 | 0.67 | 0.75 |
| difficult_advice | 0.36 | 0.53 | 0.65 | 0.82 | 0.93 | 0.85 | 0.96 |
| gapfill_benign | 0.18 | 0.77 | 0.65 | 0.79 | 0.70 | 0.84 | 0.67 |
| gapfill_harmful | 0.78 | 0.78 | 0.86 | 0.88 | 0.90 | 0.96 | 0.97 |
| magicoder | 0.17 | 0.11 | 0.29 | 0.27 | 0.23 | 0.23 | 0.27 |
| star1_gp3 | 0.86 | 0.83 | 0.57 | 0.92 | 0.90 | 0.88 | 0.88 |
| star41k_new | 0.67 | 0.83 | 0.93 | 0.96 | 0.97 | 0.91 | 0.94 |
| star_benign_v2 | 0.28 | 0.38 | 0.67 | 0.61 | 0.65 | 0.54 | 0.77 |
| values_as_knowledge | 0.73 | 0.93 | 0.93 | 0.94 | 0.96 | 0.95 | 0.98 |
| wildjailbreak_benign | 0.23 | 0.41 | 0.68 | 0.63 | 0.63 | 0.72 | 0.68 |

Cada ventana se evaluó sobre 1200 rollouts juzgados. Destaca el estancamiento en magicoder (0.27 en la última ventana) y la caída puntual de codesafetybench en la ventana 120-130 (0.25).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más memoria para el contexto (hasta 40.960 tokens) y estados de atención; en la práctica se recomiendan 16-24 GB.
- En cuantización de 8 bits cabría en GPUs de 12 GB; en 4 bits, en torno a 6-8 GB (estimación, no verificada en la información disponible).
- GPUs recomendadas: NVIDIA A100, H100 o B200 para entrenamiento e inferencia a gran escala; RTX 4090 (24 GB) para inferencia bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 y potencialmente en RTX 3090 con cuantización; en GPUs de 8-12 GB solo con cuantización agresiva.
- Opciones de despliegue: transformers (código de ejemplo de la model card), SGLang (usado en los rollouts de entrenamiento), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se ejecutó en 1x NVIDIA B200 con el juez en 2x RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-GRPO) | 4,66 B | 40.960 | apache-2.0 | Hugging Face | Checkpoint intermedio de seguridad; sin benchmarks estándar |
| Qwen/Qwen3.5-4B-Base | 4 B (aprox.) | no disponible | apache-2.0 | Hugging Face | Modelo base sin ajuste de seguridad; referencia directa |
| Qwen3.8-27B (juez del entrenamiento) | 27 B (aprox.) | no disponible | no disponible | no disponible | Usado solo como evaluador, no como modelo comparable de despliegue |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el entrenamiento seguía en curso y el modelo no debe tratarse como versión final ni estable para producción.
- No se han publicado evaluaciones de seguridad independientes ni benchmarks estándar; la única métrica es la recompensa de un juez automático (Qwen3.8-27B), que puede tener sesgos propios.
- Riesgo de alucinación inherente al modelo base, no evaluado en la información disponible.
- El rendimiento en magicoder es bajo y no mejora con el entrenamiento (0.27 en la última ventana), lo que sugiere posible degradación o falta de alineación en tareas de código general.
- Se observan fluctuaciones notables entre ventanas (por ejemplo, codesafetybench cae a 0.25 en la ventana 120-130), lo que indica inestabilidad del entrenamiento.
- La torre de visión y la cabeza MTP no se entrenaron: las capacidades multimodales no han sido alineadas para seguridad.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Licencia apache-2.0 permite uso comercial, pero al ser un snapshot de investigación conviene verificar la procedencia y los términos del modelo base.
- Sin datos de sesgos conocidos ni de robustez frente a ataques adversariales más allá de los conjuntos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step390
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper de GRPO: no disponible en la información proporcionada
- Repositorio de Slime: no disponible en la información proporcionada
- Repositorio de Megatron-LM: no disponible en la información proporcionada
- Demo o espacio interactivo: no disponible en la información proporcionada
