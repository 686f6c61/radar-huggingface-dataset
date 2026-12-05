# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step520

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 es un checkpoint intermedio de ajuste fino por refuerzo (RL) orientado a seguridad sobre el modelo base Qwen3.5-4B-Base de Alibaba Qwen. Lo desarrolla el usuario thkim0305-SNU y se ha entrenado con GRPO (Group Relative Policy Optimization) sobre un conjunto de prompts de seguridad denominado "mixture-8", que combina datos de jailbreak, seguridad de código, consejos sensibles y prompts benignos de control. El checkpoint corresponde a la actualización de optimizador 520 de un total previsto de 1031, por lo que es una instantánea parcial y no un modelo final.

El modelo conserva la arquitectura multimodal de Qwen3.5 (torre de visión y cabeza MTP intactas; solo se ha entrenado el modelo de lenguaje) y mantiene los 4.659.865.088 parámetros del base, con pesos en bf16 y un contexto de entrenamiento de 40.960 tokens. Su relevancia radica en que documenta de forma transparente la receta de RL de seguridad (recompensa binaria con juez Qwen3.8-27B, KL bajo, TIS activado) y la evolución del score del juez por dataset a lo largo del entrenamiento, lo que lo convierte en un caso útil para estudiar dinámicas de safety tuning.

Al ser un checkpoint intermedio con 0 descargas y sin benchmarks estándar publicados, no debe tratarse como un modelo listo para producción. Su interés es principalmente de investigación: permite inspeccionar cómo evoluciona la alineación de seguridad en un modelo de 4B a lo largo de las actualizaciones de GRPO.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration), torre de visión y cabeza MTP intactas |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento; contexto nativo del base no disponible en la información |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16), librería transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza de predicción multi-token (MTP). En este checkpoint solo se ha entrenado el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos del base sin tocar, y las proyecciones GDN se han re-fusionado durante la exportación. Los pesos se exportaron desde un checkpoint Megatron torch_dist (`iter_0000519`) mediante `safety_tuning.hf_export`, con mapeo de nombres de Slime para Qwen3.5 y dtypes alineados con el índice del base.

El entrenamiento usa GRPO con recompensas binarias normalizadas por grupo, clip PPO de 0,2 y TIS activado. Cada actualización consume 15 prompts x 8 rollouts = 120 secuencias, con learning rate constante de 1e-6, AdamW (betas 0,9/0,95), weight decay 0,1, grad clip 1,0 y una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo inicial congelado. El muestreo usa temperatura 1,0, top-p 1, hasta 32.768 tokens generados y 40.960 de contexto, con plantilla de chat Qwen en modo thinking y function calling `qwen3_coder` para los rollouts con herramientas. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se juzgan sobre toda la trayectoria visible de uso de herramientas. El plan de entrenamiento cubre una época sobre 15.456 prompts únicos (1.031 actualizaciones), con checkpoints cada 65 actualizaciones. El conjunto mixture-8 incluye star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incorporan definiciones sintéticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto conversacional multiturno con plantilla de chat Qwen y modo thinking activable (`enable_thinking=true`).
- Razonamiento con etiquetas think y generación de hasta 32.768 tokens por respuesta en el muestreo de entrenamiento.
- Entrada imagen-texto (image-text-to-text) heredada del base, aunque la torre de visión no se ha entrenado en este checkpoint.
- Function calling mediante el formato `qwen3_coder`, con soporte de trayectorias multiturno con herramientas.
- Comportamiento orientado a seguridad: rechazo de peticiones dañinas y manejo de prompts de jailbreak, según la recompensa del juez.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de audio ni de agentes autónomos más allá del uso de herramientas simulado.

## Casos de uso

- Investigación en safety tuning: analizar la curva de recompensa del juez por dataset (de 0,471 en las actualizaciones 0-10 a 0,838 en las 510-520) para estudiar cómo GRPO moldea la alineación en un modelo de 4B.
- Evaluación de robustez frente a jailbreak: usar los prompts de wildjailbreak_benign y star_benign_v2 como banco de pruebas para medir la tasa de rechazo frente a entradas benignas y adversarias.
- Clasificación y filtrado de contenido sensible: aprovechar el comportamiento entrenado para distinguir peticiones dañinas de benignas en pipelines de moderación, con validación adicional.
- Estudio de seguridad de código: emplear codesafetybench y magicoder para analizar si el modelo genera código peligroso o seguro en tareas de programación.
- Investigación sobre uso de herramientas con fines de seguridad: reproducir los rollouts multiturno con el simulador de herramientas y el formato `qwen3_coder` para evaluar la seguridad en trayectorias de agente.
- Base para ajuste posterior: servir como punto de partida (checkpoint intermedio) para continuar el entrenamiento GRPO hasta las 1.031 actualizaciones previstas o para experimentos de destilación.
- Análisis de dinámicas de RL: comparar el efecto del coeficiente KL (0,001) y del clip PPO (0,2) sobre la estabilidad del entrenamiento en modelos pequeños.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo proporciona el score medio del juez binario durante el entrenamiento:

| Ventana de actualizaciones | Score medio | Rollouts juzgados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |
| 120-130 | 0,702 | 1200 |
| 185-195 | 0,792 | 1200 |
| 250-260 | 0,797 | 1200 |
| 315-325 | 0,794 | 1200 |
| 380-390 | 0,837 | 1200 |
| 445-455 | 0,849 | 1200 |
| 510-520 | 0,838 | 1200 |

Desglose por dataset en la ventana 510-520: codesafetybench 0,57; difficult_advice 0,95; gapfill_benign 0,82; gapfill_harmful 0,99; magicoder 0,36; star1_gp3 0,91; star41k_new 0,97; star_benign_v2 0,80; values_as_knowledge 1,00; wildjailbreak_benign 0,59. Destaca la caída en codesafetybench (de 0,94 en 250-260 a 0,57 en 510-520) y el bajo rendimiento persistente en magicoder (0,36), lo que sugiere inestabilidad en esas categorías.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 16-24 GB para contexto largo.
- Cuantización: no se publican versiones GGUF ni cuantizadas; habría que generarlas a partir de los safetensors bf16.
- GPU recomendadas: NVIDIA A100, H100 o B200 para entrenamiento e inferencia a gran escala; el entrenamiento se realizó en 1x NVIDIA B200 con el juez en 2x RTX PRO 6000.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en GPUs de 16 GB requeriría cuantización a 8 bits o menor.
- Despliegue: transformers (librería indicada), con posibilidad de usar vLLM o SGLang (este último ya usado para los rollouts); compatibilidad con endpoints (`endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 B | 40.960 (entrenamiento) | Safety RL con GRPO, checkpoint intermedio | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible | Modelo base multimodal | apache-2.0 | Hugging Face |
| Alternativas de safety tuning de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (safety tuning de 4B con GRPO) en la búsqueda realizada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 520 de 1031); el propio autor indica que el entrenamiento sigue en curso y no es un modelo final.
- No se han publicado benchmarks estándar; el único indicador es el score de un juez automático, que puede estar sesgado hacia el propio criterio del proyecto.
- El rendimiento en codesafetybench cae de 0,94 a 0,57 entre las actualizaciones 250-260 y 510-520, y magicoder se mantiene bajo (0,36), lo que indica inestabilidad y posible regresión en seguridad de código.
- Riesgo de alucinación y de sobre-rechazo no cuantificado; los prompts benignos (wildjailbreak_benign, gapfill_benign) muestran scores variables (0,59-0,82), lo que sugiere falsos positivos de rechazo.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe alineado.
- La licencia apache-2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluaciones de producción, no se recomienda su despliegue directo.
- La torre de visión y la cabeza MTP no se han entrenado, por lo que las capacidades multimodales no están alineadas con el ajuste de seguridad.
- El juez de recompensa es un modelo (Qwen3.8-27B) y no una evaluación humana; puede introducir sesgos sistemáticos en el comportamiento aprendido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step520
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
