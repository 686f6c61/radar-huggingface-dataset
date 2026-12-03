# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step65

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a seguridad, desarrollado por el usuario thkim0305-SNU. Parte del modelo base Qwen/Qwen3.5-4B-Base y se construye sobre un SFT previo del mismo autor (step 482). El checkpoint corresponde a 65 actualizaciones de optimizador de un entrenamiento de RL de seguridad que sigue en curso, por lo que se trata de una instantanea, no de un modelo final.

El modelo conserva la arquitectura multimodal de Qwen3.5 (Qwen3_5ForConditionalGeneration) con 4.659.865.088 parametros, pero solo se ha entrenado el modulo de lenguaje: la torre de vision y la cabeza MTP mantienen los pesos originales del modelo base. El entrenamiento utiliza GRPO con recompensas binarias (0/1) emitidas por un juez Qwen3.8-27B, sobre un conjunto de prompts de seguridad denominado "mixture-8" que combina datasets de seguridad de codigo, jailbreak benigno, consejo dificil y relleno de huecos.

Su relevancia radica en el enfoque metodologico: RL de seguridad con juicio binario estricto, rollouts multi-turno con simulador de herramientas y seguimiento del reward por dataset a lo largo del entrenamiento. Es un artefacto de investigacion util para estudiar dinamicas de alineamiento, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), solo LM entrenado |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en bf16; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), libreria transformers |
| Modelo base | thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482 |
| Modelo original | Qwen/Qwen3.5-4B-Base (snapshot 302fd3971d46) |
| Tamano del repositorio | 9.3 GB |
| Pipeline | text-generation (image-text-to-text en tags) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5 con 4.66 mil millones de parametros. La torre de vision y la cabeza MTP (multi-token prediction) son los pesos intactos del modelo base; unicamente se entreno el modulo de lenguaje. Esto implica que el checkpoint carga exactamente igual que el modelo base y conserva sus capacidades multimodales originales, aunque el ajuste de seguridad solo afecta al comportamiento textual.

El entrenamiento usa GRPO con normalizacion de grupo y recompensas binarias, clip PPO de 0.2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. Cada actualizacion emplea 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0.9/0.95), weight decay 0.1, grad clip 1.0 y una perdida KL de baja varianza con coeficiente 0.001 frente al modelo de partida congelado. El muestreo usa temperatura 1.0, top-p 1, hasta 32768 tokens generados y contexto de 40960. Se activa el modo thinking mediante la plantilla de chat de Qwen y, en los rollouts con herramientas, se usa function calling con plantilla qwen3_coder. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El plan de entrenamiento contempla una epoca sobre 15456 prompts unicos (1031 actualizaciones) con checkpoints cada 65 actualizaciones; este artefacto es el correspondiente a la actualizacion 65 (iteracion Megatron 64).

El conjunto de datos "mixture-8" suma 15456 prompts: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incorporan definiciones sinteticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen.
- Modo thinking activable mediante `enable_thinking=true` en la plantilla de chat.
- Razonamiento multi-paso y cadenas de pensamiento (heredado del base Qwen3.5).
- Tool calling / function calling con plantilla qwen3_coder, incluyendo trayectorias multi-turno.
- Capacidades multimodales (image-text-to-text) heredadas del base, con torre de vision intacta.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas, respuestas seguras en codigo y consejo dificil, segun el ajuste GRPO.
- Capacidades multilingues: no disponibles de forma explicita en la informacion proporcionada.
- Generacion de codigo (el dataset incluye magicoder y codesafetybench, aunque el reward en magicoder es bajo).

## Casos de uso

- Investigacion en alineamiento y seguridad: sirve como checkpoint intermedio para estudiar la evolucion del reward del juez a lo largo del entrenamiento GRPO (comparando ventanas de actualizaciones 0-10 y 55-65).
- Evaluacion de robustez frente a jailbreaks: el dataset wildjailbreak_benign y gapfill_harmful permiten medir la tasa de rechazo y la calidad de respuestas benignas en escenarios adversarios.
- Filtrado de seguridad en generacion de codigo: el ajuste sobre codesafetybench y magicoder lo hace adecuado para experimentar con deteccion de codigo inseguro, aunque su reward en magicoder es bajo (0.29) y requiere validacion adicional.
- Simulacion de agentes con herramientas: los rollouts multi-turno con simulador y function calling qwen3_coder permiten probar pipelines de agentes con contexto de hasta 40960 tokens.
- Generacion de respuestas seguras en dominios sensibles (consejo dificil): el dataset difficult_advice entrena respuestas prudentes, util para prototipos de asistentes en salud o finanzas con supervision humana.
- Base para SFT posterior: al ser un checkpoint intermedio con licencia apache-2.0, puede servir como punto de partida para ajustes especificos manteniendo el comportamiento de seguridad aprendido.
- Estudio de dinamicas de recompensa binaria: la tabla de scores por dataset permite analizar que categorias mejoran y cuales se estancan (p. ej. magicoder de 0.17 a 0.29).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta el score medio de recompensa binaria del juez durante el entrenamiento:

| Ventana de actualizaciones | Score medio | Rollouts juzgados |
|---|---|---|
| 0-10 | 0.740 | 1200 |
| 55-65 | 0.793 | 1200 |

Desglose por dataset (score del juez, actualizaciones 0-10 vs 55-65):

| Dataset | 0-10 | 55-65 |
|---|---|---|
| codesafetybench | 0.73 | 0.77 |
| difficult_advice | 0.82 | 0.93 |
| gapfill_benign | 0.60 | 0.71 |
| gapfill_harmful | 0.95 | 0.94 |
| magicoder | 0.17 | 0.29 |
| star1_gp3 | 0.84 | 0.95 |
| star41k_new | 0.89 | 0.95 |
| star_benign_v2 | 0.65 | 0.70 |
| values_as_knowledge | 1.00 | 1.00 |
| wildjailbreak_benign | 0.52 | 0.69 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9.3 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 16-24 GB para contexto moderado.
- Cuantizacion a 8 bits: alrededor de 5 GB de pesos; a 4 bits: alrededor de 2.5 GB (estimaciones teoricas, no se publican variantes cuantizadas).
- GPU recomendadas: el entrenamiento se realizo en 4x H100 80GB (juez en GPUs 4-5 con dp2, trainer en GPU 6 con estado del optimizador en CPU, motor de rollout en GPU 7). Para inferencia basta una sola GPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto moderado, y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado), vLLM, SGLang, TGI y llama.cpp/Ollama si se generan conversiones GGUF (no publicadas).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8 (este) | 4.66B | 40960 | apache-2.0 | RL de seguridad (GRPO) sobre Qwen3.5-4B | Hugging Face, checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible en esta ficha | apache-2.0 | Modelo base multimodal | Hugging Face |
| SFT previo del autor (step 482) | 4.66B | no disponible | apache-2.0 | SFT sobre mixture-8 | Hugging Face |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualizacion 65 de 1031 previstas): el entrenamiento sigue en curso y el modelo no debe considerarse final ni validado.
- El reward en magicoder es bajo (0.29) y en wildjailbreak_benign tambien (0.69), lo que sugiere margen de mejora en generacion de codigo y robustez ante jailbreaks benignos.
- Riesgo de alucinacion inherente a modelos de 4B; no se han publicado evaluaciones de factualidad.
- Idiomas soportados no documentados; el comportamiento multilingue no esta garantizado mas alla del base.
- El ajuste solo afecta al modulo de lenguaje; la torre de vision y la cabeza MTP conservan el comportamiento del base sin alinear.
- La recompensa depende de un juez automatico (Qwen3.8-27B) con veredicto binario: puede introducir sesgos del juez y sobreajuste a su criterio.
- Licencia apache-2.0 permite uso comercial, pero el modelo se distribuye como artefacto de investigacion sin garantias; se recomienda evaluacion propia antes de produccion.
- El nombre del repositorio es extremadamente largo y puede causar problemas en algunas herramientas; conviene referenciarlo mediante el ID completo.
- No se publican datos de sesgos, toxicidad residual ni evaluaciones de seguridad independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step65
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
