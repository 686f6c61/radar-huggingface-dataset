# zzzmahesh/granite-4.1-3b-WSP-Exceptions-v2

## Resumen

`granite-4.1-3b-WSP-Exceptions-v2` es un checkpoint derivado de `ibm-granite/granite-4.1-3b` publicado por el usuario `zzzmahesh` mediante una tecnica de edicion de pesos denominada weight-space programming (WSP). El modelo conserva la arquitectura y el resto de parametros del modelo base, pero sustituye la proyeccion de salida de la ultima capa feed-forward por una version supervisada y sin gradientes, seleccionada sobre datos de desarrollo. El objetivo declarado es especializar la prediccion del siguiente token en la tarea de identificar la excepcion de Python que lanza un fragmento de codigo.

El checkpoint tiene 3.402.836.480 parametros (aproximadamente 3,4 mil millones), un tamano de repositorio de 6,8 GB en safetensors y licencia Apache 2.0. La evaluacion recogida en la model card indica que la precision de token de excepcion sin restricciones pasa de 75/120 en el modelo base a 107/120 en esta version. El autor advierte explicitamente de que no se implica ninguna capacidad general de programacion ni de desarrollo autonomo de software.

Su relevancia es metodologica: demuestra que una modificacion puntual de un unico tensor (la proyeccion de salida de la ultima capa feed-forward) puede alterar de forma medible el comportamiento de un modelo de 3B en una tarea acotada, manteniendo intactos los otros 361 tensores almacenados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de IBM Granite 4.1 (detalle de capas no disponible) |
| Parametros totales | 3.402.836.480 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (la model card indica cargar en la precision original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards; el segundo shard contiene el tensor modificado) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.1-3b` (commit `c0650403e44e78ec0262dab1c90914c65b196c4e`) y aplica una edicion supervisada y sin gradientes sobre la proyeccion de salida de la ultima capa feed-forward. Segun la model card, todos los demas tensores almacenados (361) permanecen sin cambios, y el nuevo segundo shard coincide con el hash del checkpoint empleado para verificar las predicciones registradas. Los cambios y las sumas de comprobacion de los tensores se documentan en `wsp.json`.

No se proporcionan datos sobre el corpus de preentrenamiento del modelo base, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. La modificacion especifica se selecciono sobre datos de desarrollo con controles no relacionados. El autor indica que la evaluacion se realizo en modo de evaluacion y en la precision original, sin necesidad de hooks de inferencia adicionales ni codigo remoto.

## Capacidades

- Generacion de texto autoregresiva heredada del modelo base Granite 4.1 3B.
- Prediccion de excepciones de Python en un formato de prompt concreto: el prefijo debe incluir la pregunta, la lista cerrada de excepciones candidatas, el codigo y la etiqueta `Exception:`.
- Especializacion en la tarea de clasificacion de excepciones entre seis clases: TypeError, ValueError, IndexError, KeyError, AttributeError y AssertionError.
- El autor no declara capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues especificas para este checkpoint.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion automatica de excepciones en ejercicios de Python: el modelo puede recibir un fragmento de codigo y devolver la excepcion esperada, util en plataformas de evaluacion educativa o generacion de tests de excepciones. Es adecuado porque el checkpoint fue ajustado especificamente para esta tarea con un formato de prompt documentado.
- Generacion de casos de prueba para formadores: a partir de fragmentos de codigo, el modelo predice la excepcion que se lanzaria, lo que permite construir baterias de ejercicios etiquetados.
- Anotacion asistida de datasets de codigo: el modelo puede preetiquetar excepciones en corpus de fragmentos Python antes de una revision humana, siempre que se respete el formato de prompt exacto.
- Investigacion sobre edicion de pesos: el checkpoint sirve como caso de estudio reproducible para analizar como una modificacion de un unico tensor afecta al comportamiento del modelo, gracias a que los cambios y checksums estan documentados en `wsp.json`.
- Evaluacion comparativa de tecnicas WSP: permite contrastar esta modificacion con el checkpoint anterior del mismo autor (`granite-4.1-3b-weight-edited`, orientado a nombres de funciones) sobre las mismas entradas de prueba.
- Filtrado de candidatos en pipelines de analisis estatico: como senal adicional de bajo coste para priorizar fragmentos de codigo que probablemente lanzan una excepcion concreta, siempre con validacion posterior.

## Benchmarks y rendimiento

| Metrica | Base | WSP anterior | Este checkpoint | Ganancias / perdidas vs anterior |
|---|---:|---:|---:|---:|
| Token de excepcion de Python | 75/120 | 76/120 | 107/120 | 36 / 5 |
| Secuencia exacta de tokens incluyendo parentesis de apertura | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre de funcion decodificado mas parentesis de apertura | 23/32 | 32/32 | 23/32 | 0 / 9 |

Las comparaciones son mediciones locales de investigacion bajo las reglas de puntuacion indicadas en la model card y no establecen habilidad general de programacion. Para las dos tareas de etiquetado se comparan los ganadores sin restriccion de vocabulario tras prefijos sin procesar. En las 32 entradas de nombrado el prompt incluye el bloque de codigo Python y `def`; la metrica original compara los IDs de token top-1 con teacher forcing hasta el parentesis de apertura, mientras que la metrica adicional de prefijo decodificado acepta que el tokenizador una el parentesis y un argumento en un solo token. Ninguna de las dos metricas verifica un programa completo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision original (aproximadamente 3,4B parametros en bf16/fp16): en torno a 7 GB de pesos mas memoria para el contexto y el runtime; cifra estimada, no publicada por el autor.
- En cuantizacion de 8 bits: aproximadamente 3,5-4 GB de VRAM; en 4 bits: aproximadamente 2-2,5 GB. Estimaciones orientativas, no verificadas en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es compatible con GPU de consumo como RTX 4090 o RTX 3090 en bf16, y con GPU de gama media en cuantizacion de 4 u 8 bits.
- Opciones de despliegue: la model card indica cargar con Transformers en la precision original y en modo de evaluacion, sin hooks de inferencia ni codigo remoto. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zzzmahesh/granite-4.1-3b-WSP-Exceptions-v2` | 3,4B | No disponible | Especialista en excepciones de Python via WSP | Apache 2.0 | Hugging Face |
| `ibm-granite/granite-4.1-3b` | 3,4B | No disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| `zzzmahesh/granite-4.1-3b-weight-edited` | 3,4B | No disponible | Especialista en nombrado de funciones via WSP | Apache 2.0 | Hugging Face |

El checkpoint base y el WSP anterior comparten arquitectura y numero de parametros con este modelo; las diferencias se limitan al tensor modificado y al objetivo de la tarea. No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que no se implica capacidad de desarrollo de software ni de programacion autonoma; el modelo es un especialista de siguiente token en una tarea muy acotada.
- El formato exacto del prompt es critico: la model card indica que el formato de prompt importa y que las mediciones se hicieron con prefijos sin procesar concretos.
- La metrica de secuencia exacta incluyendo el parentesis de apertura es 0/32 tanto en el base como en este checkpoint, lo que refleja una limitacion del tokenizador o del formato de evaluacion.
- Las comparativas son mediciones locales de investigacion y no establecen fiabilidad general ni preservacion del rendimiento en otras cargas de trabajo.
- El autor recomienda probar con entradas propias antes del despliegue y conservar el checkpoint original para hacer rollback.
- La modificacion es independiente y no implica el respaldo de los autores originales de IBM Granite.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, limitaciones de contexto o idioma, ni sobre restricciones adicionales de licencia mas alla de Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/granite-4.1-3b-WSP-Exceptions-v2
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b/tree/c0650403e44e78ec0262dab1c90914c65b196c4e
- Checkpoint WSP anterior (nombrado de funciones): https://huggingface.co/zzzmahesh/granite-4.1-3b-weight-edited/tree/4bee4c97c925ae030733475e264f08536e0d192b
- Documentacion de cambios y checksums: `wsp.json` (en el repositorio del modelo)
- Resultados por caso y hashes de checkpoint: `comparison.json` (en el repositorio del modelo)
- Licencia: `LICENSE` (Apache 2.0, en el repositorio del modelo)
