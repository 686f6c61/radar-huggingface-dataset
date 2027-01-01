# tensorwire/gpt-oss-20b-mxfp4

## Resumen

`tensorwire/gpt-oss-20b-mxfp4` es una redistribucion de `openai/gpt-oss-20b` en el formato de ficheros del motor Tensorwire. El modelo original es obra de OpenAI; Tensorwire ha modificado unicamente la organizacion de los tensores (un fichero `.safetensors` por capa, mas un `skeleton.safetensors` con embedding, cabeza de salida y tensores fuera de capa) y ha convertido a FP16 las matrices que el original guardaba en BF16. Los codigos y escalas MXFP4 de los expertos se copian byte a byte, sin recuantizar.

El conjunto ocupa 14,01 GB y se reparte en 24 ficheros de capa (`L00000.safetensors` a `L00023.safetensors`) mas el esqueleto. Segun la propia model card, la arquitectura es la del gpt-oss-20b de OpenAI con 24 capas y pesos de expertos en MXFP4, aunque la informacion disponible no detalla el numero de parametros totales ni activos, ni la longitud de contexto. Su relevancia es acotada: es una compilacion para un motor concreto, no un modelo nuevo, y no es cargable por transformers ni vLLM.

La licencia es Apache-2.0, heredada del original, con los ficheros `LICENSE` y `USAGE_POLICY` de OpenAI sin modificar. El repositorio tiene 26 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), 24 capas segun los ficheros de capa del repositorio |
| Parametros totales | no disponible (la model card no los indica; el recuento de parametros del Hub no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 para los codigos y escalas de los expertos (96 tensores, 10,15 GB); FP16 para matrices de atencion, router, embedding, cabeza de salida y normas (291 tensores, 3,60 GB); FP32 para sesgos de expertos y attention sinks (72 tensores, 0,03 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propio de Tensorwire (24 ficheros de capa mas `skeleton.safetensors`), indice en `model.safetensors.index.json` y descripcion en `chain-freeze.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo `openai/gpt-oss-20b` en la revision `6cee5e81ee83917806bbde320786a8fb61efebee`. Segun el reparto de tensores declarado en la model card, los expertos conservan las codificaciones y escalas MXFP4 generadas por OpenAI, mientras que las matrices de atencion, el router, el embedding, la cabeza de salida y las normas estan en FP16, y los sesgos de los expertos y los attention sinks en FP32. El repositorio incluye 96 tensores MXFP4, 291 FP16 y 72 FP32.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones tecnicas del original en la informacion proporcionada. La unica transformacion aplicada por Tensorwire es de empaquetado y precision: copia byte a byte los codigos y escalas MXFP4 y convierte a FP16 las matrices que el original guardaba en BF16, paso en el que, segun la propia card, los valores muy pequenos pierden bits. No se ha recuantizado nada.

## Capacidades

- Generacion de texto y conversacion, segun los tags `text-generation` y `conversational` del repositorio.
- No se documentan capacidades especificas de razonamiento, codigo, matematicas o vision en la informacion disponible.
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el repositorio no declara idiomas.
- Se conservan sin cambios los ficheros del autor original: `chat_template.jinja`, `generation_config.json`, `special_tokens_map.json`, `tokenizer.json` y `tokenizer_config.json`, lo que implica que el comportamiento de plantilla de chat y tokenizacion es el del gpt-oss-20b original.

## Casos de uso

- Inferencia con el motor Tensorwire: el unico caso de uso directamente soportado. El repositorio esta pensado para cargarse con ese motor, que consume el layout de un fichero por capa y `chain-freeze.json`.
- Despliegue en entornos con memoria limitada: los expertos en MXFP4 reducen el peso a 10,15 GB de los 14,01 GB totales, lo que permite servir el modelo en configuraciones donde una version en BF16 no cabria.
- Verificacion de integridad en pipelines de distribucion: el repositorio incluye `MANIFEST.md5`, de modo que un pipeline de CI puede ejecutar `md5sum -c MANIFEST.md5` antes de mover los pesos a produccion.
- Investigacion sobre cuantizacion MXFP4: al conservar los codigos y escalas originales sin recuantizar, sirve como referencia para comparar el efecto del cambio BF16 a FP16 en el resto de matrices.
- Archivado y replicacion de pesos: el indice `model.safetensors.index.json` y `chain-freeze.json` documentan la forma y ubicacion de cada tensor, util para reconstruir o auditar el conjunto.
- Evaluacion comparativa frente al original: permite medir, con el mismo motor, la deriva de respuestas introducida por el paso a FP16 frente a `openai/gpt-oss-20b`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica expresamente que las puntuaciones de benchmarks de la card original pertenecen a los pesos originales ejecutados con el software de OpenAI, no a esta redistribucion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. El conjunto de pesos ocupa 14,01 GB, por lo que el peso en memoria es al menos esa cantidad; el espacio adicional para cache KV y activaciones no esta documentado.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se documenta que quepa en ninguna GPU concreta.
- Opciones de despliegue: exclusivamente el motor Tensorwire. La model card advierte de que estos ficheros no son GGUF, que transformers y vLLM no pueden cargar este layout como modelo y que para esos programas debe usarse el repositorio original `openai/gpt-oss-20b`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Carga en transformers/vLLM |
|---|---|---|---|---|---|
| tensorwire/gpt-oss-20b-mxfp4 | no disponible | no disponible | safetensors, layout Tensorwire | Apache-2.0 | No; requiere motor Tensorwire |
| openai/gpt-oss-20b | no disponible | no disponible | safetensors original | Apache-2.0 | Si, segun la model card |
| Otras alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al par original y redistribucion porque la informacion disponible no incluye datos de modelos alternativos de la misma categoria ni cifras de parametros o contexto para ninguno de los dos.

## Limitaciones y advertencias

- Los valores en FP16 son cercanos a los originales, pero no siempre iguales; las respuestas pueden diferir de las del modelo `openai/gpt-oss-20b`.
- Las puntuaciones de benchmarks de la card original no son aplicables a estos pesos.
- Los ficheros solo son cargables por el motor Tensorwire; transformers y vLLM fallan con este layout.
- Los codigos y escalas MXFP4 se copian sin recuantizar, pero el resto de matrices ha pasado de BF16 a FP16, con perdida de bits en valores muy pequenos.
- La redistribucion no ha sido revisada por OpenAI; los cambios son obra de Tensorwire.
- Las limitaciones, riesgos y recomendaciones de uso del modelo original son aplicables y no se detallan en la informacion disponible.
- Sesgos conocidos, riesgo de alucinacion y limitaciones de idioma o contexto: no disponible.
- Uso comercial: la licencia Apache-2.0 lo permite, pero debe respetarse el fichero `USAGE_POLICY` de OpenAI incluido en el repositorio.

## Enlaces

- Repositorio del modelo: https://huggingface.co/tensorwire/gpt-oss-20b-mxfp4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Revision del modelo base citada: `6cee5e81ee83917806bbde320786a8fb61efebee`
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.
