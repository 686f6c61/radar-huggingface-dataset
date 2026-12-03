# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1574

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1574 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, construido sobre Qwen/Qwen3.5-4B-Base. Lo publica el usuario thkim0305-SNU y emplea GRPO con recompensas binarias (0/1) emitidas por un juez Qwen3.8-27B. El objetivo es alinear el comportamiento del modelo base en escenarios de riesgo: prompts dañinos, uso de herramientas en agentes, generación de código seguro y consejos delicados.

El modelo conserva la arquitectura completa del base (Qwen3_5ForConditionalGeneration, con torre de visión y cabeza MTP intactas) y solo entrena el modelo de lenguaje. Cuenta con 4.659.865.088 parámetros en bf16, licencia Apache 2.0 y un contexto de entrenamiento de 40.960 tokens. No es un modelo final: es una instantánea tras 1.574 actualizaciones de optimizador dentro de un entrenamiento que seguía en curso en el momento de la publicación.

Su relevancia es metodológica: documenta con detalle la receta de RL (Slime + Megatron-LM, SGLang para rollouts, KL baja varianza, TIS activado) y publica la evolución del reward por dataset a lo largo de 20 ventanas de entrenamiento. Resulta útil para investigadores que estudien safety tuning con RL sobre modelos pequeños con capacidades multimodales y de tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; no se especifica el máximo de inferencia |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer decoder-only con torre de visión y cabeza MTP (multi-token prediction). En este checkpoint solo se entrena el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos originales, de modo que el checkpoint carga exactamente igual que el base. El ajuste se realiza con GRPO de recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16.

La receta usa 15 prompts por actualización y 8 rollouts por prompt (120 secuencias), learning rate constante de 1e-6 con AdamW (betas 0,9/0,95, weight decay 0,1, grad clip 1,0), pérdida KL de baja varianza contra el modelo inicial con coeficiente 0,001, temperatura 1,0, top-p 1 y hasta 32.768 tokens generados. El template de chat activa thinking y, en los rollouts de herramientas, el function calling qwen3_coder. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El conjunto mixture-8 suma 11.794 prompts únicos (star1_gp3 1.000, star_benign_v2 915, agentalign_harmful 2.000, agentalign_benign 2.000, codesafetybench 900, magicoder 1.000, difficult_advice 1.982, wildjailbreak_benign 1.997), con 4.000 prompts de AgentAlign con definiciones sintéticas de herramientas y salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con template de chat Qwen y modo thinking activable.
- Razonamiento multi-turno y multi-paso, entrenado específicamente con trayectorias de uso de herramientas.
- Tool calling / function calling mediante el formato qwen3_coder.
- Comportamiento de agente con simulador de herramientas (AgentAlign), incluyendo juicio sobre la trayectoria completa.
- Capacidades de visión heredadas del base (torre de visión intacta), aunque no se entrenaron en este ajuste.
- Generación de código con foco en seguridad (codesafetybench, magicoder).
- Manejo de consejos delicados y rechazo de peticiones dañinas (difficult_advice, star_benign_v2, wildjailbreak_benign).
- Capacidades multilingües: no disponible.

## Casos de uso

- Moderación y filtrado de contenido en producción: el modelo fue ajustado con recompensas binarias sobre prompts dañinos y benignos, por lo que puede clasificar y reformular respuestas ante entradas de riesgo en pipelines de atención al cliente.
- Agentes con tool calling en entornos controlados: los 4.000 prompts de AgentAlign con herramientas sintéticas lo hacen adecuado para prototipar agentes que deben decidir cuándo invocar una función y cómo justificar la trayectoria.
- Generación de código seguro: el entrenamiento con codesafetybench y magicoder permite usarlo como asistente de código que evita patrones vulnerables en revisiones automatizadas.
- Asistencia en consejos sensibles: difficult_advice entrena respuestas matizadas ante consultas delicadas, útil en chatbots de salud o asesoramiento legal de primera línea con supervisión humana.
- Investigación en safety tuning con RL: sirve como checkpoint de referencia para reproducir curvas de reward y comparar recetas GRPO sobre modelos de 4B.
- Evaluación de robustez frente a jailbreaks: wildjailbreak_benign permite medir la resistencia del modelo a prompts adversariales en pruebas internas.
- Base para experimentos de alineación multimodal: al conservar la torre de visión, puede emplearse para estudiar cómo el RL de seguridad sobre el lenguaje afecta a tareas imagen-texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la evolución del reward medio binario del juez durante el entrenamiento:

| Ventana (updates) | Reward medio | Rollouts juzgados |
|---|---|---|
| 790-800 | 0,808 | 1200 |
| 870-880 | 0,855 | 1200 |
| 910-920 | 0,877 | 1200 |
| 990-1000 | 0,808 | 1200 |
| 1150-1160 | 0,853 | 1200 |
| 1390-1400 | 0,858 | 1200 |
| 1470-1480 | 0,793 | 1200 |
| 1550-1560 | 0,805 | 1200 |

Por dataset, destacan codesafetybench (hasta 1,00 en la ventana 1550-1560), star1_gp3 (0,88-1,00) y agentalign_harmful (0,84-0,97), mientras que magicoder muestra alta varianza (0,26-0,87) y agentalign_benign se mantiene en 0,50-0,76.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 16-24 GB para inferencia con contexto moderado.
- Cuantización: no se publican versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 40/80 GB, H100, B200 para entrenamiento; para inferencia, RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto limitado.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con bf16 y contexto moderado; en GPUs de 16 GB requeriría cuantización no publicada.
- Despliegue: transformers (código de ejemplo en la model card), vLLM y SGLang como opciones compatibles con Qwen3.5; llama.cpp/Ollama requerirían conversión a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4,66 B | 40.960 (entrenamiento) | Apache 2.0 | Safety RL con GRPO, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad |
| Qwen3.8-27B (juez) | 27 B (aprox.) | no disponible | no disponible | Juez binario usado en el reward |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el entrenamiento seguía en curso y el reward muestra fluctuaciones (caídas hasta 0,793 en la ventana 1470-1480).
- Riesgo de alucinación inherente al modelo base; el ajuste de seguridad no lo elimina.
- El reward depende de un juez automático (Qwen3.8-27B), lo que puede introducir sesgos del juez en el comportamiento aprendido.
- Idiomas soportados no documentados; el rendimiento fuera del inglés no está garantizado.
- La torre de visión y la cabeza MTP no se entrenaron, por lo que las capacidades multimodales no se benefician del ajuste de seguridad.
- Alta varianza en magicoder (0,26-0,87) sugiere inestabilidad en tareas de código durante el entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación conviene validar el comportamiento en el dominio de despliegue antes de producción.
- No se publican cuantizaciones oficiales ni resultados de benchmarks estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1574
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
