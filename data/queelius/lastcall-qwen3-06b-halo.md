# queelius/lastcall-qwen3-06b-halo

## Resumen

Lastcall-qwen3-06b-halo es un adaptador LoRA de rango 16 entrenado sobre Qwen/Qwen3-0.6B por Alexander Richard Towell (usuario @queelius) para la competición White Circle Halo. El modelo no es un LLM de propósito general, sino un adaptador especializado en dialogue state tracking (DST): dada una conversación entre un cliente y un sistema de reservas, debe identificar qué campos del estado de la reserva han cambiado (por ejemplo, fecha, tamano del grupo) y detectar ediciones extra o faltantes en la lista de cambios propuesta por el sistema.

La relevancia del adaptador reside en su caso de uso muy concreto: verificar de forma automática que un sistema de reservas ha aplicado exactamente los cambios solicitados por el cliente, sin omitir ni anadir campos. Sobre el modelo base Qwen3-0.6B, el adaptador mejora drasticamente la tarea: de 2/891 listas correctas en el modelo base a 762/891 en el modelo entrenado, segun la evaluacion del autor.

El adaptador se distribuye como pesos PEFT (safetensors), con licencia Apache 2.0 heredada del modelo base, y solo soporta ingles. No es un modelo para generar texto libre ni para razonamiento general, sino una pieza de un pipeline de validacion de estado de dialogo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre transformer decoder-only Qwen3-0.6B |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-0.6B; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con White Circle Halo 1.3.0 sobre Qwen/Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parametros. Se trata de un LoRA de rango 16 entrenado durante una epoca. El conjunto de entrenamiento consta de 8.960 preguntas derivadas de 2.452 turnos de dialogo. La tarea consiste en comparar las puntuaciones iniciales que Qwen asigna a "Yes" y "No" con el modo thinking desactivado para cada campo del estado del dialogo; cualquier campo extra o faltante hace fallar la peticion.

Los datos de entrenamiento adaptan Schema-Guided Dialogue y SGD-X de Google Research bajo licencia CC BY-SA 4.0, y se usa MultiWOZ 2.2 como test de transferencia separado. El adaptador utiliza el tokenizer del modelo base y el prompt definido en el codigo de evaluacion. No se menciona RLHF ni DPO; el entrenamiento es SFT (supervised fine-tuning) sobre la tarea de clasificacion campo a campo.

## Capacidades

- Verificacion de cambios de estado en dialogos de reservas: identifica si la lista de campos modificados coincide exactamente con los cambios solicitados.
- Deteccion de campos extra o faltantes en una propuesta de cambios.
- Clasificacion binaria por campo (Yes/No) usando las puntuaciones del modelo base con thinking desactivado.
- Transferencia limitada a dominios de dialogo similares (evaluada con MultiWOZ 2.2).
- Solo ingles.
- No soporta tool calling ni function calling de forma nativa.
- No esta disenado para generacion de texto libre, codigo, matematicas ni vision.

## Casos de uso

- Validacion de reservas en produccion: el adaptador actua como segunda comprobacion tras el sistema de reservas, verificando que los campos modificados (fecha, tamano del grupo, etc.) coinciden con lo solicitado por el cliente.
- Deteccion de ediciones no autorizadas: si el sistema cambia un campo adicional no pedido por el cliente (por ejemplo, el tamano del grupo al mover una fecha), el adaptador marca la peticion como fallida.
- Auditoria de dialogue state tracking: en pipelines de atencion al cliente, se usa para comprobar la coherencia del estado del dialogo antes de confirmar una transaccion.
- Test de regresion en sistemas de reservas: se integra en CI/CD para verificar que los cambios en el backend no introducen ediciones espurias en el estado de la reserva.
- Investigacion en DST: sirve como baseline especializado y reproducible para tareas de verificacion de estado sobre SGD-X y MultiWOZ 2.2.
- Filtrado previo en sistemas de agentes: descarta peticiones con cambios inconsistentes antes de pasarlas a un modelo mayor o a un humano.

## Benchmarks y rendimiento

| Metrica | Base | Entrenado |
|---|---:|---:|
| Listas correctas (3 ordenes de campos, 891 casos) | 2 / 891 | 762 / 891 |
| Listas correctas en orden original con 4 ejemplos y top-k | 203 | 253 (sin pistas) |
| Pares con ambos registros correctos al cambiar un valor antiguo | no disponible | 2 / 472 |

El autor indica que el modelo entrenado no puede verificar el valor nuevo ni aprobar una transaccion; solo comprueba la lista de campos modificados.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, al tratarse de un modelo de 0,6 mil millones de parametros; no se proporciona cifra exacta.
- GPU recomendadas: el autor evalua en una RTX 6000 PRO con la imagen Blackwell de Halo 1.3.0; cualquier GPU consumer con suficiente VRAM para un modelo de 0,6B es suficiente.
- Cabe en GPU consumer: si, al ser un modelo de 0,6B.
- Opciones de despliegue: el autor usa el codigo de evaluacion `lastcall.eval` con la imagen Halo 1.3.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lastcall-qwen3-06b-halo | 0,6B (LoRA r16) | no disponible | Verificacion DST | apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible | Generacion general | apache-2.0 | Hugging Face |
| Modelos DST especializados (SGD-X, MultiWOZ) | variable | variable | DST | variable | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles.
- No puede verificar el valor nuevo de un campo ni aprobar una transaccion; solo comprueba la lista de campos modificados.
- Rendimiento limitado en el test de cambio de un valor antiguo: solo 2 de 472 pares correctos.
- El modelo base Qwen3-0.6B puede presentar sesgos y alucinaciones; el adaptador no los elimina, solo especializa la tarea.
- La licencia Apache 2.0 permite uso comercial, pero los datos de entrenamiento derivan de SGD-X (CC BY-SA 4.0) y MultiWOZ 2.2, lo que puede imponer obligaciones de atribucion.
- El adaptador depende del prompt y del tokenizer del modelo base; cambios en el prompt de evaluacion pueden alterar los resultados.
- No es adecuado para generacion de texto libre ni para tareas fuera del DST.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/queelius/lastcall-qwen3-06b-halo
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Writeup: https://huggingface.co/spaces/queelius/lastcall-halo-review
- Codigo: https://github.com/queelius/halo/tree/work-lastcall/lastcall
- Recipe: https://github.com/queelius/halo/blob/work-lastcall/lastcall/sft.yaml
- Submission: https://github.com/queelius/halo/blob/work-lastcall/competition/submission.yaml
- Dataset: https://huggingface.co/datasets/queelius/lastcall-halo
- SGD-X: https://github.com/google-research-datasets/dstc8-schema-guided-dialogue
- MultiWOZ 2.2: https://github.com/budzianowski/multiwoz/tree/fe0c8e65cfcd8462bd33c86e35f21addc84ca82b/data/MultiWOZ_2.2
- White Circle Halo: https://github.com/whitecircle/halo
