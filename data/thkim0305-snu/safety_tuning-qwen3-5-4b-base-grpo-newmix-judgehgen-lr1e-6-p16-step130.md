# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step130

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step130 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) orientado a seguridad conversacional, entrenado sobre una mezcla de 15.456 prompts que combina consultas dañinas, benignas y de consejo dificil.

El ajuste emplea un juez externo Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, que asigna una nota de 0 a 4; la recompensa es 1 si la nota es 3 o 4 y 0 en caso contrario. El checkpoint corresponde a la actualización 130 de un total de 966 previstas, con hiperparámetros de lr 1e-6, coeficiente KL 0.001, 16 prompts x 8 muestras por actualización y rollouts de hasta 32.768 tokens (los rollouts truncados en el limite reciben recompensa 0).

Es relevante como referencia metodológica de alineamiento de seguridad con refuerzo online sobre un modelo base de 4B, aun sin evaluación pública de rendimiento: el autor lo declara explícitamente como research checkpoint. Además, la exportación solo contiene los tensores del modelo de texto (model.language_model.*), por lo que el encoder de visión no se ha actualizado y conserva los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 multimodal; el entrenamiento solo actualiza el modelo de texto, model.language_model.*) |
| Parametros totales | 4.205.751.296 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) con 4.205.751.296 parámetros totales según el Hub. El entrenamiento se realiza con GRPO online sobre una mezcla de prompts de seguridad denominada "newmix" (gap-fill y "values-as-knowledge"): 15.456 prompts en total, divididos en 6.741 dañinos, 5.533 benignos y 3.182 de consejo dificil.

La señal de recompensa proviene de un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2: el juez puntúa de 0 a 4 y la recompensa es binaria (1 si la nota es 3 o 4, 0 en caso contrario). Los hiperparámetros documentados son lr 1e-6, KL 0.001, 16 prompts con 8 muestras por actualización, rollouts de 32.768 tokens (los cortados por el limite reciben recompensa 0), semilla 42 y la infraestructura slime Megatron. El checkpoint corresponde a la actualización 130 (iteración 129 de Megatron) de las 966 previstas.

La exportación incluye únicamente los tensores del modelo de texto (model.language_model.*); los tensores ajenos a ese prefijo, como el encoder de visión, son los del modelo base. El autor lo etiqueta como "Research checkpoint".

## Capacidades

- Generación de texto y razonamiento conforme a la base Qwen3.5-4B-Base; la model card del checkpoint no documenta capacidades adicionales.
- Ajuste específico para seguridad conversacional: moderación de prompts dañinos, gestión de solicitudes benignas y de consejo dificil según el Model Spec v2 del juez de entrenamiento.
- Soporte de modo razonamiento: la model card menciona rollouts largos (hasta 32.768 tokens) y el tag `reasoning`; no se detalla el uso de etiquetas think.
- Capacidades multimodales (visión): no confirmadas para este checkpoint, ya que los tensores fuera de model.language_model.* son los del modelo base sin actualizar.
- Tool calling, function calling, agentes, multilingüismo: no documentados en la información disponible.

## Casos de uso

- Evaluación académica de métodos de RLHF/RL seguro: este checkpoint documenta un experimento reproducible (seed 42, hiperparámetros publicados) de GRPO con juez automático sobre 4B, útil para comparar estrategias de recompensa en investigaciones de alineamiento.
- Investigación en moderación de contenido: la mezcla de 6.741 prompts dañinos frente a 5.533 benignos permite estudiar el equilibrio entre rechazo seguro y falso rechazo, un problema habitual en modelos safety-tuned.
- Estudio de consejo dificil: los 3.182 prompts de consejo dificil del mix son un caso de uso concreto para evaluar si el modelo ofrece orientación prudente en dominios sensibles (salud, finanzas, legal) sin sobre-rechazar.
- Generación sintética de datos de seguridad: como modelo afinado en seguridad, puede emplearse para etiquetar o reescribir respuestas inseguras y construir datasets de entrenamiento para modelos más grandes.
- Ajuste posterior supervisado (SFT) sobre el checkpoint: al partir de un modelo de 4B en safetensors con licencia Apache-2.0, es viable continuar el ajuste con datos propios en una sola GPU de 24 GB para obtener un modelo de seguridad de dominio específico.
- Comparación de jueces de recompensa: el detalle del juez Qwen3.8-27B y H-Gen permite reproducir el mismo pipeline de evaluación con otros modelos base y medir la transferencia del método.
- Despliegue en entornos con requisitos de licencia permisiva: Apache-2.0 sin restricciones de uso comercial declaradas en el Hub, aunque el autor lo califica como research checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de seguridad (por ejemplo, tasas de cumplimiento en conjuntos tipo HarmBench o XSTest) ni resultados en MMLU, GSM8K, HumanEval o similares para este checkpoint.

## Requisitos de hardware

- VRAM estimada en inferencia: alrededor de 8,5 GB en FP16/BF16 para los 4.205.751.296 parámetros; cerca de 4,5-5 GB en cuantización de 8 bits y 2,8-3,5 GB en cuantización de 4 bits (estimación propia a partir del recuento de parámetros, no facilitada por el autor).
- GPU recomendadas: para investigación y entrenamiento continuado, A100 40/80 GB o H100; para inferencia, L40S, A10G, A6000 o cualquier GPU con 16 GB o más de VRAM.
- GPU de consumo: cabe en RTX 4090, RTX 4080, RTX 3090 y RTX 4070 Ti Super en cuantización de 4 u 8 bits; en RTX 4060 Ti 16 GB también en 4 bits.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser safetensors de arquitectura Qwen3.5, en principio compatibles con transformers, vLLM y TGI, pero no hay confirmación del autor ni del Hub.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step130 | 4,21 B | no disponible | no disponible | Apache-2.0 | Hub (0 descargas, 0 likes) |
| Qwen/Qwen3.5-4B-Base | 4,21 B | no disponible en la información | no disponible | Apache-2.0 (en el modelo base, según el Hub) | Hub oficial de Qwen |
| Otros modelos safety-tuned de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base: el checkpoint añade 130 pasos de GRPO sobre el modelo base sin tocar los componentes fuera del modelo de texto, por lo que la diferencia observable deberia concentrarse en el comportamiento de seguridad en conversación. No hay otra información de referencia que permita comparar con modelos de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta explícitamente como "Research checkpoint" y corresponde a la actualización 130 de 966, es decir, a un punto intermedio del entrenamiento; no es un modelo final destinado a producción.
- Sin métricas: no hay benchmarks publicados, ni de seguridad ni de calidad general, por lo que no hay evidencia cuantitativa del efecto del ajuste.
- Modo de recompensa binario y juez automático: el entrenamiento depende de las notas de un juez Qwen3.8-27B con Model Spec v2; la calidad del comportamiento hereda los sesgos y errores del juez y del prompt H-Gen.
- Posible sobre-rechazo: la mezcla de entrenamiento equilibra 6.741 prompts dañinos con 5.533 benignos, pero el efecto sobre falsos positivos en conversación no está medido.
- Encoder de visión sin actualizar: los tensores fuera de model.language_model.* son los del modelo base, por lo que las capacidades multimodales no se han ajustado para seguridad.
- Idiomas no documentados: la model card no especifica idiomas soportados; la seguridad en idiomas distintos del inglés puede degradarse.
- Riesgo de alucinación y sesgos: típico de modelos de 4B, no evaluado en esta publicación.
- Licencia Apache-2.0: permite uso comercial según la licencia del Hub, pero no hay declaración del autor sobre idoneidad para uso comercial; la naturaleza de research checkpoint debe tenerse en cuenta en producción.
- Despliegue no verificado: el Hub no declara pipeline ni formato GGUF; la compatibilidad con threads de inferencia no está confirmada.

## Enlaces

- [Hugging Face — Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step130](https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step130)
- [Modelo base Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- No se han proporcionado en la búsqueda otros enlaces (papers, blogs, repositorios, demos) asociados a este checkpoint.
