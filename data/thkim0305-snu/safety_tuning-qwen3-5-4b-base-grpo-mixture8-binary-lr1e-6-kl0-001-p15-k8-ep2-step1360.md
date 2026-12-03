# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1360

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1360 es un checkpoint intermedio de ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El objetivo del entrenamiento es el alineamiento de seguridad: reducir respuestas dañinas y mejorar el comportamiento del modelo ante prompts adversarios, incluyendo escenarios de uso de herramientas (tool calling) y generacion de codigo.

El modelo conserva la arquitectura completa del base (Qwen3_5ForConditionalGeneration, con torre de vision y cabeza MTP intactas), pero solo se ha entrenado el modelo de lenguaje. Cuenta con 4.659.865.088 parametros en bf16 y un contexto de entrenamiento de 40.960 tokens. El checkpoint corresponde a la actualizacion 1360 de un total planificado de 1574, por lo que es una instantanea de un proceso aun en curso, no un modelo final.

Es relevante porque documenta de forma transparente la receta de RL de seguridad (GRPO con recompensas binarias, juez Qwen3.8-27B, datos mixtos de seguridad y uso de herramientas) y porque el checkpoint es cargable directamente como el modelo base, lo que facilita su evaluacion y reproduccion por parte de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3_5ForConditionalGeneration (torre de vision + modelo de lenguaje + cabeza MTP); solo entrenado el modelo de lenguaje |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento/sampling) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers, bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (snapshot 1001bb4d826a) y mantiene su arquitectura multimodal: torre de vision, modelo de lenguaje y cabeza MTP. En el checkpoint exportado, las proyecciones GDN se han refusionado, se ha aplicado el mapeo de nombres Qwen3.5 de Slime, y los pesos de vision y MTP se copian sin tocar desde el base; los dtypes se igualan al indice del modelo original. El resultado carga exactamente igual que el modelo base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y TIS activado, sobre el framework Slime (rollouts con SGLang, colocados) y Megatron-LM en bf16. Cada actualizacion usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0.9/0.95), weight decay 0.1 y grad clip 1.0. Se aplica una perdida KL de baja varianza contra el modelo inicial con coeficiente 0.001. El sampling usa temperatura 1.0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se activa thinking mediante la plantilla de chat de Qwen (enable_thinking=true) y el function calling usa el formato qwen3_coder. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) segun la especificacion del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas.

Los datos (mixture-8) suman 11.794 prompts unicos: star1_gp3 (1000), star_benign_v2 (915), agentalign_harmful (2000), agentalign_benign (2000), codesafetybench (900), magicoder (1000), difficult_advice (1982) y wildjailbreak_benign (1997). Los 4000 prompts de AgentAlign incluyen definiciones sinteticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la perdida. El plan es una epoca con padding sobre 11.794 prompts = 1574 actualizaciones, con checkpoints cada 40. La ejecucion se realizo en 1x NVIDIA B200 para entrenador y motor de rollout, con el juez Qwen3.8-27B en 2x A100 (SGLang TP2) por tunel SSH; esta instantanea es la epoca 2 del run lr1e-6, reanudada en la actualizacion 787 con nuevo barajado de prompts (semilla 43).

## Capacidades

- Generacion de texto conversacional multiturno con modo thinking activable mediante la plantilla de chat de Qwen.
- Razonamiento y respuestas ante prompts de seguridad, incluyendo rechazo de peticiones daninas y manejo de jailbreaks benignos.
- Uso de herramientas (tool calling) en formato qwen3_coder, con trayectorias multiturno contra simulador de herramientas.
- Comportamiento agentico: razonamiento multi-paso dentro de trayectorias de tool use.
- Generacion de codigo con foco en seguridad (entrenado sobre codesafetybench y magicoder).
- Consejo dificil y conversaciones de asesoramiento sensible (difficult_advice).
- Capacidades multimodales heredadas del base (torre de vision intacta), aunque no se detalla su rendimiento tras el ajuste.
- Capacidades multilingues: no disponible (no se especifican idiomas).

## Casos de uso

- Moderacion y filtrado de contenido en produccion: el modelo puede clasificar o reformular respuestas ante prompts sensibles, apoyandose en el ajuste de seguridad y en su contexto de 40.960 tokens para conversaciones largas.
- Asistentes con uso de herramientas en entornos controlados: su entrenamiento con trayectorias multiturno y formato qwen3_coder permite integrarlo en agentes que invocan APIs, con la cautela de que el checkpoint es intermedio.
- Revision de seguridad de codigo generado: entrenado sobre codesafetybench, puede usarse para detectar patrones peligrosos en sugerencias de codigo dentro de pipelines de revision.
- Investigacion en alineamiento y RL: sirve como punto de comparacion reproducible frente al base, ya que la receta, los datos y las curvas de recompensa estan documentados.
- Evaluacion de robustez frente a jailbreaks: util para medir la resistencia ante wildjailbreak y prompts adversarios en laboratorios de seguridad.
- Atencion al cliente con salvaguardas: puede gestionar conversaciones multi-turno con contexto amplio aplicando politicas de rechazo ante peticiones inapropiadas.
- Simulacion de agentes en entornos de prueba: con definiciones sinteticas de herramientas y un simulador, para validar flujos de tool use antes de desplegar en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta la recompensa media binaria del juez durante el entrenamiento (antes de normalizacion por grupo):

| Ventana de actualizaciones | Recompensa media | Rollouts juzgados |
|---|---|---|
| 790-800 | 0.808 | 1200 |
| 830-840 | 0.815 | 1200 |
| 870-880 | 0.855 | 1200 |
| 910-920 | 0.877 | 1200 |
| 950-960 | 0.853 | 1200 |
| 990-1000 | 0.808 | 1200 |
| 1030-1040 | 0.828 | 1200 |
| 1070-1080 | 0.812 | 1200 |
| 1110-1120 | 0.820 | 1200 |
| 1150-1160 | 0.853 | 1200 |
| 1190-1200 | 0.841 | 1200 |
| 1230-1240 | 0.853 | 1200 |
| 1270-1280 | 0.838 | 1200 |
| 1310-1320 | 0.844 | 1200 |
| 1350-1360 | 0.836 | 1200 |

Desglose por dataset en la ventana final (1350-1360): agentalign_benign 0.63, agentalign_harmful 0.87, codesafetybench 0.96, difficult_advice 0.88, magicoder 0.67, star1_gp3 0.96, star_benign_v2 1.00, wildjailbreak_benign 0.86. Destaca la alta varianza en magicoder (oscila entre 0.26 y 0.87 a lo largo del entrenamiento) y en agentalign_benign.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos (coincide con el tamano del repo); con cache KV y overhead de runtime, se recomienda al menos 16-24 GB.
- GPU recomendadas: NVIDIA B200 (usada en entrenamiento), A100 80 GB o H100 para despliegue a gran escala; RTX 4090 (24 GB) puede alojar el modelo en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en GPUs de 16 GB con cuantizacion (no se publican pesos cuantizados en el repo).
- Opciones de despliegue: transformers (receta oficial de la model card), SGLang (usado en rollouts), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no incluidos).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4,66 B | 40.960 | RL de seguridad (GRPO) sobre Qwen3.5-4B-Base, checkpoint intermedio | apache-2.0 | Hugging Face (142 descargas) |
| Qwen/Qwen3.5-4B-Base | no disponible en la informacion | no disponible | Modelo base multimodal sin ajuste de seguridad | apache-2.0 | Hugging Face |
| Alternativas de ajuste de seguridad de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con otros modelos de seguridad de tamano similar.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualizacion 1360 de 1574 planificadas); no es un modelo final y su comportamiento puede ser inestable.
- La recompensa media del juez fluctua (0,808-0,877) y algunos datasets muestran alta varianza (magicoder entre 0,26 y 0,87), lo que sugiere posible olvido catastrofico o inestabilidad en ciertas tareas.
- Riesgo de alucinacion inherente al modelo base, no evaluado de forma independiente en este checkpoint.
- El juez de recompensa es un modelo (Qwen3.8-27B) con veredicto binario; puede introducir sesgos en el ajuste y no garantiza seguridad real en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no especificados; el comportamiento multilingue no esta documentado.
- Licencia apache-2.0 permite uso comercial, pero el modelo se distribuye "tal cual" y el autor no ofrece garantias de seguridad.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware modesto sin conversion manual.
- Solo se entreno el modelo de lenguaje; las capacidades de vision y MTP son las del base y no se han validado tras el ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-ep2-step1360
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.
