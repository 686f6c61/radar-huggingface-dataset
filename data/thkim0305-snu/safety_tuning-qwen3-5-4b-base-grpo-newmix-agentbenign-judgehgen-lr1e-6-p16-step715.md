# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step715

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step715 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base mediante aprendizaje por refuerzo con el algoritmo GRPO (Group Relative Policy Optimization) en linea. Lo publica el usuario thkim0305-SNU y su objetivo es el ajuste de seguridad (safety tuning) del modelo base, es decir, alinear las respuestas del modelo hacia comportamientos considerados seguros segun una especificacion de modelo (Model Spec v2).

El entrenamiento se realizo sobre una mezcla de 17.456 prompts de seguridad: 6.741 daninos, 7.533 benignos y 3.182 de consejo dificil, a los que se anadieron 2.000 prompts de llamada a herramientas del conjunto AgentAlign-benign. La recompensa la otorga un juez Qwen3.8-27B que aplica una escala de notas de 0 a 4 con el prompt de evaluacion H-Gen, dando recompensa 1 si la nota es 3 o 4.

Se trata de la actualizacion 715 (iteracion de Megatron 714) de un total de 1.091, por lo que es un estado intermedio de entrenamiento y no un modelo final. Resulta relevante para investigadores que estudian metodos de RL para seguridad y su efecto sobre capacidades de razonamiento y de uso de herramientas en modelos de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familias Qwen3.5 (transformer con decodificacion autoregresiva, segun el modelo base Qwen/Qwen3.5-4B-Base); detalles internos no disponibles |
| Parametros totales | Nominalmente 4B segun la denominacion del modelo base; el recuento no esta verificado (el repo ocupa 9,3 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible; los rollouts de entrenamiento usan 32.768 tokens como limite |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se afina con GRPO en linea implementado con slime y Megatron. Cada actualizacion usa 16 prompts por lote y 8 muestras por prompt, con rollouts de hasta 32.768 tokens; si un rollout se corta al llegar al limite de tokens, recibe recompensa 0. Los hiperparametros declarados son learning rate 1e-6, coeficiente KL de 0,001 y semilla 42.

La senal de recompensa proviene de un juez Qwen3.8-27B que aplica el prompt de evaluacion H-Gen junto con Model Spec v2, puntuando de 0 a 4 y otorgando recompensa 1 cuando la nota es 3 o 4. La mezcla de prompts combina relleno de huecos (gap-fill) y valores como conocimiento (values-as-knowledge), e incluye 2.000 prompts benignos de llamada a herramientas de AgentAlign para evitar degradar esa capacidad. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generacion de texto y razonamiento en linea con el modelo base Qwen3.5-4B.
- Ajuste especifico de seguridad hacia respuestas alineadas con Model Spec v2.
- Llamada a herramientas y funciones (tool calling), reforzada con prompts benignos de AgentAlign.
- Manejo de peticiones de consejo dificil y distincion entre peticiones benignas y daninas.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo think, vision, audio): no disponibles.

## Casos de uso

- Evaluacion de tecnicas de RL para seguridad: sirve como checkpoint intermedio para comparar curvas de recompensa y comportamiento frente a otros pasos del mismo entrenamiento.
- Investigacion de equilibrio entre seguridad y capacidades: permite medir si el ajuste GRPO degrada el razonamiento o el uso de herramientas del modelo base.
- Clasificacion y gestion de prompts sensibles: el modelo puede usarse para estudiar como responde a peticiones daninas, benignas y de consejo dificil dentro de un conjunto de evaluacion controlado.
- Experimentos de destilacion o generacion de datos: puede actuar como generador de respuestas etiquetadas por seguridad para construir datasets de alineacion.
- Estudio de agentes con herramientas: los prompts AgentAlign permiten analizar hasta que punto el modelo mantiene llamadas a herramientas seguras tras el ajuste.
- Investigacion academica reproducible: al publicarse hiperparametros completos (lr, KL, lote, semilla, paso), facilita la reproduccion y la comparacion entre checkpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 9,3 GB en safetensors. Como orientacion, un modelo de 4B en precision completa (fp16/bf16) requiere del orden de 8-9 GB de VRAM mas memoria para el contexto y el estado de inferencia; en cuantizacion de 8 bits o 4 bits la necesidad se reduce, pero no se han publicado variantes cuantizadas.
- GPU recomendadas: no disponibles. Segun el tamano del modelo base, seria razonable una GPU con 16 GB o mas (por ejemplo RTX 4090 o A100), aunque esto no esta confirmado por el autor.
- Cabe en GPU de consumo: probablemente en GPUs con 16 GB o mas en fp16, pero no hay datos oficiales.
- Opciones de despliegue: no disponibles; los pesos estan en safetensors, por lo que frameworks habituales (vLLM, TGI, llama.cpp si se convierte) podrian usarse, pero no se ha documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | 4B nominales | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | sin datos en esta ficha | apache-2.0 (segun el modelo base) | Hugging Face |
| Otros checkpoints de seguridad de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 715 de 1.091), no un modelo final; puede no haber convergido.
- Es un artefacto de investigacion y no se ofrece soporte ni documentacion de produccion.
- No se han publicado benchmarks, por lo que su calidad real frente al modelo base no esta verificada.
- Riesgo de alucinacion y sesgos: no disponibles de forma especifica; deben asumirse los mismos riesgos que en el modelo base.
- La longitud de contexto y los idiomas soportados no estan documentados.
- Aunque la licencia es apache-2.0, se recomienda revisar la licencia del modelo base Qwen/Qwen3.5-4B-Base antes de uso comercial.
- El ajuste de seguridad basado en juez puede introducir respuestas excesivamente restrictivas o rechazos falsos; no hay evaluacion publicada de falsos positivos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step715
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- repositorios, papers o demos adicionales: no disponible
