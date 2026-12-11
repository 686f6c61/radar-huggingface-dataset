# netprojects/Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-4bit

## Resumen

Este repositorio contiene una derivacion cuantizada en MLX 4-bit del modelo Qwen4-35B-A3B, publicada por el usuario netprojects. No se trata de un modelo entrenado desde cero, sino de una exportacion que combina tres elementos: el modelo base Qwen4-35B-A3B de Qwen, un adaptador LoRA de correccion multilingue (denominado "Multilingual Fix", obra de LPFchan, de rango 37) fusionado en la cabeza de salida en BF16, y una asignacion de cuantizacion mixta propia (LayerFit, con capas en 3, 4 y 5 bits). El objetivo declarado es ofrecer una build ejecutable en hardware Apple Silicon mediante MLX que mantenga la calidad multilingue del adaptador sobre el modelo base.

El modelo base es un transformer de tipo MoE (qwen4_moe) con 56.823.261.843 parametros totales segun los tensores safetensors del repo, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token. Esta discrepancia entre el nombre y el recuento real de tensores no se resuelve en la informacion disponible. El contexto maximo, la composicion del dataset de entrenamiento y los idiomas exactos tampoco se detallan en la model card.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantizacion mixta selectiva (LayerFit) sobre un MoE con componentes multimodales; por otro, advierte de que el propio autor no ha verificado la calidad en tiempo de ejecucion ni el rendimiento multilingue de esta derivacion concreta, solo la integridad estructural de los tensores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`); incluye pesos de vision y MTP |
| Parametros totales | 56.823.261.843 (segun safetensors); el nombre indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta LayerFit 3/4/5 bits en el tronco; tabla n-gram en 4-bit affine (group 32); vision y MTP en BF16 |
| Idiomas soportados | no disponible (incluye un adaptador "Multilingual Fix") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |
| Tamano del repositorio | 35,9 GB |
| Runtime requerido | oMLX compatible con Qwen4 (conversion con 0.8.5) |

## Arquitectura y entrenamiento

El tronco es un transformer de mezcla de expertos (MoE) heredado del Qwen4-35B-A3B, con pesos multimodales (vision) y de multi-token prediction (MTP) conservados en BF16. Sobre ese tronco se aplica una cuantizacion mixta denominada LayerFit, que asigna 3, 4 o 5 bits por capa de forma no uniforme, mas una tabla n-gram cuantizada en 4-bit affine con grupo 32. La cabeza de salida incorpora, fusionado en BF16, el adaptador LoRA de rango 37 "Multilingual Fix" de LPFchan, cuyo objetivo es corregir el comportamiento multilingue del modelo base.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. El autor indica que la exportacion supero comprobaciones estructurales, incluida la paridad byte a byte de la cabeza adaptada y de los tensores MTP (teniendo en cuenta cambios de layout del conversor), pero que la calidad en tiempo de ejecucion y la calidad multilingue no se han probado sobre esta derivacion exacta. El runner incluido desactiva la decodificacion especulativa MTP y selecciona `mmap` para la tabla n-gram; los clientes MLX genericos pueden no aplicar esa configuracion.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B.
- Capacidades multimodales: los pesos de vision se conservan en BF16, por lo que el modelo mantiene la ruta de imagen del base.
- Multilingue: el adaptador fusionado busca corregir el comportamiento en idiomas distintos del ingles; la model card incluye una prueba manual en griego con preservacion literal de nombres y URLs en ingles.
- Tool calling y function calling: no confirmado explicitamente en la informacion disponible; depende de las capacidades del base.
- Razonamiento multi-paso y agentes: no confirmado en la informacion disponible.
- Decodificacion especulativa MTP: los pesos estan presentes, pero el runner incluido la desactiva y no se ha verificado la tasa de aceptacion de borradores.
- Ejecucion local en Apple Silicon mediante MLX.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y la cuantizacion mixta permiten cargar un MoE de gran tamano en memoria unificada, usando `mmap` para la tabla n-gram y evitando el coste de VRAM dedicada.
- Procesamiento multilingue en produccion ligera: el adaptador "Multilingual Fix" esta pensado para tareas donde el modelo base degrada la calidad fuera del ingles; util en traduccion, resumen o redaccion en idiomas europeos.
- Tareas con preservacion literal de entidades: la prueba manual de la model card (nombre propio y URL en ingles dentro de una frase en griego) apunta a casos de extraccion o generacion donde no deben alterarse cadenas exactas.
- Prototipado de pipelines multimodales: al conservar los pesos de vision en BF16, sirve para experimentar con entrada de imagen y texto en local antes de pasar a un despliegue en servidor.
- Evaluacion de tecnicas de cuantizacion: el esquema LayerFit 3/4/5 bits es un caso de estudio para medir el impacto de la asignacion no uniforme de bits en un MoE.
- Pruebas de integracion con runtimes MLX: el runner offline incluido permite validar la paridad de salida frente al modelo base en un entorno controlado.
- Base para experimentos de decodificacion especulativa: los tensores MTP en BF16 permiten probar variantes de speculative decoding, aunque el runner por defecto las desactive.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el rendimiento y la calidad multilingue no se han probado sobre esta derivacion exacta, y que la evaluacion del adaptador original corresponde al autor upstream (LPFchan), enlazada por separado.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo ocupa 35,9 GB, por lo que se necesita al menos ese margen mas overhead del runtime; en la practica, un Mac con 48 GB o 64 GB de memoria unificada es el objetivo realista.
- GPU recomendadas: no aplica GPU dedicada por el formato MLX; el destino son chips Apple M-series (M2 Pro/Max/Ultra, M3/M4 Max/Ultra). En CUDA no es cargable directamente.
- GPU de consumo: no disponible para el formato MLX; para el modelo base en otros formatos habria que consultar las builds GGUF del mismo autor.
- Opciones de despliegue: runtime oMLX compatible con Qwen4 (conversion con 0.8.5) y el helper `run_qwen4.py` incluido; clientes MLX genericos pueden no respetar la configuracion de `mmap` ni la desactivacion de MTP.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-4bit | 56,8B (segun safetensors) | no disponible | MLX safetensors | Apache 2.0 | Esta ficha; cuantizacion mixta LayerFit |
| Qwen/Qwen4-35B-A3B | 35B-A3B (nominal) | no disponible | safetensors BF16 | no disponible | Modelo base sin adaptador |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | no disponible | no disponible | LoRA | no disponible | Adaptador original de rango 37 |
| netprojects/Qwen4-35B-A3B-Multilingual-Fix-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | Build alternativa del mismo autor para llama.cpp |

## Limitaciones y advertencias

- Calidad no verificada: el propio autor declara que la calidad en tiempo de ejecucion y multilingue no se ha probado sobre esta derivacion exacta; solo se valido la integridad estructural de los tensores.
- Discrepancia de parametros: el nombre indica 35B-A3B pero los safetensors suman 56,8B; conviene verificar el recuento real antes de planificar memoria.
- Dependencia de runtime: requiere oMLX 0.8.5 o compatible; clientes MLX genericos pueden ignorar el `mmap` de la tabla n-gram y la desactivacion de MTP, alterando el comportamiento.
- MTP sin validar: la tasa de aceptacion de borradores, la paridad de salida y la ganancia de velocidad no estan verificadas.
- Riesgo de alucinacion: inherente al modelo base; no hay evaluacion especifica para esta build.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: aunque el adaptador se llama "Multilingual Fix", no se lista el conjunto exacto de idiomas soportados ni su cobertura.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el adaptador upstream pueden tener condiciones propias que conviene revisar.
- Repositorio con 105 descargas y 0 likes: ecosistema de validacion muy limitado; no hay issues ni reportes de terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-Multilingual-Fix-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Commit de actualizacion 1207 del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Adaptador LoRA original: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA/tree/b34eb577a3a488f593a992c8f7a2f82cbf940a67
- Guia de ejecucion local (build GGUF del mismo autor): https://huggingface.co/netprojects/Qwen4-35B-A3B-Multilingual-Fix-GGUF/blob/main/RUN-QWEN4-LOCALLY.md
