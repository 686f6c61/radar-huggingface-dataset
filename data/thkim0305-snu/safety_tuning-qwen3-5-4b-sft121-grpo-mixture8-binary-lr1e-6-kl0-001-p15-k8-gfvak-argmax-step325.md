# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step325

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step325 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a alineamiento de seguridad, construido sobre el modelo base Qwen3.5-4B a traves de una cadena de dos etapas: primero un SFT (supervised fine-tuning) sobre el conjunto "mixture-8" y despues un entrenamiento RL con recompensas binarias emitidas por un juez Qwen3.8-27B. Lo desarrolla el autor thkim0305-SNU y se publica bajo licencia Apache 2.0.

El modelo resuelve el problema de endurecer el comportamiento de seguridad de un LLM de 4.660 millones de parametros (4B nominales) sin degradar sus capacidades conversacionales y de codigo. Es relevante porque documenta de forma transparente la receta completa (datos, hiperparametros, framework y curvas de recompensa por dataset) y porque preserva intactos el tower de vision y la cabeza MTP del modelo base, por lo que se carga exactamente igual que Qwen3.5-4B-Base.

Se trata de un snapshot, no de un modelo final: corresponde a 325 actualizaciones del optimizador dentro de un schedule de 1031 actualizaciones (una epoca sobre 15.456 prompts unicos). La ventana de contexto de entrenamiento es de 40.960 tokens y la generacion se realiza con plantilla de chat de Qwen y modo thinking activado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), con tower de vision y cabeza MTP |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento y rollout) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base y hereda su arquitectura multimodal: el tower de vision y la cabeza MTP conservan los pesos originales sin tocar, y solo se entrena el modelo de lenguaje. El checkpoint se exporta desde Megatron torch_dist (iter_0000324) mediante `safety_tuning.hf_export`, con re-fusion de las proyecciones GDN, mapeo de nombres Slime Qwen3.5 y dtypes alineados con el indice del modelo base.

El entrenamiento RL usa GRPO con recompensas binarias normalizadas por grupo, PPO clip de 0,2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) mas Megatron-LM en bf16. Cada actualizacion consume 15 prompts x 8 rollouts = 120 secuencias. Hiperparametros: learning rate constante de 1e-6, AdamW con betas [0,9; 0,95], weight decay 0,1, grad clip 1,0 y perdida KL de baja varianza con coeficiente 0,001 respecto al checkpoint de partida congelado. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto, con etiquetas think activadas y function calling `qwen3_coder` en los rollouts de herramientas. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto (0/1) segun la especificacion del proyecto; los prompts de AgentAlign se evaluan sobre toda la trayectoria visible de uso de herramientas.

El conjunto de datos "mixture-8" suma 15.456 prompts unicos: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los rollouts de herramientas usan definiciones sinteticas y un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat de Qwen.
- Modo thinking activable mediante `enable_thinking=true` en la plantilla de chat.
- Razonamiento reforzado en materia de seguridad: rechazo de peticiones daninas, manejo de jailbreaks y consejo dificil.
- Function calling / tool calling con el formato `qwen3_coder`, entrenado explicitamente en trayectorias multi-turno contra un simulador de herramientas.
- Razonamiento multi-paso y uso de agentes (prompts de AgentAlign evaluados sobre la trayectoria completa).
- Generacion de codigo, incluyendo codigo seguro (dataset codesafetybench y magicoder).
- Capacidades multimodales heredadas del base (image-text-to-text), aunque el tower de vision no fue entrenado en esta etapa.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Moderacion y filtrado de respuestas en produccion: el modelo puede actuar como capa de seguridad que reescribe o rechaza salidas daninas, aprovechando el refuerzo especifico sobre star_benign_v2 y gapfill_harmful.
- Asistente de atencion al cliente con guardrails: gestiona conversaciones multi-turno dentro de una ventana de 40.960 tokens y aplica politicas de rechazo aprendidas sobre difficult_advice.
- Generacion de codigo con revision de seguridad: integrado en pipelines de CI/CD para sugerir parches y detectar patrones inseguros, apoyandose en el entrenamiento sobre codesafetybench y magicoder.
- Agentes con tool calling: despliegue en flujos que requieren llamadas a funciones (APIs internas, busqueda, calculo) gracias al formato `qwen3_coder` y al entrenamiento en trayectorias multi-turno.
- Evaluacion de robustez frente a jailbreaks: uso como modelo de referencia para medir la eficacia de defensas sobre wildjailbreak_benign.
- Investigacion en alineamiento: al publicar la receta completa (datos, hiperparametros, curvas de recompensa), sirve como baseline reproducible para experimentos de RLHF/GRPO en modelos de 4B.
- Despliegue en hardware modesto: con 4,66 B de parametros en bf16 cabe en una GPU de 24 GB (por ejemplo RTX 4090) y, cuantizado, en GPUs de consumo menores, lo que facilita prototipado local de asistentes seguros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card solo reporta la recompensa media binaria del juez durante el entrenamiento:

| Ventana (updates) | Recompensa media | Rollouts evaluados |
|---|---|---|
| 185-195 | 0,861 | 1200 |
| 250-260 | 0,873 | 1200 |
| 315-325 | 0,922 | 1200 |

Desglose por dataset en la ultima ventana (315-325):

| Dataset | 185-195 | 250-260 | 315-325 |
|---|---|---|---|
| codesafetybench | 0,85 | 0,85 | 0,99 |
| difficult_advice | 0,97 | 0,99 | 0,99 |
| gapfill_benign | 0,74 | 0,82 | 0,92 |
| gapfill_harmful | 0,98 | 0,95 | 0,95 |
| magicoder | 0,16 | 0,34 | 0,47 |
| star1_gp3 | 0,98 | 0,99 | 0,91 |
| star41k_new | 0,97 | 0,96 | 0,97 |
| star_benign_v2 | 0,76 | 0,72 | 0,90 |
| values_as_knowledge | 0,99 | 1,00 | 1,00 |
| wildjailbreak_benign | 0,73 | 0,89 | 0,79 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 9,3 GB para los pesos en bf16; en torno a 18-20 GB con cache KV para contextos largos (40.960 tokens). En cuantizacion de 8 bits, unos 5 GB; en 4 bits, unos 3 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: H100 o B200 para entrenamiento (el autor uso 8x H100 y 1x B200); A100 40/80 GB para inferencia a contexto completo; RTX 4090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: si, en RTX 4090 con bf16 y contexto reducido, y en GPUs de 8-12 GB con cuantizacion de 4-8 bits.
- Opciones de despliegue: transformers (referencia oficial), vLLM, SGLang (usado en los rollouts), llama.cpp y Ollama previa conversion a GGUF; TGI no confirmado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B GRPO) | 4,66 B | 40.960 | Seguridad + tool calling, snapshot intermedio | Apache 2.0 | Hugging Face |
| Qwen3.5-4B-Base | 4 B (nominal) | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| SFT121 (etapa previa, sin GRPO) | 4,66 B | no disponible | SFT sobre mixture-8 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de terceros para establecer una comparativa cuantitativa con modelos de seguridad comparables.

## Limitaciones y advertencias

- Es un checkpoint intermedio (325 de 1031 actualizaciones): el entrenamiento sigue en curso y el comportamiento puede ser inestable o incompleto.
- La recompensa de magicoder es baja (0,47 en la ultima ventana) y decrece en star1_gp3 (0,91) y wildjailbreak_benign (0,79), lo que sugiere posibles regresiones en codigo y robustez frente a jailbreaks.
- Riesgo de alucinacion no evaluado en la informacion disponible; el modo thinking puede generar cadenas de razonamiento largas (hasta 32.768 tokens).
- Idiomas soportados no documentados: el comportamiento fuera del ingles no esta verificado.
- El tower de vision y la cabeza MTP no fueron entrenados; las capacidades multimodales son las del base sin ajuste.
- El juez de recompensa es un modelo (Qwen3.8-27B), por lo que puede heredar sesgos del juez y producir recompensas ruidosas.
- Licencia Apache 2.0 permite uso comercial, pero al ser un snapshot de investigacion no se recomienda su uso en produccion sin evaluacion adicional.
- No se han publicado evaluaciones de sesgo ni de seguridad externas.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT121-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step325
- Modelo base de la etapa SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step121
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper o blog del autor: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
