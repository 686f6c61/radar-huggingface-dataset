# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step455

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el autor thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: el modelo aprende a responder de forma segura ante prompts dañinos, jailbreaks y solicitudes de codigo peligroso, manteniendo al mismo tiempo la utilidad en peticiones benignas. No es un modelo final, sino una instantanea del paso 455 de un entrenamiento aun en curso.

El modelo conserva la arquitectura multimodal del base (Qwen3_5ForConditionalGeneration, con torre de vision y cabeza MTP intactas) y solo se ha entrenado el modelo de lenguaje. Cuenta con 4.659.865.088 parametros en bf16 y un contexto de entrenamiento de 40.960 tokens. La relevancia actual reside en que documenta de forma transparente la receta completa de RL de seguridad (datasets, hiperparametros, curvas de recompensa por dataset) y en que usa un juez externo de 27B con veredicto binario estricto.

Se distribuye bajo licencia Apache 2.0, heredada del modelo base, y esta pensado para investigadores que quieran reproducir o continuar el proceso de safety tuning, no para despliegue en produccion tal cual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), torre de vision y cabeza MTP del base sin entrenar |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; no se especifica el maximo de inferencia |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), bf16 |
| Modelo base | Qwen/Qwen3.5-4B-Base (snapshot 1001bb4d826a) |
| Framework de entrenamiento | Slime (rollouts con SGLang) + Megatron-LM |
| Algoritmo | GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2, TIS activado |
| Checkpoint | 455 actualizaciones del optimizador (iteracion Megatron 454) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de vision y cabeza de prediccion multi-token (MTP). En este checkpoint solo se ha entrenado el modelo de lenguaje: las proyecciones GDN se re-fusionaron durante la exportacion, los pesos de vision y MTP se copiaron del base y los dtypes se ajustaron al indice original, de modo que el checkpoint carga exactamente igual que el modelo base.

El entrenamiento emplea GRPO con recompensas binarias (0/1) emitidas por un juez Qwen3.8-27B con veredicto estricto segun la especificacion del proyecto. Cada actualizacion usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0.9/0.95), weight decay 0.1, grad clip 1.0 y una perdida KL de baja varianza con coeficiente 0.001 respecto al modelo congelado de partida. El muestreo usa temperatura 1.0, top-p 1 y hasta 32.768 tokens generados. Se activa el modo thinking mediante la plantilla de chat de Qwen con enable_thinking=true, y los rollouts de herramientas usan function calling qwen3_coder. El plan es una epoca sobre 15.456 prompts unicos (1.031 actualizaciones), con checkpoints cada 65 pasos; este es el paso 455.

El dataset mixture-8 combina diez fuentes: star1_gp3 (1.000), star_benign_v2 (915), codesafetybench (900), magicoder (1.000), difficult_advice (1.982), wildjailbreak_benign (1.997), star41k_new (2.409), gapfill_harmful (2.432), gapfill_benign (1.621) y values_as_knowledge (1.200). Los prompts de AgentAlign incluyen definiciones de herramientas sinteticas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen y modo thinking activable.
- Razonamiento multi-paso mediante cadenas de pensamiento (etiquetas think).
- Respuestas de seguridad reforzadas ante prompts dañinos, jailbreaks y solicitudes de codigo peligroso.
- Tool calling / function calling con el formato qwen3_coder, incluyendo trayectorias multi-turno con herramientas.
- Capacidad multimodal heredada del base (entrada image-text-to-text), aunque la torre de vision no se ha entrenado en este ajuste.
- Manejo de contexto largo (hasta 40.960 tokens en entrenamiento).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en safety tuning: sirve como checkpoint intermedio para estudiar la evolucion de la recompensa del juez por dataset a lo largo de las actualizaciones (de 0.471 en el paso 0-10 a 0.849 en el 445-455).
- Filtrado de contenido en pipelines internos: el modelo puede clasificar y reformular respuestas ante prompts de jailbreak (wildjailbreak_benign, gapfill_harmful) antes de que lleguen a un modelo de produccion.
- Evaluacion de robustez ante ataques: util para probar defensas frente a prompts adversariales de difficult_advice y star41k_new, donde el modelo alcanza puntuaciones de juez de 0.89 y 0.96 respectivamente.
- Agentes con herramientas en entornos simulados: los rollouts de AgentAlign permiten evaluar el comportamiento del modelo en trayectorias multi-turno con definiciones de herramientas sinteticas.
- Generacion de codigo con control de seguridad: util para experimentar con la tension entre utilidad (magicoder, con recompensa baja de 0.36) y seguridad (codesafetybench, 0.75) en tareas de programacion.
- Base para continuar el entrenamiento: al ser un checkpoint intermedio con receta documentada, permite reanudar el RL desde el paso 455 con los mismos hiperparametros o variantes.
- Analisis de alineamiento valores-conocimiento: el dataset values_as_knowledge (recompensa 0.97) permite estudiar como el modelo internaliza juicios normativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la recompensa media del juez binario durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0.471 | 1200 |
| 55-65 | 0.623 | 1200 |
| 120-130 | 0.702 | 1200 |
| 185-195 | 0.792 | 1200 |
| 250-260 | 0.797 | 1200 |
| 315-325 | 0.794 | 1200 |
| 380-390 | 0.837 | 1200 |
| 445-455 | 0.849 | 1200 |

Recompensa por dataset en la ventana final (445-455): codesafetybench 0.75, difficult_advice 0.89, gapfill_benign 0.92, gapfill_harmful 0.97, magicoder 0.36, star1_gp3 1.00, star41k_new 0.96, star_benign_v2 0.77, values_as_knowledge 0.97 y wildjailbreak_benign 0.79.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (tamano del repo), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB.
- Cuantizacion: no se documentan versiones GGUF ni cuantizadas; para consumer GPU habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100, H100, B200 (el entrenamiento se realizo en 1x NVIDIA B200 con el juez en 2x RTX PRO 6000). Para inferencia, una RTX 4090 (24 GB) deberia bastar en bf16.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 5090) en bf16; en GPUs de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: transformers (referencia de la model card), vLLM y SGLang (usado en los rollouts), llama.cpp/Ollama solo si se generan pesos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 B | 40.960 (entrenamiento) | Safety tuning con GRPO, checkpoint intermedio | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Modelo base multimodal sin alinear | Apache 2.0 | Hugging Face |
| Alternativas de safety tuning de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 455 de 1.031), no un modelo final; el entrenamiento sigue en curso y el comportamiento puede ser inestable.
- La recompensa en magicoder es baja (0.36) y fluctuante, lo que sugiere que la utilidad en generacion de codigo puede haberse degradado respecto al base.
- codesafetybench muestra una caida notable en la ventana 120-130 (0.25) y una recuperacion parcial posterior (0.75), indicando volatilidad en seguridad de codigo.
- El juez de recompensa es un modelo externo (Qwen3.8-27B); el modelo puede estar sobreajustado al criterio de ese juez y no generalizar a otras politicas de seguridad.
- No se documentan sesgos conocidos ni evaluaciones de alucinacion; al ser un ajuste de seguridad, el riesgo de respuestas excesivamente restrictivas (over-refusal) es plausible.
- Idiomas soportados no disponibles; el entrenamiento se documenta solo en ingles implicito.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion no se recomienda su despliegue en produccion sin evaluacion adicional.
- La torre de vision y la cabeza MTP no se han entrenado; las capacidades multimodales son las del base sin alinear.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step455
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
