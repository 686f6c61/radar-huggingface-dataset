# zzzmahesh/granite-4.1-3b-weight-edited

## Resumen

Este repositorio contiene una variante editada de `ibm-granite/granite-4.1-3b`, el modelo de lenguaje de 3.400 millones de parametros desarrollado por IBM. La modificacion no es un fine-tuning: se trata de dos ediciones de pesos en forma cerrada (weight-space programming) aplicadas por el autor `zzzmahesh` sobre seis tensores concretos de las capas 22 y 33, sin pasos de gradiente, sin optimizador y sin LoRA. El objetivo es corregir una clase de fallo muy especifica: cuando se le da al modelo una tarea de codigo con un test que invoca la funcion por nombre pero sin firma explicita, el modelo original a menudo escribe la funcion con otro nombre y todos los tests fallan aunque la logica sea correcta.

La relevancia de esta ficha es doble. Por un lado, documenta una tecnica emergente de edicion de modelos que modifica el comportamiento sin reentrenar, con resultados medibles (+7,4 puntos de pass@1 en MBPP+). Por otro, sirve como caso de estudio de los limites de estas tecnicas: la mejora solo aparece en un formato de prompt concreto, no se traslada a HumanEval+ y no mejora la logica de los programas. El modelo base mantiene la licencia Apache-2.0 y la tokenizador, plantilla de chat y configuracion originales.

Es importante subir que este no es un modelo nuevo ni un checkpoint oficial de IBM, sino un artefacto experimental de investigacion sobre el modelo base. Para produccion conviene evaluar cuidadosamente si el sesgo introducido (favorecer nombres de funcion concretos) es deseable en el caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Granite de IBM) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16 en el repo) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 6,8 GB |
| Modelo base | ibm-granite/granite-4.1-3b (revision c065040) |
| Biblioteca | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso de 3.400 millones de parametros de la familia Granite de IBM, orientado a generacion de texto y codigo. No hay informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base; esos datos corresponden a la ficha oficial de `ibm-granite/granite-4.1-3b` y no se reproducen aqui.

La innovacion de esta variante es el proceso de edicion, no el entrenamiento. Se identificaron cuatro neuronas feed-forward en la capa 33 (indices 390, 1810, 4506 y 8092) y dos en la capa 22 (indices 940 y 5182). Cada neurona editada sustituye a una de las neuronas menos influyentes de su capa. En total se modificaron 46.068 valores almacenados en seis tensores: `model.layers.33.mlp.{gate,up,down}_proj.weight` y `model.layers.22.mlp.{gate,up,down}_proj.weight`. El resto de tensores son identicos al original. El pipeline que genero las ediciones es scriptado: calcula cada edicion en un solo paso a partir de lecturas del modelo y solo la conserva si supera un test estadistico de aceptacion sobre datos de desarrollo. Los forward passes se usaron unicamente para medir, no para entrenar.

El mecanismo que explican los autores es interpretativo: las cabezas de la capa 34 que leen la llamada del test deciden que nombre se escribe. Las dos neuronas de la capa 33 orientan esas cabezas hacia el nombre testeado mientras se escribe el identificador, y otras dos neuronas de la capa 33 mas dos de la capa 22 apuntan siete cabezas de la capa 34 y las cabezas de la capa 23 hacia el nombre en su primer token.

## Capacidades

- Generacion de texto y codigo en Python, heredadas del modelo base Granite.
- Generacion de funciones a partir de una tarea y un test que las invoca por nombre, con mayor probabilidad de usar el identificador esperado.
- Razonamiento y matematicas basicas, segun las capacidades del modelo base (no medidas en esta variante).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de funciones Python en pipelines de evaluacion automatica: cuando el harness de tests invoca la funcion por nombre sin dar la firma, este modelo reduce los fallos por nombre incorrecto, lo que mejora la tasa de aprobacion en suites tipo MBPP+.
- Investigacion sobre edicion de pesos: sirve como caso reproducible para estudiar tecnicas de weight-space programming, ya que el repositorio incluye `wsp_edits.json` con las neuronas editadas y los resultados medidos.
- Prototipado de asistentes de codigo con requisitos estrictos de nomenclatura: en entornos donde las funciones deben llamarse exactamente como indica el test o la interfaz, el sesgo introducido puede ser util.
- Benchmarking de tecnicas de intervencion: util para comparar edicion de pesos frente a fine-tuning o LoRA en tareas de correccion de un fallo concreto, con el mismo modelo base como control.
- Educacion y divulgacion: ejemplo didactico de como unas pocas neuronas modificadas alteran una decision de generacion concreta y medible.
- Evaluacion de robustez: permite estudiar si una edicion localizada en capas 22 y 33 introduce efectos colaterales en prompts no relacionados con codigo (el autor reporta que el panel de control de deriva se mantuvo dentro de limites en 100 items de MMLU-Pro).

## Benchmarks y rendimiento

Resultados reportados por el autor. Pass@1 sobre todos los tests, incluidos los ocultos, decodificacion greedy, maximo 512 tokens nuevos, bfloat16 en CPU. MBPP+ y HumanEval+ son las versiones de EvalPlus (evalplus 0.3.1). El margen "+/-" es un error estandar de la diferencia medido problema a problema.

| Conjunto | Modelo original | Este modelo | Cambio |
|---|---|---|---|
| MBPP+ (378 problemas) | 60,6% | 68,0% | +7,4 +/- 1,4 (29 nuevos aprobados, 1 nuevo fallo) |
| HumanEval+ (164 problemas) | 75,6% | 75,6% | +0,0 (ningun problema cambia de resultado) |
| 400 problemas estilo MBPP de otra fuente, no leidos durante el trabajo | 87,8% | 89,2% | +1,5 +/- 0,9 |

En los datos de desarrollo usados por los tests de aceptacion (problemas fuera de MBPP+ y HumanEval+), el pass@1 paso del 56,4% al 62,6% en el split de feedback (353 problemas) y del 54,1% al 63,9% en el split de confirmacion (194 problemas). El autor advierte que estos splits no son estimaciones limpias porque cada edicion se conservo solo tras el acuerdo del split de confirmacion.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Como referencia, con 3.400 millones de parametros, en bfloat16 los pesos ocupan aproximadamente 6,8 GB; en cuantizacion de 8 bits, unos 3,4 GB; en 4 bits, unos 1,7 GB (estimaciones genericas, no verificadas para esta variante).
- GPU recomendadas: no disponible en la informacion proporcionada. Los benchmarks del autor se ejecutaron en CPU en bfloat16.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 8 GB o mas de VRAM en cuantizacion de 4 u 8 bits, y en tarjetas de 12-16 GB en bfloat16, aunque no hay mediciones publicadas para esta variante.
- Opciones de despliegue: transformers (libreria indicada en la model card). vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 MBPP+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| granite-4.1-3b-weight-edited (esta variante) | 3,4 B | no disponible | 68,0% | Apache-2.0 | Hugging Face |
| ibm-granite/granite-4.1-3b (base) | 3,4 B | no disponible | 60,6% | Apache-2.0 | Hugging Face |
| Otros modelos de ~3 B de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion mas directa es contra el modelo base, ya que la unica diferencia son las dos ediciones de pesos. No se dispone de datos de benchmarks de otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Una unica clase de fallo y un unico formato de prompt: la mejora se da en prompts que incluyen una llamada a test y no una firma de funcion. HumanEval+, que da la firma en el prompt, no gana nada.
- No mejora la logica del programa: solo el nombre de la funcion. Los errores de razonamiento o de implementacion persisten.
- Sesgo de seleccion de benchmarks: MBPP+ y HumanEval+ se consultaron tres veces para este modelo y la clase de fallo se eligio a partir de conteos agregados de la primera consulta. Las ediciones se construyeron solo con datos de desarrollo, pero el conjunto de 400 problemas no tiene ese historial y alli la ganancia es de 1,6 errores estandar, no establecida por si sola.
- Efecto de estilo: la segunda edicion reduce ligeramente la log-probabilidad de las respuestas correctas del propio modelo (0,002 nats por token) y cambia la redaccion de mas respuestas que la primera.
- Solo se objetivo codigo Python: no se midieron prompts de estilo razonamiento ni otros lenguajes.
- Riesgo de alucinacion: no evaluado especificamente en esta variante; el autor solo reporta un panel de control de deriva en 100 items de MMLU-Pro dentro de limites.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, igual que el original, permite uso comercial. Es una version modificada de un modelo de IBM y debe atribuirse como tal.
- Caveat para produccion: es un artefacto experimental con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento ni de soporte.

## Enlaces

- Hugging Face: https://huggingface.co/zzzmahesh/granite-4.1-3b-weight-edited
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b
- EvalPlus (benchmark): https://github.com/evalplus/evalplus
- No se han encontrado en la informacion proporcionada papers, blogs, repositorios de codigo ni demos adicionales del autor.
