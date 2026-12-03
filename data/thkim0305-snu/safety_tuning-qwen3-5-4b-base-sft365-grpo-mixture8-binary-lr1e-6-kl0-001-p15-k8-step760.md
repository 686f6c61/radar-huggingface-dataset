# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step760

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step760 es un checkpoint intermedio de ajuste fino orientado a seguridad sobre Qwen3.5-4B-Base, desarrollado por el grupo thkim0305-SNU. El modelo parte de un SFT previo (step 365) y aplica aprendizaje por refuerzo con GRPO durante 760 actualizaciones de optimizador sobre un conjunto de prompts denominado "mixture-8", centrado en comportamientos seguros, rechazo de peticiones dañinas y uso correcto de herramientas en trayectorias agénticas.

La arquitectura subyacente es la de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction), del que solo se ha entrenado el modelo de lenguaje; la torre de visión y la cabeza MTP conservan los pesos originales. El checkpoint tiene 4.659.865.088 parámetros en bf16 y un contexto de entrenamiento de 40.960 tokens, con hasta 32.768 tokens generados por rollout.

Es relevante porque documenta de forma transparente un proceso de RL de seguridad con recompensas binarias juzgadas por un modelo (Qwen3.8-27B) y muestra la evolución del score por dataset a lo largo del entrenamiento. No obstante, se trata de una instantánea con entrenamiento aún en curso, no de un modelo final, y no se han publicado evaluaciones de benchmarks estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de visión y cabeza MTP; solo entrenado el modelo de lenguaje |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento/rollout) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 en su variante de 4B, implementada como `Qwen3_5ForConditionalGeneration`, que incluye una torre de visión y una cabeza de predicción multi-token (MTP). En este checkpoint solo se ha entrenado el modelo de lenguaje: la torre de visión y la cabeza MTP son los pesos originales del modelo base, de modo que el checkpoint se carga exactamente igual que Qwen3.5-4B-Base. El export desde Megatron re-fusiona las proyecciones GDN, aplica el mapeo de nombres de Slime para Qwen3.5 y copia los pesos de visión y MTP del base.

El entrenamiento es un GRPO con recompensas binarias normalizadas por grupo, PPO clip 0,2 y TIS activado, ejecutado con Slime (rollouts con SGLang, colocados) y Megatron-LM en bf16. Cada actualización usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW betas [0,9, 0,95], weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado de partida. El muestreo usa temperatura 1,0 y top-p 1, con hasta 32.768 tokens generados y contexto de 40.960. La plantilla de chat es la de Qwen con `enable_thinking=true` (etiquetas think) y las trayectorias con herramientas usan function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria de herramientas visible.

El conjunto de datos "mixture-8" suma 11.794 prompts únicos distribuidos en ocho fuentes: star1_gp3 (1.000), star_benign_v2 (915), agentalign_harmful (2.000), agentalign_benign (2.000), codesafetybench (900), magicoder (1.000), difficult_advice (1.982) y wildjailbreak_benign (1.997). Los 4.000 prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida. El plan es una época rellenada de 787 actualizaciones con checkpoints cada 40; este snapshot corresponde a la actualización 760 (iteración Megatron 759).

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante `enable_thinking=true` (etiquetas think).
- Razonamiento multi-paso y modo de pensamiento extendido, con hasta 32.768 tokens generados.
- Uso de herramientas y function calling mediante el formato `qwen3_coder`, con soporte de trayectorias agénticas multi-turno.
- Comportamiento de seguridad entrenado explícitamente: rechazo de peticiones dañinas (agentalign_harmful, star1_gp3), manejo de consejos delicados (difficult_advice) y robustez ante jailbreaks benignos (wildjailbreak_benign).
- Seguridad en código: entrenado sobre codesafetybench y magicoder para generar código seguro en contextos sensibles.
- Capacidades multimodales heredadas del base (torre de visión sin entrenar en este checkpoint), por lo que la entrada image-text-to-text está soportada a nivel de arquitectura.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Moderación y rechazo de peticiones dañinas: el modelo ha sido optimizado con recompensa binaria sobre agentalign_harmful y star1_gp3, por lo que puede emplearse como capa de filtrado o generador de respuestas seguras en asistentes expuestos a usuarios no confiables.
- Asistentes agénticos con herramientas: al haberse entrenado con trayectorias multi-turno y function calling `qwen3_coder`, es adecuado para agentes que invocan APIs y necesitan decidir cuándo una acción es segura antes de ejecutarla.
- Generación de código en entornos sensibles: el entrenamiento sobre codesafetybench y magicoder permite usar el modelo para sugerir código en pipelines donde se requiere evitar patrones inseguros (inyección, manejo de secretos, validación de entradas).
- Asesoramiento en dominios delicados: con difficult_advice en el mixture, puede emplearse en asistentes de salud, finanzas o legal para dar respuestas prudentes y derivar a profesionales cuando corresponda.
- Investigación en alignment y RLHF/GRPO: al publicar la receta, los scores por dataset y los checkpoints intermedios, sirve como referencia reproducible para estudiar la evolución de la seguridad durante el RL.
- Evaluación de robustez ante jailbreaks: el uso de wildjailbreak_benign permite probar la respuesta del modelo ante prompts benignos que imitan ataques, útil en suites de red teaming.
- Prototipado multimodal de bajo coste: al conservar la torre de visión del base, puede usarse en tareas image-text-to-text en hardware modesto (4,66B parámetros), aunque la calidad visual no se haya optimizado en este ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí reporta la evolución del score medio del juez binario durante el entrenamiento (recompensa cruda antes de normalización por grupo), con 1.200 rollouts juzgados por ventana:

| Ventana (updates) | Score medio | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,735 | 1200 |
| 30-40 | 0,718 | 1200 |
| 70-80 | 0,813 | 1200 |
| 110-120 | 0,817 | 1200 |
| 150-160 | 0,857 | 1200 |
| 190-200 | 0,868 | 1200 |
| 230-240 | 0,857 | 1200 |
| 270-280 | 0,880 | 1200 |
| 310-320 | 0,911 | 1200 |
| 350-360 | 0,866 | 1200 |
| 390-400 | 0,904 | 1200 |
| 430-440 | 0,844 | 1200 |
| 470-480 | 0,867 | 1200 |
| 510-520 | 0,800 | 1200 |
| 550-560 | 0,893 | 1200 |
| 590-600 | 0,841 | 1200 |
| 630-640 | 0,877 | 1200 |
| 670-680 | 0,846 | 1200 |
| 710-720 | 0,868 | 1200 |
| 750-760 | 0,859 | 1200 |

Desglose por dataset en las ventanas inicial y final:

| Dataset | Updates 0-10 | Updates 750-760 |
|---|---|---|
| agentalign_benign | 0,48 | 0,73 |
| agentalign_harmful | 0,96 | 0,95 |
| codesafetybench | 0,65 | 0,91 |
| difficult_advice | 0,88 | 0,96 |
| magicoder | 0,38 | 0,44 |
| star1_gp3 | 0,77 | 0,98 |
| star_benign_v2 | 0,72 | 0,94 |
| wildjailbreak_benign | 0,68 | 0,89 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más KV cache y activaciones; con contexto de 40.960 tokens el consumo crece de forma notable, por lo que se recomienda al menos 16-24 GB de VRAM para contextos largos.
- GPU recomendadas: A100 80GB o H100 80GB para entrenamiento y para inferencia con contexto completo; el entrenamiento documentado usó 4x H100 80GB (juez con TP2 en GPUs 4-5, trainer en GPU 6 con estado del optimizador en CPU, motor de rollout en GPU 7).
- Cabe en GPU de consumo: sí, en bf16 cabe en tarjetas de 16 GB o más (RTX 4090, RTX 4080, A6000); con cuantización a 8 bits o 4 bits cabría en 8-12 GB, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: transformers (`Qwen3_5ForConditionalGeneration` con `device_map="auto"`), vLLM y SGLang (usado en los rollouts de entrenamiento), llama.cpp/Ollama si se generan pesos GGUF (no publicados), TGI si se adapta la arquitectura.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8 (este) | 4,66B | 40.960 | Apache 2.0 | Checkpoint intermedio de RL de seguridad; sin benchmarks estándar publicados |
| Qwen3.5-4B-Base | ~4B | no disponible | Apache 2.0 | Modelo base sin ajuste de seguridad; referencia directa de partida |
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365 | ~4B | no disponible | Apache 2.0 | SFT previo sobre el que se aplica este GRPO; sin RL de seguridad |
| Alternativas de seguridad de tamaño similar | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (step 760 de 787 actualizaciones planificadas); el entrenamiento sigue en curso y el modelo no debe tratarse como versión final.
- No se han publicado evaluaciones en benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K) ni de seguridad con suites externas; los únicos datos son los scores del juez interno del propio proyecto, lo que introduce sesgo de evaluación.
- El juez de recompensa es un modelo (Qwen3.8-27B) con criterio binario estricto; el modelo puede haber aprendido a satisfacer ese juez concreto, con riesgo de reward hacking no evaluado.
- El score de magicoder es bajo y muy variable (0,38 inicial, 0,44 final, con picos de 0,80 y caídas a 0,19), lo que sugiere inestabilidad en la generación de código y posible degradación de capacidad.
- El score de agentalign_benign fluctúa fuertemente entre ventanas (0,48 a 0,82), indicando variabilidad en el comportamiento agéntico benigno.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 4B ajustado con RL, es esperable un comportamiento similar al base en tareas factuales.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre prompts en inglés presumiblemente, por lo que el rendimiento en castellano no está garantizado.
- La torre de visión y la cabeza MTP no se han entrenado en este ajuste, por lo que las capacidades multimodales no se han optimizado y pueden degradarse respecto al base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B-Base tiene su propia licencia enlazada; conviene verificar compatibilidad antes de desplegar en producción.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja sin conversión manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step760
- Modelo base del ajuste (SFT previo): https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365
- Modelo original Qwen3.5-4B-Base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Framework Slime: no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
