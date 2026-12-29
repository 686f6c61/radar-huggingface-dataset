# wrldsuksgo2mars/GLM-5.4-FITQ2-3.25bpw

## Resumen

GLM-5.4-FITQ2-3.25bpw es una cuantizacion en formato FITQ 2.0 del modelo base zai-org/GLM-5.4-BF16, publicada por el usuario wrldsuksgo2mars. Emplea una asignacion mixta de bits por matriz (entre 0,50 y 8,00 bpw) que promedia 3,25 bpw en las matrices del modelo de lenguaje y 3,21 bpw en los expertos enrutados, reduciendo el paquete on-disk a 320,66 GB (298,64 GiB) frente al peso BF16 original. El modelo conserva la torre de vision y un drafter MTP integrado, por lo que su pipeline declarado es image-text-to-text.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE de 85.285.296.760 parametros totales con menos de 300 GiB de pesos en GPU, a cambio de depender de un runtime especifico (CuteAFD) y de un formato que `transformers`, vLLM y otras herramientas estandar no pueden cargar directamente. No es un modelo nuevo, sino un artefacto de compresion con manifiesto de integridad verificable.

Advertencia importante: la model card no documenta el contexto, los idiomas soportados ni resultados de benchmarks; esos datos no estan disponibles en la informacion proporcionada y no se infieren del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE); 75 capas MoE (capas 3-77) x 256 expertos, mas torre de vision y capa MTP integrada (capa 78); tag `glm_loop` |
| Parametros totales | 85.285.296.760 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 2.0 mixto: `fq0p5`, `fq0p75`, `fq1`, `fq1p25`, `fq1p5`, `fq1p75`, `fq2`, `fq2p5`, `fq3`, `fq3p5`, `fq4`, `fq4p5`, `fq5`, `fq5p5`, `fq6`, `plain8`, mas BF16 exacto en 459 tensores y `int8row` en embeddings; activaciones en bloque-128 dinamico `A8` |
| Idiomas soportados | no disponible |
| Licencia | other (GLM-5.4 License, enlazada desde el repo base) |
| Formato de pesos | FITQ 2.0 (77 shards, `input_major`), safetensors dentro del formato; tamano total 320,66 GB (298,64 GiB) |

Datos adicionales del manifiesto: 291,00 GiB de pesos de texto en GPU, 298,55 GiB totales incluyendo 0,49 GiB de vision y 7,05 GiB de drafter MTP; compatibilidad nativa TP=1; SHA-256 de pesos `10f615ba778e5442256022229a1d5ca5b65c41e2e6056e3ed726474f08cce7d6`, SHA-256 de manifiesto `b9dc29c415d3e0a96fcb9c6711e0771be33eaf39c5b7b755f8a6e65db72d8549`; 60.321 registros de tensores en `fitq_manifest.json`.

## Arquitectura y entrenamiento

El modelo base es zai-org/GLM-5.4-BF16 (revision a546af7b525aac32187222e5fcff6a67ed960a08), un MoE con 85.285.296.760 parametros. La cuantizacion FITQ 2.0 aplica una asignacion de anchura guiada por sensibilidad tipo Fisher, con redondeo bilateral `H_out`, que asigna mas bits a las matrices criticas y menos a las redundantes. Los expertos enrutados (38.400 matrices, con `gate_up` fusionado y `down`) se codifican en mixto con media de 3,21 bpw; las proyecciones densas (`attn`, `mlp`, `indexer`) y `lm_head` reciben codigos altos (`fq6` en 67 matrices, incluida `lm_head`) o BF16 exacto (459 tensores: `q_a_proj`, `kv_a_proj_with_mqa`, `kv_b_proj`, `shared_experts`). Los embeddings se guardan como filas int8 con escala FP16 por fila (`int8row`).

La capa MTP (capa 78, 535 tensores) se conserva con `fq6` en 522 tensores y exacta en 13, lo que sugiere decodificacion especulativa mediante drafter integrado, aunque la card no aporta tasas de aceptacion ni mediciones de velocidad. La torre de vision (`model.visual.*`) usa `fq6` en 124 tensores y BF16 exacto en 223. No hay informacion sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni datos de calibracion mas alla del dataset wrldsuksgo2mars/GLM-5.4-sensitivity-FITQ-2.0.1-auto, identificado como datos de sensibilidad y `H_out` sin perdida.

## Capacidades

- Generacion de texto conversacional multi-turno, segun los tags `conversational` y `image-text-to-text`.
- Procesamiento de entradas de imagen y texto combinadas: conserva la torre de vision y el procesador del repo base.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base GLM-5.4, sin resultados cuantificados en la informacion disponible.
- MoE con 256 expertos en cada una de las 75 capas enrutadas.
- Decodificacion especulativa mediante la capa MTP incluida (drafter de 7,05 GiB).
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Inferencia multimodal en centro de datos con GPU de gran memoria: el paquete ocupa 298,55 GiB en GPU, por lo que puede desplegarse en un nodo de 8x H100 80 GB (640 GiB) o 4x H100 80 GB (320 GiB) con margen reducido, cubriendo tareas de imagen-texto y chat.
- Evaluacion de estrategias de cuantizacion extrema: sirve como referencia reproducible para comparar 3,25 bpw frente al hermano de 2 bpw (wrldsuksgo2mars/GLM-5.4-FITQ2-2bpw, 1,98 bpw) y medir la perdida de calidad por bit.
- Decodificacion especulativa con MTP: el drafter integrado permite acelerar generacion en el runtime CuteAFD siempre que se acepten las restricciones de formato.
- Investigacion de MoE de gran escala: el manifiesto expone bit-width por matriz (311 matrices a `fq0p5`, 13.293 a `fq3p5`) y permite estudiar que proyecciones toleran menos precision.
- Verificacion de integridad en pipelines de MLOps: `fitq verify .` comprueba 60.321 tensores con SHA-256, util para auditorias de artefactos descargados.
- Pruebas de despliegue con TP=1: al declararse compatibilidad nativa TP=1, se puede usar en escenarios de una sola particion de tensor y medir latencia frente a configuraciones multi-GPU del modelo base BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta metricas de compresion (3,25 bpw promedio, 3,21 bpw en expertos, 320,66 GB on-disk) y checksums; no hay MMLU, HumanEval, GSM8K ni comparaciones de calidad frente al BF16.

## Requisitos de hardware

- VRAM estimada: 298,55 GiB de pesos en GPU (291,00 GiB de texto + 0,49 GiB de vision + 7,05 GiB de drafter MTP), mas memoria para KV cache y activaciones en bloque-128 `A8`, no cuantificada en la informacion disponible.
- GPU recomendadas: un nodo de 8x H100 80 GB o 4x A100 80 GB cubre el peso total; 4x H100 80 GB deja solo unos 20 GiB para cache y activaciones.
- Consumer GPU: no cabe. Ni una RTX 4090 (24 GB) ni una RTX PRO 6000 (96 GB) pueden alojar el modelo completo; no se documentan variantes de offloading.
- Opciones de despliegue: exclusivamente CuteAFD (https://github.com/tpurtell/cuteafd). La card indica explicitamente que `transformers`, vLLM y otros runtimes no pueden cargar este repositorio FITQ 2.0 directamente.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wrldsuksgo2mars/GLM-5.4-FITQ2-3.25bpw | 85.285.296.760 totales (activos no disponible) | no disponible | FITQ 2.0, 3,25 bpw, 320,66 GB | other (GLM-5.4 License) | Hub, solo CuteAFD |
| wrldsuksgo2mars/GLM-5.4-FITQ2-2bpw | derivado del mismo base | no disponible | FITQ 2.0, 1,98 bpw | other | Hub, solo CuteAFD |
| zai-org/GLM-5.4-BF16 | 85.285.296.760 totales | no disponible | BF16 sin cuantizar | GLM-5.4 License | Hub, runtimes estandar |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Incompatibilidad de runtime: no se puede cargar con `transformers`, vLLM ni otras herramientas estandar; requiere CuteAFD y el toolkit FITQ.
- Tamanos: 320,66 GB en disco y 298,55 GiB en GPU hacen inviable el despliegue en equipos de consumo o estaciones de trabajo de una sola GPU.
- Calidad: no hay benchmarks publicados, por lo que la perdida respecto al BF16 a 3,25 bpw es desconocida; matrices codificadas a 0,50 bpw (311 tensores, 0,9% del peso) son un riesgo plausible de degradacion.
- Dataset y metodo: la asignacion de bits depende de un dataset de sensibilidad propio del autor (wrldsuksgo2mars/GLM-5.4-sensitivity-FITQ-2.0.1-auto), no validado de forma independiente.
- Licencia: hereda la licencia `other` de zai-org/GLM-5.4-BF16; no se detallan en la informacion disponible las restricciones de uso comercial, que deben consultarse en el archivo LICENSE del repo.
- Idiomas, contexto y sesgos: no disponible; conviene consultar la model card del modelo base.
- Repositorio con 0 descargas y 1 like, creado el 29 de diciembre de 2026: nivel de validacion comunitaria practicamente nulo.
- Dependencia del drafter MTP: los 7,05 GiB adicionales solo aportan valor si el runtime aprovecha la decodificacion especulativa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wrldsuksgo2mars/GLM-5.4-FITQ2-3.25bpw
- Modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16
- Licencia del modelo base: https://huggingface.co/zai-org/GLM-5.4-BF16/blob/a546af7b525aac32187222e5fcff6a67ed960a08/LICENSE
- Version hermano de 2 bpw: https://huggingface.co/wrldsuksgo2mars/GLM-5.4-FITQ2-2bpw
- Dataset de calibracion y sensibilidad: https://huggingface.co/datasets/wrldsuksgo2mars/GLM-5.4-sensitivity-FITQ-2.0.1-auto
- Toolkit FITQ: https://github.com/Morrowmake/fitq
- Motor de inferencia CuteAFD: https://github.com/tpurtell/cuteafd
