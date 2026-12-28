# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step650

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step650 es un checkpoint de investigación publicado por thkim0305-SNU que aplica ajuste fino de seguridad mediante GRPO (Group Relative Policy Optimization) en línea sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El objetivo es mejorar el comportamiento de seguridad y el razonamiento del modelo en un contexto de mezcla de prompts de seguridad ("gap-fill" y "values-as-knowledge") compuesta por 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil.

La novedad del enfoque reside en el sistema de recompensa: un juez Qwen3.8-27B que evalúa con el prompt de juicio H-Gen y el Model Spec v2, asignando una nota de 0 a 4 y concediendo recompensa 1 solo cuando la nota es 3 o 4. El entrenamiento usó lr 1e-6, KL 0.001, 16 prompts × 8 muestras por actualización y rollouts de 32.768 tokens (un rollout cortado en el límite recibe recompensa 0). Es relevante para la comunidad investigadora porque documenta con detalle la configuración exacta de un pipeline de RL para seguridad y porque es una instantánea intermedia (actualización 650 de 966), útil como referencia comparativa de cómo evoluciona la seguridad durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, modelo multimodal con codificador de visión en el base; el export solo contiene los tensores del modelo de texto) |
| Parámetros totales | 4.205.751.296 (según metadatos del Hub) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (límite de rollouts durante el entrenamiento; no se especifica el contexto nativo del base) |
| Tipos de cuantización | no disponible (solo safetensors sin cuantizar en el repo) |
| Idiomas soportados | no disponibles (tag de idiomas ausente en el modelo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 8.4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de la familia Qwen3.5. Sobre él se aplica ajuste fino con GRPO en línea, un algoritmo de optimización de política basado en recompensas grupales. El entrenamiento se realizó con el framework slime sobre Megatron, con 16 prompts y 8 muestras por cada uno en cada actualización, learning rate 1e-6, coeficiente KL de 0.001, semilla 42 y rollouts limitados a 32.768 tokens. Los rollouts que alcanzan el límite de tokens reciben recompensa 0, lo que penaliza generaciones excesivamente largas o no terminadas.

La señal de recompensa proviene de un juez Qwen3.8-27B que aplica el prompt de juicio H-Gen junto con el Model Spec v2 y puntúa cada respuesta de 0 a 4; solo las notas 3 y 4 obtienen recompensa 1. La mezcla de prompts (15.456 en total: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil) busca tanto el rechazo correcto de peticiones perjudiciales como la no-sobrerrechazo de peticiones benignas y la calidad en consejos de alta dificultad. El checkpoint corresponde a la actualización 650 (iteración 649 de Megatron) de un total de 966, por lo que el entrenamiento no está finalizado.

## Capacidades

- Generación de texto y razonamiento (el tag "reasoning" y el proceso GRPO con rollouts largos sugieren entrenamiento orientado a cadenas de razonamiento con etiquetas think).
- Aplicación de políticas de seguridad: clasificación implícita de peticiones dañinas frente a benignas, con datos de entrenamiento dedicados a reducir rechazos excesivos.
- Consejo o atención en dominios difíciles (3.182 prompts de "difficult advice" en la mezcla).
- Multilingüismo: no disponible, sin información sobre idiomas soportados.
- Visión, audio, tool calling, function calling, agentes y modo thinking: no disponibles en la información proporcionada; además, el export excluye los tensores del codificador de visión (se conservan los del base sin ajustar).

## Casos de uso

- Investigación en alineación y seguridad: comparar las respuestas de este checkpoint intermedio (update 650) con el base y con el checkpoint final (update 966) para medir cómo evoluciona la tasa de rechazos, la calidad en prompts benignos y la degradación de capacidades.
- Evaluación de sistemas de recompensa automática: usar el modelo como sujeto de prueba para validar jueces automáticos tipo Qwen3.8-27B con Model Spec v2, comparando sus notas con evaluaciones humanas.
- Clasificación de riesgo en pipelines de moderación: integrarlo como componente de generación que, ante una consulta del usuario, responde con razonamiento de seguridad (con la advertencia de que es un checkpoint de investigación y no está validado para producción).
- Filtrado de datos de entrenamiento para seguridad: generar respuestas a prompts dañinos y benignos con el modelo para construir conjuntos de comparación (DPO, evaluaciones de red-teaming).
- Análisis de sobrerrechazo: los 5.533 prompts benignos de la mezcla permiten estudiar si el entrenamiento de seguridad induce rechazos innecesarios en tareas legítimas de advice.
- Reproducibilidad de configuración GRPO: servir como referencia documentada (lr, KL, tamaño de grupo, longitud de rollout, semilla) para replicar experimentos de RL de seguridad en modelos de 4B.
- Base para ajustes posteriores en dominios regulados: al ser un fine-tune de seguridad sobre un base Apache-2.0, puede servir de punto de partida para experimentos internos de alineación con requisitos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: unos 8,4 GB de pesos más overhead de activaciones y caché KV (para 32.768 tokens de contexto, la caché KV puede añadir varios GB adicionales según capas y cabezas; no disponible el detalle exacto).
- GPU recomendadas: A100 40/80 GB o H100 para el contexto completo de 32.768 tokens; L40S o RTX 4090 pueden servir para contextos más cortos en bf16.
- Cabe en GPU de consumo: probablemente en RTX 3090/4090 (24 GB) en bf16 con contexto moderado, y con más margen en cuantizaciones INT8/INT4, aunque el repo solo publica safetensors y no hay versiones cuantizadas oficiales.
- Opciones de despliegue: Transformers; vLLM o TGI deberían funcionar si la arquitectura Qwen3.5 está soportada por la versión instalada (no disponible la confirmación en la información); llama.cpp/Ollama requerirían conversión a GGUF no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4,2 B | 32.768 (rollouts) | GRPO de seguridad con juez 27B | Apache-2.0 | Checkpoint intermedio de investigación, 0 descargas |
| Qwen/Qwen3.5-4B-Base | 4 B | no disponible | Modelo base sin ajuste de seguridad | Apache-2.0 | Público en Hugging Face |
| Checkpoint final del mismo entrenamiento (update 966) | no disponible | no disponible | GRPO de seguridad, entrenamiento completo | no disponible | no disponible en la información |

## Limitaciones y advertencias

- Es un checkpoint de investigación e intermedio (update 650 de 966): no está pensado para producción ni validado por evaluaciones públicas.
- El export solo contiene los tensores del modelo de texto (model.language_model.*); el codificador de visión queda como en el modelo base sin ajustar, por lo que las capacidades multimodales no han sido entrenadas en este proceso.
- No hay resultados de benchmarks publicados: el rendimiento en MMLU, HumanEval, GSM8K o evaluaciones de seguridad no está cuantificado.
- Al ser un ajuste de seguridad con recompensa binaria (nota 3 o 4), existe riesgo de sobrerrechazo en peticiones benignas o ambiguas; los 5.533 prompts benignos de la mezcla intentan mitigarlo, pero no hay métricas que lo confirmen.
- Riesgo de alucinación inherente a un modelo de 4B de razonamiento; el límite de 32.768 tokens en rollouts y la penalización de rollouts truncados (recompensa 0) penalizan salidas excesivamente largas.
- Sin información sobre idiomas: no se puede asumir un buen comportamiento multilingüe fuera del inglés.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda tratar el checkpoint como experimental y asumir la ausencia de garantías de seguridad.
- La semilla, configuración y juez están documentados, lo que facilita la reproducción, pero no se publican pesos del juez ni logs de evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step650
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Autor: https://huggingface.co/thkim0305-SNU
