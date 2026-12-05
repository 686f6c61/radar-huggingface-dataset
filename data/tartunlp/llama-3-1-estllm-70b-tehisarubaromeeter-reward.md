# tartuNLP/Llama-3.1-EstLLM-70B-TehisaruBaromeeter-Reward

## Resumen

Llama-3.1-EstLLM-70B-TehisaruBaromeeter-Reward es un modelo de recompensa (reward model) desarrollado por el grupo de investigacion tartuNLP de la Universidad de Tartu. Se construye mediante fine-tuning supervisado a partir del checkpoint instructivo tartuNLP/Llama-3.1-EstLLM-70B-Instruct-0826, que a su vez deriva de la familia Llama 3.1 de Meta con preentrenamiento continuado y post-entrenamiento orientados al estonio. El modelo devuelve un valor escalar para la ultima respuesta del asistente en una conversacion dada, de forma que valores mas altos indican respuestas preferidas por humanos.

Su proposito es modelar las preferencias humanas recogidas en la plataforma Tehisaru Baromeeter (un sistema de evaluacion de asistentes en estonio) combinadas con el dataset HelpSteer3 de NVIDIA. Esto lo convierte en una pieza util para RLHF, evaluacion automatica de respuestas y ranking de candidatos generados por otros modelos, especialmente en el dominio del estonio y en contextos bilingues estonio-ingles.

Con 69.503.041.536 parametros (aproximadamente 70B) y un repositorio de 139 GB en safetensors, es un modelo de gran tamano pensado para despliegues con GPU de datacenter. Su licencia es Llama 3.1, lo que impone las restricciones habituales de la familia Llama para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con cabeza de clasificacion de regresion (num_labels=1) |
| Parametros totales | 69.503.041.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Llama 3.1, sin confirmar en la model card) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizacion posible via herramientas externas) |
| Idiomas soportados | et (estonio), en (ingles) |
| Licencia | llama3.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint instructivo EstLLM 70B, que es un Llama 3.1 70B sometido a preentrenamiento continuado y post-entrenamiento para reforzar capacidades en estonio. Sobre esa base se anade una cabeza de clasificacion con una sola etiqueta (`num_labels=1`) que produce un logit escalar por conversacion, interpretado como puntuacion de recompensa de la ultima respuesta del asistente. La atencion puede ejecutarse con FlashAttention 2 segun el ejemplo de la model card.

El entrenamiento combina datos de preferencias recogidos de forma colaborativa en la plataforma Tehisaru Baromeeter con el dataset nvidia/HelpSteer3. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF sobre el reward model. La innovacion principal es el uso de preferencias humanas reales en estonio para alinear el modelo con juicios de calidad en ese idioma, un recurso escaso en la comunidad.

## Capacidades

- Puntuacion de recompensa: devuelve un escalar por conversacion que refleja la preferencia humana sobre la ultima respuesta del asistente.
- Ranking de respuestas: permite ordenar multiples candidatos generados para el mismo contexto comparando sus puntuaciones.
- Evaluacion automatica: util como metrica de calidad en pipelines de generacion en estonio e ingles.
- Soporte bilingue estonio-ingles en la evaluacion de respuestas.
- Integracion con transformers mediante `AutoModelForSequenceClassification` y `apply_chat_template`.
- Compatible con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No es un modelo generativo: no produce texto, solo puntuaciones.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- RLHF y alineacion: usar el modelo como reward model en un bucle de optimizacion (PPO, DPO con reetiquetado) para ajustar un LLM generativo en estonio, aprovechando las preferencias recogidas en Tehisaru Baromeeter.
- Evaluacion automatica de asistentes en estonio: puntuar respuestas de un chatbot desplegado y detectar regresiones de calidad sin necesidad de anotacion humana continua, gracias a su entrenamiento sobre preferencias reales del idioma.
- Ranking de candidatos en generacion: dado un prompt, generar N respuestas con un modelo generativo y seleccionar la de mayor puntuacion del reward model, una tecnica de best-of-N sampling para mejorar la calidad final.
- Filtrado de datos de entrenamiento: puntuar pares instruccion-respuesta de un corpus y descartar los de baja calidad antes de usarlos en fine-tuning, reduciendo ruido en el dataset.
- Control de calidad en produccion: monitorizar conversaciones reales de un asistente y marcar aquellas con puntuaciones bajas para revision humana, priorizando el esfuerzo de anotacion.
- Investigacion en preferencias multilingues: comparar la sensibilidad del modelo a respuestas en estonio frente a ingles y estudiar sesgos de preferencia en modelos multilingues.
- Benchmarking interno de LLMs: usar el reward model como juez complementario a evaluaciones con LLM-as-a-judge, aportando una senal entrenada especificamente con preferencias humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): en torno a 139 GB solo para pesos, mas overhead de activaciones y cache KV, por lo que se recomienda un nodo multi-GPU.
- GPU recomendadas: 2x A100 80GB o 2x H100 80GB en bf16; una sola H100 80GB no es suficiente para pesos completos sin cuantizacion.
- Cuantizacion: con 8 bits cabria en aproximadamente 70 GB (una A100/H100 80GB); con 4 bits en torno a 35-40 GB, lo que permitiria ejecutarlo en una RTX 6000 Ada o A6000 de 48 GB, aunque la cuantizacion no esta documentada oficialmente para este checkpoint.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 sin cuantizacion agresiva a 4 bits y offloading, con latencia muy degradada.
- Opciones de despliegue: transformers con `device_map="auto"` y FlashAttention 2 segun la model card; text-embeddings-inference aparece en los tags; vLLM y TGI no estan confirmados para este checkpoint de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tipo |
|---|---|---|---|---|---|
| tartuNLP/Llama-3.1-EstLLM-70B-TehisaruBaromeeter-Reward | 69,5B | no disponible | et, en | llama3.1 | Reward model |
| nvidia/Llama-3.1-Nemotron-70B-Reward | ~70B | no disponible | en (principalmente) | llama3.1 | Reward model |
| RLHFlow/Llama-3.1-8B-Reward | ~8B | no disponible | en | llama3.1 | Reward model |
| Skywork/Skywork-Reward-Llama-3.1-8B | ~8B | no disponible | en | llama3.1 | Reward model |

La comparativa se basa en caracteristicas generales de la categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. La principal diferencia de este modelo es su especializacion en estonio y el uso de preferencias humanas recogidas en una plataforma propia, frente a alternativas mayoritariamente centradas en ingles.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse sobre preferencias recogidas en una plataforma concreta (Tehisaru Baromeeter), puede heredar sesgos de los anotadores y de la distribucion de prompts de esa plataforma.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero la puntuacion puede no correlacionar con la calidad real en dominios alejados del entrenamiento (por ejemplo, codigo, matematicas o jerga tecnica).
- Limitaciones de idioma: el soporte esta declarado para estonio e ingles; su comportamiento en otros idiomas no esta garantizado.
- Restricciones de licencia: la licencia llama3.1 impone condiciones de uso comercial, requisitos de atribucion y politicas de uso aceptable de Meta; es necesario revisarlas antes de un despliegue en produccion.
- Uso previsto restringido: es un reward model, no un modelo de chat; usarlo como generador daria resultados incorrectos.
- Dependencia del checkpoint base: cualquier limitacion del EstLLM 70B Instruct subyacente (conocimiento, sesgos) se traslada a las puntuaciones.
- Sin datos de benchmarks publicos en la informacion disponible, por lo que la validacion en el caso de uso concreto es imprescindible antes de confiar en sus puntuaciones.
- El ejemplo de la model card muestra puntuaciones negativas; la escala absoluta no es interpretable directamente, solo el orden relativo entre respuestas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-TehisaruBaromeeter-Reward
- Modelo base: https://huggingface.co/tartuNLP/Llama-3.1-EstLLM-70B-Instruct-0826
- Plataforma Tehisaru Baromeeter: https://baromeeter.tartunlp.ai/
- Dataset HelpSteer3: https://huggingface.co/datasets/nvidia/HelpSteer3
- Paper EstLLM (arXiv): https://arxiv.org/abs/2603.02041
