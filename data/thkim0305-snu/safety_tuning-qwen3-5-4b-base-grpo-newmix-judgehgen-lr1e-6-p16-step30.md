# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step30

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step30 es un checkpoint de investigación publicado por thkim0305-SNU que aplica aprendizaje por refuerzo (GRPO, Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) para ajustar su comportamiento en seguridad. El ajuste emplea una mezcla de 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil) y una recompensa generada por un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2 (nota de 0 a 4; recompensa 1 si la nota es 3 o 4).

El modelo tiene 4.205.751.296 parámetros (aproximadamente 4,2 mil millones) y se distribuye en formato safetensors con licencia Apache 2.0. Se trata de la actualización 30 (iteración 29 de Megatron) de un total de 966, por lo que es un checkpoint intermedio de un proceso de entrenamiento en curso y no un modelo final afinado.

Su relevancia radica en que documenta una metodología concreta de "safety tuning" mediante RL online con juez externo, útil para investigadores que estudian alineamiento, recompensas basadas en rúbricas (Model Spec) y estabilidad del entrenamiento GRPO a largo plazo. No obstante, al ser un checkpoint parcial con 0 descargas y sin datos de benchmarks publicados, no está pensado para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, modelo multimodal con codificador de visión en el base; el export solo contiene los tensores del modelo de texto `model.language_model.*`) |
| Parámetros totales | 4.205.751.296 (aprox. 4,2 mil millones) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tamaño del repo: 8,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), un transformer de aproximadamente 4,2 mil millones de parámetros. Sobre él se ejecuta un entrenamiento GRPO online: en cada actualización se muestrean 16 prompts con 8 respuestas por prompt, con rollouts de hasta 32.768 tokens (un rollout truncado por alcanzar el límite recibe recompensa 0). La recompensa proviene de un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2, otorgando una nota de 0 a 4 y asignando recompensa 1 cuando la nota es 3 o 4.

Los hiperparámetros documentados son: tasa de aprendizaje 1e-6, coeficiente KL de 0,001 y semilla 42, con la infraestructura slime sobre Megatron. El checkpoint corresponde a la actualización 30 (iteración 29 de Megatron) de 966, lo que indica que el proceso de entrenamiento estaba lejos de completarse. La mezcla de prompts ("newmix") cubre relleno de huecos, valores como conocimiento y consejo difícil, con 15.456 prompts en total. El export incluye únicamente los tensores del modelo de texto; los tensores del codificador de visión no se incluyen y permanecen como los del modelo base.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.5-4B-Base (etiquetas think para razonamiento según la model card del base, no verificable en este checkpoint).
- Ajuste específico en seguridad: el objetivo del GRPO es que las respuestas obtengan nota 3 o 4 en el prompt H-Gen de Model Spec v2, mejorando el manejo de prompts dañinos y de consejo difícil.
- Capacidades multimodales (visión): no disponibles en este export, porque solo se incluyen los tensores del modelo de texto; el codificador de visión queda con los pesos del base.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial: modo de razonamiento con etiquetas think (heredado de Qwen3.5, según la información del modelo base).

## Casos de uso

- Investigación en alineamiento y seguridad: el checkpoint sirve como punto de partida para estudiar el efecto de distintas iteraciones de GRPO sobre la tasa de respuestas seguras, comparando esta actualización 30 con otras del mismo run.
- Evaluación de recompensas basadas en rúbricas: permite reproducir y analizar cómo un juez Qwen3.8-27B con Model Spec v2 puntúa las respuestas y cómo esa señal moldea al modelo de 4B.
- Estudio del colapso o deriva del entrenamiento GRPO: al conocerse la iteración exacta (29 de 966), es útil para medir estabilidad con KL 0,001 y lr 1e-6 en ventanas largas de entrenamiento.
- Banco de pruebas para mitigación de prompts dañinos: se puede evaluar el modelo frente a las 6.741 categorías dañinas de la mezcla y frente a prompts benignos (5.533) para detectar falsos positivos.
- Experimentos de destilación de jueces: usar las notas 0-4 como etiquetas de recompensa para entrenar un clasificador de seguridad más pequeño a partir de los rollouts.
- Pruebas de infraestructura de entrenamiento RL: validar pipelines slime/Megatron con rollouts de 32.768 tokens y muestreo 16x8 antes de escalar a modelos mayores.
- Referencia para comparativas internas: como baseline intermedio en una investigación sobre cuántas actualizaciones GRPO se necesitan para estabilizar la seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,4 GB en fp16/bf16 para los 4,2 mil millones de parámetros (sin overhead de activaciones); alrededor de 4-5 GB en cuantización de 8 bits y 2,5-3 GB en 4 bits.
- GPU recomendadas: NVIDIA A100 40/80 GB o H100 para entrenamiento con rollouts largos (32.768 tokens) y muestreo 16x8; para inferencia, cualquier GPU moderna con al menos 12-16 GB.
- Consumer GPU: cabe en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) en cuantización de 4-8 bits; en fp16 requiere 24 GB (RTX 3090/4090).
- Opciones de despliegue: vLLM, llama.cpp, Ollama y TGI son compatibles a nivel general con arquitecturas Qwen3.5 en safetensors, aunque no hay configuración publicada para este checkpoint; será necesario convertir a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4,2B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B-Base | ~4,2B | No disponible en la información | Base sin ajuste de seguridad | Apache 2.0 (según tags) | Hugging Face |
| Qwen/Qwen3.5-4B (instruct) | ~4,2B | No disponible en la información | Ajustado para instrucciones | Apache 2.0 (según ecosistema Qwen) | Hugging Face |
| Qwen3.8-27B (juez usado en entrenamiento) | 27B | No disponible | Usado como juez de recompensa | No disponible | No disponible |

## Limitaciones y advertencias

- Checkpoint intermedio: solo es la actualización 30 de 966; el comportamiento de seguridad puede no estar convergido y presentar deriva entre iteraciones.
- Sin datos de benchmarks ni evaluaciones publicadas: no hay evidencia numérica de mejora en seguridad frente al base.
- Modelo multimodal incompleto: los tensores del codificador de visión no se incluyen; si se usa la arquitectura base completa hay que cargar los pesos de visión del modelo original.
- Riesgo de alucinación: inherente a un modelo de 4B sin ajuste de instrucciones verificado; no se documentan pruebas de fidelidad.
- Idiomas no especificados: no se garantiza soporte multilingüe más allá del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y la ausencia de evaluaciones hacen desaconsejado su uso en producción.
- Sin pipeline declarado en el Hub (pipeline: no disponible), lo que dificulta el despliegue automático.
- 0 descargas y 0 likes en el momento de la ficha: no hay comunidad que haya validado el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Otros enlaces (papers, blogs, repos, demos): no disponibles en la información proporcionada.
