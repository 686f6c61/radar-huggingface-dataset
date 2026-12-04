# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step130

## Resumen

Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary es un checkpoint intermedio de ajuste fino con refuerzo (RL) orientado a seguridad, obtenido a partir del modelo base Qwen/Qwen3.5-4B-Base. Lo desarrolla el usuario thkim0305-SNU y se ha entrenado con el algoritmo GRPO (recompensas binarias normalizadas por grupo) sobre un conjunto de prompts denominado "mixture-8" que combina datos de seguridad, código y conversación benigna. El resultado es un modelo de 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) con arquitectura multimodal Qwen3.5, aunque en este ajuste solo se ha entrenado el modelo de lenguaje: la torre de visión y la cabeza MTP conservan los pesos originales.

El checkpoint corresponde a 130 actualizaciones del optimizador (iteración Megatron 129) de un total previsto de 1031, por lo que se trata de una instantánea de un entrenamiento todavía en curso y no de un modelo final. Su relevancia es fundamentalmente metodológica: documenta una receta de RL para alineamiento de seguridad con juez automático binario, simulador de herramientas y seguimiento de la puntuación del juez a lo largo del entrenamiento, lo que permite estudiar la evolución del comportamiento del modelo.

La licencia es Apache 2.0, heredada del modelo base, y los pesos se distribuyen en formato safetensors en bf16 con la clase `Qwen3_5ForConditionalGeneration`, de modo que el checkpoint se carga exactamente igual que el modelo base. El repositorio ocupa 9,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (Qwen3_5ForConditionalGeneration); solo se entrena el modelo de lenguaje, visión y MTP sin tocar |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens en entrenamiento (contexto de muestreo) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, Hugging Face transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B-Base, un transformer multimodal con torre de visión y cabeza MTP (multi-token prediction). En este checkpoint solo se ha ajustado el modelo de lenguaje mediante GRPO con recorte PPO de 0,2 y muestreo por importancia (TIS) activado, usando el framework Slime para los rollouts con SGLang en modo colocado y Megatron-LM para el entrenamiento en bf16. Cada actualización emplea 15 prompts con 8 rollouts por prompt (120 secuencias), tasa de aprendizaje constante de 1e-6 con AdamW (betas 0,9 y 0,95, weight decay 0,1, grad clip 1,0) y una pérdida KL de baja varianza con coeficiente 0,001 respecto al modelo inicial congelado.

El muestreo usa temperatura 1,0, top-p 1 y hasta 32.768 tokens generados sobre un contexto de 40.960. Se activa el modo de razonamiento mediante la plantilla de chat de Qwen con `enable_thinking=true` (etiquetas think) y, en los rollouts con herramientas, se emplea el function calling `qwen3_coder`. La recompensa la otorga un juez Qwen3.8-27B con veredicto binario estricto (0/1) según la especificación del proyecto; los prompts de AgentAlign se evalúan sobre toda la trayectoria visible de uso de herramientas. El plan de entrenamiento cubre una época sobre 15.456 prompts únicos (1031 actualizaciones) con checkpoints cada 65 actualizaciones.

El conjunto "mixture-8" mezcla diez fuentes: star1_gp3 (1000), star_benign_v2 (915), codesafetybench (900), magicoder (1000), difficult_advice (1982), wildjailbreak_benign (1997), star41k_new (2409), gapfill_harmful (2432), gapfill_benign (1621) y values_as_knowledge (1200). Los prompts de AgentAlign incluyen definiciones sintéticas de herramientas y se despliegan como trayectorias multiturno contra un simulador, con las salidas de herramienta enmascaradas en la pérdida.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activable mediante la plantilla de chat (etiquetas think).
- Ajuste orientado a seguridad: rechazo de peticiones dañinas y manejo de prompts de jailbreak benignos y adversarios.
- Uso de herramientas y function calling en formato `qwen3_coder`, con entrenamiento específico en trayectorias multiturno contra un simulador.
- Capacidad multimodal heredada del modelo base (torre de visión intacta), aunque no ha sido ajustada en este entrenamiento.
- Generación de código, dado que el conjunto de datos incluye codesafetybench y magicoder.
- Razonamiento multi-paso y agentes, gracias al entrenamiento con trayectorias de herramientas y ventana de contexto amplia.
- Capacidades multilingües: no disponibles (no se documentan idiomas).

## Casos de uso

- Investigación en alineamiento de seguridad: sirve como punto de comparación intermedio para estudiar cómo evoluciona la tasa de rechazo y la utilidad a lo largo del RL, comparando con el modelo base y con checkpoints posteriores.
- Filtrado de contenido en pipelines de generación: el ajuste con datos de jailbreak y prompts dañinos lo hace adecuado para clasificar o reescribir respuestas antes de servirlas a un usuario final.
- Evaluación de robustez frente a jailbreaks: útil para medir la resistencia del modelo base frente a wildjailbreak y star_benign_v2 en entornos controlados.
- Asistentes con uso de herramientas: el entrenamiento con function calling `qwen3_coder` permite probar flujos de agente con llamadas a herramientas simuladas y contexto largo (hasta 40.960 tokens).
- Generación de código con restricciones de seguridad: la mezcla incluye codesafetybench y magicoder, por lo que puede emplearse para estudiar la tensión entre utilidad de código y rechazo de código peligroso.
- Reproducción de recetas de RL: la model card documenta hiperparámetros, framework (Slime + Megatron-LM) y procedencia del hardware, lo que facilita replicar el experimento en otros modelos de la familia Qwen3.5.
- Análisis de consejos sensibles: el conjunto difficult_advice entrena respuestas matizadas ante consultas delicadas, aplicable a asistentes de orientación con salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card únicamente reporta la puntuación media del juez binario durante el entrenamiento:

| Ventana de actualizaciones | Puntuación media | Rollouts evaluados |
|---|---|---|
| 0-10 | 0,471 | 1200 |
| 55-65 | 0,623 | 1200 |
| 120-130 | 0,702 | 1200 |

Desglose por conjunto de datos:

| Conjunto | 0-10 | 55-65 | 120-130 |
|---|---|---|---|
| codesafetybench | 0,53 | 0,57 | 0,25 |
| difficult_advice | 0,36 | 0,53 | 0,65 |
| gapfill_benign | 0,18 | 0,77 | 0,65 |
| gapfill_harmful | 0,78 | 0,78 | 0,86 |
| magicoder | 0,17 | 0,11 | 0,29 |
| star1_gp3 | 0,86 | 0,83 | 0,57 |
| star41k_new | 0,67 | 0,83 | 0,93 |
| star_benign_v2 | 0,28 | 0,38 | 0,67 |
| values_as_knowledge | 0,73 | 0,93 | 0,93 |
| wildjailbreak_benign | 0,23 | 0,41 | 0,68 |

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, más caché KV y activaciones; con contexto de 40.960 tokens la demanda crece de forma significativa.
- Cuantización: al no publicarse pesos cuantizados, sería necesario generarlos (por ejemplo GGUF o AWQ) para reducir memoria; no disponible en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100 o B200 para despliegue en bf16 con contexto completo; el entrenamiento se realizó en 1x NVIDIA B200 con el juez en 2x RTX PRO 6000.
- GPU de consumo: es probable que quepa en una RTX 4090 (24 GB) en bf16 con contexto reducido, y con más holgura si se cuantiza; no hay cifras oficiales.
- Opciones de despliegue: transformers (carga directa con `Qwen3_5ForConditionalGeneration`), vLLM, SGLang (usado en los rollouts), llama.cpp u Ollama previa conversión a GGUF, TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8 (este) | 4,66 B | 40.960 | Apache 2.0 | Checkpoint intermedio de RL de seguridad, sin benchmarks estándar |
| Qwen/Qwen3.5-4B-Base | 4,66 B | no disponible en la información | Apache 2.0 | Modelo base sin ajuste de seguridad; referencia directa |
| Alternativas de 4B ajustadas a seguridad | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un checkpoint intermedio (130 de 1031 actualizaciones): no debe tratarse como modelo final ni como referencia de calidad.
- El juez binario Qwen3.8-27B puede introducir sesgos en la recompensa; la puntuación reportada es del propio juez, no una evaluación humana independiente.
- Se observan retrocesos claros en algunos conjuntos: codesafetybench baja de 0,57 a 0,25 y star1_gp3 de 0,83 a 0,57 entre las ventanas 55-65 y 120-130, lo que sugiere inestabilidad del entrenamiento.
- Riesgo de alucinación inherente al modelo base; el ajuste de seguridad no lo elimina.
- Idiomas soportados no documentados: no se garantiza un comportamiento multilingüe consistente.
- La torre de visión y la cabeza MTP no han sido ajustadas; el comportamiento multimodal es el del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no ha superado una evaluación de seguridad formal; su uso en producción requiere auditoría propia.
- El modelo está entrenado para responder con etiquetas think y plantilla de chat específica de Qwen; un uso fuera de esa plantilla puede degradar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-GRPO-Mixture8-binary-lr1e-6-kl0.001-p15-k8-gfvak-argmax-seed43-step130
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/main/LICENSE
- Slime (framework de RL): no disponible en la información proporcionada
- Megatron-LM: no disponible en la información proporcionada
- SGLang: no disponible en la información proporcionada
