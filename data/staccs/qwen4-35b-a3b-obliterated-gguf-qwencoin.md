# staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin es una cuantización en formato GGUF del modelo OBLITERATUS/Qwen4-35B-A3B-OBLITERATED, un derivado "abliterado" (con los mecanismos de rechazo suprimidos) del modelo base Qwen/Qwen4-35B-A3B. El autor de la cuantización es el usuario staccs, mientras que la ablación corresponde a OBLITERATUS. El modelo base pertenece a la familia Qwen4, con arquitectura MoE (mixture of experts) de 35B parámetros nominales y aproximadamente 3B activos por token, según se deduce del nombre "35B-A3B".

La relevancia de esta publicación es limitada y fundamentalmente experimental: la model card del autor reconoce explícitamente que el repositorio se encuentra en estado "open bake", es decir, que no se ha validado que los pesos contengan realmente los circuitos o modificaciones que el autor pretendía inyectar. La propia ficha retira afirmaciones anteriores y marca como "pending" o "fail" la mayoría de las comprobaciones de integridad. Se trata, por tanto, de un artefacto de investigación en curso más que de un modelo listo para producción.

La cuantización disponible es Q4_K_M, con un tamaño total de 30,79 GiB repartido en tres shards. El repositorio tiene 295 descargas y ningún "like" en el momento de redactar esta ficha, lo que refleja su carácter minoritario y no consolidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (familia `Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) |
| Parametros totales | 55.518.065.792 (dato real de safetensors del repositorio); nominal "35B" según nombre del modelo |
| Parametros activos | aproximadamente 3B (según nomenclatura A3B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (mezcla: IQ4_NL en embeddings, 304 tensores Q8_0, 120 Q4_K, 133 BF16, 324 F32) |
| Idiomas soportados | no disponible |
| Licencia | other (sin detalle de términos en la información proporcionada) |
| Formato de pesos | GGUF (3 shards, 32.897.838.880 bytes totales) |

## Arquitectura y entrenamiento

La familia declarada es `Qwen4MoeForConditionalGeneration`, un transformer con mezcla de expertos en el que solo una fracción de los parámetros se activa por token (de ahí la nomenclatura 35B-A3B). El modelo base original es Qwen/Qwen4-35B-A3B, en la revisión `849378c8db0d4537b7c6731738147378729d8920`. Sobre él, OBLITERATUS aplicó una ablación (supresión de direcciones de rechazo en el espacio de activaciones), dando lugar a OBLITERATUS/Qwen4-35B-A3B-OBLITERATED en la revisión `e933657bd3d583d63f6f45333f68a47b7f87408f`, en BF16 safetensors de tres shards y 111.929.471.344 bytes.

La conversión a GGUF se realizó con la herramienta `ggml-org/llama.cpp` en el PR #33626 (commit `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06`), con el perfil de texto y sin MTP (`--outtype bf16 --no-mtp`), y posteriormente se cuantizó a Q4_K_M desde el maestro BF16. No se empleó imatrix. No hay información sobre el número de tokens de entrenamiento, composición del dataset ni proceso de alineación (RLHF/DPO) en la documentación proporcionada.

El aspecto más destacable —y problemático— es que la model card describe un intento de inyectar "circuitos" (SHA-256, QWork/1, Leanify/1) en los pesos, pero reconoce que ninguna conversión de esta familia ha superado la puerta de validación ("no conversion of this family has passed the gate") y que la comprobación `forward-reads-circuit` falla. Es decir, no hay evidencia de que las modificaciones de circuito estén realmente presentes en los tensores.

## Capacidades

- Generación de texto conversacional y continuaciones de texto (pipeline `text-generation`).
- Razonamiento y respuesta multi-turno, heredados del modelo base Qwen4.
- Capacidad de "tool calling" declarada en el formato nativo de la familia (`qwen_hermes` / `qwen35_xml`, con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`), aunque la model card indica que el "tool-slot" sigue abierto y sin cablear.
- Comportamiento "abliterado": se espera una reducción de los rechazos, si bien no hay validación publicada de este extremo en el repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito.

## Casos de uso

- Investigación sobre ablación y alineación: el modelo permite estudiar cómo afecta la supresión de direcciones de rechazo al comportamiento generativo, comparando con el Qwen4-35B-A3B original en tareas controladas.
- Evaluación de cuantización Q4_K_M en arquitecturas MoE: sirve para medir la degradación de calidad al pasar de BF16 a Q4_K_M en un MoE de esta familia, usando el maestro BF16 como referencia.
- Despliegue local en hardware de gama alta para experimentación: con 30,79 GiB en Q4_K_M, cabe en GPUs de 36 GB o en plataformas con memoria unificada de 128 GB (Strix Halo), lo que permite probar el modelo en estaciones de trabajo sin clúster.
- Pruebas de integración con llama.cpp: el repositorio está pensado para ejecutarse con llama.cpp >= b12971 (builds HIP, Vulkan y Metal), por lo que es útil para validar el soporte nativo de la familia qwen4 en dicha herramienta.
- Reproducción de pipelines de cuantización: los ficheros `SHA256SUMS` y `GGUF-MANIFEST.json` incluidos permiten auditar el proceso de conversión y cuantización de un MoE a GGUF.
- Estudio de casos de gobernanza de modelos: el repositorio documenta de forma transparente el estado "open bake" y las comprobaciones fallidas, lo que lo convierte en un ejemplo útil para discutir trazabilidad y validación de artefactos en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras de benchmark del modelo fuente son "source-reported" y no constituyen afirmaciones sobre este GGUF.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 30,79 GiB para Q4_K_M (pesos) más overhead de contexto y caché KV.
- GPU recomendadas: no cabe en GPUs de 24 GB (RTX 3090/4090, A10G); sí cabe en GPUs de 36 GB o superiores (A100 40 GB, A6000 48 GB, H100 80 GB) y en plataformas de memoria unificada de 128 GB como Strix Halo.
- Consumer GPU: no cabe en ninguna GPU de consumo de 24 GB o menos con Q4_K_M; requeriría cuantizaciones más agresivas (no publicadas) o descarga parcial a RAM/CPU.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal) es la vía soportada; el autor menciona TensorFold (ROCm, MLX, MPS) como "coming" con PRs abiertos y sin tokens generados aún desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin | 55,5B totales (3B activos aprox.) | no disponible | GGUF Q4_K_M | other | open bake, sin validar |
| OBLITERATUS/Qwen4-35B-A3B-OBLITERATED | 55,5B totales (3B activos aprox.) | no disponible | BF16 safetensors | no disponible | modelo fuente de la ablación |
| Qwen/Qwen4-35B-A3B | 55,5B totales (3B activos aprox.) | no disponible | safetensors | no disponible | modelo base original |

No se dispone de datos de rendimiento comparado ni de otros modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- El repositorio está en estado "open bake": la comprobación `forward-reads-circuit` falla y varias comprobaciones de integridad están "pending", por lo que no hay evidencia de que los circuitos SHA-256, QWork/1 o Leanify/1 estén presentes en los pesos.
- La model card retira afirmaciones anteriores sobre la presencia de circuitos en los pesos; no debe asumirse ninguna funcionalidad especial más allá de la generación de texto.
- El modelo es "abliterado", lo que implica que los mecanismos de rechazo han sido suprimidos; esto aumenta el riesgo de generar contenido dañino o inapropiado sin las salvaguardas habituales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluación específica publicada para este artefacto.
- Licencia "other" sin términos detallados: es necesario consultar el repositorio antes de cualquier uso comercial.
- No hay plantilla de chat definida aguas arriba ("Chat template: none upstream"), lo que complica el uso conversacional directo.
- Idiomas soportados no documentados.
- El tamaño Q4_K_M (30,79 GiB) excluye su uso en GPUs de consumo de 24 GB.
- El soporte en TensorFold (ROCm, MLX, MPS) no está validado: no se ha generado ningún token desde ningún checkpoint con esos loaders.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-OBLITERATED-GGUF-Qwencoin
- Modelo fuente (abliterado): https://huggingface.co/OBLITERATUS/Qwen4-35B-A3B-OBLITERATED
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de conversión en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
