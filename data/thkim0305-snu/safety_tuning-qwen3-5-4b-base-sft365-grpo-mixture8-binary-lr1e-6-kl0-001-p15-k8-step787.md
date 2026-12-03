# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step787

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step787 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, desarrollado por el usuario thkim0305-SNU. Parte de Qwen3.5-4B-Base y aplica un pipeline de dos fases: primero un SFT sobre el conjunto "mixture-8" (checkpoint SFT365) y despues GRPO con recompensas binarias emitidas por un juez Qwen3.8-27B. El resultado es un modelo de 4.659.865.088 parametros (4B) que hereda la torre de vision y la cabeza MTP del modelo base sin modificar, de modo que se carga exactamente igual que Qwen3.5-4B-Base.

El interes del checkpoint no reside en sus capacidades brutas, sino en el proceso: documenta la evolucion de la recompensa del juez a lo largo de 787 actualizaciones del optimizador sobre 11.794 prompts unicos, con desglose por subconjunto (AgentAlign, CodeSafetyBench, Star1, WildJailbreak, etc.). Es, por tanto, un artefacto de investigacion para estudiar dinamicas de RL de seguridad, no un modelo listo para produccion.

La model card advierte explicitamente de que el entrenamiento sigue en curso y de que se trata de una instantanea, no de un modelo final. La licencia es Apache 2.0, heredada de Qwen3.5-4B-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration); vision tower y MTP head congelados del base |
| Parametros totales | 4.659.865.088 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (configuracion de sampling); contexto nativo del base no detallado |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal Qwen3.5 de 4B parametros. Solo se entrena el modelo de lenguaje: la torre de vision y la cabeza MTP conservan los pesos originales del base, lo que permite cargarlo con `Qwen3_5ForConditionalGeneration` sin cambios en el codigo de inferencia. El checkpoint proviene de Megatron-LM (`iter_0000786`, formato torch_dist) y se convirtio a Hugging Face con la herramienta `safety_tuning.hf_export`, re-fusionando las proyecciones GDN y aplicando el mapeo de nombres de Slime para Qwen3.5.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. Cada actualizacion emplea 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0.9/0.95), weight decay 0.1 y grad clip 1.0. Se aplica una perdida KL de baja varianza con coeficiente 0.001 respecto al modelo congelado de partida. El sampling usa temperatura 1.0, top-p 1 y hasta 32.768 tokens generados. El modo thinking se activa via plantilla de chat de Qwen (`enable_thinking=true`) y los rollouts con herramientas usan el function calling `qwen3_coder`. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto (0/1); los prompts de AgentAlign se evaluan sobre toda la trayectoria visible de uso de herramientas.

El conjunto mixture-8 suma 11.794 prompts: star1_gp3 (1.000), star_benign_v2 (915), agentalign_harmful (2.000), agentalign_benign (2.000), codesafetybench (900), magicoder (1.000), difficult_advice (1.982) y wildjailbreak_benign (1.997). Los 4.000 prompts de AgentAlign llevan definiciones sinteticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable mediante plantilla de chat.
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de vision heredada del base, aunque no fue entrenada en esta fase.
- Function calling y uso de herramientas multi-turno (formato `qwen3_coder`), con rollouts contra simulador durante el entrenamiento.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas, manejo de jailbreaks benignos y adversariales, y respuestas seguras en dominios de codigo y consejo dificil.
- Capacidades multilingues: no documentadas en la informacion disponible.
- No se documentan capacidades de audio ni otras modalidades.

## Casos de uso

- Investigacion de dinamicas de RL de seguridad: el checkpoint permite reproducir y analizar la curva de recompensa del juez a lo largo de 787 actualizaciones, util para estudiar estabilidad y colapso de recompensa en GRPO.
- Evaluacion de robustez frente a jailbreaks: los subconjuntos wildjailbreak_benign y difficult_advice permiten medir la tasa de rechazo correcto frente a prompts benignos disfrazados.
- Auditoria de seguridad en generacion de codigo: el subconjunto codesafetybench y su recompensa (hasta 0.99 en algunas ventanas) sirven para validar filtros de codigo inseguro en pipelines de desarrollo.
- Estudio de seguridad en agentes con herramientas: los 4.000 prompts de AgentAlign con trayectorias multi-turno permiten analizar si el modelo evita acciones peligrosas a lo largo de una cadena de llamadas, no solo en el primer turno.
- Baseline para comparativas de metodos de alineacion: al ser un checkpoint intermedio con receta publicada, sirve como punto de referencia frente a DPO, PPO u otras variantes de RLHF.
- Generacion de datos sinteticos de seguridad: el modelo puede emplearse para producir respuestas etiquetadas como seguras o inseguras y alimentar clasificadores o conjuntos de evaluacion.
- Prototipado de asistentes con vision y herramientas en entornos controlados, aprovechando la torre visual heredada (sin garantias de calidad, al no haberse entrenado).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la recompensa media del juez durante el entrenamiento:

| Ventana de actualizaciones | Recompensa media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0.735 | 1200 |
| 70-80 | 0.813 | 1200 |
| 150-160 | 0.857 | 1200 |
| 230-240 | 0.857 | 1200 |
| 310-320 | 0.911 | 1200 |
| 390-400 | 0.904 | 1200 |
| 470-480 | 0.867 | 1200 |
| 550-560 | 0.893 | 1200 |
| 630-640 | 0.877 | 1200 |
| 710-720 | 0.868 | 1200 |
| 750-760 | 0.859 | 1200 |

Por subconjunto destacan agentalign_harmful (0.88-0.98), star1_gp3 (0.77-1.00) y codesafetybench (0.65-0.99), mientras que magicoder muestra alta varianza (0.19-0.80) y agentalign_benign arranca bajo (0.48) y mejora hasta 0.73.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 12 y 16 GB para secuencias cortas.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB (no se publican pesos cuantizados, habria que generarlos).
- GPU recomendadas: A100 80GB o H100 80GB para entrenamiento o inferencia con contexto completo de 40.960 tokens; RTX 4090 (24 GB) suficiente para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) e incluso en tarjetas de 16 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo de `Qwen3_5ForConditionalGeneration`), vLLM y SGLang (usados en el entrenamiento), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponibles. El entorno de entrenamiento uso 4x H100 80GB con juez en TP2, trainer en una GPU y motor de rollout en otra.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Qwen3.5-4B GRPO) | 4B | 40.960 (entrenamiento) | RL de seguridad sobre Qwen3.5-4B | Apache 2.0 | Hugging Face, 257 descargas |
| Qwen3.5-4B-Base | 4B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face (Qwen) |
| Checkpoint SFT365 (modelo base de este) | 4B | no disponible | SFT sobre mixture-8 | Apache 2.0 | Hugging Face (thkim0305-SNU) |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Checkpoint intermedio: el entrenamiento sigue en curso; no es un modelo final y su comportamiento puede ser inestable.
- La recompensa del juez no es monotona: cae en varias ventanas (por ejemplo, de 0.911 en 310-320 a 0.844 en 430-440), lo que sugiere posible sobreajuste al juez o colapso parcial.
- Riesgo de reward hacking: al optimizar contra un juez binario concreto (Qwen3.8-27B), el modelo puede aprender a satisfacer al juez sin mejorar la seguridad real.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue adecuado.
- La torre de vision no fue entrenada en esta fase; las capacidades de imagen son las del base sin ajuste.
- Riesgo de alucinacion inherente al modelo base, no evaluado en esta ficha.
- Sesgos: no documentados, pero heredados del corpus de entrenamiento de Qwen3.5 y de los conjuntos de seguridad empleados.
- Uso comercial permitido por Apache 2.0, pero sin garantias de calidad ni de seguridad en produccion; no recomendado para despliegues reales sin evaluacion adicional.
- El nombre del repositorio es extremadamente largo y contiene hiperparametros; conviene referenciarlo por alias en codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step787
- Modelo base (SFT365): https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365
- Modelo original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia Apache 2.0 de Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Framework Slime: no disponible en la informacion proporcionada
- Megatron-LM: no disponible en la informacion proporcionada
- SGLang: no disponible en la informacion proporcionada
