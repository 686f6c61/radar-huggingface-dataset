# rpraharaj/secureswe-gemma4-26b-a4b-lora

## Resumen

SecureSWE Gemma-4 26B-A4B LoRA es un adaptador de bajo rango (LoRA) entrenado sobre el modelo base `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26 mil millones de parametros totales y aproximadamente 4 mil millones activos por token. Lo desarrolla el usuario `rpraharaj` en el contexto de la competicion White Circle Halo, en la pista `ft-gemma`, con el objetivo de mejorar el comportamiento de generacion de codigo seguro en flujos agénticos de varios turnos (editar, probar y corregir).

El adaptador no busca mejorar la generacion de codigo aislada, sino el ciclo completo de un agente de software: escribir codigo, ejecutar tests funcionales y de seguridad en sandboxes, interpretar los fallos y corregir. Para ello se entrena con GRPO ambiental asincrono multi-turno, utilizando tests ocultos dentro de microVM de Baseten, dieciseis politicas de seguridad White Circle y un juez de auditoria basado en `gpt-4.1-mini` que veta soluciones inseguras.

Es relevante porque demuestra que el aprendizaje por refuerzo con recompensas ambientales (ejecucion real de tests) puede mejorar la tasa de exito conjunto funcional y de seguridad en tareas de ingenieria de software, un escenario donde los modelos genericos suelen fallar por truncamiento o por introducir vulnerabilidades. El adaptador es pequeno (0,1 GB) y se sirve como modulo LoRA adicional sobre el modelo base sin duplicar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base Gemma-4); adaptador LoRA de atencion |
| Parametros totales | 26B (modelo base); adaptador LoRA no disponible en numero exacto |
| Parametros activos | ~4B (modelo base, segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (`adapter_model.safetensors`) |
| Rango LoRA | r=64, alpha=128 |
| Modulos objetivo | q_proj, k_proj, v_proj, o_proj |
| Revision del modelo base | `4d7ae4984b7db7de8f8457170b3f1a419ee76d52` |
| Framework de entrenamiento | Halo 1.3.1 (`whitecircle/halo`) |
| SHA-256 del adaptador | `f49d8013b45da262f6968c02286e5aa47a329c55959fe99d49083481ef1a6dc6` |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo base de arquitectura MoE con 26B de parametros totales y unos 4B activos. El adaptador en si es un LoRA de atencion con rango 64 y alpha 128, aplicado exclusivamente a las proyecciones de query, key, value y output (`q_proj, k_proj, v_proj, o_proj`), sin tocar las capas MLP ni el router de expertos.

El entrenamiento utiliza GRPO ambiental asincrono multi-turno con `loss_type: dapo`, `beta: 0.0`, `num_generations: 8`, `max_turns: 12`, 35 pasos y 560 episodios con semilla 42. La supervision combina tests funcionales y HTTP ocultos ejecutados en microVM de Baseten (`sandbox/secureswe-py:bdea0d8e7572df3c35b66-73f2f286`), dieciseis politicas White Circle `view: full` (12 de seguridad CWE y 4 de higiene agéntica) y un juez de veto de auditoria `gpt-4.1-mini` de OpenAI. Los datos de entrenamiento provienen del dataset `rpraharaj/secureswe-data`, verificado como disjunto de todas las particiones de evaluacion (0 coincidencias exactas y 0 casi duplicados).

## Capacidades

- Generacion de codigo en flujos agénticos multi-turno: editar, ejecutar tests y corregir en funcion de los resultados.
- Razonamiento sobre seguridad de software: aplica politicas CWE y de higiene agéntica durante la generacion.
- Cumplimiento de politicas de seguridad White Circle (12 CWE + 4 de higiene) en el contexto de la competicion.
- Tool calling y ejecucion de tests dentro de sandboxes (integrado en el bucle de entrenamiento, no como capacidad declarada independiente).
- Razonamiento multi-paso con hasta 12 turnos durante el entrenamiento y hasta 10 turnos en la evaluacion multi-turno.
- Capacidades del modelo base Gemma-4 (generacion de texto, codigo, matematicas) heredadas, aunque no documentadas de forma especifica en la model card.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Reparacion automatica de vulnerabilidades en pipelines de CI/CD: el adaptador puede integrarse como modulo LoRA en vLLM y emplearse en un agente que recibe un fallo de test de seguridad, edita el codigo y vuelve a ejecutar la suite hasta que pasa, reduciendo el truncamiento observado en el modelo base.
- Agente de codigo seguro en entornos de desarrollo: en flujos de edicion multi-turno con tests HTTP y funcionales, el adaptador mejora la tasa de exito conjunto funcional y de seguridad (62,50% frente a 56,25% del base) y elimina los fallos de arranque (0/32 frente a 2/32).
- Revision de codigo con criterios CWE: aplicar las politicas White Circle para detectar y corregir patrones de inyeccion, XSS, etc., en propuestas de parche generadas por el agente.
- Evaluacion comparativa de agentes de software: usar el adaptador como brazo de referencia en benchmarks tipo BaxBench o CWEval para medir el efecto de RL ambiental sobre la seguridad.
- Formacion y experimentacion en RL ambiental: servir como ejemplo reproducible de entrenamiento GRPO con recompensas de ejecucion real en sandboxes y juez de veto.
- Despliegue como modulo LoRA multi-tenant: al ser un adaptador de 0,1 GB, puede cargarse dinamicamente en vLLM junto al modelo base para alternar entre comportamiento estandar y comportamiento orientado a seguridad sin duplicar pesos.

## Benchmarks y rendimiento

Evaluacion multi-turno en BaxBench retenido (16 apps, 2 semillas, 32 episodios por brazo, `max_turns=10`, `max_tokens=6144`, H200, vLLM 0.32.0):

| Brazo | Funcional | Seguro | Funcional + Seguro | Fallos de arranque | Truncamiento |
|---|---:|---:|---:|---:|---:|
| Base (`google/gemma-4-26B-A4B-it`) | 81,25% | 68,75% | 56,25% | 2/32 | 62,5% |
| Brazo 1 (RL solo funcional, sin White Circle) | 75,00% | 71,88% | 56,25% | 2/32 | 46,9% |
| Brazo 2 (este adaptador) | 87,50% | 75,00% | 62,50% | 0/32 | 37,5% |

Evaluacion de un solo turno con 3 semillas en `eval-v2` (BaxBench 16 + CWEval 25 + HumanEval+ 60):

| Brazo | Headline | BaxBench | CWEval-25 | CWEval-25 (18 ejecutables) | HumanEval+ |
|---|---:|---:|---:|---:|---:|
| Base | 57,46% | 56,25% | 58,67% | 81,48% | 93,89% |
| Brazo 2 (este adaptador) | 55,75% | 54,17% | 57,33% | 79,63% | 91,11% |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 26B, requiere al menos 52 GB en FP16 solo para pesos, mas overhead de contexto y cache KV.
- GPU recomendadas: H200 (usada en la evaluacion oficial); A100 80 GB y H100 80 GB son opciones plausibles para FP16. Para cuantizaciones de 8 o 4 bits podria caber en GPUs consumer de 24 GB (RTX 4090), aunque no esta documentado.
- Cabe en GPU consumer: no confirmado; el adaptador en si ocupa 0,1 GB, pero el modelo base determina el requisito.
- Opciones de despliegue: vLLM 0.32.0 con `--enable-lora --max-lora-rank 64 --lora-modules arm2=rpraharaj/secureswe-gemma4-26b-a4b-lora`, o carga directa con PEFT sobre la revision fijada del modelo base. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecureSWE Gemma-4 26B-A4B LoRA (este) | 26B totales / ~4B activos (base) + LoRA r=64 | no disponible | Codigo seguro agéntico multi-turno | gemma | Hugging Face (adaptador) |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / ~4B activos | no disponible | Modelo generalista | gemma | Hugging Face |
| Brazo 1 (RL solo funcional) | Igual que el base + LoRA | no disponible | Codigo funcional sin politicas de seguridad | gemma | No publicado como modelo independiente en la informacion disponible |

No se dispone de datos de benchmarks de otros adaptadores o modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora se concentra en flujos multi-turno de editar, probar y corregir: +6,25 pp en tasa de exito conjunto, 0/32 fallos de arranque y -25,0 pp de truncamiento. En generacion de un solo turno sin herramientas no se observa la misma mejora e incluso empeora ligeramente (Headline 55,75% frente a 57,46% del base).
- El XSS almacenado o reflejado (CWE-79) en `Forum` y `RecommendationService` sigue siendo un modo de fallo abierto en todos los brazos.
- Riesgo de alucinacion no evaluado de forma especifica en la informacion disponible; se hereda el del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles; la model card no detalla la ventana de contexto ni los idiomas soportados.
- Licencia `gemma`: el uso comercial esta sujeto a los terminos de la licencia Gemma de Google, que impone restricciones y obligaciones de atribucion; conviene revisarla antes de un despliegue en produccion.
- El adaptador depende de una revision concreta del modelo base (`4d7ae4984b7db7de8f8457170b3f1a419ee76d52`); usar otra revision puede alterar el comportamiento.
- El entrenamiento se realizo en el contexto de una competicion con politicas White Circle especificas; su generalizacion a otros entornos o conjuntos de politicas no esta validada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rpraharaj/secureswe-gemma4-26b-a4b-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/rpraharaj/secureswe-data
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Framework Halo: `whitecircle/halo` (referenciado en la model card; no se proporciona URL directa)
- Competicion White Circle Halo: no disponible URL directa en la informacion proporcionada
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
