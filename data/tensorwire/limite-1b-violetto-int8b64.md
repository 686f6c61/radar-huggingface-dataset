# tensorwire/limite-1b-violetto-int8b64

## Resumen

`limite-1b-violetto-int8b64` es una cuantizacion a 8 bits del modelo `paradigma-inc/limite-1b-violetto`, realizada por el autor `tensorwire`. El modelo original lo desarrollo Paradigma y esta orientado a problemas matematicos planteados de uno en uno, no a ser un asistente general. La cuantizacion convierte las capas lineales de atencion y MLP, asi como la cabeza de salida, al formato propietario `int8b64`, mientras que las dos tablas de embeddings se almacenan en FP16 y los tensores de control en FP32.

El resultado ocupa 1,92 GB y se distribuye en 48 ficheros safetensors (uno por capa) mas `skeleton.safetensors` para los tensores que no pertenecen a ninguna capa. Es relevante porque permite ejecutar el modelo con menos memoria que la version original en BF16, siempre que se disponga del motor Tensorwire. No es un GGUF: transformers y vLLM no pueden cargar este layout como modelo.

La ficha se limita a los datos disponibles: el identificador del repositorio contiene "1b", pero el recuento de parametros no esta verificado y no debe usarse para inferir peso ni VRAM. La model card tampoco publica idiomas soportados ni resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 48 capas (deducido del reparto de ficheros por capa); detalles de atencion y MLP no disponibles |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado) |
| Parametros activos | No disponible; no se indica que sea MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64: bloques de 64 pesos en int8 con una escala FP16 por bloque; embeddings en FP16; tensores de control en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con layout propio de Tensorwire (48 ficheros de capa + `skeleton.safetensors`, `chain-freeze.json`, `MANIFEST.md5`); no es GGUF |

## Arquitectura y entrenamiento

La model card de la cuantizacion no describe el entrenamiento del modelo original: no hay datos de tokens, composicion del dataset, RLHF ni DPO. Lo que si se detalla es el proceso de cuantizacion. Las capas lineales de atencion y MLP y la cabeza de salida se cuantizan a `int8b64`, donde cada fila de una matriz se divide en bloques de 64 pesos y cada peso es un entero con signo de 8 bits multiplicado por la escala FP16 de su bloque. En cada fila se almacenan primero todos los enteros y despues las escalas. Las dos tablas de embeddings son FP16 y los tensores de control pequenos permanecen en FP32.

Hay tres cambios adicionales respecto al original: las filas de las matrices `q_proj` y `k_proj` se reordenan para el codigo de posicion del motor Tensorwire (listadas en `chain-freeze.json` bajo `row_deinterleave`); los valores BF16 de las dos tablas de embeddings se truncan a FP16, con perdida de bits en valores muy pequenos; y los tensores se reparten en un fichero por capa. Ademas, el original usa una seule matriz compartida entre embedding y cabeza de salida, mientras que aqui son dos tensores: el embedding en FP16 y la cabeza cuantizada. El origen es `paradigma-inc/limite-1b-violetto` en la revision `190ee8d9c6777b7c5f8e7592cc00caf495a90ca7`.

## Capacidades

- Generacion de texto orientada a problemas matematicos, planteados de uno en uno.
- Generacion conversacional basica, segun el pipeline declarado (`text-generation`, `conversational`) y la plantilla de chat incluida (`chat_template.jinja`).
- No se documentan capacidades de codigo, vision, audio, tool calling, function calling ni razonamiento agente multi-paso.
- Capacidades multilingues: no disponibles; la model card no declara idiomas soportados.
- No se mencionan modos especiales como thinking mode ni etiquetas think.

## Casos de uso

- Resolucion de problemas matematicos individuales: es el uso que la model card del original declara explicitamente, enviando una pregunta cerrada por vez y evaluando la respuesta.
- Prototipado de motores de inferencia propios: el repositorio sirve para validar el formato `int8b64`, el reordenado `row_deinterleave` y el reparto por capas dentro de Tensorwire.
- Verificacion de integridad de artefactos: `MANIFEST.md5` permite comprobar con `md5sum -c MANIFEST.md5` que la descarga de 1,92 GB esta completa antes de desplegarla.
- Pruebas de cuantizacion comparativa: util para medir la deriva de respuestas entre los pesos BF16 originales y esta version int8 con la misma bateria de problemas matematicos.
- Despliegue en entornos aislados con el motor Tensorwire: al ocupar 1,92 GB en disco y no requerir transformers ni vLLM, encaja en maquinas donde se quiera evitar ese stack de dependencias.
- Integracion en evaluaciones academicas de calidad numerica: sirve como variante cuantizada de referencia frente al modelo de Paradigma en experimentos sobre perdida de precision a 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de esta cuantizacion en la informacion disponible. La model card indica expresamente que las puntuaciones de la tarjeta original pertenecen a los pesos originales en el software del creador, no a este formato.

## Requisitos de hardware

- VRAM para inferencia: no disponible; la model card no da cifras y el recuento de parametros no esta verificado, por lo que no se debe inferir a partir del tamano del repositorio.
- Tamano en disco: 1,92 GB en total, de los cuales 1,03 GB son tensores `int8b64` (337 tensores), 0,47 GB son dos tensores F16 y menos de 0,01 GB son 405 tensores F32.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente el motor Tensorwire. No es compatible con llama.cpp (no es GGUF), ni con transformers ni vLLM; para esos entornos hay que usar `paradigma-inc/limite-1b-violetto`. La libreria declarada es `tensorwire` y el codigo es `custom_code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Carga en transformers/vLLM | Carga en llama.cpp | Comentario |
|---|---|---|---|---|---|
| `tensorwire/limite-1b-violetto-int8b64` | Safetensors con layout Tensorwire, int8b64 | Apache-2.0 | No | No | Requiere motor Tensorwire; 1,92 GB |
| `paradigma-inc/limite-1b-violetto` | Pesos originales BF16, referencia del cuantizado | Apache-2.0 | Si | No disponible | Modelo fuente de esta cuantizacion |
| Otros modelos de ~1B cuantizados a 8 bits | GGUF Q8_0 habitualmente | Variable | No | Si | No se dispone de datos concretos en la informacion proporcionada |

No hay datos de rendimiento comparado en la informacion disponible para incluir en la comparativa.

## Limitaciones y advertencias

- Los pesos a 8 bits son cercanos a los originales pero no identicos; las respuestas pueden diferir de las del modelo de Paradigma.
- El modelo original esta pensado para problemas matematicos de uno en uno y no es un asistente general, segun su propia tarjeta.
- El truncado de BF16 a FP16 en las tablas de embeddings pierde bits en valores muy pequenos.
- El reordenado de filas en `q_proj` y `k_proj` es especifico del motor Tensorwire; cargar estos ficheros en cualquier otro software produce un modelo incorrecto aunque safetensors los lea.
- `config.json` referencia dos ficheros Python del repositorio original que no estan incluidos en este conjunto y que el motor Tensorwire no utiliza.
- La cuantizacion la ha realizado Tensorwire y Paradigma no la ha revisado.
- La licencia es Apache-2.0, pero el repositorio no incluye fichero de licencia del original y no nombra titular de derechos; el `LICENSE` del cuantizado es el texto estandar de Apache-2.0.
- Sesgos, riesgo de alucinacion y limitaciones de idioma: no disponibles en la model card, que remite a las limitaciones y avisos del modelo original.
- En produccion, el principal caveat es la dependencia total del motor Tensorwire; sin el, el artefacto no es ejecutable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tensorwire/limite-1b-violetto-int8b64
- Modelo base: https://huggingface.co/paradigma-inc/limite-1b-violetto
- Enlace de licencia citado en la model card: https://huggingface.co/paradigma-inc/limite-1b-violetto/blob/190ee8d9c6777b7c5f8e7592cc00caf495a90ca7/README.md
- Texto de licencia Apache-2.0: https://apache.org
