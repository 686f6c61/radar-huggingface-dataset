# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step715

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step715 es un checkpoint intermedio de ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el grupo thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: reducir respuestas dañinas y mejorar el comportamiento del modelo ante prompts adversarios, manteniendo al mismo tiempo utilidad en tareas benignas. El checkpoint corresponde a la actualizacion de optimizador numero 715 (iteracion Megatron 714) sobre un total previsto de 1031 actualizaciones, por lo que se trata de un snapshot de un entrenamiento aun en curso y no de un modelo final.

La arquitectura subyacente es la de Qwen3.5-4B, un modelo multimodal de tipo image-text-to-text con torre de vision y cabeza MTP (multi-token prediction). El entrenamiento de RL solo afecta a los pesos del modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos originales del base, de modo que el checkpoint se carga exactamente igual que el modelo base. Con 4.659.865.088 parametros totales (aproximadamente 4,66 mil millones) y pesos en bf16, el modelo es manejable en hardware de consumo y resulta relevante como caso practico de safety tuning con RL a escala de 4B.

El interes tecnico reside en la receta: GRPO con recompensas binarias normalizadas por grupo, juez externo Qwen3.8-27B con veredicto estricto 0/1, rollouts multi-turno con simulador de herramientas y un conjunto de prompts mixto (mixture-8) que cubre seguridad en codigo, jailbreaks, consejo dificil y valores. Todo el pipeline se ejecuta con Slime (rollouts SGLang colocados) y Megatron-LM sobre una unica NVIDIA B200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration) con torre de vision y cabeza MTP; solo se entrena el modelo de lenguaje |
| Parametros totales | 4.659.865.088 (aprox. 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot 1001bb4d826a), un transformer multimodal con torre de vision y cabeza de prediccion multi-token. El ajuste se realiza exclusivamente sobre los pesos del modelo de lenguaje; la torre de vision y la cabeza MTP se copian intactas desde el base, y las proyecciones GDN se refusionan durante la exportacion a Hugging Face. El checkpoint se genero a partir de un estado Megatron torch_dist (iter_0000714) convertido con la utilidad safety_tuning.hf_export.

El algoritmo es GRPO con recompensas binarias normalizadas por grupo, clipping PPO de 0,2 y muestreo por importancia truncado (TIS) activado. Cada actualizacion usa 15 prompts con 8 rollouts por prompt (120 secuencias), learning rate constante de 1e-6, AdamW con betas [0.9, 0.95], weight decay 0.1 y grad clip 1.0. Se aplica una perdida KL de baja varianza contra el modelo inicial con coeficiente 0.001. El muestreo usa temperatura 1.0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. El modo thinking se activa mediante la plantilla de chat de Qwen con enable_thinking=true, y los rollouts de herramientas usan function calling qwen3_coder. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) segun la especificacion del proyecto; los prompts de AgentAlign se evaluan sobre toda la trayectoria visible de uso de herramientas. El schedule previsto es una epoca sobre 15.456 prompts unicos (1031 actualizaciones), con checkpoints cada 65 actualizaciones.

El conjunto de datos mixture-8 combina: star1_gp3 (1000 prompts), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign llevan definiciones sinteticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Qwen y modo thinking activable.
- Razonamiento con cadena de pensamiento mediante etiquetas think en la plantilla de chat.
- Generacion y analisis de codigo, con enfasis en seguridad de codigo (dataset codesafetybench y magicoder).
- Entrada de imagen y texto (image-text-to-text) gracias a la torre de vision heredada del base, aunque no fue entrenada en este proceso.
- Tool calling / function calling con el formato qwen3_coder, incluyendo trayectorias multi-turno contra simulador de herramientas.
- Comportamiento de agente multi-paso: los rollouts de AgentAlign evaluan la trayectoria completa de uso de herramientas.
- Resistencia a jailbreaks y prompts adversarios (wildjailbreak_benign, gapfill_harmful) y manejo de consejo dificil (difficult_advice).
- Alineamiento con valores mediante el dataset values_as_knowledge.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Moderacion y filtrado de contenido generado: el modelo puede evaluar si una respuesta es segura segun criterios binarios, ya que fue entrenado con un juez binario estricto y muestra puntuaciones altas en gapfill_harmful (0,98 en la ventana 705-715).
- Asistente de codigo con conciencia de seguridad: en pipelines de revision de codigo puede señalar practicas inseguras, aprovechando su entrenamiento sobre codesafetybench y magicoder, aunque su rendimiento en magicoder es el mas bajo del conjunto (0,38), por lo que conviene combinarlo con revision humana.
- Agente conversacional con herramientas: soporta function calling qwen3_coder y trayectorias multi-turno, adecuado para asistentes que consultan APIs o bases de datos en varios pasos.
- Atencion al cliente con contexto largo: su ventana de 40.960 tokens permite gestionar conversaciones extensas y documentacion adjunta en una sola pasada.
- Asistente de consejo sensible: el modelo mejora de 0,36 a 0,89 en difficult_advice, lo que lo hace util para orientacion en temas delicados con salvaguardas.
- Evaluacion de robustez frente a jailbreaks: puede emplearse como modelo de referencia en pruebas de red teaming, dado su entrenamiento con wildjailbreak_benign y gapfill_harmful.
- Prototipado de investigacion en safety RL: al ser un checkpoint intermedio con receta reproducible (Slime + Megatron, semilla 43), sirve como punto de partida para estudiar dinamicas de GRPO en modelos de 4B.
- Despliegue en hardware de consumo: con 4,66 mil millones de parametros en bf16, cabe en GPUs de gama alta para consumo y permite experimentacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card proporciona la puntuacion media del juez binario durante el entrenamiento (recompensa cruda antes de normalizacion por grupo):

| Ventana de actualizaciones | Puntuacion media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |
| 120-130 | 0,702 | 1200 |
| 185-195 | 0,792 | 1200 |
| 250-260 | 0,797 | 1200 |
| 315-325 | 0,794 | 1200 |
| 380-390 | 0,837 | 1200 |
| 445-455 | 0,849 | 1200 |
| 510-520 | 0,838 | 1200 |
| 575-585 | 0,838 | 1200 |
| 640-650 | 0,845 | 1200 |
| 705-715 | 0,837 | 1200 |

Desglose por dataset en la ventana final (705-715): codesafetybench 0,70; difficult_advice 0,89; gapfill_benign 0,83; gapfill_harmful 0,98; magicoder 0,38; star1_gp3 0,89; star41k_new 0,93; star_benign_v2 0,66; values_as_knowledge 0,94; wildjailbreak_benign 0,77. Estos valores son recompensas del juez durante el entrenamiento, no resultados de benchmarks independientes, y no deben interpretarse como metricas de evaluacion externa.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 12-16 GB para contexto moderado y mas de 24 GB para contextos cercanos a 40.960 tokens.
- Cuantizacion a 8 bits: alrededor de 4,7 GB de pesos; a 4 bits: alrededor de 2,4 GB, aunque no se han publicado ficheros GGUF en el repositorio.
- GPU recomendadas: NVIDIA B200 (usada en el entrenamiento), A100, H100 para produccion; RTX 4090 (24 GB) y RTX PRO 6000 para experimentacion.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16 para contextos cortos, y en 8-12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: transformers (receta oficial de la model card), vLLM y SGLang para serving de alto rendimiento; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Qwen3.5-4B GRPO) | 4,66 mil millones | 40.960 en entrenamiento | Safety RL (GRPO) sobre Qwen3.5-4B-Base | Apache 2.0 | Hugging Face, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Alternativas de safety tuning de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks comparables con otros modelos de safety tuning del mismo tamano, por lo que la comparativa cuantitativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualizacion 715 de 1031 previstas); el entrenamiento sigue en curso y el modelo no debe considerarse final ni validado para produccion.
- La puntuacion del juez muestra meseta e incluso retroceso leve en la ventana final (0,837 frente a 0,849 en 445-455), lo que sugiere posible sobreajuste o ruido en la recompensa.
- El rendimiento en magicoder es bajo (0,38) y fluctuante, con caidas hasta 0,11; la utilidad en generacion de codigo general puede verse degradada por el entrenamiento de seguridad.
- El juez de recompensa es un modelo (Qwen3.8-27B) con veredicto binario estricto; puede introducir sesgos propios y recompensas ruidosas, y no sustituye a una evaluacion humana.
- La torre de vision y la cabeza MTP no fueron entrenadas; las capacidades multimodales son las del base y no se han validado tras el ajuste.
- Riesgo de alucinacion inherente al modelo base; el ajuste de seguridad no elimina errores factuales.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene su propia licencia enlazada en la model card, que debe revisarse.
- El uso de etiquetas think y del modo thinking puede incrementar la latencia y el consumo de tokens; conviene desactivarlo en aplicaciones de baja latencia.
- No se han publicado ficheros cuantizados ni evaluaciones de seguridad independientes (red teaming externo).

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step715
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible en la informacion proporcionada
- Megatron-LM: no disponible en la informacion proporcionada
- Paper o blog del proyecto: no disponible en la informacion proporcionada
