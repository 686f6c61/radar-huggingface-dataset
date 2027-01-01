# tensorwire/Spark-X2.5-4B-int5k32

## Resumen

Spark-X2.5-4B-int5k32 es una version cuantizada a 5 bits del modelo XHToken/Spark-X2.5-4B, realizada por Tensorwire y publicada el 29 de diciembre de 2026. El modelo original lo desarrolla XHToken, un actor chino (etiquetas `maker-china`, `base-china`), y la cuantizacion reduce el peso total de los pesos a 3,82 GB repartidos en 36 ficheros safetensors, uno por capa, mas un `skeleton.safetensors` con embeddings y cabeza de salida.

La relevancia de esta variante es la reduccion de huella de memoria: el esquema int5k32 almacena cada peso en 5 bits (5,5 bits efectivos por peso incluyendo escalas de bloque y minimos, con factores FP16 por grupo de 256 pesos), lo que permite ejecutar un modelo de 4.000 millones de parametros en equipos con menos VRAM que su version en BF16. El precio es una dependencia estricta del motor Tensorwire: el formato no es GGUF ni un layout estandar de safetensors para transformers o vLLM.

Se trata, por tanto, de un artefacto muy nichado (27 descargas, 1 like en el momento de la consulta) y pensado exclusivamente para el ecosistema Tensorwire. Para cualquier otro runtime debe usarse el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (inferida del repo original: 36 capas, proyecciones q_proj/k_proj/v_proj/o_proj, embedding y output head); detalles exactos no disponibles |
| Parametros totales | 4B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int5k32 (5 bits por peso, bloques de 32 con escala y minimo de 6 bits, factores FP16 por grupo de 256); capas lineales y output head en int5k32; embedding y normalizaciones en FP16 |
| Idiomas soportados | no disponibles (la model card no indica idiomas; el modelo base esta etiquetado como `maker-china`/`base-china`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con layout propietario de Tensorwire (`L00000.safetensors` a `L00035.safetensors`, `skeleton.safetensors`, `chain-freeze.json`, `model.safetensors.index.json`, `MANIFEST.md5`); no es GGUF |

## Arquitectura y entrenamiento

El modelo base es XHToken/Spark-X2.5-4B, un transformer de tipo decoder-only con 36 capas, segun la estructura de ficheros del repositorio cuantizado. El cuantizador desglosa la matriz combinada `q_k_v_proj` de cada capa en `q_proj`, `k_proj` y `v_proj`, renombra `out_proj` a `o_proj` y `model.embedding` a `model.embed_tokens`, y separa la matriz compartida de embedding/salida en dos tensores: un embedding en FP16 y una cabeza de salida cuantizada.

En cuanto al entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO), no hay informacion disponible en la model card proporcionada. La unica innovacion tecnica documentada es el esquema de cuantizacion int5k32: reutiliza la estructura de bloques de Q5_K de llama.cpp (grupos de 256 pesos divididos en bloques de 32, con escala y minimo de 6 bits por bloque y dos factores FP16 por grupo), con un orden de bytes propio de Tensorwire. El resultado es de 5,5 bits por peso: 289 tensores en int5k32 (2,83 GB) y 74 tensores en FP16 (0,67 GB). Los tensores originales en BF16 se truncan a FP16, lo que introducen perdidas de precision en valores muy pequenos.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`), segun los metadatos del repositorio.
- Capacidad de razonamiento, codigo y matematicas: no confirmada en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; el repositorio incluye un `chat_template.jinja` y tokens especiales del autor original sin cambios.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Inferencia local en el motor Tensorwire: el uso previsto del artefacto es cargar los 36 ficheros por capa y el `skeleton.safetensors` en el runtime Tensorwire, con una huella de pesos de 3,82 GB en lugar de la que exigiria el original en BF16.
- Despliegue en equipos con VRAM limitada: al ocupar 3,82 GB de pesos, cabe en GPUs de consumo de 8 GB o incluso 6 GB si el runtime permite offload parcial de contexto y de tensores FP16.
- Integracion en pipelines de generacion conversacional: el repositorio conserva el `chat_template.jinja` y el `generation_config.json` del autor original, de modo que el formato de dialogo se mantiene al migrar del modelo base.
- Evaluacion comparativa de cuantizacion: util para medir la deriva de calidad entre los pesos originales y los pesos de 5 bits, comparando respuestas sobre el mismo prompt set.
- Archivado y distribucion con verificacion de integridad: el `MANIFEST.md5` permite comprobar la copia con `md5sum -c MANIFEST.md5`, algo relevante en entornos de despliegue donde se valida el binario de pesos antes de ejecutarlo.
- Prototipado de un servidor de modelos propio: si el equipo construye un servicio sobre el motor Tensorwire, este repositorio sirve como artefacto de referencia de extremo a extremo (config, tokenizer, indice de tensores y pesos por capa).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente de que las puntuaciones del modelo original pertenecen a los pesos originales con el software del autor, no a esta version cuantizada. Los pesos de 5 bits son cercanos a los originales pero no identicos, y las respuestas pueden diferir.

## Requisitos de hardware

- VRAM estimada para inferencia: 3,82 GB solo para los pesos; hay que anadir el coste de la KV cache (36 capas, contexto no documentado) y el overhead del runtime. Como orden de magnitud, entre 4 y 5 GB de VRAM para contextos cortos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para inferencia comoda; A100, H100 o RTX 4090 quedan sobradamente dimensionadas para un modelo de 4B cuantizado a 5 bits.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con 8 GB o mas; con 6 GB el margen depende del contexto.
- Opciones de despliegue: exclusivamente el motor Tensorwire. Los `.safetensors` son legibles por cualquier lector safetensors, pero transformers y vLLM no pueden cargar este layout como modelo; para esos runtimes debe usarse XHToken/Spark-X2.5-4B. No hay GGUF, por lo que llama.cpp, Ollama y TGI no son compatibles sin conversion previa.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pesos | Licencia | Runtime |
|---|---|---|---|---|---|
| tensorwire/Spark-X2.5-4B-int5k32 | 4B (no verificado) | no disponible | 3,82 GB (int5k32/FP16) | Apache-2.0 | Solo Tensorwire |
| XHToken/Spark-X2.5-4B (original) | 4B (no verificado) | no disponible | no disponible | Apache-2.0 (segun esta derivada) | transformers, vLLM y otros estandar |
| No disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion solida es frente al modelo original: mismo autor de base, misma licencia y misma configuracion de tokenizer, pero distinto formato de pesos y distinto runtime. No hay datos suficientes en la informacion proporcionada para comparar con modelos de otros desarrolladores de tamano similar.

## Limitaciones y advertencias

- Dependencia dura de Tensorwire: el repositorio no es GGUF y transformers o vLLM no lo cargan como modelo. Si el motor Tensorwire no esta disponible o cambia su formato, el artefacto queda inutilizable.
- Perdida de precision: los pesos de 5 bits no son iguales a los originales y las respuestas pueden divergir; el truncado de BF16 a FP16 en los tensores FP16 afecta a valores muy pequenos.
- Los benchmarks publicados del modelo original no aplican a esta version.
- Sin revisión del autor original: Tensorwire declara que XHToken no ha revisado esta cuantizacion.
- Sin datos de idiomas, contexto ni sesgos: la model card no documenta el comportamiento multilingue ni los sesgos del modelo de base. Se aplican las limitaciones y riesgos de la model card original, que no se incluye en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero al ser una obra derivada conviene conservar `LICENSE` y las atribuciones del autor original.
- Riesgo de alucinacion: no documentado de forma especifica; es inherente a modelos generativos de 4B y conviene validar en produccion.
- Repositorio con muy poca traccion (27 descargas, 1 like): ausencia de comunidad que haya validado el artefacto en condiciones reales.

## Enlaces

- Repositorio cuantizado: https://huggingface.co/tensorwire/Spark-X2.5-4B-int5k32
- Modelo base: https://huggingface.co/XHToken/Spark-X2.5-4B
- Revision del modelo base usada: `0bcb35678590218655dff3765b9e61c83b35e9c4`
- Paper, blog, repositorio de codigo o demo del motor Tensorwire: no disponibles en la informacion proporcionada.
