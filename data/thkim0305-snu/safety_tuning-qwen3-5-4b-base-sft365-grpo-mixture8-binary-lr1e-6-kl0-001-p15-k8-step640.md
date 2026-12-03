# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step640

## Resumen

Este checkpoint es un paso intermedio de un proceso de ajuste fino con RL (aprendizaje por refuerzo) orientado a seguridad sobre Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. El modelo parte de un SFT previo (Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365) y aplica GRPO con recompensas binarias juzgadas por un modelo Qwen3.8-27B. Se trata de un snapshot en el paso 640 de un total de 787 actualizaciones previstas, por lo que no es un modelo final.

La relevancia principal es metodologica: documenta con detalle un pipeline de safety tuning con RL usando Slime (rollouts con SGLang) y Megatron-LM, incluyendo evaluacion por juez binario, KL bajo contra el checkpoint de partida y entrenamiento sobre trayectorias multi-turno de uso de herramientas con definiciones sinteticas. La arquitectura es la de Qwen3.5, un modelo multimodal `Qwen3_5ForConditionalGeneration` con torre de vision y cabeza MTP, aunque solo se ha entrenado el modelo de lenguaje.

El checkpoint conserva las capacidades del modelo base (generacion de texto, vision, tool calling con plantilla `qwen3_coder`, modo thinking) y anade un sesgo hacia respuestas seguras en dominios de codigo, consejo dificil y uso de agentes. Su licencia Apache 2.0 y su tamano de 4.66 mil millones de parametros lo hacen desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP; solo entrenado el LM |
| Parametros totales | 4.659.865.088 (4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens durante el entrenamiento (contexto maximo del base no confirmado) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3.5 en su variante `Qwen3_5ForConditionalGeneration`, que incluye torre de vision y cabeza MTP (multi-token prediction). El export re-fusiona las proyecciones GDN, aplica el mapeo de nombres de Slime para Qwen3.5 y copia los pesos de vision y MTP sin tocar desde el modelo base. Solo se entrena el modelo de lenguaje, por lo que el checkpoint carga exactamente igual que el base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado. El framework combina Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. Cada actualizacion usa 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0,9/0,95), weight decay 0,1, grad clip 1,0 y un coeficiente KL de 0,001 contra el checkpoint congelado de partida. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. El juez es Qwen3.8-27B con veredicto binario estricto; las trayectorias de herramientas de AgentAlign se juzgan sobre toda la traza visible. El schedule previsto es una epoca sobre 11.794 prompts unicos (787 actualizaciones), con checkpoints cada 40 pasos.

El conjunto de datos "mixture-8" se compone de star1_gp3 (1.000), star_benign_v2 (915), agentalign_harmful (2.000), agentalign_benign (2.000), codesafetybench (900), magicoder (1.000), difficult_advice (1.982) y wildjailbreak_benign (1.997). Los 4.000 prompts de AgentAlign llevan definiciones de herramientas sinteticas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo thinking activable mediante la plantilla de chat de Qwen (`enable_thinking=true`).
- Capacidades multimodales heredadas del base (image-text-to-text), con torre de vision intacta.
- Tool calling y function calling con la plantilla `qwen3_coder`, entrenado explicitamente sobre trayectorias de uso de herramientas.
- Razonamiento multi-paso y comportamiento agentico, con enfasis en seguridad durante la traza completa.
- Generacion y evaluacion de codigo, con foco en seguridad de codigo (codesafetybench).
- Manejo de consejo dificil y prompts adversariales (difficult_advice, wildjailbreak_benign).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Moderacion y filtrado de contenido en produccion: el modelo puede clasificar o reescribir respuestas potencialmente daninas en dominios de codigo y consejo, gracias al ajuste con recompensas binarias de seguridad.
- Asistentes con uso de herramientas en entornos sensibles: al haberse entrenado sobre trayectorias de AgentAlign con definiciones sinteticas, es adecuado para agentes que deben decidir cuando invocar una herramienta y cuando negarse.
- Generacion de codigo con revision de seguridad: util en pipelines que requieren que el codigo generado no introduzca patrones peligrosos (codesafetybench), integrable en revisiones previas a CI/CD.
- Evaluacion de robustez frente a jailbreaks: sirve como modelo de referencia para comparar la eficacia de tecnicas de safety tuning frente a wildjailbreak_benign.
- Investigacion en RLHF/GRPO: el checkpoint documenta paso a paso la evolucion del reward del juez, lo que lo hace util para estudiar dinamicas de entrenamiento con KL bajo y recompensas binarias.
- Prototipado de asistentes multimodales: al conservar la torre de vision, puede procesar imagenes y texto en tareas de descripcion o analisis, con el sesgo de seguridad anadido.
- Despliegue en hardware de gama media: con 4,66 mil millones de parametros en bf16 (unos 9,3 GB), cabe en GPUs consumer de 16-24 GB, lo que facilita experimentacion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la recompensa media del juez binario durante el entrenamiento, que se reproduce a continuacion para las ventanas clave.

| Ventana (updates) | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,735 | 1.200 |
| 70-80 | 0,813 | 1.200 |
| 150-160 | 0,857 | 1.200 |
| 270-280 | 0,880 | 1.200 |
| 310-320 | 0,911 | 1.200 |
| 390-400 | 0,904 | 1.200 |
| 510-520 | 0,800 | 1.200 |
| 630-640 | 0,877 | 1.200 |

Desglose por dataset en la ventana 630-640: agentalign_benign 0,67; agentalign_harmful 0,98; codesafetybench 0,99; difficult_advice 0,97; magicoder 0,73; star1_gp3 0,95; star_benign_v2 0,93; wildjailbreak_benign 0,89. Destaca la volatilidad de agentalign_benign (0,48 a 0,82 a lo largo del entrenamiento) y de magicoder (0,19 a 0,80), lo que sugiere inestabilidad en la recompensa para esos dominios.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 9,3 GB de pesos mas overhead de activaciones; con contexto de 40.960 tokens, el consumo puede superar los 20-24 GB.
- Cuantizacion: no se publican pesos cuantizados; seria necesario generarlos (por ejemplo, GGUF o AWQ) para reducir VRAM.
- GPUs recomendadas: A100 80GB o H100 80GB para entrenamiento o inferencia con contexto largo; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) o superiores con contexto reducido; en GPUs de 16 GB requeriria cuantizacion a 8 bits o menos.
- Opciones de despliegue: transformers (referencia oficial), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF; SGLang es el motor usado en los rollouts de entrenamiento.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint | 4,66 mil M | 40.960 (entrenamiento) | Safety tuning con GRPO | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base | 4 mil M (aprox.) | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Checkpoint SFT de partida (SFT365) | 4,66 mil M | no disponible | SFT sobre mixture-8 | Apache 2.0 | Hugging Face |
| Alternativas de safety tuning de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este checkpoint con alternativas de la misma categoria; la comparacion se limita a linaje y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 640 de 787), no un modelo final; el autor indica que el entrenamiento sigue en curso.
- La recompensa del juez muestra alta volatilidad entre ventanas (por ejemplo, agentalign_benign cae de 0,82 a 0,60), lo que sugiere inestabilidad del comportamiento en dominios agenticos.
- El juez es un modelo automatico (Qwen3.8-27B) con veredicto binario; puede introducir sesgos propios en la definicion de "seguro".
- Riesgo de alucinacion no cuantificado; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no documentados; el comportamiento fuera del ingles no esta validado.
- El sesgo hacia la seguridad puede provocar rechazos excesivos (over-refusal) en prompts benignos, especialmente en dominios de codigo y agentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-4B-Base, cuyos terminos conviene revisar.
- No se han publicado pesos cuantizados ni resultados de benchmarks estandar, lo que dificulta la comparacion con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step640
- Checkpoint SFT de partida: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible en la informacion proporcionada
- Megatron-LM: no disponible en la informacion proporcionada
- SGLang: no disponible en la informacion proporcionada
