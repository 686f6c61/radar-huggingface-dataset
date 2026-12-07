# Rumiii/Qwen3-14B-Antic

## Resumen

Qwen3-14B-Antic es un ajuste fino de Qwen3-14B desarrollado por Rumiii que convierte descripciones de objetivos en lenguaje natural en planes de accion JSON estructurados y de multiples pasos. El nombre Antic responde a las siglas Agentic Navigation, Task Intelligence and Control. El modelo no ejecuta acciones: actua exclusivamente como planificador de orquestacion, generando un grafo de acciones que un runtime externo valida y ejecuta. Esta especializacion lo diferencia de los asistentes genericos de proposito general, ya que su salida esta restringida a un unico objeto JSON con acciones, dependencias y cadena de variables.

Tecnicamente se trata de un transformer decoder-only de 14.768.307.200 parametros (aproximadamente 14,8B), 40 capas y atencion GQA con 40 cabezas de consulta y 8 de clave/valor, heredado de la arquitectura Qwen3. El ajuste se realizo mediante QLoRA (base en 4 bits, rango 32) con Unsloth sobre una unica GPU NVIDIA T4 de 16 GB, y el adaptador se fusiono en los pesos bf16 originales. El contexto nativo es de 32.768 tokens, ampliable a 131.072 mediante YaRN, y opera en modo no-thinking por defecto.

Su relevancia actual radica en el auge de los sistemas agenticos: muchas arquitecturas de agentes necesitan un componente que traduzca intenciones de alto nivel en secuencias ejecutables con dependencias explicitas, puertas de verificacion y acciones de rollback. Este modelo cubre esa capa de planificacion con una licencia Apache-2.0 permisiva y un formato de salida estricto, lo que facilita su integracion en pipelines de automatizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), GQA 40Q/8KV, 40 capas |
| Parametros totales | 14.768.307.200 (aprox. 14,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens nativo; 131.072 con YaRN |
| Tipos de cuantizacion | no disponible en la model card; el repo publica pesos safetensors en bf16; al derivar de Qwen3-14B son aplicables las cuantizaciones estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | ingles (el modelo base es multilingue, pero el ajuste fino solo uso datos en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); repo de 29,5 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer decoder-only con 40 capas y atencion agrupada por consultas (40 cabezas Q, 8 cabezas KV). El ajuste fino se realizo con QLoRA sobre la base cuantizada en 4 bits, con rango 32, alpha 32 y dropout 0, aplicado a todas las proyecciones de atencion y MLP. Se uso el optimizador AdamW de 8 bits con tasa de aprendizaje 2e-4, programacion coseno y 5% de warmup, lote de 1 por dispositivo con 8 pasos de acumulacion de gradiente, entrenamiento en fp16 y fusion final en bf16. El calculo de perdida se limito al turno final del asistente, enmascarando los tokens de prompt, y las secuencias se procesaron completas sin truncamiento. Todo el entrenamiento cupo en una unica NVIDIA T4 de 16 GB.

Los datos de entrenamiento consisten en una unica epoca sobre el dataset Qapdex/agentic-foresight-actions-2k (1.800 conversaciones de entrenamiento y validacion, con el split de test reservado), complementado con unas 420 conversaciones generadas de identidad, saludos y capacidades, unas 240 conversaciones generadas de tool calling nativo para preservar la funcion de llamada a herramientas, 40 conversaciones de saludo seguido de plan y hasta 150 muestras de chat general como mezcla de replay. La cobertura tematica abarca 30 subsectores en 5 industrias: operaciones empresariales y SaaS, servicios financieros y legal tech, comercio electronico y logistica, salud y bioinformatica, e infraestructura inteligente y hosteleria. El modelo opera en modo no-thinking por defecto (enable_thinking=False en la plantilla) y devuelve el plan directamente sin bloque de razonamiento.

## Capacidades

- Descomposicion jerarquica de herramientas: divide un objetivo en entre 3 y 12 pasos ordenados y ejecutables.
- Seguimiento de dependencias: cada paso declara sus prerequisitos mediante depends_on_steps, sin referencias hacia delante.
- Paso de variables con consciencia de estado: los pasos consumen salidas anteriores a traves de variable_chain, por ejemplo {{step_1.output.instance_id}}.
- Acciones de rollback y compensacion: los pasos de riesgo se emparejan con flujos de mitigacion, como eliminar un grupo de seguridad temporal si falla una creacion de base de datos posterior.
- Puertas de verificacion: comprobaciones previas y posteriores alrededor de acciones criticas.
- Formato de salida estricto: un unico objeto JSON con las claves actions, dependencies y variable_chain, sin texto circundante.
- Tool calling nativo: conserva el formato `<tool_call>` de Qwen3 cuando se proporcionan herramientas a traves de la plantilla de chat.
- Generacion de texto conversacional general, preservada mediante la mezcla de replay.
- Capacidades multilingues del modelo base, aunque no reforzadas por el ajuste fino.

## Casos de uso

- Orquestacion de pipelines DevOps: dado un objetivo como desplegar una build en staging, verificar que esta activa y notificar al equipo, el modelo genera una secuencia con pasos de despliegue, verificacion y notificacion, mas un paso de teardown condicionado al fallo de validacion. El contexto de 32K permite incluir descripciones largas de infraestructura.
- Onboarding de empleados y cumplimiento: traduce un objetivo de alta de empleado en acciones encadenadas (crear cuenta, asignar permisos, registrar formacion obligatoria) con puertas de verificacion entre pasos, adecuado para flujos de RRHH y compliance.
- Automatizacion de logistica e inventario: genera planes de seguimiento de stock y monitorizacion de flota con dependencias explicitas, de modo que el runtime puede ejecutar pasos en paralelo cuando el grafo lo permite.
- Planificacion de operaciones clinicas y de instalaciones: produce secuencias para sincronizacion de historiales (EMR) o escalado de telemetria, con acciones de rollback para minimizar el impacto de fallos en entornos sensibles.
- Optimizacion energetica en infraestructura inteligente: convierte objetivos de ajuste de HVAC o mantenimiento industrial en grafos de acciones con verificaciones previas y posteriores, integrables en sistemas de gestion de edificios.
- Cumplimiento AML y facturacion multidivisa: estructura flujos de verificacion regulatoria y emision de facturas con pasos de validacion intermedios, apropiado por la cobertura del ajuste en servicios financieros y legal tech.
- Generacion de codigo de orquestacion: el JSON de salida puede alimentar directamente un motor de ejecucion propio o un framework de agentes, usando decodificacion greedy o temperatura <= 0,3 para maximizar la validez del formato.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se reportan puntuaciones de benchmark; solo se verifico el formato de salida (JSON valido, sin texto adicional) sobre muestras del split de test reservado del dataset.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 29-30 GB, por lo que requiere GPU con 32 GB o mas (A100 40 GB, H100, L40S).
- VRAM estimada en cuantizacion de 8 bits: en torno a 15-16 GB; en 4 bits: en torno a 8-10 GB, aunque la model card no publica cuantizaciones oficiales y habria que generarlas con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100, L40S para bf16; RTX 4090 (24 GB) viable en 8 bits o con cuantizacion; RTX 3090 y GPUs de 16 GB viables en 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y tarjetas de 16 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (>= 4.51.0), text-generation-inference (etiqueta tgi en el repo), vLLM, llama.cpp y Ollama previa conversion a GGUF.
- Latencia y throughput: no disponibles. El entrenamiento se realizo en una T4, pero no se publican mediciones de inferencia.
- Recomendacion de decodificacion: greedy (do_sample=False) o temperatura <= 0,3, con max_new_tokens suficiente para planes de hasta 12 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-Antic | 14,8B | 32.768 (131.072 con YaRN) | Planificacion agentica en JSON | Apache-2.0 | Hugging Face |
| Qwen3-14B (base) | 14,8B | 32.768 (131.072 con YaRN) | Proposito general, thinking/non-thinking | Apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct | 14,7B | 32.768 (128K con YaRN) | Instrucciones generales, tool calling | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la generacion anterior de Qwen, dado que no se dispone de datos de benchmarks del ajuste ni de otros ajustes equivalentes de planificacion agentica en la informacion proporcionada. El modelo base ofrece mayor generalidad y capacidades multilingues; Antic sacrifica generalidad por un formato de salida estricto y capacidades especificas de planificacion (dependencias, rollback, puertas de verificacion) que el base no garantiza de forma consistente.

## Limitaciones y advertencias

- El modelo solo planifica; no ejecuta acciones. Cualquier ejecucion debe realizarla un runtime externo que valide el grafo antes de actuar.
- No es apto para ejecucion no supervisada de planes en finanzas, salud, seguridad o sistemas de produccion.
- El ajuste fino se entreno exclusivamente en ingles; la fiabilidad de planificacion en otros idiomas no esta garantizada aunque el base sea multilingue.
- No se publican benchmarks, por lo que el rendimiento real en tareas de planificacion debe validarse en cargas de trabajo propias antes de desplegar.
- Riesgo de alucinacion inherente a los modelos de lenguaje: puede generar pasos, dependencias o variables inexistentes o inconsistentes; se recomienda validacion estricta del JSON y del grafo en el runtime.
- Sesgos conocidos: no disponibles en la model card; al derivar de Qwen3-14B hereda los sesgos del corpus de entrenamiento del base.
- Licencia Apache-2.0 permisiva para uso comercial, pero el autor no ofrece garantias sobre la idoneidad para entornos criticos.
- El modelo tiene un volumen de descargas bajo (218) y ningun like, lo que sugiere poca validacion por parte de la comunidad; conviene tratarlo con cautela en produccion.
- La model card esta truncada en el apartado de limitaciones, por lo que podrian existir advertencias adicionales del autor no recogidas aqui.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rumiii/Qwen3-14B-Antic
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Dataset de entrenamiento: https://huggingface.co/datasets/Qapdex/agentic-foresight-actions-2k
- Paper de referencia (arxiv:2505.09388): https://arxiv.org/abs/2505.09388
- Perfil del autor: https://huggingface.co/Rumiii
