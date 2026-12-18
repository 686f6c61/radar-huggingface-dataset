# staccs/Qwen3.5-397B-A17B-FP8-Qwencoin

## Resumen

`staccs/Qwen3.5-397B-A17B-FP8-Qwencoin` es un repositorio derivado del modelo base `Qwen/Qwen3.5-397B-A17B-FP8`, publicado por el usuario `staccs` bajo el marco que el propio autor denomina "open bake". No es un modelo entrenado ni afinado de forma convencional: la model card describe un trabajo en curso para incorporar capas ejecutables adicionales (circuitos SHA-256, QWork/1 y Leanify/1) sobre los pesos del modelo base, manteniendo intactos los tensores originales. El estado declarado del repositorio es "bake status: OPEN", con la mayoria de las comprobaciones de la puerta de calidad en estado pendiente o fallido.

El modelo base pertenece a la familia `Qwen3_5MoeForConditionalGeneration` (`model_type: qwen3_5_moe`), una arquitectura de mezcla de expertos (MoE) multimodal de tipo image-text-to-text. Los metadatos del Hub indican 403.397.928.944 parametros totales y un tamano de repositorio de 411,8 GB, con pesos en safetensors cuantizados en FP8 (E4M3), repartidos en 94 ficheros que suman 378,3 GiB. La licencia declarada es Apache 2.0.

La relevancia de este repositorio es limitada y debe interpretarse con cautela: se trata de un artefacto experimental cuyo propio autor reconoce que no ha pasado la puerta de verificacion, que no ha generado ni un solo token desde ninguno de sus checkpoints y que no incluye manifiesto de circuitos. Para evaluar el modelo subyacente conviene acudir al repositorio oficial de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, familia `Qwen3_5MoeForConditionalGeneration` (`model_type: qwen3_5_moe`) |
| Parametros totales | 403.397.928.944 (metadatos del Hub) |
| Parametros activos | 17B (segun la nomenclatura A17B del nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (E4M3) en safetensors; no hay GGUF en el repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8), 378,3 GiB en 94 ficheros; repo total 411,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con capacidad multimodal de entrada (image-text-to-text), identificado en los metadatos como `qwen3_5_moe` y cargable mediante la clase `Qwen3_5MoeForConditionalGeneration` de transformers. El nombre del checkpoint indica 397B parametros totales con 17B activos por token, lo que situa al modelo en la categoria de MoE de gran escala con activacion dispersa. Los pesos se distribuyen en FP8 (E4M3) sobre 94 ficheros safetensors.

No hay informacion disponible sobre el entrenamiento del modelo base en la documentacion proporcionada: no se detallan el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF, DPO u otras tecnicas de alineamiento. Respecto al repositorio derivado, la model card indica explicitamente que no se ha modificado ningun peso ("card revision (no weights changed)"), que no existe plantilla de chat upstream y que la construccion de circuitos no ha superado la puerta de verificacion. El autor declara que la fila `forward-reads-circuit` de la puerta esta en estado "fail" porque el checkpoint preparado no tiene mapa de pesos, y que el resto de comprobaciones (`stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`) estan pendientes. La unica fila en estado "pass" es la de la propia model card.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo base Qwen3.5 MoE.
- Procesamiento multimodal de entrada image-text-to-text (pipeline declarado en el Hub).
- Razonamiento y generacion de codigo, segun las capacidades del modelo base (no verificadas en este repositorio).
- Soporte de tool calling segun la sintaxis nativa de la familia (`qwen_hermes`/`qwen35_xml`), mencionada en la lista de trabajo del autor.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales del "bake" (circuitos SHA-256, QWork/1, Leanify/1): no operativas; el autor indica que ninguna construccion ha pasado la puerta y que no se ha generado ningun token desde ningun checkpoint.

## Casos de uso

- Evaluacion de tecnicas de "baking" de circuitos sobre modelos MoE: el repositorio sirve como banco de pruebas para investigar como insertar tensores ejecutables en rutas residuales no enrutadas de un MoE sin alterar los tensores originales, tal como describe la lista de trabajo del autor.
- Estudio de cuantizacion FP8 en modelos de gran escala: permite analizar el impacto de FP8 (E4M3) en un checkpoint de 378,3 GiB y comparar el comportamiento de la ruta de dequantizacion en transformers y vLLM.
- Pruebas de conformidad de kernel: el autor propone vectores fijos para SHA-256, Leanify y nodos, lo que puede servir como material de referencia para disenar suites de conformidad en proyectos de inferencia determinista.
- Despliegue experimental en infraestructura de gran memoria: con 378,3 GiB de pesos FP8, el checkpoint solo es viable en nodos con multiples GPU de 80 GB o superiores, por lo que su uso practico se limita a entornos de investigacion con ese hardware.
- Comparacion de cargadores: el repositorio documenta PRs abiertos para TensorFold (ROCm, MLX, MPS), lo que lo convierte en un caso de prueba para validar cargadores alternativos frente a transformers y vLLM.
- Auditoria de reproducibilidad: las huellas de commit upstream y bake, junto con las filas de la puerta, permiten estudiar practicas de trazabilidad en artefactos derivados de modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, y el autor indica que no se ha generado ningun token desde los checkpoints, por lo que no existen datos de rendimiento medidos sobre este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos FP8 ocupan 378,3 GiB, por lo que se necesita un entorno con al menos esa capacidad agregada mas margen para KV cache y activaciones; el autor indica explicitamente que no cabe en 24 GB, 36 GB ni en un Strix Halo de 128 GB.
- GPU recomendadas: nodos con multiples GPU de 80 GB o superiores (A100 80 GB, H100 80 GB, H200) para repartir los 94 ficheros safetensors; no es viable en GPU de consumo.
- GPU de consumo: no cabe en ninguna GPU consumer actual (RTX 4090 24 GB, RTX 5090 32 GB, etc.).
- Opciones de despliegue: transformers y vLLM con safetensors segun la model card; no hay GGUF en el repositorio, por lo que llama.cpp y Ollama no son aplicables sin conversion previa. TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y sin validar.
- Latencia y throughput: no disponibles; no se ha ejecutado ninguna generacion desde este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `staccs/Qwen3.5-397B-A17B-FP8-Qwencoin` | 403B totales, 17B activos | no disponible | Apache 2.0 | Repo derivado, 168 descargas, 0 likes | Bake abierto, puerta de calidad pendiente/fallida |
| `Qwen/Qwen3.5-397B-A17B-FP8` | 397B totales, 17B activos | no disponible | Apache 2.0 | Repositorio oficial upstream | Modelo base de referencia, sin circuitos anadidos |
| `Qwen/Qwen3.5-397B-A17B` (sin cuantizar) | 397B totales, 17B activos | no disponible | Apache 2.0 | Repositorio oficial upstream | Version en precision completa, mayor huella de memoria |

La comparativa se limita al modelo base y su variante sin cuantizar, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de contexto para establecer comparaciones cuantitativas con otras familias.

## Limitaciones y advertencias

- Estado experimental: el autor declara "bake status: OPEN" y que la fila `forward-reads-circuit` de la puerta esta en estado "fail"; el repositorio no debe considerarse un modelo funcional para produccion.
- Sin generacion verificada: no se ha generado ningun token desde ningun checkpoint de este repositorio, segun la propia model card.
- Sin manifiesto de circuitos: el fichero `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto, y no existe `qwencoin-circuits.json`.
- Sin plantilla de chat: la model card indica "Chat template: none upstream", lo que complica el uso conversacional directo.
- Riesgo de alucinacion: no evaluado; al no haber benchmarks ni generaciones, no hay evidencia sobre el comportamiento del modelo derivado.
- Sesgos conocidos: no disponibles; no se ha publicado informacion al respecto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado incompleto del artefacto desaconseja su uso en produccion.
- Requisitos de hardware extremos: 378,3 GiB en FP8 excluyen cualquier despliegue en GPU de consumo o en equipos de 128 GB.
- Trazabilidad incompleta: las comprobaciones de integridad (`sha256-trace`, `leanify-trace`, `node-invariant`) estan pendientes, por lo que no se puede verificar que los tensores anadidos sean correctos.
- La model card incluye enlaces promocionales a un servicio de radio en streaming ajeno al modelo; deben ignorarse como fuente tecnica.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen3.5-397B-A17B-FP8-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-397B-A17B-FP8
- PRs de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales incluidos en la model card (sin relacion tecnica con el modelo): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
