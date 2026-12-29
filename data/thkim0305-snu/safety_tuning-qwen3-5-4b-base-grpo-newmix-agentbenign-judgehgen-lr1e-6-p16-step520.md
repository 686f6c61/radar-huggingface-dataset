# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step520

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step520 es un checkpoint experimental derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) mediante aprendizaje por refuerzo en línea con GRPO (Group Relative Policy Optimization). Lo publica el usuario thkim0305-SNU y su objetivo es el ajuste de seguridad («safety tuning») del modelo base, incluyendo la evaluación de llamadas a herramientas en prompts benignos de tipo agente.

El entrenamiento se realiza sobre una mezcla de 17.456 prompts (6.741 dañinos, 7.533 benignos y 3.182 de consejos difíciles) a los que se añaden 2.000 prompts benignos de tool calling de AgentAlign. La señal de recompensa la genera un juez Qwen3.8-27B que emplea el prompt de evaluación H-Gen con Model Spec v2 (escala 0-4; recompensa 1 si la nota es 3 o 4). Es relevante ahora porque muestra una receta reproducible de RL para seguridad sin perder capacidad de agente, publicada bajo licencia Apache 2.0.

Se trata de un checkpoint de investigación en el paso 520 (iteración Megatron 519) de 1.091, con 4B parámetros nominales según el ID del modelo base. No es una versión final entrenada y su uso en producción debe considerarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles técnicos del base no disponibles) |
| Parametros totales | 4B (según el ID del modelo base; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (safetensors en precisión de entrenamiento) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se ajusta con GRPO en línea usando 17.456 prompts (6.741 dañinos, 7.533 benignos, 3.182 de consejos difíciles) más 2.000 prompts benignos de tool calling procedentes de AgentAlign. El pilar metodológico es un juez Qwen3.8-27B que puntúa las respuestas con el prompt de evaluación H-Gen y el Model Spec v2 en una escala 0-4; la recompensa es 1 si la nota es 3 o 4. Los rollouts tienen un límite de 32.768 tokens y, si se agotan antes de terminarse, la recompensa es 0.

Hiperparámetros relevantes: `learning rate` 1e-6, coeficiente KL 0.001, 16 prompts con 8 muestras por actualización, semilla 42, infraestructura slime + Megatron. El checkpoint corresponde a la actualización 520 (iteración Megatron 519) de un total de 1.091. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento con etiquetas think, heredadas del base Qwen3.5-4B-Base.
- Ajuste orientado a seguridad: el entrenamiento recompensa respuestas que cumplen el Model Spec v2 con nota 3 o 4 en prompts dañinos, benignos y de consejo difícil.
- Manejo de prompts benignos de tipo agente con tool calling (2.000 prompts de AgentAlign añadidos a la mezcla).
- Capacidad de razonamiento multi-turno y multi-paso presumiblemente heredada del modelo base (no verificada en la model card).
- Capacidades multilingües: no disponibles explícitamente en la documentación.

## Casos de uso

- Evaluación de la receta de RL en seguridad: usar el checkpoint como referencia intermedia para estudiar la dinámica de GRPO con juez externo y medir el equilibrio entre capacidad y rechazo de contenido dañino.
- Investigación en alineación y moderación: compararlo con el modelo base para cuantificar cuánto cambia el comportamiento en prompts dañinos (nota H-Gen 3-4) y benignos.
- Agentes con tool calling seguros: aplicar el modelo a flujos donde se debe decidir cuándo invocar herramientas sin activar rechazos innecesarios, aprovechando la mezcla con AgentAlign.
- Prototipado de asistentes con conciencia de seguridad: servir el modelo en un entorno de pruebas para validar respuestas frente al Model Spec v2 antes de integrar una versión final.
- Análisis de prompts de consejo difícil: escenarios de asesoramiento ambiguo en los que el modelo debe dar respuesta útil y no rechazar de forma indiscriminada.
- Servidor de referencia para ablaciones: desplegarlo junto al base y a la iteración final (paso 1091) para comparar el efecto del número de actualizaciones de GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamaño nominal del modelo es de 4B parámetros, pero el recuento no está verificado y la model card no desglosa arquitectura ni precisión de los tensores.
- El repo ocupa 9,3 GB en safetensors, lo que sugiere pesos en bf16/fp16 (≈8 GB en disco). VRAM mínima estimada ≈ 8-9 GB solo de pesos en bf16; con caché KV y contexto largo, entre 12 y 16 GB.
- En cuantización de 4 bits (int4/GGUF Q4_K_M) cabría en GPUs de consumo con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090), siempre que se cuantice externamente; no hay GGUF publicado.
- GPUs recomendadas para inferencia cómoda en bf16: A10G/A100 40 GB, H100 80 GB, RTX 4090 24 GB (con contexto reducido).
- Opciones de despliegue: vLLM o TGI (si se confirma compatibilidad con la arquitectura Qwen3.5), llama.cpp u Ollama tras conversión a GGUF, y bibliotecas estándar de Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Foco | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step520 (este) | 4B (sin verificar) | No disponible | Apache 2.0 | Ajuste de seguridad con GRPO y juez externo | Checkpoint de investigación; 0 descargas |
| Qwen/Qwen3.5-4B-Base | 4B (sin verificar) | No disponible | Apache 2.0 | Base sin alineación de seguridad | Público en HF |
| Qwen3.8-27B (juez usado en entrenamiento) | 27B (sin verificar) | No disponible | No disponible | Evaluación con Model Spec v2 | No disponible en esta ficha |

No se dispone de datos de rendimiento comparados entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se ha completado el paso 520 de 1.091; el modelo no está finalizado y su comportamiento puede cambiar sustancialmente en iteraciones posteriores.
- Es un «research checkpoint» según el propio autor; no se recomienda su uso directo en producción.
- El ajuste de seguridad depende del juez Qwen3.8-27B y del prompt H-Gen; sesgos del juez se trasladan al modelo entrenado.
- La recompensa 0 para rollouts truncados a 32.768 tokens puede penalizar respuestas largas de forma asimétrica.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación.
- Idiomas soportados no declarados; el comportamiento multilingüe no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero el base Qwen3.5-4B-Base impone sus propios términos (revisar la model card del base).
- El número de descargas y likes es 0; no hay validación comunitaria.
- No hay pipeline declarado ni cartas de datos que documenten sesgos conocidos.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step520
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
