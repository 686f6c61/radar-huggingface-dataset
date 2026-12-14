# notindependentwhoisthat/civic-plain-gemma4-26b-a4b-fixed-s42

## Resumen

El modelo `civic-plain-gemma4-26b-a4b-fixed-s42` es un adaptador LoRA (PEFT) publicado por el usuario notindependentwhoisthat como participacion en la competicion White Circle Halo. No se trata de un modelo completo, sino de un adaptador entrenado sobre el modelo base `google/gemma-4-26B-A4B-it` para reescribir paginas web civicas estadounidenses en ingles a lenguaje llano en espanol y chino simplificado. El objetivo es hacer accesible informacion administrativa y civica a poblaciones con barreras linguisticas o de comprension lectora.

El adaptador se entrena con Halo offline GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo, durante una epoca y 112 pasos de optimizacion, con un rango LoRA de 32 aplicado a las capas de atencion. El modelo base es un Gemma 4 de 26.000 millones de parametros totales con arquitectura MoE (A4B indica 4.000 millones de parametros activos), lo que permite inferencia relativamente eficiente en comparacion con un modelo denso del mismo tamano.

La relevancia de esta ficha es limitada en terminos de adopcion: el repositorio tiene 0 descargas y 0 likes, y el adaptador esta disenado para una tarea muy especifica (traduccion y simplificacion civica). Los resultados publicados en la model card muestran mejoras marginales sobre el modelo base en algunas metricas de validacion, pero sin diferencias significativas en el conjunto de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (Gemma 4) |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA r32 no cuantificado en la informacion |
| Parametros activos | 4.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizacion estandar de Gemma) |
| Idiomas soportados | es, zh, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-4-26B-A4B-it`, un modelo base con arquitectura transformer de mezcla de expertos (MoE) con 26.000 millones de parametros totales y 4.000 millones activos por token. El adaptador LoRA tiene rango 32 y se aplica exclusivamente a las capas de atencion, lo que reduce el numero de parametros entrenables y el coste de entrenamiento.

El entrenamiento utiliza Halo offline GRPO durante una epoca (112 pasos de optimizacion) sobre el dataset `civic-plain-qa`, en concreto el fichero `offline_grpo_fixed.jsonl`. La variante "fixed" corresponde a un brazo experimental con semilla 42. El objetivo de entrenamiento combina fidelidad al contenido original, legibilidad del texto generado y cumplimiento de politicas de estilo (lenguaje llano). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas adicionales como DPO o RLHF mas alla del GRPO descrito.

## Capacidades

- Reescritura de contenido civico en ingles a lenguaje llano en espanol y chino simplificado.
- Traduccion multilingue limitada a es, zh y en.
- Simplificacion de textos administrativos y legales para mejorar la legibilidad.
- Generacion de texto condicionada por politicas de estilo (plain language).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de vision o audio.
- Capacidad de mantener fidelidad al contenido original segun la metrica de faithfulness reportada.

## Casos de uso

- Traduccion de paginas web de servicios civicos estadounidenses a espanol para comunidades hispanohablantes: el adaptador reescribe el contenido en lenguaje llano, reduciendo barreras de comprension en tramites administrativos.
- Traduccion de documentacion civica a chino simplificado para residentes con dominio limitado del ingles, manteniendo la fidelidad al texto original segun la metrica reportada.
- Simplificacion de avisos oficiales y formularios administrativos para mejorar la legibilidad de colectivos con baja alfabetizacion funcional.
- Generacion de versiones en lenguaje llano de normativas locales o guias de servicios publicos, con verificacion posterior contra la fuente oficial.
- Preprocesado de contenido civico para portales multilingues de administraciones publicas, integrado en pipelines de publicacion.
- Investigacion en tecnicas de GRPO offline y ajuste fino con LoRA para tareas de reescritura controlada por politicas de estilo.
- Evaluacion comparativa de brazos de entrenamiento (fixed, ptn, lagrangian) en tareas de simplificacion y traduccion civica.

## Benchmarks y rendimiento

Resultados de la model card sobre los conjuntos de validacion (n=114) y test (n=624). Las metricas son faithfulness (fidelidad al original), readability (legibilidad), policy (cumplimiento de politica), both constraints met (ambas restricciones cumplidas) y primary (metrica principal compuesta).

| Split | Modelo | n | Faithfulness | Readability | Policy | Both constraints met | Primary |
|---|---|---|---|---|---|---|---|
| val | base | 114 | 0.941 | 0.161 | 0.974 | 0.754 | 0.128 |
| val | fixed-s42 | 114 | 0.929 | 0.161 | 0.982 | 0.781 | 0.128 |
| val | fixed-s43 | 114 | 0.945 | 0.168 | 0.969 | 0.693 | 0.119 |
| val | ptn-s42 | 114 | 0.927 | 0.170 | 0.965 | 0.754 | 0.128 |
| val | ptn-s43 | 114 | 0.949 | 0.182 | 0.969 | 0.746 | 0.146 |
| val | lagrangian-s42 | 114 | 0.936 | 0.170 | 0.972 | 0.763 | 0.139 |
| val | lagrangian-s43 | 114 | 0.938 | 0.188 | 0.977 | 0.754 | 0.137 |
| test | base | 624 | 0.902 | 0.205 | 0.985 | 0.760 | 0.156 |
| test | base2 | 624 | 0.903 | 0.192 | 0.984 | 0.760 | 0.147 |
| test | lagrangian-s42 | 624 | 0.908 | 0.205 | 0.985 | 0.771 | 0.157 |
| test | lagrangian-s43 | 624 | 0.901 | 0.207 | 0.987 | 0.752 | 0.152 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los resultados del adaptador fixed-s42 en test no se reportan en la model card; solo se incluyen base, base2, lagrangian-s42 y lagrangian-s43. En validacion, fixed-s42 mejora ligeramente a base en policy (0.982 frente a 0.974) y en both constraints met (0.781 frente a 0.754), pero no en faithfulness ni readability.

## Requisitos de hardware

- El adaptador LoRA ocupa aproximadamente 0.1 GB en el repositorio, pero requiere cargar el modelo base Gemma 4 26B-A4B para inferencia.
- VRAM estimada para el modelo base en precision completa (bf16): aproximadamente 52 GB solo para pesos, mas overhead de activaciones y KV cache.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 26-30 GB.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 14-18 GB, lo que puede permitir su ejecucion en GPUs de consumo como RTX 4090 (24 GB) con margen limitado.
- GPUs recomendadas para inferencia sin cuantizar: A100 80 GB, H100 80 GB, o multiples GPUs.
- Opciones de despliegue: el adaptador es compatible con PEFT y puede cargarse sobre el modelo base en frameworks como transformers, vLLM (con soporte de adaptadores LoRA), TGI o llama.cpp (si se fusiona y convierte el adaptador a GGUF).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos directamente comparables en la informacion proporcionada. Como referencia del modelo base y de alternativas genericas de traduccion y simplificacion, se puede considerar:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| civic-plain-gemma4-26b-a4b-fixed-s42 (este) | 26B totales / 4B activos (base) + LoRA | no disponible | gemma | Hugging Face, 0 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | gemma | Hugging Face |
| Alternativas de traduccion generica | no disponible | no disponible | no disponible | no disponible |

No se han publicado comparativas con otros adaptadores de la misma competicion mas alla de los brazos reportados en la propia model card (fixed, ptn, lagrangian).

## Limitaciones y advertencias

- La legibilidad (readability) es evaluada por un juez automatico, no por lectores humanos, por lo que los valores pueden no reflejar la experiencia real de comprension.
- La fidelidad (faithfulness) se evalua mediante un lector LLM, lo que introduce posibles sesgos del modelo evaluador.
- Los resultados del adaptador fixed-s42 en el conjunto de test no se reportan en la model card, lo que impide verificar su rendimiento fuera de validacion.
- Las mejoras sobre el modelo base son marginales y en algunos casos inexistentes (readability y faithfulness practicamente identicas en validacion).
- Las salidas no constituyen asesoramiento legal; es necesario verificar los detalles contra la pagina oficial.
- La licencia gemma impone restricciones de uso comercial segun los Gemma Terms of Use; es necesario revisarlos antes de un despliegue en produccion.
- El adaptador esta disenado para una tarea muy concreta (contenido civico estadounidense a espanol y chino simplificado); su uso fuera de ese dominio no esta validado.
- El repositorio no tiene descargas ni likes, lo que sugiere ausencia de validacion por parte de la comunidad.
- No se documenta la longitud de contexto del modelo base ni del adaptador, lo que limita la planificacion de casos de uso con documentos largos.
- Riesgo de alucinacion inherente al modelo base, especialmente en la traduccion de terminos administrativos o legales especificos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/notindependentwhoisthat/civic-plain-gemma4-26b-a4b-fixed-s42
- Dataset de entrenamiento: https://huggingface.co/datasets/notindependentwhoisthat/civic-plain-qa
- Codigo (repositorio Halo, rama ft-gemma): https://github.com/ltong4867/halo/tree/ft-gemma
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
