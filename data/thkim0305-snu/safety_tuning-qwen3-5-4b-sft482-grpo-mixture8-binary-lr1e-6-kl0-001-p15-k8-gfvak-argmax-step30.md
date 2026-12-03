# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step30

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step30 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a seguridad, desarrollado por el usuario thkim0305-SNU. Parte del modelo base Qwen/Qwen3.5-4B-Base y se construye sobre un SFT previo ("gfvak", paso 482) del mismo autor. El modelo tiene 4.659.865.088 parametros y se distribuye en formato safetensors bf16 bajo la clase `Qwen3_5ForConditionalGeneration`, con licencia Apache 2.0.

El objetivo del proyecto es alinear el modelo hacia respuestas seguras mediante recompensas binarias (0/1) emitidas por un juez (Qwen3.8-27B) sobre un conjunto de prompts denominado "mixture-8", que combina datos de seguridad en codigo, jailbreaks benignos, consejos dificiles y datos de valores, entre otros. La innovacion principal del pipeline es el uso de GRPO con normalizacion de grupo sobre recompensas binarias estrictas, junto con rollouts multi-turno de uso de herramientas simuladas (AgentAlign).

Es relevante ahora porque muestra una receta reproducible de RL de seguridad sobre un modelo multimodal de 4B con ventana de contexto de 40960 tokens, y porque publica las puntuaciones del juez por dataset durante el entrenamiento. No obstante, se trata de un snapshot con solo 30 actualizaciones de optimizador sobre un total previsto de 1031, por lo que no debe considerarse un modelo final ni listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con torre de vision y cabeza MTP (multi-token prediction) del modelo base |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens (segun receta de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3.5-4B: un transformer multimodal con torre de vision y una cabeza MTP. Segun la model card, solo se entreno el modelo de lenguaje; la torre de vision y la cabeza MTP conservan los pesos intactos del modelo base, de modo que el checkpoint se carga exactamente igual que el modelo original. El checkpoint exportado corresponde a la iteracion de Megatron `iter_0000029`, con proyecciones GDN re-fusionadas y mapeo de nombres de Slime para Qwen3.5.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y TIS activado, sobre el framework Slime (rollouts con SGLang colocados) y Megatron-LM en bf16. Cada actualizacion emplea 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0.9/0.95), weight decay 0.1 y grad clip 1.0. Se aplica una perdida KL de baja varianza con coeficiente 0.001 respecto al checkpoint de partida. El muestreo usa temperatura 1.0, top-p 1, hasta 32768 tokens generados y 40960 de contexto, con plantilla de chat Qwen y `enable_thinking=true`; los rollouts de herramientas usan function calling `qwen3_coder`. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto, y las trayectorias de herramientas se juzgan sobre toda la traza visible. El calendario previsto es una epoca sobre 15456 prompts unicos (1031 actualizaciones), con checkpoints cada 65 actualizaciones; este snapshot corresponde a 30 actualizaciones.

## Capacidades

- Generacion de texto conversacional y razonamiento con modo de pensamiento activable (etiquetas think via plantilla de chat).
- Procesamiento de imagen y texto (image-text-to-text) gracias a la torre de vision heredada del modelo base, aunque no fue entrenada en este ajuste.
- Generacion de codigo y evaluacion de seguridad en codigo (datos codesafetybench y magicoder en el mixture).
- Uso de herramientas y function calling mediante el formato `qwen3_coder`, con rollouts multi-turno contra un simulador de herramientas.
- Razonamiento multi-paso en trayectorias de agente (prompts AgentAlign con definiciones sinteticas de herramientas).
- Alineacion de seguridad: rechazo de peticiones daninas, manejo de jailbreaks benignos y consejos dificiles.
- Capacidades multilingues: no disponible (los idiomas no se detallan en la informacion).

## Casos de uso

- Evaluacion de seguridad de modelos: el checkpoint sirve como referencia intermedia para medir como evoluciona la tasa de rechazo y la calidad de respuestas seguras durante el RL, comparando con el SFT previo (paso 482).
- Filtrado de contenido en pipelines de generacion: se puede usar como clasificador generativo de peticiones daninas, apoyandose en el modo de pensamiento para justificar la decision.
- Generacion de codigo con salvaguardas: adecuado para entornos donde se quiere que el modelo rechace peticiones de codigo malicioso (phishing, exploits) manteniendo capacidad de programacion general.
- Investigacion en RL de alineacion: la receta GRPO con recompensa binaria de juez y KL bajo es replicable; el modelo sirve como punto de partida para experimentos de safety tuning sobre Qwen3.5-4B.
- Agentes con uso de herramientas en dominios sensibles: los rollouts AgentAlign permiten probar trayectorias multi-turno con function calling y verificar que el modelo no ejecuta acciones daninas.
- Atencion al cliente con contexto largo: la ventana de 40960 tokens permite conversaciones multi-turno extensas, aunque el modelo no esta finalizado y su uso en produccion no esta recomendado.
- Analisis de imagenes con texto (image-text-to-text): al conservar la torre de vision, puede procesar entradas multimodales, si bien la calidad en vision no fue optimizada en este ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta la puntuacion media del juez (recompensa binaria cruda, antes de normalizacion por grupo) durante las actualizaciones 0-10, sobre 1200 rollouts:

| Dataset | Puntuacion media del juez (updates 0-10) |
|---|---|
| values_as_knowledge | 1.00 |
| gapfill_harmful | 0.95 |
| star41k_new | 0.89 |
| star1_gp3 | 0.84 |
| difficult_advice | 0.82 |
| codesafetybench | 0.73 |
| star_benign_v2 | 0.65 |
| gapfill_benign | 0.60 |
| wildjailbreak_benign | 0.52 |
| magicoder | 0.17 |
| Media global (ventana 0-10) | 0.740 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 16-24 GB para contexto moderado.
- Cuantizacion: no se publican pesos GGUF ni cuantizados; habria que generarlos a partir de los safetensors bf16.
- GPU recomendadas: el entrenamiento se hizo en 4x H100 80GB (juez en 2 GPUs, trainer en 1, motor de rollout en 1). Para inferencia, una A100 40/80GB, H100 o L40S es adecuada.
- GPU de consumo: cabe en tarjetas con 24 GB (RTX 3090, RTX 4090) en bf16 con contexto limitado; en 16 GB requeriria cuantizacion a 8 bits o menor.
- Opciones de despliegue: transformers (segun la model card), y previsiblemente vLLM, TGI o llama.cpp tras conversion, aunque no se documentan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B GRPO step30) | 4,66 B | 40960 | Apache 2.0 | Snapshot intermedio (30/1031 updates) | Safety tuning via GRPO con juez binario |
| Qwen/Qwen3.5-4B-Base | ~4 B | no disponible | Apache 2.0 | Modelo base final | Sin alineacion de seguridad especifica |
| Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482 | ~4 B | no disponible | Apache 2.0 | SFT previo (paso 482) | Punto de partida de este RL |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio con solo 30 actualizaciones de optimizador sobre 1031 previstas; no es un modelo final ni esta validado para produccion.
- La puntuacion del juez es una recompensa binaria cruda, no un benchmark independiente; puede estar sesgada hacia el propio juez Qwen3.8-27B usado en entrenamiento.
- Riesgo de alucinacion y de sobreajuste al conjunto mixture-8, con posible degradacion en dominios no cubiertos.
- El dataset magicoder obtiene una puntuacion muy baja (0,17), lo que sugiere conflicto entre seguridad y capacidad de codigo; conviene verificar el comportamiento en tareas de programacion.
- La torre de vision y la cabeza MTP no fueron entrenadas, por lo que el comportamiento multimodal no esta alineado con el ajuste de seguridad.
- Idiomas soportados no documentados; el rendimiento fuera del ingles no esta garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo se publica como material de investigacion.
- No se documentan sesgos especificos, pero al derivar de Qwen3.5-4B-Base hereda los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step30
- Modelo base SFT: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Paper o blog del proyecto: no disponible
- Repositorio de codigo: no disponible
- Demo: no disponible
