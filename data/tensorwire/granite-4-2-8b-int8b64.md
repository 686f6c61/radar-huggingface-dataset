# tensorwire/granite-4.2-8b-int8b64

## Resumen

tensorwire/granite-4.2-8b-int8b64 es una cuantizacion a 8 bits del modelo ibm-granite/granite-4.2-8b realizada por Tensorwire. El modelo original lo desarrolla IBM dentro de la familia Granite 4 y resuelve tareas de generacion de texto y conversacion en un tamano de 8 000 millones de parametros. Esta variante reduce el numero de bits por peso para disminuir el espacio en disco y la huella de memoria, manteniendo las capas lineales y la cabeza de salida en int8.

La pieza clave es que no es un formato estandar: los pesos cuantizados usan un diseno de bloques propio de Tensorwire (8 bits con signo y una escala FP16 cada 64 pesos) y requieren su motor de inferencia. No es un GGUF para llama.cpp ni carga en transformers o vLLM; para esos runtime hay que usar el repositorio original. Con 9,8 GB de repo y 40 ficheros de capa (L00000 a L00039), ademas de un fichero skeleton con embeddings, cabeza de salida y normalizacion final.

Es relevante ahora porque ofrece una alternativa de pesos reducidos a la familia Granite 4, pero con una dependencia fuerte del motor Tensorwire y con cambios de precision (BF16 a FP16 y luego a int8) que afectan al rendimiento respecto al original. La licencia es Apache-2.0, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (según la card, 40 capas; arquitectura del base ibm-granite/granite-4.2-8b) |
| Parametros totales | no disponible (el recuento no esta verificado; no inferir tamano de pesos ni VRAM a partir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8b64 (bloques de 64 pesos, entero con signo de 8 bits y escala FP16 por bloque) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors por capa (L00000-L00039), skeleton.safetensors, index y manifest MD5; requiere motor Tensorwire |

## Arquitectura y entrenamiento

El modelo base ibm-granite/granite-4.2-8b es un modelo de la familia Granite 4 de IBM, y esta version es una cuantizacion post-entrenamiento hecha por Tensorwire. La card detalla que los tensores de las capas lineales y la cabeza de salida se convierten a int8b64: cada fila de una matriz de pesos se parte en bloques de 64 pesos, cada peso es un entero de 8 bits con signo y cada bloque tiene una escala FP16; el peso original se reconstruye multiplicando el entero por la escala. La escala se calcula a partir del peso de mayor magnitud de cada bloque. Los embeddings y las normas quedan en FP16.

El proceso de creacion incluye dos perdidas de precision: primero los valores BF16 originales se truncan a FP16, de modo que los valores muy pequenos pierden bits; despues se cuantizan las matrices mencionadas a int8b64. Los tensores se reparten en un fichero por capa (40 capas) y un skeleton.safetensors con embeddings, cabeza de salida y norm final. Se mantienen config.json, generation_config.json, tokenizer.json, tokenizer_config.json, special_tokens_map.json y chat_template.jinja de IBM sin cambios. La revision fuente es f8de16cdcdbc6c779ca517604e050d82cc119e44.

No hay informacion en la card sobre el numero de tokens de entrenamiento, la composicion del dataset, RLHF/DPO ni innovaciones tecnicas especificas del modelo base. La propia card advierte de que el benchmark de la card original corresponde a los pesos originales, no a esta forma cuantizada.

## Capacidades

- Generacion de texto y conversacion (pipeline text-generation, etiqueta conversational).
- Capacidades de razonamiento y codigo: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.
- Plantilla de chat incluida (chat_template.jinja) procedente de IBM, aunque la card no detalla su contenido.

## Casos de uso

- Despliegue en el motor Tensorwire: dado que el formato int8b64 solo lo carga el motor Tensorwire, el caso principal es ejecutar inferencia de texto con ese runtime y pesos de 8 bits.
- Servicio de chat conversacional: la etiqueta conversational y la plantilla de chat permiten construir un endpoint de chat multi-turno, siempre que el motor Tensorwire lo soporte.
- Integracion en pipelines propietarios: equipos que ya usan Tensorwire pueden sustituir el modelo base por esta version para reducir tamano de almacenamiento y memoria de pesos.
- Evaluacion comparativa de cuantizacion: util para medir la perdida de calidad del formato int8b64 frente a FP16/BF16 y frente al GGUF Q8_0 de IBM.
- Prototipado en entornos con restricciones de disco: el repo ocupa 9,8 GB en safetensors por capa, lo que permite construir pipelines de carga incremental por capa en el motor.
- Aplicaciones de generacion de texto general donde no se necesita precision aritmetica fina: la card advierte de que no debe usarse como calculadora (62 aciertos de 100 sumas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La card indica que los benchmarks de la card original pertenecen a los pesos originales y no a esta cuantizacion. Como unica referencia empirica aportada: en una prueba de 100 sumas, esta version dio 62 respuestas correctas, las mismas que el GGUF Q8_0 propio de IBM ejecutado en llama.cpp.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la informacion proporcionada no verifica el recuento de parametros y desaconseja inferir tamano de pesos o VRAM. No se puede estimar con rigor a partir del tamano del repo (9,8 GB).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: requiere el motor Tensorwire; no carga en transformers ni vLLM y no es un GGUF para llama.cpp. Para esos runtime debe usarse ibm-granite/granite-4.2-8b original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tensorwire/granite-4.2-8b-int8b64 | no disponible | no disponible | int8b64, safetensors, motor Tensorwire | Apache-2.0 | repo con 24 descargas |
| ibm-granite/granite-4.2-8b | no disponible | no disponible | BF16 (original) | Apache-2.0 | modelo base de IBM |
| GGUF Q8_0 de IBM para granite-4.2-8b | no disponible | no disponible | Q8_0, GGUF | Apache-2.0 (presumible, segun la card) | referenciado en la card |

La comparativa cuantitativa no esta disponible porque ni parametros ni contexto ni benchmarks se han publicado en la informacion suministrada.

## Limitaciones y advertencias

- El formato int8b64 es propietario de Tensorwire: no funciona en transformers, vLLM ni llama.cpp.
- Los pesos int8 difieren de los originales en precision; las respuestas pueden variar respecto al modelo base.
- Doble perdida de precision: BF16 a FP16 trunca valores muy pequenos y luego se cuantiza a int8.
- En una prueba de 100 sumas obtuvo 62 aciertos: no usar como calculadora.
- Los resultados de benchmark de la card original no son validos para esta version.
- No se ha revisado este trabajo por IBM; es una modificacion no oficial.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma: no disponibles.
- Licencia Apache-2.0, compatible con uso comercial, pero el formato y el motor pueden condicionar el despliegue en produccion.
- La version de origen esta fijada a una revision concreta del modelo base, por lo que no hereda futuras actualizaciones del original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorwire/granite-4.2-8b-int8b64
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Revision fuente: https://huggingface.co/ibm-granite/granite-4.2-8b/tree/f8de16cdcdbc6c779ca517604e050d82cc119e44
- Texto de licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
