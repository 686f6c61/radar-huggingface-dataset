# staccs/Muse-Spark-Open-816B-A42B-lecore-mlx

## Resumen

Muse-Spark-Open-816B-A42B-lecore-mlx es una cuantizacion en formato MLX del modelo base meta-models/Muse-Spark-Open-816B-A42B, publicada por el usuario staccs. Se trata de un transformer de tipo mezcla de expertos (MoE) con 819.990.552.064 parametros totales, de los que aproximadamente 42.000 millones estarian activos por token segun la nomenclatura A42B del nombre. El repositorio ocupa 263,3 GB y distribuye los pesos en 33 shards safetensors cuantizados a 4 bits afines, con una tecnica de precision mixta que el autor denomina lecore.

El modelo base pertenece a la familia MuseSparkForConditionalGeneration (model_type: muse_spark) y esta publicado bajo la licencia Muse Model License, con un Usage Policy adjunto como Exhibit A. La model card del autor es inusualmente critica con su propio artefacto: declara el estado de "bake" como abierto y reconoce explicitamente que no se ha ejecutado una carga completa con from_pretrained ni una generacion de tokens verificada desde este checkpoint. Es decir, la publicacion es un artefacto de pesos cuantizados sin validacion funcional documentada.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de escala frontera (816B) disponible en un formato ejecutable en Apple Silicon via mlx-lm; por otro, sirve como caso de estudio de publicaciones de cuantizaciones con trazabilidad incompleta, algo cada vez mas frecuente en el ecosistema open weight. Cualquier evaluacion en produccion debe tratar este checkpoint como no verificado hasta que se reproduzca una generacion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), familia MuseSparkForConditionalGeneration (model_type: muse_spark) |
| Parametros totales | 819.990.552.064 (aproximadamente 816B) |
| Parametros activos | aproximadamente 42B (inferido de la nomenclatura A42B; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit affine con precision mixta (lecore); solo 4-bit disponible en este repo |
| Idiomas soportados | en (ingles) |
| Licencia | other (Muse Model License, con Usage Policy como Exhibit A) |
| Formato de pesos | safetensors (MLX), 33 shards, 242,4 GiB de pesos, 263,3 GB de repo |
| Libreria | mlx (probado con mlx-lm 0.32.1 y mlx 0.32.4) |
| Plantilla de chat | chat_template.jinja incluida (16,3 KB); la model card indica "none upstream" |
| Estado de validacion | bake abierto; carga completa y forward no verificados |

## Arquitectura y entrenamiento

La informacion disponible confirma que el modelo base es un transformer con mezcla de expertos de 816B parametros totales y aproximadamente 42B activos por token, implementado en la clase MuseSparkForConditionalGeneration. La model card menciona explicitamente un "Mixture-of-experts host" con un router aprendido, lo que confirma el mecanismo de enrutamiento por token hacia expertos especializados. No se dispone de datos sobre el numero de expertos, la dimension oculta, el numero de capas ni la estrategia de atencion (completa, lineal o hibrida).

Respecto al entrenamiento, la informacion proporcionada no incluye el volumen de tokens, la composicion del dataset ni si se aplicaron fases de RLHF, DPO o similares. La model card del autor de la cuantizacion no reproduce esos datos del modelo base. Tampoco hay informacion sobre innovaciones tecnicas especificas del modelo base mas alla de la propia arquitectura MoE.

La innovacion documentada en este repositorio es la cuantizacion: 4 bits afines en formato MLX con una tecnica de precision mixta llamada lecore, que reduce los pesos a 242,4 GiB. El autor incluye un fichero muse_spark.py (11,7 KB) con la implementacion MLX necesaria, ya que mlx-lm no incluye aun la familia muse_spark. La model card menciona tambien un fichero model-qwencoin-circuits.safetensors sin manifiesto asociado, y un trabajo pendiente para integrar circuitos SHA-256, QWork/1 y Leanify/1 en los pesos, cuyo estado es "fail" en la puerta de validacion del propio autor. Estos elementos deben considerarse no funcionales.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y respuesta a instrucciones en ingles, asumiendo el comportamiento estandar de un modelo base de escala frontera; no verificado en este checkpoint.
- Soporte de tool calling: la model card menciona un "tool channel" nativo y sintaxis generica de herramientas openai_tools_jinja, aunque el trabajo de integracion figura como pendiente.
- Capacidades de agente y razonamiento multi-paso: mencionadas en el trabajo pendiente del autor, no verificadas.
- Multilingue: limitado a ingles segun el campo language del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion en Apple Silicon mediante mlx-lm, previa copia manual del fichero muse_spark.py en mlx_lm/models/.

## Casos de uso

- Evaluacion de modelos frontera en hardware Apple: el checkpoint permite cargar un MoE de 816B en un Mac con memoria unificada suficiente (por encima de 256 GB), algo inviable con pesos en BF16. Adecuado para laboratorios que quieran estudiar el comportamiento de modelos de esta escala sin infraestructura de datacenter.
- Investigacion sobre cuantizacion de precisión mixta: el esquema lecore a 4 bits sobre un MoE de gran tamano es un objeto de estudio directo para medir la degradacion de calidad frente al modelo base en tareas de razonamiento y codigo.
- Generacion de texto asistida en ingles: con la plantilla de chat incluida, puede emplearse para redaccion, resumen y reescritura de documentos en ingles, siempre que se valide previamente la calidad de la cuantizacion.
- Prototipado de pipelines de agentes con tool calling: la sintaxis openai_tools_jinja permite integrarlo en frameworks que esperan el formato OpenAI, util para probar flujos multi-paso antes de migrar a infraestructura GPU.
- Reproduccion y auditoria de publicaciones: el repositorio documenta commits, hashes y una lista de trabajo concreta, lo que lo convierte en un caso practico para estudiar como auditar un checkpoint publicado y detectar afirmaciones no verificadas.
- Formacion y docencia sobre ecosistema MLX: sirve para ilustrar el flujo completo de cuantizar, publicar y cargar un modelo grande en mlx-lm, incluida la necesidad de anadir implementaciones de arquitecturas no soportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica de calidad, y tampoco documenta latencia o throughput medidos. El autor indica explicitamente que no se ha generado ningun token desde el checkpoint en el momento de la publicacion.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 242,4 GiB solo de pesos, mas overhead de activaciones y cache KV; en la practica se necesita un equipo con al menos 256 GB de memoria unificada.
- GPU dedicadas: la model card indica que el checkpoint no cabe en 24 GB ni en 36 GB; tampoco en una RTX 4090 (24 GB) ni en una A100 de 40 GB. Una A100 de 80 GB o una H100 de 80 GB tampoco albergarian los pesos completos sin offloading o sharding multi-GPU.
- Consumer GPU: no cabe en ninguna GPU de consumo actual por si sola.
- Apple Silicon: es la via soportada (mlx-lm); requiere un Mac con memoria unificada de 256 GB o superior (Mac Studio M3 Ultra con 512 GB, por ejemplo).
- Strix Halo (128 GB): descartado explicitamente en la tabla del autor.
- Opciones de despliegue: mlx-lm 0.32.1 con mlx 0.32.4 y el fichero muse_spark.py copiado en mlx_lm/models/. vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato segun la informacion disponible. TensorFold (ROCm, MLX, MPS) figura como "coming" con PRs abiertos y sin tokens generados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Muse-Spark-Open-816B-A42B-lecore-mlx | 816B | aproximadamente 42B | no disponible | Muse Model License (other) | MLX 4-bit, 263 GB, solo Apple Silicon |
| meta-models/Muse-Spark-Open-816B-A42B (base) | 816B | aproximadamente 42B | no disponible | Muse Model License (other) | Pesos originales, disponibilidad no detallada |
| Alternativas MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion se limita a parametros, formato y licencia.

## Limitaciones y advertencias

- Checkpoint no verificado: el autor declara que la carga completa con from_pretrained no se ha ejecutado y que no se ha generado ningun token desde este commit. No debe usarse en produccion sin una validacion propia.
- Puerta de validacion en estado "fail": la fila forward-reads-circuit falla porque el checkpoint no incluye un mapa de pesos que permita trazar la construccion. Las demas filas estan pendientes.
- Artefactos sin manifiesto: el fichero model-qwencoin-circuits.safetensors no esta cubierto por ningun manifiesto, lo que genera ambiguedad sobre su contenido y proposito.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado ni documentado.
- Licencia restrictiva: Muse Model License con Usage Policy adjunta; es responsabilidad del usuario revisar ambas antes de cualquier uso comercial.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de esta escala; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados en la informacion disponible.
- Requisitos de hardware extremos: 242,4 GiB de pesos implican equipos de gama muy alta; no es desplegable en infraestructura convencional sin cuantizaciones adicionales o sharding.
- Integracion manual: requiere copiar muse_spark.py en mlx_lm/models/, lo que anade friccion y riesgo de incompatibilidad con futuras versiones de mlx-lm.
- Longitud de contexto desconocida: no se puede planificar su uso en tareas de contexto largo sin medirla empiricamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Muse-Spark-Open-816B-A42B-lecore-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Pull request TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- Pull request TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- Pull request TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
- Papers, blogs y demos adicionales: no disponibles en la informacion proporcionada.
