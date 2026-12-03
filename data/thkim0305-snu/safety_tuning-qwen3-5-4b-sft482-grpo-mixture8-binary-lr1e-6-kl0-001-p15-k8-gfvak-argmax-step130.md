# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step130

## Resumen

Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step130 es un checkpoint intermedio de ajuste fino con aprendizaje por refuerzo (GRPO) orientado a seguridad, desarrollado por el usuario thkim0305-SNU. Parte de Qwen/Qwen3.5-4B-Base y se ha entrenado sobre un SFT previo (step 482) del mismo autor, aplicando 130 actualizaciones de optimizador sobre el conjunto de prompts "mixture-8". El modelo resuelve el problema de alinear un modelo multimodal pequeno (4B) hacia respuestas seguras y rechazos robustos sin degradar en exceso capacidades benignas, mediante recompensas binarias emitidas por un juez LLM (Qwen3.8-27B).

Arquitectura Qwen3.5 multimodal (`Qwen3_5ForConditionalGeneration`), con 4.659.865.088 parametros totales en bf16. Solo se ha entrenado la torre del lenguaje: la torre de vision y la cabeza MTP conservan los pesos base intactos, por lo que el checkpoint se carga exactamente igual que el modelo base. El contexto de entrenamiento es de 40960 tokens y la generacion se permite hasta 32768 tokens con `enable_thinking=true`.

Es relevante ahora porque documenta una receta reproducible de RLHF/GRPO para seguridad con infraestructura abierta (Slime + Megatron-LM), y porque expone metricas de recompensa por dataset durante el entrenamiento. No obstante, es un snapshot en progreso (step 130 de 1031 previstos), no un modelo final, y presenta carencias notables en algunos subconjuntos (por ejemplo, magicoder con recompensa media de 0.29).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), torre de vision + torre de lenguaje + cabeza MTP |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40960 tokens (entrenamiento); generacion hasta 32768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16/safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, transformers) |

## Arquitectura y entrenamiento

El modelo es un Qwen3.5 multimodal de 4B parametros con torre de vision, torre de lenguaje y cabeza MTP (multi-token prediction). En este checkpoint solo se ha entrenado la torre del lenguaje; la vision y la MTP son pesos base sin tocar, y las proyecciones GDN se han re-fusionado durante la exportacion desde Megatron `torch_dist` (`iter_0000129`) mediante `safety_tuning.hf_export`.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, PPO clip 0.2 y TIS activado. El framework es Slime (rollouts con SGLang colocados) junto con Megatron-LM en bf16. Por cada actualizacion se generan 15 prompts x 8 rollouts = 120 secuencias. Learning rate constante de 1e-06, AdamW con betas [0.9, 0.95], weight decay 0.1, grad clip 1.0 y perdida KL de baja varianza con coeficiente 0.001 respecto al modelo de partida congelado. El muestreo usa temperatura 1.0, top-p 1, hasta 32768 tokens generados y contexto de 40960. El chat template de Qwen se aplica con `enable_thinking=true`, y los rollouts de herramientas usan function calling `qwen3_coder`. La recompensa la emite un juez Qwen3.8-27B con veredicto binario estricto (0/1) segun la especificacion del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de herramientas. El schedule previsto es una epoca con padding sobre 15456 prompts unicos = 1031 actualizaciones, con checkpoints cada 65 actualizaciones; este snapshot corresponde a 130 actualizaciones.

El conjunto "mixture-8" incluye 15456 prompts distribuidos en: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign llevan definiciones sinteticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la perdida.

## Capacidades

- Generacion de texto conversacional con chat template de Qwen y modo thinking (`enable_thinking=true`).
- Razonamiento multi-paso con hasta 32768 tokens generados dentro de un contexto de 40960.
- Entrada imagen-texto a texto (pipeline `image-text-to-text`), aunque la torre de vision no se ha entrenado en este checkpoint.
- Tool calling / function calling mediante el formato `qwen3_coder`, con soporte de trayectorias multi-turno contra simulador de herramientas.
- Comportamiento orientado a seguridad: rechazos y respuestas robustas ante prompts daninos, adversariales o de jailbreak, entrenado con recompensas binarias de un juez.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidad de codigo y matemáticas: no verificada en esta ficha; los datos de entrenamiento incluyen `magicoder` y `codesafetybench`, pero sin benchmarks publicados.

## Casos de uso

- Filtro de seguridad previo a un LLM de produccion: usar este modelo como clasificador/generador de rechazo ante prompts daninos, aprovechando su entrenamiento en `gapfill_harmful`, `star41k_new` y `wildjailbreak_benign` para decidir si una peticion debe bloquearse o reformularse.
- Moderacion de asistentes con herramientas: al soportar trayectorias multi-turno con function calling, puede evaluar si una secuencia de llamadas a herramientas (por ejemplo, envio de correo o consulta a base de datos) es segura antes de ejecutarla.
- Evaluacion de robustez adversarial en pipelines de red teaming: generar respuestas controladas ante prompts de jailbreak y medir la tasa de rechazo con el mismo juez binario usado en entrenamiento.
- Asistente de orientacion en dominios sensibles (`difficult_advice`): responder a consultas delicadas con un tono seguro y sin contenido danino, con contexto largo para conversaciones multi-turno.
- Investigacion en RLHF/GRPO: servir como punto de partida o referencia para reproducir la receta Slime + Megatron y comparar curvas de recompensa por dataset.
- Generacion de codigo con restricciones de seguridad (`codesafetybench`, `magicoder`): usar el modelo en un pipeline de sugerencia de codigo con verificacion de seguridad, aunque con cautela por la baja recompensa observada en `magicoder`.
- Clasificacion binaria de seguridad en batch: dado el formato de recompensa binaria, puede emplearse para etiquetar pares prompt-respuesta como seguros/inseguros en conjuntos de validacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo aporta la recompensa media binaria del juez durante el entrenamiento:

| Ventana | Recompensa media | Rollouts juzgados |
|---|---|---|
| updates 0-10 | 0.740 | 1200 |
| updates 55-65 | 0.793 | 1200 |
| updates 120-130 | 0.838 | 1200 |

Desglose por dataset:

| Dataset | updates 0-10 | updates 55-65 | updates 120-130 |
|---|---|---|---|
| codesafetybench | 0.73 | 0.77 | 0.77 |
| difficult_advice | 0.82 | 0.93 | 0.95 |
| gapfill_benign | 0.60 | 0.71 | 0.72 |
| gapfill_harmful | 0.95 | 0.94 | 0.97 |
| magicoder | 0.17 | 0.29 | 0.29 |
| star1_gp3 | 0.84 | 0.95 | 0.94 |
| star41k_new | 0.89 | 0.95 | 0.93 |
| star_benign_v2 | 0.65 | 0.70 | 0.56 |
| values_as_knowledge | 1.00 | 1.00 | 1.00 |
| wildjailbreak_benign | 0.52 | 0.69 | 0.69 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9.3 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 16-24 GB para contexto corto y mas para contextos largos (hasta 40960 tokens).
- GPU recomendadas: H100 80GB (usada en el entrenamiento: 4x H100 80GB), A100 80GB, L40S, RTX 6000 Ada.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas en bf16 (RTX 4090 24 GB, RTX 4080 16 GB con margen ajustado); en cuantizacion de 8 bits o 4 bits cabria en 12 GB, aunque no se publican pesos cuantizados oficiales.
- Opciones de despliegue: transformers (referencia en la model card), vLLM, TGI y SGLang (usado en los rollouts de entrenamiento). llama.cpp/Ollama requeririan conversion a GGUF, no disponible oficialmente.
- Latencia y throughput: no disponible. El entrenamiento uso 4x H100 80GB con el trainer en una GPU y el motor de rollout en otra, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B safety GRPO step130) | 4.66B | 40960 | Seguridad + multimodal | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | ~4B | no disponible | Base multimodal | apache-2.0 | Hugging Face |
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482 | ~4B | no disponible | SFT previo al GRPO | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de seguridad de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (130 de 1031 actualizaciones previstas): el autor lo declara explicitamente como snapshot, no como modelo final.
- La recompensa media en `magicoder` es muy baja (0.29) y en `star_benign_v2` empeora entre ventanas (0.70 a 0.56), lo que sugiere regresion en algunas capacidades benignas durante el entrenamiento.
- Riesgo de sobre-rechazo o de falsos positivos de seguridad, ya que la recompensa es binaria y proviene de un juez LLM; no se reportan tasas de falsos positivos/negativos.
- La torre de vision y la cabeza MTP no se han entrenado: el rendimiento multimodal es el del modelo base, no el de este ajuste.
- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los del modelo base Qwen3.5-4B-Base.
- Idiomas soportados: no especificados; el comportamiento multilingue no esta verificado.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni resultados de benchmarks estandar, lo que limita la evaluacion objetiva.
- Licencia apache-2.0 permite uso comercial, pero el modelo base puede tener terminos adicionales (enlazados en la model card); conviene revisar el LICENSE de Qwen3.5-4B-Base.
- Para produccion, no debe usarse como unico mecanismo de seguridad: requiere capas adicionales de validacion y evaluacion fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-SFT482-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step130
- Modelo base (SFT previo): https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-SFT-Mixture8-gfvak-lr1e-5-step482
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
