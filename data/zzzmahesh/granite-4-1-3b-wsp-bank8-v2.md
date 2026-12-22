# zzzmahesh/granite-4.1-3b-WSP-Bank8-v2

## Resumen

`zzzmahesh/granite-4.1-3b-WSP-Bank8-v2` es un punto de control derivado de `ibm-granite/granite-4.1-3b` (modelo base de IBM Granite, 3.402.836.480 parametros) modificado mediante una tecnica de edicion de pesos denominada weight-space programming (WSP). El autor, `zzzmahesh`, ha sustituido de forma supervisada y sin gradientes la proyeccion de salida de la ultima capa feed-forward, dejando intactos los otros 361 tensores almacenados del modelo original. El resultado es un especialista en clasificacion de intenciones de soporte bancario sobre ocho etiquetas derivadas del conjunto Banking77.

La relevancia de esta ficha es metodologica mas que de rendimiento general: demuestra que una edicion quirurgica de un unico tensor puede elevar la precision de siguiente token en una tarea acotada de 237/320 a 310/320 sin reentrenar el modelo completo. No obstante, el propio autor advierte de que la mejora es local, depende estrictamente del formato del prompt y no implica ninguna capacidad general de programacion ni fiabilidad financiera. Se distribuye bajo licencia Apache 2.0 en formato safetensors para la libreria Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base: IBM Granite 4.1 3B); edicion de pesos en la proyeccion de salida de la ultima capa feed-forward |
| Parametros totales | 3.402.836.480 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor recomienda cargar en la precision original) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 6,8 GB, dos shards) |

## Arquitectura y entrenamiento

El modelo parte de `ibm-granite/granite-4.1-3b` en un commit concreto (`c0650403e44e78ec0262dab1c90914c65b196c4e`) y aplica una sustitucion supervisada y libre de gradientes sobre la proyeccion de salida de la ultima capa feed-forward. Todos los demas tensores (361 en total) permanecen sin cambios, y el segundo shard coincide en hash con el checkpoint usado para verificar las predicciones registradas. Los cambios y sumas de comprobacion de tensores estan documentados en `wsp.json`. No se requiere codigo remoto ni hooks de inferencia adicionales: basta cargar con Transformers en la precision original y en modo evaluacion.

El ajuste se selecciono sobre datos de desarrollo con controles no relacionados, orientado a una tarea de siguiente token restringida a ocho intenciones de Banking77 (activate, age, delivery, exchange, lost, pin, refund, duplicate). Los ejemplos se adaptaron de PolyAI Banking77 (Casanueva et al., 2020, CC BY 4.0) mediante filtrado de clases, eliminacion de duplicados, seleccion de subconjunto y etiquetas cortas. No se documenta el numero de tokens de entrenamiento ni si hubo RLHF o DPO, ya que el procedimiento no es un fine-tuning clasico sino una edicion puntual de pesos.

## Capacidades

- Generacion de texto de siguiente token con Transformers (`pipeline_tag: text-generation`).
- Clasificacion de intenciones de soporte bancario sobre ocho etiquetas concretas cuando el prompt sigue el formato exacto documentado.
- Especializacion inducida por edicion de pesos en la proyeccion de salida final, sin reentrenamiento completo.
- Compatibilidad con endpoints (tag `endpoints_compatible`) y carga directa en Transformers sin codigo remoto.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Capacidades multilingues no disponibles en la informacion proporcionada.
- El autor indica explicitamente que no se implica capacidad de desarrollo de software ni de programacion autonoma.

## Casos de uso

- Clasificacion de tickets de soporte bancario en ocho categorias: el modelo puede recibir un prefijo con instrucciones y el ticket y devolver la etiqueta, aprovechando la mejora medida de 237/320 a 310/320 en precision de siguiente token sin restricciones sobre el formato de prompt documentado.
- Enrutado de conversaciones en un centro de atencion al cliente: util como componente de triaje previo a un sistema mayor, siempre que se respete el formato exacto del prefijo y se valide con datos propios.
- Investigacion en edicion de pesos: sirve como caso reproducible de weight-space programming para comparar tecnicas de modificacion de un unico tensor frente a fine-tuning completo, con `wsp.json` y `comparison.json` como material de referencia.
- Evaluacion de robustez de especialistas locales: permite medir cuanto se degrada el rendimiento fuera de la tarea objetivo, dado que el autor no garantiza preservacion en otras cargas de trabajo.
- Prototipado de clasificadores ligeros en entornos con Transformers: al no requerir hooks ni codigo remoto, se integra en pipelines existentes de inferencia en la precision original.
- Banco de pruebas para comparar checkpoints derivados del mismo base: el repositorio incluye comparativas frente al checkpoint previo `granite-4.1-3b-weight-edited`, lo que facilita analisis de transferencia entre objetivos de edicion.

## Benchmarks y rendimiento

| Metrica | Base | WSP previo | Este checkpoint | Ganancias / perdidas vs previo |
|---|---:|---:|---:|---:|
| Bank8 token | 237/320 | 239/320 | 310/320 | 72 / 1 |
| Secuencia exacta de tokens incluyendo parentesis de apertura | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre de funcion decodificado mas parentesis de apertura | 23/32 | 32/32 | 22/32 | 0 / 10 |

Las metricas de las dos tareas de etiquetado comparan el ganador sobre vocabulario sin restricciones tras prefijos crudos. Las puntuaciones del especialista y del base proceden de predicciones guardadas previamente y pesos fijados; el modelo previo se puntuo posteriormente. Los casos de prueba se reutilizan. Para las 32 entradas de nombrado (16 operaciones con dos grafias), el prompt incluye el bloque de codigo Python y `def`; la metrica original compara los ID de token top-1 bajo teacher forcing hasta el parentesis de apertura, mientras que la metrica de prefijo decodificado acepta que el tokenizador una el parentesis y un argumento en un mismo token. Ninguna de las dos metricas verifica un programa completo. Los resultados a nivel de caso y los hashes de checkpoint estan en `comparison.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repo ocupa 6,8 GB en safetensors, por lo que la carga en precision original requiere al menos esa huella mas overhead de activaciones.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible; con 3.402.836.480 parametros, la viabilidad dependera de la precision y de la cuantizacion aplicada, que el autor no documenta.
- Opciones de despliegue: Transformers (libreria declarada), con compatibilidad de endpoints indicada por el tag `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zzzmahesh/granite-4.1-3b-WSP-Bank8-v2` | 3.402.836.480 | no disponible | Bank8 token 310/320 | apache-2.0 | Hugging Face, 78 descargas |
| `ibm-granite/granite-4.1-3b` (base) | 3.402.836.480 | no disponible | Bank8 token 237/320 | no disponible en la informacion | Hugging Face |
| `zzzmahesh/granite-4.1-3b-weight-edited` (WSP previo) | no disponible | no disponible | Bank8 token 239/320; nombrado 32/32 | no disponible en la informacion | Hugging Face |

La comparativa se limita a los tres checkpoints documentados por el autor en la model card. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora de 237/320 a 310/320 es una medicion local de investigacion bajo reglas de puntuacion especificas; no establece habilidad general de programacion ni fiabilidad financiera.
- El formato exacto del prompt es critico: pequenas variaciones pueden degradar el rendimiento, segun advierte el autor.
- No se garantiza preservacion del comportamiento en otras cargas de trabajo distintas de la tarea de clasificacion evaluada.
- El rendimiento en la tarea de nombrado de funciones empeora frente al checkpoint previo (22/32 frente a 32/32 en la metrica de prefijo decodificado).
- La metrica de secuencia exacta de tokens incluyendo parentesis de apertura es 0/32 en los tres checkpoints, lo que refleja una limitacion del criterio estricto y del tokenizador.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion independiente no implica respaldo de los autores originales de IBM Granite.
- Los ejemplos de Banking77 estan bajo CC BY 4.0 con atribucion a Casanueva et al. (2020); no se automatizan decisiones sobre clientes.
- Se recomienda conservar el checkpoint original para rollback y probar con entradas propias antes de desplegar.
- Idiomas soportados y longitud de contexto no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/granite-4.1-3b-WSP-Bank8-v2
- Modelo base: https://huggingface.co/ibm-granite/granite-4.1-3b/tree/c0650403e44e78ec0262dab1c90914c65b196c4e
- Checkpoint WSP previo: https://huggingface.co/zzzmahesh/granite-4.1-3b-weight-edited/tree/4bee4c97c925ae030733475e264f08536e0d192b
- Dataset Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Documentacion de cambios y checksums: `wsp.json` en el repositorio del modelo
- Resultados por caso y hashes: `comparison.json` en el repositorio del modelo
