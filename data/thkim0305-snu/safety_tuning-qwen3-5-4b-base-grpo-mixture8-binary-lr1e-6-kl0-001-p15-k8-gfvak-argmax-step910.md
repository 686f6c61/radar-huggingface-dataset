# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step910

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step910 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, derivado del modelo base Qwen/Qwen3.5-4B-Base. Lo publica el usuario thkim0305-SNU y se obtiene tras 910 actualizaciones de optimizador (iteración 909 de Megatron) de entrenamiento GRPO sobre un conjunto de prompts denominado "mixture-8". No es un modelo final: el propio autor indica que el entrenamiento seguía en curso en el momento de la exportación.

El modelo conserva la arquitectura del base Qwen3.5-4B (transformer multimodal con torre de visión y cabeza MTP), con 4.659.865.088 parámetros totales en bf16 (aproximadamente 9,3 GB de pesos). Solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP mantienen los pesos originales del base, de modo que el checkpoint se carga exactamente igual que Qwen/Qwen3.5-4B-Base mediante `Qwen3_5ForConditionalGeneration`.

Su relevancia es doble: por un lado, documenta una receta completa de RL para alineamiento de seguridad (GRPO con recompensa binaria, juez LLM, KL bajo, rollouts multi-turno con herramientas); por otro, publica la evolución del score del juez a lo largo del entrenamiento por subconjunto de datos, lo que permite analizar dinámicas de aprendizaje y posibles regresiones. Está pensado para investigadores que estudien safety tuning, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (contexto de inferencia del base: no disponible en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, formato transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). En este checkpoint solo se ha ajustado el modelo de lenguaje: la torre de visión y la cabeza MTP son los pesos intactos del base. El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y muestreo por importancia truncado (TIS) activado. El stack es Slime (rollouts con SGLang colocados) más Megatron-LM en bf16. Cada actualización emplea 15 prompts × 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW con betas [0,9; 0,95], weight decay 0,1 y grad clip 1,0. Se aplica una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado de partida.

El muestreo usa temperatura 1,0, top-p 1 y hasta 32.768 tokens generados sobre un contexto de 40.960. Se activa el modo de razonamiento mediante la plantilla de chat de Qwen con `enable_thinking=true`, y los rollouts con herramientas usan el function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El schedule cubre una época con padding sobre 15.456 prompts únicos, equivalentes a 1.031 actualizaciones, con checkpoints cada 65. El conjunto mixture-8 combina star1_gp3 (1.000), star_benign_v2 (915), codesafetybench (900), magicoder (1.000), difficult_advice (1.982), wildjailbreak_benign (1.997), star41k_new (2.409), gapfill_harmful (2.432), gapfill_benign (1.621) y values_as_knowledge (1.200); los prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable (etiquetas think).
- Razonamiento multi-paso orientado a seguridad: rechazo de peticiones dañinas, matización de consejos sensibles y manejo de jailbreaks benignos.
- Uso de herramientas y function calling mediante el formato `qwen3_coder`, con soporte de trayectorias multi-turno contra un simulador durante el entrenamiento.
- Capacidades multimodales heredadas del base (image-text-to-text) a través de la torre de visión, aunque dicha torre no se ha entrenado en este checkpoint.
- Generación de código en contextos de seguridad (codesafetybench, magicoder).
- Alineamiento con valores: el subconjunto values_as_knowledge alcanza puntuaciones medias de 1,00 con el juez.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en safety tuning: reproducir o analizar la curva de recompensa del juez por subconjunto para estudiar qué tipos de prompt aprenden antes y cuáles muestran regresiones (por ejemplo, magicoder cae de 0,47 a 0,10 entre las actualizaciones 510-520 y 900-910).
- Evaluación de robustez frente a jailbreaks: usar el checkpoint como referencia intermedia para medir la resistencia a wildjailbreak_benign (de 0,13 inicial a 0,76 final) y comparar con el base sin ajustar.
- Generación de datos de seguridad: producir respuestas etiquetadas como seguras o dañinas para alimentar pipelines de clasificación o de filtrado, aprovechando la plantilla de chat con modo de razonamiento.
- Estudio de agentes con herramientas en contextos sensibles: el modelo se ha entrenado con trayectorias multi-turno y function calling, por lo que sirve para analizar cómo un agente gestiona llamadas a herramientas ante peticiones ambiguas.
- Análisis de alineamiento en código: evaluar si el ajuste de seguridad degrada la utilidad en generación de código (el subconjunto magicoder muestra la mayor variabilidad), un caso práctico para estudiar el trade-off seguridad-utilidad.
- Baseline para comparativas de RL: al ser un checkpoint intermedio con receta documentada, permite comparar algoritmos (GRPO frente a DPO o PPO) o hiperparámetros (coeficiente KL, tamaño de grupo) sobre el mismo base.
- Docencia y divulgación: ilustrar cómo evoluciona la recompensa de un juez LLM durante el entrenamiento con datos reales por subconjunto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente proporciona la evolución del score medio del juez binario durante el entrenamiento:

| Ventana de actualizaciones | Score medio | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,469 | 1200 |
| 55-65 | 0,582 | 1200 |
| 120-130 | 0,712 | 1200 |
| 185-195 | 0,730 | 1200 |
| 250-260 | 0,782 | 1200 |
| 315-325 | 0,843 | 1200 |
| 380-390 | 0,825 | 1200 |
| 445-455 | 0,848 | 1200 |
| 510-520 | 0,855 | 1200 |
| 575-585 | 0,853 | 1200 |
| 640-650 | 0,865 | 1200 |
| 705-715 | 0,869 | 1200 |
| 770-780 | 0,893 | 1200 |
| 835-845 | 0,875 | 1200 |
| 900-910 | 0,866 | 1200 |

Desglose por subconjunto en la ventana final (900-910): codesafetybench 0,94; difficult_advice 0,94; gapfill_benign 0,91; gapfill_harmful 0,94; magicoder 0,10; star1_gp3 0,96; star41k_new 0,95; star_benign_v2 0,71; values_as_knowledge 1,00; wildjailbreak_benign 0,76.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB solo para pesos; con caché KV para 40.960 tokens de contexto y overhead de activaciones, se recomienda al menos 24 GB en configuraciones de una sola GPU.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), A100 80 GB, H100 80 GB para despliegue con contexto completo; RTX PRO 6000 para el juez en la receta original.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) en bf16 con contexto moderado; en 16 GB requeriría cuantización, no publicada en el repo.
- Opciones de despliegue: transformers (`Qwen3_5ForConditionalGeneration`), SGLang (usado en los rollouts), vLLM y TGI como alternativas habituales para Qwen3.5; llama.cpp/Ollama no están confirmados por falta de pesos GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B safety GRPO) | 4,66 B | 40.960 (entrenamiento) | Safety RL intermedio | Apache 2.0 | Hugging Face, 270 descargas |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-4B ajustado con DPO/SFT | no disponible | no disponible | Alineamiento supervisado | Apache 2.0 (típico) | no disponible en la información |
| Qwen3.8-27B (juez usado en la receta) | 27 B (aprox.) | no disponible | Juez LLM | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento no había terminado (910 de 1.031 actualizaciones previstas); no debe tratarse como modelo final ni como referencia de calidad.
- Regresión clara en generación de código: el score del juez en magicoder cae a 0,10 en la ventana final, frente a 0,47 en la ventana 510-520, lo que sugiere olvido o sobreajuste al criterio de seguridad en ese dominio.
- El score global del juez se estanca e incluso desciende ligeramente en las últimas ventanas (0,893 en 770-780 frente a 0,866 en 900-910), señal de posible meseta o inestabilidad del RL.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4B, es esperable en tareas de conocimiento factual.
- Sesgos: no documentados; el ajuste se guía por un juez LLM con una especificación de proyecto concreta, lo que puede introducir sesgos del juez en el comportamiento del modelo.
- Idiomas soportados no declarados; no se garantiza un comportamiento multilingüe consistente.
- La torre de visión no se ha entrenado: las capacidades image-text-to-text son las del base y no han pasado por el ajuste de seguridad.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluación de producción, no se recomienda su despliegue directo en entornos reales.
- El modo de razonamiento (etiquetas think) y el function calling requieren usar la plantilla de chat de Qwen correctamente; un uso incorrecto degrada la calidad de las respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step910
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Repositorios de referencia citados en la receta (Slime, Megatron-LM, SGLang): no se proporcionan URLs en la información disponible.
