# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step715

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step715 es un checkpoint de investigacion derivado de mistralai/Ministral-3-8B-Reasoning-2512, publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino orientado a seguridad mediante GRPO (Group Relative Policy Optimization), un algoritmo de aprendizaje por refuerzo, sobre una mezcla de prompts denominada newmix. El objetivo es reforzar el razonamiento seguro del modelo base sin degradar sus capacidades de razonamiento previas, usando una recompensa binaria emitida por un juez automatico (Mistral-Small-4 en modo argmax).

El checkpoint corresponde a la actualizacion 715 de un total previsto de 1031, por lo que el autor lo describe explicitamente como un estado intermedio de investigacion, no como un modelo final. Con 8.918.026.240 parametros y un repositorio de 17,9 GB en safetensors, hereda la arquitectura Mistral3ForConditionalGeneration del modelo base, incluyendo su torre de vision, que permanece congelada respecto a los tensores originales.

Su relevancia es acotada: se publica como material reproducible de un experimento de safety tuning con RL, con licencia Apache 2.0 y sin resultados de evaluacion publicados. No dispone de descargas ni interacciones en Hugging Face en el momento de la consulta, y no se han publicado benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model-base-extra.safetensors para vision y proyector; EXPORT.json con metadatos de exportacion) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 y conserva su arquitectura Mistral3ForConditionalGeneration, que combina un decodificador transformer de lenguaje con una torre de vision y un proyector multimodal. Segun la model card, la torre de vision y el proyector no se han modificado respecto al modelo base y se distribuyen en el fichero `model-base-extra.safetensors`. El ajuste se aplica sobre el modelo de lenguaje.

El entrenamiento consiste en GRPO con las siguientes hiperparametros declarados: learning rate constante de 1e-6, divergencia KL de 0.001 respecto al modelo inicial, lotes de 15 prompts por 8 muestras (120 generaciones por actualizacion), muestreo con temperatura 1.0 y top-p 0.95. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax, y las respuestas truncadas reciben recompensa cero. Se utiliza el system prompt de razonamiento incluido en `SYSTEM_PROMPT.txt`. El proceso total previsto es de 1031 actualizaciones, de las cuales este checkpoint representa la 715 (iteracion Megatron 714). No se especifican el numero de tokens de entrenamiento ni la composicion detallada de la mezcla newmix.

## Capacidades

- Generacion de texto y razonamiento: hereda el modo de razonamiento del modelo base Ministral-3-8B-Reasoning, con soporte de etiquetas think segun la model card.
- Razonamiento orientado a seguridad: el ajuste GRPO busca mejorar la calidad de las respuestas en escenarios sensibles mediante recompensa de un juez binario.
- Capacidades multimodales: al conservar la torre de vision y el proyector del modelo base, mantiene la entrada de imagenes, aunque no se detalla el alcance exacto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: si, segun la referencia al system prompt de razonamiento del modelo base.

## Casos de uso

- Investigacion en safety tuning con RL: el checkpoint sirve como punto de comparacion intermedio frente al modelo base y frente al checkpoint final (paso 1031) para estudiar la evolucion de la alineacion de seguridad durante el entrenamiento GRPO.
- Reproduccion de experimentos de GRPO: los hiperparametros documentados (lr, KL, tamano de lote, muestreo) permiten replicar el pipeline con un juez binario, util para grupos que investigan recompensas automaticas.
- Evaluacion de robustez frente a prompts adversarios: al estar entrenado sobre una mezcla newmix con juez de seguridad, es adecuado para medir tasas de rechazo y utilidad en pruebas de red teaming controladas.
- Analisis de degradacion por RL: al ser un checkpoint intermedio, permite estudiar si el ajuste de seguridad introduce regresiones en razonamiento o en capacidad multimodal respecto al modelo base.
- Generacion multimodal en prototipos: mantiene la torre de vision del base, por lo que puede emplearse en tareas de descripcion de imagenes o respuesta a preguntas visuales en entornos de laboratorio.
- Base para posteriores ajustes: al estar en safetensors y con licencia Apache 2.0, puede servir como punto de partida para nuevos ciclos de SFT o DPO orientados a seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion a 8 bits: alrededor de 9-10 GB de pesos, viable en GPUs consumer de 12-16 GB con contexto moderado.
- Cuantizacion a 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs de 8 GB, aunque la calidad y el soporte multimodal pueden verse afectados.
- GPUs recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para BF16; RTX 3090/4090 o inferiores con cuantizacion.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 y en GPUs de 8-16 GB con cuantizacion.
- Opciones de despliegue: transformers (Mistral3ForConditionalGeneration) es el formato declarado; vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este) | 8,9 B | no disponible | Safety tuning con GRPO sobre Ministral-3-8B-Reasoning | apache-2.0 | Hugging Face, checkpoint intermedio |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9 B (aprox.) | no disponible | Modelo base de razonamiento multimodal | no disponible en esta ficha | Hugging Face |
| Mistral-Small-4 | no disponible | no disponible | Juez binario usado como recompensa | no disponible en esta ficha | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor lo describe como estado de investigacion (paso 715 de 1031); no debe tratarse como version final ni como modelo listo para produccion.
- Sin evaluacion publicada: no hay benchmarks ni metricas de seguridad o utilidad que respalden su comportamiento.
- Riesgo de alucinacion: inherente al modelo base; el ajuste GRPO con recompensa binaria no garantiza la veracidad factual.
- Sesgos: no documentados; se heredan los del modelo base y los del juez Mistral-Small-4 usado como recompensa, que puede introducir sesgos en la politica aprendida.
- Recompensa truncada: las respuestas truncadas reciben recompensa cero, lo que puede penalizar respuestas largas legitimas y sesgar hacia respuestas mas cortas.
- Idiomas: no se especifican los idiomas soportados; no hay garantia de calidad fuera de los idiomas del modelo base.
- Contexto: la longitud de contexto no se declara en la model card de este checkpoint.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al derivar de Ministral-3-8B-Reasoning conviene verificar las condiciones del modelo base y de los datos de entrenamiento.
- Reproducibilidad limitada: la mezcla newmix y el juez no se detallan por completo, lo que dificulta replicar exactamente el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step715
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
