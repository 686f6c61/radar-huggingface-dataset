# staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF

## Resumen

Este repositorio, publicado por el usuario staccs, es una cuantizacion GGUF de un modelo derivado de la familia Qwen3.5, concretamente del checkpoint DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF. Se presenta como un "open bake": una revision de la model card en la que el autor retira afirmaciones previas sobre circuitos integrados en los pesos (SHA-256, QWork/1, Leanify/1) y declara que dichos circuitos no estan probados en los bytes que se distribuyen. El repositorio ofrece cuatro cuantizaciones (IQ4_NL, Q4_K_M, Q6_K y Q8_0) pensadas para ejecutarse con llama.cpp en backends HIP, Vulkan y Metal.

El modelo base es una variante "abliterated" y sin censura, derivada a su vez de un modelo Qwen3.5 de 9B con soporte de decodificacion multi-token (MTP) y capacidad de entrada imagen-texto. El pipeline declarado es image-text-to-text y el unico idioma listado es el ingles. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion utilizable de un modelo de 9B sin censura; por otro, es un caso instructivo de repositorio cuyas afirmaciones tecnicas han sido retiradas por su propio autor, con un listado explicito de comprobaciones fallidas o pendientes. Cualquier uso en produccion debe partir de esa advertencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer de la familia Qwen35ForCausalLM (model_type: qwen35), con decodificacion multi-token (MTP) segun el modelo base |
| Parametros totales | el autor del modelo base lo denomina 9B; el campo de parametros del repo indica 456.010.480 (dato no coherente con la denominacion, probablemente parcial o erroneo) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_NL (6,29 GiB de pesos, 6,54 GiB total), Q4_K_M (6,50 / 6,75 GiB), Q6_K (8,16 / 8,41 GiB), Q8_0 (10,00 / 10,25 GiB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; el repo incluye ademas un sidecar model-qwencoin-circuits.safetensors que, segun el autor, ningun manifiesto cubre |

## Arquitectura y entrenamiento

La arquitectura declarada es la familia Qwen35ForCausalLM (model_type qwen35), un transformer con soporte de decodificacion multi-token (MTP) heredado del modelo base. El modelo base ha sido sometido a un proceso de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) por parte de DavidAU, lo que da lugar a una variante sin censura ("Heretic uncensored base"). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

El autor del repositorio advierte de que la construccion de los circuitos anunciados no ha superado su puerta de validacion: la clase Qwen35ForCausalLM no existe en transformers (fila stock-loader en estado fail), el checkpoint preparado no tiene mapa de pesos (forward-reads-circuit en fail) y no se han generado los ficheros de conformidad SHA256-CONFORMANCE.json, LEANIFY-CONFORMANCE.json ni NODE-CONFORMANCE.json. La construccion se describe como "none: no conversion of this family has passed the gate". No hay plantilla de chat upstream. En consecuencia, no debe asumirse ninguna innovacion tecnica adicional mas alla de las heredadas del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles.
- Entrada multimodal imagen-texto segun el pipeline declarado (image-text-to-text).
- Decodificacion multi-token (MTP) heredada del modelo base, orientada a acelerar la generacion.
- Comportamiento sin censura (abliterated), con menor tendencia a rechazar peticiones.
- Soporte de tool calling: no disponible; el autor indica que no se detecta plantilla de chat ni ranura nativa de herramientas upstream.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada.
- Capacidades multilingues: limitadas al ingles declarado.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con modelos sin censura en entornos de investigacion controlados: el modelo permite estudiar el efecto de la abliteration sobre las respuestas, comparando con el checkpoint base sin modificar.
- Generacion de texto creativo sin filtros editoriales: util para prototipos de narrativa o guiones donde se quiere evaluar el comportamiento del modelo sin rechazos, siempre con revision humana posterior.
- Inferencia local en equipos de gama alta de consumo: las cuantizaciones IQ4_NL y Q4_K_M (6,5 GiB) caben en GPUs de 8-12 GB, lo que permite desplegar el modelo en una RTX 3060/4060 Ti o similar mediante llama.cpp.
- Despliegue en hardware de memoria unificada: las cuatro cuantizaciones caben en un equipo con 24 GB, 36 GB o un Strix Halo de 128 GB, segun la tabla del autor, lo que facilita pruebas en estaciones de trabajo sin GPU dedicada de datacenter.
- Evaluacion de pipelines multimodales imagen-texto: al declarar pipeline image-text-to-text, sirve para probar la integracion de entrada de imagen en llama.cpp, aunque la calidad no esta verificada.
- Estudio de integridad de artefactos: el repositorio documenta un caso real de afirmaciones retiradas y comprobaciones fallidas, util como material docente sobre verificacion de pesos y reproducibilidad en modelos publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun tabla del autor): IQ4_NL 6,54 GiB totales; Q4_K_M 6,75 GiB; Q6_K 8,41 GiB; Q8_0 10,25 GiB.
- Las cuatro cuantizaciones caben en GPU de 24 GB y de 36 GB, y en un Strix Halo de 128 GB con memoria unificada.
- En GPU de consumo: IQ4_NL y Q4_K_M son viables en tarjetas de 8 GB o mas; Q6_K requiere al menos 10-12 GB; Q8_0 requiere 12 GB o mas.
- Backends soportados actualmente: llama.cpp con compilaciones HIP, Vulkan y Metal.
- TensorFold (ROCm, MLX, MPS) esta anunciado como proximo, con loaders en pull requests abiertos; el autor indica que todavia no se ha generado ningun token desde esos checkpoints.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF | 9B (segun denominacion) | no disponible | Apache 2.0 | GGUF | Cuantizacion de un derivado abliterated; circuitos no validados |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF | 9B | no disponible | no disponible en esta ficha | GGUF | Modelo base directo de este repositorio, sin la capa de "bake" |
| Modelos Qwen3.5 de 9B oficiales | 9B | no disponible | no disponible en esta ficha | safetensors/GGUF | Referencia sin abliteration, con censura estandar |

## Limitaciones y advertencias

- El propio autor retira las afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 integrados en los pesos; la fila forward-reads-circuit figura como fail y las de conformidad como pending.
- El campo de parametros del repositorio (456.010.480) no concuerda con la denominacion "9B"; conviene verificar el tamano real antes de planificar recursos.
- No hay plantilla de chat upstream ni ranura nativa de herramientas, lo que complica el uso conversacional estructurado y el tool calling.
- Modelo abliterated y sin censura: puede producir contenido ofensivo, sesgado o inseguro; requiere filtros y supervision en cualquier despliegue.
- Solo declara soporte de ingles; el rendimiento en castellano no esta verificado.
- Riesgo de alucinacion no cuantificado; no hay benchmarks publicados en la informacion disponible.
- La licencia Apache 2.0 se declara en el repositorio, pero las condiciones del modelo base y de los datos de entrenamiento originales no se detallan; conviene revisar la licencia del checkpoint de DavidAU antes de uso comercial.
- El sidecar model-qwencoin-circuits.safetensors no esta cubierto por ningun manifiesto y no se lee desde el runtime GGUF.
- El soporte para ROCm, MLX y MPS esta pendiente y no verificado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3.5-9B-Ablit-Qwencoin-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP-GGUF
- Pull requests de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Commit upstream citado: 44338b9e1de418f4b7452a8289159d6ae48774cb
- Commit de bake citado: b2ae0f6923aac882e99e292c946db5c566f6771e60f4e6d7c39a454af1809219
