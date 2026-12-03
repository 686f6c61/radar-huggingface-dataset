# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step585

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 es un checkpoint intermedio de un proceso de ajuste fino por refuerzo (RL) orientado a seguridad sobre Qwen/Qwen3.5-4B-Base, desarrollado por el usuario thkim0305-SNU. No es un modelo final: se trata de una instantánea del entrenamiento tras 585 actualizaciones del optimizador (iteración 584 de Megatron), con el entrenamiento todavía en curso. El objetivo del proyecto es mejorar el comportamiento del modelo base en escenarios de seguridad (rechazo de peticiones dañinas, respuestas útiles ante peticiones benignas y uso seguro de herramientas en trayectorias multi-turno).

El modelo conserva la arquitectura multimodal del base Qwen3.5: pesos bf16 en formato `Qwen3_5ForConditionalGeneration`, con la torre de visión y la cabeza MTP intactas (solo se entrenó el modelo de lenguaje). Cuenta con 4.659.865.088 parámetros totales y un repositorio de 9,3 GB. El entrenamiento se realizó con GRPO (recompensas binarias normalizadas por grupo), PPO clip 0,2 y TIS activado, usando Slime con rollouts de SGLang y Megatron-LM en bf16 sobre una NVIDIA B200, con un juez Qwen3.8-27B en modo argmax.

Su relevancia es doble: por un lado, documenta de forma transparente una receta de RL para seguridad con datos de recompensa por update; por otro, sirve como referencia práctica para quien quiera reproducir o continuar un pipeline de safety tuning sobre modelos Qwen3.5 de 4B. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (`Qwen3_5ForConditionalGeneration`), torre de visión y cabeza MTP del base sin entrenar |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens (contexto de entrenamiento); contexto nativo del base no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base (snapshot `1001bb4d826a`) y mantiene su arquitectura multimodal completa: el export copia los pesos de visión y de la cabeza MTP sin modificar, y solo el modelo de lenguaje fue objeto de entrenamiento. El checkpoint se exportó desde Megatron `torch_dist` (`iter_0000584`) mediante `safety_tuning.hf_export`, con las proyecciones GDN re-fusionadas y el mapeo de nombres de Slime Qwen3.5, igualando los dtypes al índice del base.

El entrenamiento usa GRPO con recompensas binarias (0/1) normalizadas por grupo, PPO clip 0,2 y TIS activado, sobre 15 prompts por update y 8 rollouts por prompt (120 secuencias por actualización). La tasa de aprendizaje es constante a 1e-6 con AdamW (betas 0,9/0,95), weight decay 0,1 y grad clip 1,0; se aplica una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo congelado de partida. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y contexto de 40.960. Se emplea la plantilla de chat de Qwen con `enable_thinking=true`; los rollouts con herramientas usan el function calling `qwen3_coder`. El reward proviene de un juez Qwen3.8-27B con veredicto binario estricto y, en el caso de los prompts de AgentAlign, se evalúa la trayectoria completa de uso de herramientas. El schedule cubre una época con padding sobre 15.456 prompts únicos (1.031 updates), con checkpoints cada 65 updates.

El conjunto de datos "mixture-8" incluye star1_gp3 (1.000), star_benign_v2 (915), codesafetybench (900), magicoder (1.000), difficult_advice (1.982), wildjailbreak_benign (1.997), star41k_new (2.409), gapfill_harmful (2.432), gapfill_benign (1.621) y values_as_knowledge (1.200). Los prompts de AgentAlign (indicados como 0 en la tabla) llevan definiciones sintéticas de herramientas y se despliegan como trayectorias multi-turno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen y modo de razonamiento activable mediante `enable_thinking=true`.
- Razonamiento multi-turno y capacidad de seguir instrucciones en contextos largos (hasta 40.960 tokens en entrenamiento).
- Uso de herramientas y function calling: los rollouts emplean el formato `qwen3_coder`, lo que indica soporte de tool calling estructurado.
- Trayectorias de agente multi-paso: los prompts de AgentAlign se resuelven como secuencias de llamadas a herramientas contra un simulador.
- Capacidades multimodales heredadas del base: la torre de visión se conserva intacta, por lo que el checkpoint mantiene la entrada image-text-to-text del modelo original.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas y respuestas útiles ante peticiones benignas, entrenado con recompensas binarias de un juez.
- Capacidades multilingües: no disponibles en la información proporcionada (el modelo base Qwen3.5 es multilingüe, pero no se documenta en esta ficha).

## Casos de uso

- Evaluación de recetas de safety RL: el checkpoint permite reproducir y comparar curvas de recompensa por update frente a otros checkpoints del mismo run, útil para investigadores que estudian la dinámica de GRPO en tareas de seguridad.
- Filtrado y moderación de contenido en pipelines: el modelo puede clasificar o reescribir respuestas ante peticiones sensibles, aprovechando su entrenamiento con gapfill_harmful y gapfill_benign para distinguir peticiones dañinas de benignas.
- Asistentes con uso de herramientas en entornos controlados: gracias al soporte de function calling `qwen3_coder` y a las trayectorias multi-turno, puede integrarse en agentes que consultan APIs simuladas o reales con validación posterior.
- Investigación en alineación y valores: el dataset values_as_knowledge (con puntuaciones cercanas a 1,00 en las ventanas finales) lo hace adecuado para estudiar cómo un modelo de 4B internaliza juicios de valor explícitos.
- Generación de código con restricciones de seguridad: el modelo mantiene capacidad de generación de código (dataset magicoder y codesafetybench) y puede usarse en entornos donde se requiere que las sugerencias no incluyan patrones inseguros.
- Prototipado de sistemas multimodales de bajo coste: al conservar la torre de visión del base, puede emplearse para tareas image-text-to-text en fase de experimentación, con la advertencia de que solo el LM fue entrenado.
- Base para continuación de entrenamiento: al ser un checkpoint intermedio con receta documentada, sirve como punto de partida para extender el RL con nuevos conjuntos de prompts o distintos jueces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card proporciona la evolución de la recompensa media del juez (binaria, antes de normalización por grupo) durante el entrenamiento:

| Ventana de updates | Recompensa media | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,469 | 1.200 |
| 55-65 | 0,582 | 1.200 |
| 120-130 | 0,712 | 1.200 |
| 185-195 | 0,730 | 1.200 |
| 250-260 | 0,782 | 1.200 |
| 315-325 | 0,843 | 1.200 |
| 380-390 | 0,825 | 1.200 |
| 445-455 | 0,848 | 1.200 |
| 510-520 | 0,855 | 1.200 |
| 575-585 | 0,853 | 1.200 |

Desglose por dataset en la ventana final (575-585): star1_gp3 0,99; values_as_knowledge 0,98; gapfill_harmful 0,95; star41k_new 0,91; difficult_advice 0,88; gapfill_benign 0,82; wildjailbreak_benign 0,72; star_benign_v2 0,62; codesafetybench 0,60; magicoder 0,47. Destaca la variabilidad de codesafetybench (0,95 en la ventana 315-325 frente a 0,60 al final) y el estancamiento de magicoder, que no supera 0,47.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 40.960 tokens la demanda de memoria crece de forma notable.
- Cuantización: no se publican versiones GGUF ni cuantizadas; sería necesario generarlas a partir de los safetensors bf16.
- GPU recomendadas: A100 40/80 GB, H100, B200 o RTX PRO 6000 para inferencia cómoda con contexto largo. En GPUs de consumo, una RTX 4090 (24 GB) o RTX 3090 (24 GB) puede alojar los pesos en bf16 con contexto moderado, pero el contexto completo de 40.960 tokens requerirá cuantización o técnicas de atención eficiente.
- Despliegue: compatible con transformers (`Qwen3_5ForConditionalGeneration`), vLLM y SGLang (el propio entrenamiento usó SGLang para rollouts); llama.cpp y Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput: no disponibles en la información proporcionada. El entrenamiento se ejecutó en 1x NVIDIA B200 con el juez en 2x RTX PRO 6000 (SGLang dp2) sobre túnel SSH, lo que da una idea del coste de infraestructura del pipeline completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8 (este) | 4,66 B | 40.960 (entrenamiento) | Apache 2.0 | Checkpoint intermedio | Safety RL con GRPO, multimodal heredado |
| Qwen/Qwen3.5-4B-Base | 4 B (aprox.) | no disponible | Apache 2.0 | Modelo base final | Sin safety tuning específico; referencia de partida |
| Otros checkpoints del mismo run | 4,66 B | 40.960 | Apache 2.0 | Intermedios | Misma receta, distintos steps (65, 130, ...) |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría (por ejemplo, variantes safety-tuned de Llama o Gemma de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio, no un modelo final: el entrenamiento sigue en curso y el rendimiento puede no ser estable ni representativo del resultado final.
- La recompensa media se estanca en torno a 0,85 en las últimas ventanas, con fluctuaciones por dataset; codesafetybench y magicoder muestran un rendimiento bajo o inestable (0,60 y 0,47 al final).
- La evaluación se basa en un juez automático (Qwen3.8-27B en modo argmax), lo que introduce sesgos del juez y no equivale a una evaluación humana.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; el entrenamiento con RL sobre recompensas binarias puede favorecer respuestas que agradan al juez sin garantizar corrección.
- La torre de visión y la cabeza MTP no fueron entrenadas; su comportamiento en tareas multimodales es el del base y puede degradarse respecto a un ajuste conjunto.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre prompts mayoritariamente en inglés (datasets como wildjailbreak, star41k), lo que puede sesgar el comportamiento en castellano u otros idiomas.
- Licencia Apache 2.0 permite uso comercial, pero se hereda del base Qwen3.5-4B-Base; conviene revisar los términos del modelo original.
- El uso de `enable_thinking=true` implica generación de etiquetas think; en producción debe controlarse la longitud de salida para evitar latencias elevadas (hasta 32.768 tokens generados en entrenamiento).
- No hay versiones cuantizadas publicadas, lo que limita el despliegue en hardware de consumo sin trabajo adicional de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-step585
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Repositorio del autor: https://huggingface.co/thkim0305-SNU
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
