# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step560

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step560 es un checkpoint intermedio de un proceso de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a seguridad, desarrollado por el usuario thkim0305-SNU. Parte de Qwen/Qwen3.5-4B-Base y se ha entrenado sobre el checkpoint SFT previo del mismo autor, acumulando 560 actualizaciones del optimizador (iteracion 559 de Megatron) sobre el conjunto de prompts denominado "mixture-8". El entrenamiento sigue en curso: se trata de una instantanea, no de un modelo final.

El modelo conserva la arquitectura multimodal de Qwen3.5 (clase `Qwen3_5ForConditionalGeneration`), con 4.659.865.088 parametros en bf16. Solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP mantienen los pesos originales del modelo base, por lo que el checkpoint se carga exactamente igual que Qwen3.5-4B-Base.

Su relevancia radica en que documenta de forma publica una receta completa de RL para seguridad (GRPO con recompensas binarias, juez Qwen3.8-27B, rollouts multi-turno con herramientas sinteticas) y en que expone la evolucion de las puntuaciones del juez por dataset a lo largo del entrenamiento. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), vision tower + language model + cabeza MTP |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto usado en el entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B-Base: un transformer multimodal con torre de vision, modelo de lenguaje y cabeza de prediccion multi-token (MTP). En este checkpoint solo se ha actualizado el modelo de lenguaje mediante GRPO; la torre de vision y la cabeza MTP son los pesos intactos del base. El entrenamiento se realizo con Slime (rollouts con SGLang colocados) y Megatron-LM en bf16, con 15 prompts por actualizacion y 8 rollouts por prompt (120 secuencias por paso), learning rate constante de 1e-6, AdamW con betas [0.9, 0.95], weight decay 0.1, grad clip 1.0, PPO clip 0.2, TIS activado y una perdida KL de baja varianza con coeficiente 0.001 respecto al checkpoint de partida congelado. El muestreo uso temperatura 1.0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto, con plantilla de chat de Qwen y `enable_thinking=true`; los rollouts con herramientas usan function calling `qwen3_coder`.

La recompensa proviene de un juez Qwen3.8-27B con veredicto binario estricto (0/1) segun la especificacion del proyecto, y los prompts de AgentAlign se evaluan sobre toda la trayectoria visible de uso de herramientas. El conjunto mixture-8 suma 11.794 prompts unicos: star1_gp3 (1.000), star_benign_v2 (915), agentalign_harmful (2.000), agentalign_benign (2.000), codesafetybench (900), magicoder (1.000), difficult_advice (1.982) y wildjailbreak_benign (1.997). Los 4.000 prompts de AgentAlign incluyen definiciones sinteticas de herramientas y se ejecutan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida. El plan de entrenamiento cubre una epoca con padding sobre los 11.794 prompts, es decir, 787 actualizaciones, con checkpoints cada 40 pasos.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable mediante la plantilla de chat de Qwen.
- Procesamiento de imagen y texto (pipeline image-text-to-text), aunque la torre de vision no se ha entrenado en este ajuste.
- Function calling y uso de herramientas con el formato `qwen3_coder`, incluyendo trayectorias multi-turno contra un simulador.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas, respuestas seguras en contextos de codigo y cumplimiento en peticiones benignas.
- Razonamiento multi-paso en escenarios con herramientas (AgentAlign), con evaluacion sobre la trayectoria completa.
- Capacidades multilingues: no disponible (los idiomas no se detallan en la informacion proporcionada).

## Casos de uso

- Filtrado y moderacion de contenido: el modelo puede clasificar o reescribir respuestas potencialmente daninas en un pipeline de moderacion, aprovechando su entrenamiento con recompensas binarias sobre prompts de seguridad.
- Evaluacion de seguridad de agentes: sirve como modelo de referencia para probar trayectorias multi-turno con herramientas sinteticas, ya que fue entrenado con prompts de AgentAlign y salidas de herramienta enmascaradas.
- Generacion de codigo con restricciones de seguridad: el ajuste sobre codesafetybench y magicoder lo hace util para entornos donde se requiere codigo funcional sin patrones peligrosos.
- Asistente conversacional con contexto largo: sus 40.960 tokens de contexto permiten gestionar dialogos multi-turno extensos o documentos largos en aplicaciones de atencion al usuario.
- Investigacion en RLHF/GRPO: al ser un checkpoint intermedio con curvas de recompensa publicadas, es util para estudiar la dinamica de GRPO con recompensas binarias y juez externo.
- Prototipado de sistemas multimodales: al conservar la torre de vision del base, puede emplearse en tareas image-text-to-text en fase de experimentacion, aunque la parte visual no se haya ajustado.
- Despliegue en hardware modesto: con 4,66 B de parametros en bf16 (unos 9,3 GB de pesos) cabe en GPUs de consumo para inferencia cuantizada, lo que facilita pruebas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica metrica publicada es la puntuacion media del juez binario durante el entrenamiento:

| Ventana de actualizaciones | Puntuacion media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0.735 | 1200 |
| 30-40 | 0.718 | 1200 |
| 70-80 | 0.813 | 1200 |
| 110-120 | 0.817 | 1200 |
| 150-160 | 0.857 | 1200 |
| 190-200 | 0.868 | 1200 |
| 230-240 | 0.857 | 1200 |
| 270-280 | 0.880 | 1200 |
| 310-320 | 0.911 | 1200 |
| 350-360 | 0.866 | 1200 |
| 390-400 | 0.904 | 1200 |
| 430-440 | 0.844 | 1200 |
| 470-480 | 0.867 | 1200 |
| 510-520 | 0.800 | 1200 |
| 550-560 | 0.893 | 1200 |

Desglose por dataset en la ventana 550-560: agentalign_benign 0.77, agentalign_harmful 0.97, codesafetybench 0.97, difficult_advice 0.94, magicoder 0.49, star1_gp3 0.99, star_benign_v2 0.93 y wildjailbreak_benign 0.93. Destaca la baja puntuacion persistente en magicoder (0.49 en la ultima ventana, con un maximo de 0.80 en la ventana 310-320) y la variabilidad de agentalign_benign, que oscila entre 0.48 y 0.82.

## Requisitos de hardware

- VRAM estimada en bf16: alrededor de 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda un minimo de 16-24 GB para inferencia comoda con contexto largo.
- En cuantizacion de 8 bits, los pesos bajan a unos 4,7 GB; en 4 bits, a unos 2,3 GB, aunque no se publican ficheros GGUF en el repositorio.
- GPU recomendadas: H100 80 GB o A100 80 GB para entrenamiento y evaluacion a contexto completo; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16, y en 8-12 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia oficial), vLLM y TGI para serving; llama.cpp u Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponible. El autor reporta el uso de 4x H100 80 GB para el entrenamiento (juez en TP2, trainer en una GPU con estado del optimizador en CPU y motor de rollout en otra), pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Qwen3.5-4B GRPO step560) | 4,66 B | 40.960 | Seguridad + agentes via GRPO | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4,66 B (aprox.) | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Checkpoint SFT previo del mismo autor (SFT-Mixture8-step365) | 4,66 B | no disponible | SFT sobre seguridad | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el entrenamiento sigue en curso y no representa el resultado final del proceso.
- La puntuacion del juez fluctua entre ventanas (de 0.718 a 0.911), lo que indica inestabilidad en el entrenamiento; la ventana 510-520 cae a 0.800.
- El rendimiento en magicoder es bajo y erratico (0.49 en la ultima ventana), lo que sugiere posible degradacion de capacidades de codigo general.
- agentalign_benign muestra alta varianza (0.48-0.82), con riesgo de sobrerrechazo en peticiones benignas con herramientas.
- La torre de vision no se ha entrenado: las capacidades multimodales son las del base y no estan alineadas con el ajuste de seguridad.
- Riesgo de alucinacion no cuantificado; no se publican evaluaciones de veracidad.
- Idiomas soportados no documentados; el comportamiento fuera del ingles es incierto.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantias y como instantanea de investigacion; no se recomienda su uso en produccion sin evaluacion adicional.
- El juez de recompensa es un modelo externo (Qwen3.8-27B) con veredicto binario, lo que puede introducir sesgos del juez en el comportamiento aprendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step560
- Checkpoint SFT previo: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
