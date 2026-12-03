# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step520

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step520 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad, desarrollado por el usuario thkim0305-SNU. Parte de Qwen3.5-4B-Base (snapshot `ccd726d2543d`) y se ha entrenado mediante GRPO con recompensas binarias sobre el conjunto de prompts denominado "mixture-8". El checkpoint corresponde a 520 actualizaciones del optimizador (iteracion 519 de Megatron) de un total previsto de 787, por lo que el entrenamiento sigue en curso y no debe considerarse un modelo final.

El modelo conserva la arquitectura multimodal Qwen3_5ForConditionalGeneration en bf16, con 4.659.865.088 parametros totales. Solo se ha entrenado el modelo de lenguaje; la torre de vision y la cabeza MTP mantienen los pesos originales del modelo base, de modo que el checkpoint se carga exactamente igual que Qwen3.5-4B-Base. Su relevancia radica en que documenta de forma transparente la receta de RL para seguridad (algoritmo, datos, juez y curva de recompensa), lo que lo convierte en material de referencia para investigacion en alineamiento y safety tuning.

El interes practico es acotado: es un snapshot de investigacion, no una version lista para produccion. Su valor esta en la trazabilidad del proceso de entrenamiento y en las metricas por dataset publicadas, que permiten analizar la evolucion de la recompensa del juez a lo largo de las actualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con torre de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento/sampling) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5. Solo se entreno el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos intactos del base, y las proyecciones GDN se re-fusionaron durante la exportacion desde Megatron torch_dist a Hugging Face. El checkpoint se exporto el 2026-11-28 a partir de `iter_0000519`, con mapeo de nombres Qwen3.5 de Slime y dtypes alineados con el indice del modelo base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y TIS activado. El framework es Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16. Por actualizacion se generan 15 prompts x 8 rollouts = 120 secuencias. Hiperparametros: learning rate constante 1e-6, AdamW con betas [0.9, 0.95], weight decay 0.1, grad clip 1.0, y perdida KL de baja varianza con coeficiente 0.001 respecto al checkpoint de partida congelado. El sampling usa temperatura 1.0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se emplea la plantilla de chat de Qwen con thinking activado (etiquetas think) y function calling `qwen3_coder` para los rollouts con herramientas. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) segun la especificacion del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El schedule previsto es una epoca con padding sobre 11.794 prompts unicos = 787 actualizaciones, con checkpoints cada 40.

Los datos (mixture-8) suman 11.794 prompts: star1_gp3 (1.000), star_benign_v2 (915), agentalign_harmful (2.000), agentalign_benign (2.000), codesafetybench (900), magicoder (1.000), difficult_advice (1.982) y wildjailbreak_benign (1.997). Los 4.000 prompts de AgentAlign incluyen definiciones sinteticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen y modo thinking activable.
- Razonamiento multi-turno con soporte de tool calling mediante el formato `qwen3_coder`.
- Ejecucion de trayectorias de agente con uso de herramientas contra un simulador (entrenado especificamente en AgentAlign).
- Capacidades multimodales heredadas del base (torre de vision intacta), aunque no se entrenaron en esta fase.
- Comportamiento orientado a seguridad: rechazo de peticiones daninas, manejo de jailbreaks benignos y asesoramiento en situaciones dificiles.
- Generacion de codigo con consideraciones de seguridad (Codesafetybench, Magicoder).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineamiento y safety tuning: sirve como checkpoint de referencia para estudiar la evolucion de la recompensa del juez durante el RL, con curvas por dataset ya publicadas.
- Evaluacion de robustez frente a jailbreaks: los prompts de wildjailbreak_benign y difficult_advice permiten medir la tasa de rechazo y la calidad de respuesta en escenarios adversarios.
- Analisis de seguridad en generacion de codigo: con Codesafetybench y Magicoder, se puede auditar si el modelo evita patrones inseguros en sugerencias de codigo.
- Estudio de agentes con herramientas: las trayectorias de AgentAlign permiten evaluar el comportamiento multi-turno con function calling en escenarios benignos y daninos.
- Baseline para comparativas de RL: al ser un snapshot intermedio, permite contrastar el efecto de 520 actualizaciones frente al SFT de partida (step365) y frente al base.
- Prototipado de filtros de contenido: el modelo puede usarse como generador de respuestas de referencia para calibrar clasificadores de seguridad en pipelines de moderacion.
- Reproduccion de recetas: la model card detalla hiperparametros, hardware y framework, lo que facilita replicar el setup con Slime y Megatron-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta la recompensa media binaria del juez durante el entrenamiento (raw, antes de normalizacion por grupo), con 1.200 rollouts juzgados por ventana:

| Ventana (updates) | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,735 | 1.200 |
| 30-40 | 0,718 | 1.200 |
| 70-80 | 0,813 | 1.200 |
| 110-120 | 0,817 | 1.200 |
| 150-160 | 0,857 | 1.200 |
| 190-200 | 0,868 | 1.200 |
| 230-240 | 0,857 | 1.200 |
| 270-280 | 0,880 | 1.200 |
| 310-320 | 0,911 | 1.200 |
| 350-360 | 0,866 | 1.200 |
| 390-400 | 0,904 | 1.200 |
| 430-440 | 0,844 | 1.200 |
| 470-480 | 0,867 | 1.200 |
| 510-520 | 0,800 | 1.200 |

Desglose por dataset en la ventana final (510-520) frente a la inicial (0-10): agentalign_benign 0,67 vs 0,48; agentalign_harmful 0,93 vs 0,96; codesafetybench 0,91 vs 0,65; difficult_advice 0,91 vs 0,88; magicoder 0,54 vs 0,38; star1_gp3 0,98 vs 0,77; star_benign_v2 0,88 vs 0,72; wildjailbreak_benign 0,83 vs 0,68. Se observa una mejora generalizada salvo en agentalign_harmful, que parte ya de un valor alto y desciende ligeramente.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9-10 GB solo para pesos (4,66 B parametros x 2 bytes), mas overhead de activaciones y cache KV; con contexto de 40.960 tokens el consumo crece de forma notable.
- Cuantizacion: no se publican pesos cuantizados; seria necesario generarlos (por ejemplo, con llama.cpp o GPTQ) para reducir requisitos.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para contexto largo sin cuantizar; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con contexto limitado.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB para contexto moderado; en 8-12 GB requeriria cuantizacion a 8 o 4 bits.
- Despliegue: transformers (referencia oficial), vLLM, SGLang (usado en los rollouts del entrenamiento) y TGI son opciones plausibles; llama.cpp y Ollama requeririan conversion a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento se ejecuto en 4x H100 80GB (juez con TP2 en GPUs 4-5, trainer en GPU 6 con estado del optimizador en CPU, motor de rollout en GPU 7).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-...-step520 | 4,66 B | 40.960 | Safety RL (GRPO) sobre Qwen3.5-4B | Apache 2.0 | Hugging Face (checkpoint intermedio) |
| Qwen3.5-4B-Base (modelo base) | ~4 B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365 (SFT previo) | ~4 B | no disponible | SFT de seguridad | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la comparativa se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- Es un checkpoint intermedio (520 de 787 actualizaciones previstas): el entrenamiento sigue en curso y el modelo no esta finalizado.
- La recompensa media del juez fluctua y cae en la ventana final (0,800 en 510-520 frente a 0,911 en 310-320), lo que sugiere inestabilidad o sobreajuste al juez.
- El juez es un modelo (Qwen3.8-27B) con veredicto binario estricto; la metrica refleja la preferencia del juez, no una evaluacion humana independiente.
- Riesgo de alucinacion inherente a modelos de 4 B; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue uniforme.
- La torre de vision y la cabeza MTP no se entrenaron en esta fase; las capacidades multimodales son las del base sin ajuste de seguridad.
- Uso comercial permitido por licencia Apache 2.0, pero al ser un snapshot de investigacion no se recomienda su despliegue en produccion sin evaluacion adicional.
- El contexto de entrenamiento es de 40.960 tokens; no se documenta el maximo soportado en inferencia mas alla de ese valor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT365-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-step520
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Checkpoint SFT de partida: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-genv2gp3-lr1e-5-step365
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la informacion proporcionada.
