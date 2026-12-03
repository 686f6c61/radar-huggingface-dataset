# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1400

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1400 es un checkpoint intermedio de ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es la alineación de seguridad: reducir respuestas dañinas y mejorar el comportamiento del modelo en escenarios de riesgo, incluyendo uso de herramientas y trayectorias agénticas. Se trata de un snapshot en el paso 1400 de un entrenamiento que seguía en curso en el momento de su publicación, no de un modelo final.

El modelo conserva la arquitectura multimodal del base (Qwen3_5ForConditionalGeneration, con torre de visión y cabeza MTP intactas) pero solo se entrenó el modelo de lenguaje. Cuenta con 4.659.865.088 parámetros en bf16 y un contexto de entrenamiento de 40960 tokens, con hasta 32768 tokens generados por rollout. Su relevancia radica en que documenta de forma transparente una receta completa de RL de seguridad con recompensas binarias juzgadas por un modelo juez, útil para investigadores que estudien safety tuning y estabilidad del entrenamiento.

La licencia es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en formato safetensors con la librería transformers. El repositorio ocupa 9,3 GB e incluye únicamente pesos en bf16, sin versiones cuantizadas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), torre de visión y cabeza MTP intactas del base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40960 tokens en entrenamiento |
| Tipos de cuantizacion | no disponible (solo pesos bf16 publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot 1001bb4d826a) y aplica GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado. El framework de entrenamiento es Slime (con rollouts de SGLang colocados) junto con Megatron-LM en bf16. Cada actualización usa 15 prompts con 8 rollouts por prompt (120 secuencias), learning rate constante de 1e-6 con AdamW (betas 0,9 y 0,95, weight decay 0,1, grad clip 1,0) y una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado de partida. El muestreo emplea temperatura 1,0, top-p 1 y hasta 32768 tokens generados sobre un contexto de 40960.

La recompensa proviene de un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El conjunto de datos "mixture-8" suma 11794 prompts únicos: star1_gp3 (1000), star_benign_v2 (915), agentalign_harmful (2000), agentalign_benign (2000), codesafetybench (900), magicoder (1000), difficult_advice (1982) y wildjailbreak_benign (1997). De ellos, 4000 prompts de AgentAlign incluyen definiciones sintéticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. El plan de entrenamiento cubre una época con padding (1574 actualizaciones) con checkpoints cada 40 pasos; este snapshot corresponde a la iteración Megatron 1399, reanudada en el paso 787 con un nuevo barajado de prompts (semilla 43).

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante etiquetas think.
- Razonamiento multi-step en modo thinking, con hasta 32768 tokens generados.
- Uso de herramientas y function calling con el formato qwen3_coder, incluyendo trayectorias multiturno contra un simulador.
- Comportamiento agéntico: el entrenamiento incluye 4000 prompts de AgentAlign con definiciones de herramientas sintéticas.
- Capacidad multimodal heredada del base (image-text-to-text), aunque la torre de visión no se entrenó y mantiene los pesos originales.
- Alineación de seguridad: respuestas a prompts dañinos, benignos, de consejo difícil y de jailbreak, además de seguridad en código.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en safety tuning: sirve como punto de comparación intermedio para estudiar la evolución de la recompensa del juez a lo largo de las actualizaciones (de 0,808 en el paso 790-800 a 0,858 en el 1390-1400).
- Evaluación de robustez frente a jailbreaks: los prompts de wildjailbreak_benign y difficult_advice permiten medir la resistencia a ataques de elicitación en un modelo de 4B.
- Seguridad en generación de código: el conjunto codesafetybench entrena y evalúa la producción de código potencialmente peligroso, útil para pipelines de revisión automática.
- Agentes con uso de herramientas: las trayectorias de AgentAlign permiten probar el comportamiento del modelo en entornos simulados con function calling antes de desplegarlo en producción.
- Filtrado y moderación de contenido: el ajuste con recompensas binarias lo hace adecuado como componente de un clasificador o generador de respuestas seguras en sistemas de moderación.
- Base para ajuste posterior: al mantener la arquitectura y los pesos de visión del base, puede servir de punto de partida para fine-tuning específico de dominio con licencia Apache 2.0.
- Estudio de estabilidad del RL: la tabla de recompensas por dataset muestra oscilaciones (por ejemplo, magicoder cae de 0,76 a 0,26 entre ventanas), lo que lo convierte en material útil para analizar varianza en GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta la recompensa media del juez durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 790-800 | 0,808 | 1200 |
| 870-880 | 0,855 | 1200 |
| 910-920 | 0,877 | 1200 |
| 990-1000 | 0,808 | 1200 |
| 1150-1160 | 0,853 | 1200 |
| 1270-1280 | 0,838 | 1200 |
| 1390-1400 | 0,858 | 1200 |

Por dataset en la ventana 1390-1400: agentalign_benign 0,76; agentalign_harmful 0,91; codesafetybench 0,98; difficult_advice 0,90; magicoder 0,55; star1_gp3 0,99; star_benign_v2 0,94; wildjailbreak_benign 0,88.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 40960 tokens la demanda crece de forma notable.
- GPU recomendadas: el entrenamiento se realizó en 1x NVIDIA B200 para el modelo y 2x A100 (SGLang TP2) para el juez; para inferencia basta una GPU con 24 GB o más.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB (RTX 3090, RTX 4090) usando bf16 o cuantización de 8 bits; en 16 GB requeriría cuantización a 4 bits no publicada oficialmente.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM y SGLang (usado en los rollouts); llama.cpp y Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B + GRPO safety) | 4,66B | 40960 | Safety tuning con RL | Apache 2.0 |
| Qwen/Qwen3.5-4B-Base | 4B (aprox.) | no disponible | Modelo base multimodal | Apache 2.0 |
| Alternativas de safety tuning de 4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el entrenamiento seguía en curso y no representa un modelo final pulido.
- Solo se entrenó el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos del base sin ajuste de seguridad, lo que puede generar comportamientos no alineados en entradas de imagen.
- La recompensa del juez es binaria y proviene de un único modelo (Qwen3.8-27B), con posible sesgo del juez y riesgo de sobreajuste a sus criterios.
- La tabla de recompensas muestra alta varianza entre ventanas (magicoder oscila entre 0,26 y 0,87), lo que indica inestabilidad del entrenamiento y posible degradación de capacidades de código.
- Riesgo de alucinación inherente al modelo base; el ajuste de seguridad no lo elimina.
- Idiomas soportados no documentados; el comportamiento multilingüe puede degradarse respecto al base.
- No hay versiones cuantizadas publicadas ni resultados de benchmarks estándar que permitan validar el rendimiento en producción.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datasets de entrenamiento antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1400
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
