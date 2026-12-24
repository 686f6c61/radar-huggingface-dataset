# NeoChen1024/gemma-4-26B-A4B-it-qat-W4A16

## Resumen

`gemma-4-26B-A4B-it-qat-W4A16` es una cuantizacion W4A16 en formato `compressed-tensors` (`pack-quantized`) del checkpoint oficial de Google `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, un modelo multimodal de tipo image-text-to-text de la familia Gemma 4 con arquitectura Mixture-of-Experts (A4B indica aproximadamente 4B de parametros activos sobre un total de 26B, segun la nomenclatura del ID). El trabajo lo firma el usuario de Hugging Face NeoChen1024 y su objetivo es ofrecer un artefacto listo para servir en vLLM y SGLang con kernels Marlin, sin necesidad de convertir manualmente desde GGUF ni de aplicar cuantizacion minmax ingenua sobre pesos ya entrenados con QAT.

La aportacion tecnica principal es la recuperacion directa de la rejilla QAT: como los pesos del checkpoint fuente ya estan ajustados a multiplos enteros de 4 bits (`[-8, 7]`) por grupo de 32 elementos, el script incluido busca el pico entero y refina la escala en BF16, logrando un error relativo L2 medio de ~0,2 % frente a los pesos BF16 originales y escalas estrictamente positivas. El resultado ocupa 36,8 GB en el repositorio (16,39 GiB de pesos empaquetados en 4 shards) y mantiene sin cuantizar el tower de vision, los routers MoE, las normas y los embeddings atados al `lm_head`, lo que preserva la compatibilidad con el decodificador especulativo MTP de Gemma 4.

Su relevancia ahora es practica: permite desplegar un modelo multimodal MoE de 26B en GPUs con menos memoria que la version BF16, con cuantizacion de 4 bits solo en las proyecciones lineales del decodificador (atencion, MLP denso y expertos), y con soporte declarado para vLLM, SGLang y Marlin. La licencia declarada es Apache 2.0, aunque el enlace de licencia apunta a los terminos de Gemma 4 de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture-of-Experts (familia Gemma 4); atencion completa en capas 5, 11, 17, 23 y 29 con `attention_k_eq_v` (omiten `v_proj`) |
| Parametros totales | 26B segun el ID del modelo (recuento sin verificar; no se infiere tamano de pesos ni VRAM a partir de el) |
| Parametros activos | ~4B segun el sufijo A4B del ID (no disponible como dato verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 `pack-quantized` de `compressed-tensors`: entero con signo de 4 bits simetrico (`[-8, 7]`), group-wise con `group_size=32`, escalas BF16 positivas; embeddings y `lm_head` atados en BF16; tower de vision, routers MoE y normas sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con `license_link` a los terminos de Gemma 4 de Google) |
| Formato de pesos | safetensors (`compressed-tensors`, `pack-quantized`), 4 shards, 16,39 GiB; repo de 36,8 GB |

## Arquitectura y entrenamiento

El checkpoint fuente es `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized`, que segun la model card contiene pesos oficiales de Google entrenados con Quantization-Aware Training (QAT) en BF16. La arquitectura combina un tower de vision (mantenido integro en BF16) con un decodificador MoE: hay capas de atencion completa identificadas en los indices 5, 11, 17, 23 y 29 que omiten `v_proj` por `attention_k_eq_v`, un MLP denso con proyecciones `gate_proj`, `up_proj` y `down_proj` de dimension 2112, y 30 capas de expertos MoE con 128 expertos cada una y proyecciones de dimension 704. Los routers MoE (`router.proj`), las layer norms, los escalares y los embeddings atados al `lm_head` (`tie_word_embeddings: true`) quedan sin cuantizar.

La innovacion destacable de esta ficha es el metodo de conversion, implementado en `quantize_qat_to_ct.py`. En lugar de aplicar minmax (`amax / 7.0` o `amax / 7.5`), que desalinea los grupos cuyo pico cae en `-8` o recorta por debajo de `7` y anade entre un 7,1 % y un 7,4 % de error relativo L2, el script lee los tensores BF16 QAT directamente en GPU, busca el pico entero candidato `k` en el rango 1..8 con refinamiento de escala por minimos cuadrados y comprobaciones de +/- 1 ULP en BF16, y empaqueta con `pack_to_int32` de `compressed-tensors`. El resultado medido sobre 35.923 tensores de salida (205 proyecciones 2D cuantizadas, 11.520 proyecciones por experto y 748 tensores BF16 sin cuantizar) es un error relativo L2 medio de 0,002125 en atencion, 0,002073 en MLP denso y 0,001974 en expertos MoE, con entre un 87,69 % y un 89,61 % de elementos identicos en BF16. Las comprobaciones puntuales de forward pass dan similitud coseno de 0,99999559 (matmul `q_proj` de la capa 15), 0,99999154 (GeGLU del MLP denso de la capa 0) y 0,99998420 (GeGLU del experto 42 de la capa 10). No se documentan en la informacion disponible datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat incluida (`chat_template.jinja`) y uso previsto via `/v1/chat/completions`.
- Procesamiento multimodal image-text-to-text: el tower de vision se conserva completo en BF16, por lo que el modelo acepta imagenes y texto como entrada.
- Razonamiento y generacion de codigo: capacidad esperada de un modelo instruct de la familia Gemma 4, aunque no se detallan evaluaciones concretas en la informacion disponible.
- Soporte de decodificacion especulativa MTP (Multi-Token Prediction) de Gemma 4, siempre que no se cuantice el `lm_head` en tiempo de carga.
- Compatibilidad con tool calling y function calling: no disponible como dato explicito en la model card.
- Soporte de agentes y razonamiento multi-paso: no disponible como dato explicito.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede recibir capturas de pantalla, fotos de productos o documentos escaneados junto con texto y responder en conversaciones multi-turno; el tower de vision sin cuantizar evita degradar la parte perceptiva.
- Asistentes sobre documentacion tecnica con imagenes: analisis de diagramas de arquitectura, esquemas o manuales escaneados combinando OCR visual y generacion de explicaciones en texto.
- Despliegue economico en produccion con vLLM: servir el modelo con `vllm serve` y `--gpu-memory-utilization 0.85` reduce la huella de memoria frente al BF16 al cuantizar solo las proyecciones lineales del decodificador a 4 bits.
- Servicio con SGLang: lanzar el modelo con `python -m sglang.launch_server --model-path ...` para aprovechar el soporte nativo de `compressed-tensors` y el endpoint compatible con OpenAI.
- Evaluacion e investigacion de tecnicas QAT: el repositorio incluye el script de conversion y las metricas de paridad, lo que permite reproducir la cuantizacion y estudiar el impacto de W4A16 con `group_size=32` sobre un MoE multimodal.
- Clasificacion y extraccion de informacion de imagenes en pipelines internos: uso del pipeline `image-text-to-text` para etiquetar, resumir o extraer campos de imagenes en lotes.
- Despliegue en GPUs de gama alta con tensor parallelism: con `TP=2` es necesario reconstruir el checkpoint con `--skip-dense-mlp` para mantener el MLP denso en BF16 y que los expertos MoE se dividan limpiamente con el padding Marlin (`768` es multiplo de 128).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad de la cuantizacion frente al checkpoint BF16 QAT:

| Comprobacion | Similitud coseno | Rel L2 |
|---|---:|---:|
| Matmul `q_proj` capa 15 | 0,99999559 | 0,002976 |
| GeGLU MLP denso capa 0 (2112 -> 2176) | 0,99999154 | 0,004128 |
| GeGLU experto 42 MoE capa 10 (704 -> 768) | 0,99998420 | 0,005620 |

| Grupo de pesos | Tensores | Rel L2 medio vs. BF16 QAT | Rel L2 maximo | Elementos BF16 exactos |
|---|---:|---:|---:|---:|
| Atencion (`q/k/v/o_proj`) | 115 | 0,002125 | 0,002192 | 87,69 % |
| MLP denso (`gate/up/down_proj`) | 90 | 0,002073 | 0,002170 | 89,61 % |
| Expertos MoE (128 x 3 x 30) | 11.520 | 0,001974 | 0,002027 | 89,11 % |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos empaquetados ocupan 16,39 GiB en 4 shards; el repositorio completo mide 36,8 GB. La VRAM total depende ademas del tower de vision en BF16, de las capas sin cuantizar y de la cache KV, cuyo tamano no se especifica en la informacion disponible.
- GPU recomendadas: no se indican modelos concretos en la model card; el uso de kernels Marlin W4A16 y la mencion a GPUs con cuello de botella de ancho de banda sugieren GPUs de centro de datos (A100, H100) y GPUs consumer recientes con soporte Marlin.
- Cabe en consumer GPU: no disponible como dato verificado; el checkpoint esta disenado para vLLM y SGLang con kernels Marlin, no se menciona soporte en llama.cpp, Ollama o TGI.
- Opciones de despliegue: vLLM (`vllm serve NeoChen1024/gemma-4-26B-A4B-it-qat-W4A16 --gpu-memory-utilization 0.85`) y SGLang (`python -m sglang.launch_server --model-path ...`). Opcionalmente, vLLM puede cuantizar el `lm_head` atado en tiempo de carga con `--quantization-config.lm_head int4_per_group_32_asym`, lo que anade entre 0,4 y 0,7 GiB de VRAM para la copia cuantizada de la cabeza e impide usar MTP.
- Tensor parallelism: con `TP=1` las dimensiones con padding Marlin (`2176` y `768`) cumplen `K % 128`; con `TP=2` el MLP denso falla (`1088` no es multiplo de 128) y hay que reconstruir con `--skip-dense-mlp` para dejarlo en BF16.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NeoChen1024/gemma-4-26B-A4B-it-qat-W4A16` | 26B (A4B) segun ID | no disponible | `compressed-tensors` W4A16 g32, safetensors | apache-2.0 | Hugging Face, 1.342 descargas, 3 likes |
| `google/gemma-4-26B-A4B-it-qat-q4_0-unquantized` | 26B (A4B) segun ID | no disponible | BF16 QAT sin cuantizar (checkpoint fuente) | Gemma 4 (segun enlace de licencia) | Hugging Face, modelo base oficial |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al tratarse de un modelo de la familia Gemma, cabe esperar los sesgos habituales de los modelos entrenados con datos web, pero no hay datos concretos en la ficha.
- Riesgo de alucinacion: no se reporta evaluacion especifica; como en cualquier modelo generativo instruct, existe riesgo de respuestas plausibles pero incorrectas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan informados.
- Restricciones de licencia: la etiqueta declara `apache-2.0`, pero el `license_link` apunta a los terminos de licencia de Gemma 4 de Google; conviene revisar esos terminos antes de un uso comercial.
- Padding Marlin: las dimensiones del MLP denso (2112 -> 2176) y de los expertos MoE (704 -> 768) se rellenan con ceros para cumplir `K % 128`; el relleno no contribuye a la salida, pero invalida `TP >= 2` en el MLP denso salvo que se reconstruya con `--skip-dense-mlp`.
- Cuantizacion del `lm_head` en vLLM: la opcion `int4_per_group_32_asym` anade 0,4-0,7 GiB de VRAM y es incompatible con el MTP de Gemma 4.
- Compatibilidad de servidores: el checkpoint esta pensado para vLLM y SGLang con kernels Marlin; no se menciona soporte para llama.cpp, Ollama u otros motores.
- Recuento de parametros sin verificar: el tamano de 26B y los 4B activos provienen del ID del modelo, no de un recuento verificado, y no deben usarse para inferir VRAM.
- Conversion reproducible: el script `quantize_qat_to_ct.py` requiere descargar el checkpoint fuente oficial de Google; los resultados de paridad reportados corresponden a la ejecucion del autor.

## Enlaces

- Hugging Face: https://huggingface.co/NeoChen1024/gemma-4-26B-A4B-it-qat-W4A16
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it-qat-q4_0-unquantized
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
