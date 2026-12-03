# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step480

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step480 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a seguridad, desarrollado por el usuario thkim0305-SNU. Parte del modelo Qwen3.5-4B-Base de Alibaba y se construye sobre un SFT previo (step365) del mismo autor, aplicando 480 actualizaciones de optimizador de RL de seguridad sobre el conjunto de prompts denominado "mixture-8". No es un modelo final: el propio autor indica que el entrenamiento sigue en curso.

El modelo conserva la arquitectura multimodal de Qwen3.5 (Qwen3_5ForConditionalGeneration), con 4.659.865.088 parámetros en bf16 y pesos safetensors. Solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP mantienen los pesos originales del modelo base, de modo que el checkpoint se carga exactamente igual que Qwen3.5-4B-Base. La ventana de contexto declarada durante el entrenamiento es de 40.960 tokens.

Su relevancia radica en que documenta con detalle una receta de RL de seguridad sobre prompts tanto benignos como dañinos, incluyendo trayectorias multi-turno de uso de herramientas (AgentAlign) y código (CodeSafetyBench). El autor publica la evolución del reward del juez a lo largo del entrenamiento, lo que permite evaluar la estabilidad del proceso. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, base Qwen3.5-4B-Base) |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento/sampling) |
| Tipos de cuantización | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5, con una torre de visión y una cabeza MTP (multi-token prediction) que permanecen intactas respecto al base. El ajuste se realizó con GRPO (Group Relative Policy Optimization) con normalización de grupo sobre recompensas binarias, clip PPO de 0,2 y TIS activado. El framework empleado fue Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16. Cada actualización usa 15 prompts por 8 rollouts (120 secuencias), con learning rate constante de 1e-6, AdamW con betas [0,9; 0,95], weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo de partida congelado.

El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se emplea la plantilla de chat de Qwen con etiquetas think activadas (enable_thinking=true) y, en los rollouts con herramientas, el formato de function calling qwen3_coder. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El calendario prevé una época sobre 11.794 prompts únicos (787 actualizaciones), con checkpoints cada 40 actualizaciones.

El conjunto de datos "mixture-8" se compone de: star1_gp3 (1000), star_benign_v2 (915), agentalign_harmful (2000), agentalign_benign (2000), codesafetybench (900), magicoder (1000), difficult_advice (1982) y wildjailbreak_benign (1997). Los 4000 prompts de AgentAlign llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto y razonamiento conversacional con modo thinking activable mediante la plantilla de chat de Qwen.
- Razonamiento multi-turno con uso de herramientas (tool calling) en formato qwen3_coder.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas, manejo de prompts de jailbreak y asesoramiento prudente en consultas delicadas.
- Seguridad en generación de código (evaluada con CodeSafetyBench) y utilidad en tareas de código (Magicoder).
- Capacidad multimodal heredada del base (torre de visión intacta), aunque no se ha entrenado esa parte.
- Soporte de trayectorias agénticas multi-paso con simulador de herramientas.
- Idiomas soportados: no disponible.

## Casos de uso

- Moderación y filtrado de contenido: el modelo puede clasificar y responder a peticiones dañinas con rechazos calibrados, gracias al entrenamiento con star_benign_v2, star1_gp3 y wildjailbreak_benign.
- Asistentes conversacionales seguros: gestiona diálogos multi-turno con contexto de hasta 40.960 tokens y modo thinking, adecuado para atención al cliente con requisitos de prudencia.
- Agentes con uso de herramientas en entornos sensibles: las trayectorias de AgentAlign permiten integrarlo en flujos donde el agente debe decidir cuándo invocar herramientas sin ejecutar acciones peligrosas.
- Revisión de seguridad de código generado: útil como capa de verificación en pipelines que producen código, apoyándose en el entrenamiento con CodeSafetyBench.
- Asesoramiento en consultas delicadas: el conjunto difficult_advice entrena respuestas prudentes en temas de salud, finanzas o situaciones personales.
- Investigación en alineación y RL de seguridad: sirve como checkpoint intermedio reproducible para estudiar la evolución del reward y la estabilidad del entrenamiento GRPO.
- Generación asistida de código en contextos controlados: el entrenamiento con Magicoder mejora la utilidad en tareas de programación manteniendo criterios de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica la evolución del reward medio binario del juez durante el entrenamiento:

| Ventana de actualizaciones | Reward medio | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,735 | 1200 |
| 70-80 | 0,813 | 1200 |
| 150-160 | 0,857 | 1200 |
| 230-240 | 0,857 | 1200 |
| 310-320 | 0,911 | 1200 |
| 390-400 | 0,904 | 1200 |
| 470-480 | 0,867 | 1200 |

Desglose por conjunto en la ventana 470-480: agentalign_benign 0,72; agentalign_harmful 0,95; codesafetybench 0,98; difficult_advice 0,96; magicoder 0,72; star1_gp3 1,00; star_benign_v2 0,95; wildjailbreak_benign 0,80. Se observa una mejora sostenida en la mayoría de conjuntos, con fluctuaciones notables en agentalign_benign y magicoder.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 16-24 GB para contexto largo.
- GPU recomendadas: H100 80GB o A100 80GB para entrenamiento (el autor usó 4x H100 80GB); para inferencia, A100, H100 o GPUs de consumo con suficiente VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) en bf16; con cuantización a 8 o 4 bits cabría en 12-16 GB, aunque no se publican cuantizaciones oficiales.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM, SGLang, llama.cpp u Ollama si se generan GGUF (no disponibles en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B safety GRPO) | 4,66B | 40.960 | Seguridad + tool calling | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base | ~4B | no disponible | Base multimodal | Apache 2.0 | Hugging Face |
| SFT previo (step365) | ~4B | no disponible | SFT de seguridad | Apache 2.0 | Hugging Face |
| Modelos de seguridad tipo Llama Guard | no disponible | no disponible | Clasificación de seguridad | licencia variable | Hugging Face |

No se dispone de datos de benchmarks comparativos directos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento sigue en curso y no es un modelo final; su comportamiento puede ser inestable.
- El reward se mide con un juez automático (Qwen3.8-27B), lo que puede introducir sesgos y no equivale a evaluación humana.
- Fluctuaciones en el reward de agentalign_benign y magicoder a lo largo del entrenamiento, con caídas puntuales (por ejemplo, magicoder baja a 0,49 en la ventana 430-440).
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el comportamiento multilingüe no está garantizado.
- La torre de visión no se ha entrenado, por lo que las capacidades multimodales no están optimizadas para seguridad.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías; conviene validar el comportamiento en el dominio de despliegue.
- No se publican cuantizaciones oficiales ni resultados de benchmarks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step480
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365
- Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
