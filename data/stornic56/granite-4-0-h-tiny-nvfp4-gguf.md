# stornic56/granite-4.0-h-tiny-NVFP4-GGUF

## Resumen

`stornic56/granite-4.0-h-tiny-NVFP4-GGUF` es una cuantizacion GGUF en precision mixta NVFP4 del modelo `ibm-granite/granite-4.0-h-tiny` de IBM, publicada por el usuario stornic56 bajo licencia Apache 2.0. El modelo base es un transformer hibrido que combina capas de espacio de estados Mamba-2 con atencion GQA y capas MoE de grano fino: 40 bloques totales, de los cuales 36 son Mamba-2 y solo 4 son atencion (indices 5, 15, 25 y 35), con 64 expertos enrutados por capa (6 activos por token) mas un experto compartido siempre activo.

El modelo base tiene aproximadamente 6.939.037.368 parametros totales (~7B) con ~1B activos por token, ventana de contexto nativa de 131.072 tokens con esquema posicional NoPE y vocabulario de 100.352 tokens con embeddings de entrada/salida atados. Esta cuantizacion concreta ocupa 4,07 GiB (5,03 BPW) y aplica NVFP4 solo a los expertos enrutados (`ffn_.*_exps`), manteniendo en Q8_0 las proyecciones SSM (`ssm_in`, `ssm_out`), las proyecciones de atencion (`attn_*`), los expertos compartidos (`ffn_*_shexp`) y los embeddings (`token_embd`); routers, normas y parametros de estado SSM quedan en F32.

La relevancia practica de esta publicacion es doble: por un lado, permite ejecutar un modelo MoE hibrido de ~7B con contexto de 128K en GPUs de consumo (estimacion de ~5-6 GB de VRAM), y por otro, al tener 36 de 40 bloques SSM con estado recurrente de tamano fijo, la cache KV solo crece en las 4 capas de atencion, lo que abarata mucho el despliegue en contextos largos. La cuantizacion esta calibrada con una importance matrix de 3.004 fragmentos de 512 tokens (perplejidad reportada de 4,5405 ± 0,01352) que se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `granitehybrid` (`GraniteMoeHybridForCausalLM`): Mamba-2 SSM + GQA + MoE |
| Parametros totales | 6.939.037.368 (~7B) |
| Parametros activos | ~1B por token |
| Longitud de contexto | 131.072 tokens (nativo, esquema NoPE) |
| Tipos de cuantizacion | NVFP4 mixto: expertos enrutados en NVFP4 (E2M1 con escalas de subbloque UE4M3 de 16 elementos), SSM/atencion/expertos compartidos/embeddings en Q8_0, routers y estados en F32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (4,07 GiB, 5,03 BPW); imatrix F32 de 74 MB incluida |
| Bloques totales | 40 (36 Mamba-2 SSM + 4 GQA en indices 5, 15, 25, 35) |
| Expertos por capa MoE | 64 enrutados, 6 activos por token, 1 compartido (`shared_intermediate_size = 1024`) |
| Vocabulario | 100.352 tokens, embeddings atados |
| Entrada | Texto |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un hibrido poco habitual: 36 de los 40 bloques son capas de espacio de estados Mamba-2, que mantienen un estado recurrente de tamano fijo y sustituyen a la atencion en la mayor parte de la red, mientras que solo 4 bloques (indices 5, 15, 25 y 35) usan atencion con Grouped-Query Attention. Sobre esa columna vertebral se insertan capas MoE de grano fino con 64 expertos enrutados, 6 activos por token y un experto compartido siempre activo de dimension intermedia 1024, lo que da ~1B parametros activos sobre ~7B totales. El esquema posicional es NoPE, sin embeddings posicionales explicitos, lo que junto con el estado recurrente permite sostener la ventana nativa de 131.072 tokens.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF/DPO) no hay informacion en la documentacion proporcionada; solo se referencian los papers arXiv 2505.02390, 2608.27513 y 2210.17323 en las etiquetas del repositorio. La innovacion tecnica de esta publicacion concreta es el esquema de cuantizacion mixta consciente de la arquitectura: se cuantiza a NVFP4 unicamente las matrices de los expertos enrutados, que son las mas tolerantes al ruido de redondeo, y se preservan en Q8_0 las proyecciones recurrentes SSM y las de atencion, mas sensibles. El pipeline se ejecuto con `llama.cpp` 1.1.0-dev (build 12840, commit 115deee8e) parcheado para habilitar `LLAMA_FTYPE_MOSTLY_NVFP4`, con postprocesado mediante `fix_nvfp4_scales.py` para inyectar los tensores `.scale` en F32 que el cargador necesita.

## Capacidades

- Generacion de texto conversacional y no conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento multi-paso y cadenas de pensamiento, segun la familia Granite 4.0.
- Procesamiento de contextos muy largos: hasta 131.072 tokens nativos, con coste de cache KV limitado a las 4 capas de atencion.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta cuantizacion.
- Capacidades de agente: no confirmado en la informacion proporcionada.
- Vision y audio: no soportados (entrada exclusivamente de texto).
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas del repositorio).

## Casos de uso

- Procesamiento de documentos largos en local: con 131.072 tokens de contexto y una cache KV que solo crece en 4 capas, se puede analizar un contrato, un informe o un libro completo en una GPU de consumo de 8-12 GB, resumiendo o extrayendo clausulas sin truncar el texto.
- Asistente de codigo en estacion de trabajo: el modelo cabe en ~5-6 GB de VRAM, por lo que se puede servir con `llama-server` junto al IDE y mantener conversaciones multi-turno con el repositorio completo en contexto.
- Chat de atencion al cliente autoalojado: el bajo coste de inferencia (~1B parametros activos) y la licencia Apache 2.0 permiten desplegar el modelo en servidores propios sin cuotas por token ni restricciones comerciales, gestionando historiales largos de conversacion.
- Clasificacion y extraccion de informacion sobre lotes grandes: al ser MoE con 6 de 64 expertos activos, el throughput por token es bajo en computo, lo que abarata procesar miles de documentos en pipelines batch con `llama-cli`.
- Resumen y generacion en dispositivos con GPU AMD o Intel: la cuantizacion NVFP4 esta soportada via kernels genericos MMQ/MMVQ en ROCm/HIP y shaders en Vulkan, lo que abre el despliegue en Radeon (RDNA2/3/4, CDNA) e Intel Arc (SYCL/Vulkan) sin GPU NVIDIA.
- Prototipado de agentes y automatizaciones: servir el modelo con `llama-server --jinja` como backend compatible con la API de chat permite integrarlo en orquestadores de agentes y flujos de trabajo internos.
- Evaluacion de arquitecturas hibridas SSM+MoE: util para investigadores que quieran medir el comportamiento de Mamba-2 con MoE en tareas de recuperacion de contexto largo sin invertir en hardware de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento reportado es la perplejidad de calibracion de la importance matrix: `PPL = 4,5405 ± 0,01352` sobre 3.004 fragmentos de 512 tokens, que corresponde al proceso de cuantizacion y no a una evaluacion comparativa del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: ~5-6 GB con el fichero NVFP4 de 4,07 GiB a contextos moderados.
- GPU de consumo: cabe en tarjetas de 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070, RX 7600 XT, Arc B580). En 6 GB el margen es muy ajustado y obliga a reducir contexto.
- GPU profesionales: A100, H100, L40S y RTX 4090 sin problema; en Blackwell (sm_100+) se ejecuta con MMA de tensor cores nativo W4A4, mientras que en Ampere, Ada y Pascal se usa dequantizacion generica MMQ/MMVQ.
- Aceleracion por backend: CUDA (NVIDIA), ROCm/HIP y Vulkan (AMD RDNA2/3/4 y CDNA), SYCL y Vulkan (Intel Arc, con optimizaciones XMX/ESIMD para Battlemage/Xe2 en desarrollo, PR #32981).
- Despliegue: `llama.cpp` build b12840 o superior (incluye `GGML_TYPE_NVFP4`, tipo 40); `llama-server` con `-ngl 99 -c 16384 --jinja` o `llama-cli`. No se documenta soporte en vLLM, TGI ni Ollama en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| granite-4.0-h-tiny-NVFP4-GGUF (esta ficha) | ~6,94B | ~1B | 131.072 | Apache 2.0 | GGUF NVFP4 mixto | Hibrido Mamba-2 + GQA + MoE, 4,07 GiB |
| ibm-granite/granite-4.0-h-tiny (base) | ~6,94B | ~1B | 131.072 | Apache 2.0 | safetensors (BF16) | Referencia sin cuantizar; ~13,2 GiB en BF16 |
| Alternativas de ~7B densos con contexto largo | ~7B | ~7B | variable | variable | GGUF/safetensors | No disponible en la informacion proporcionada |

La comparacion con modelos de la misma categoria (tamano o tarea) no esta disponible en la informacion proporcionada mas alla del propio modelo base. Frente a un denso de ~7B, la ventaja estructural de este modelo es el coste de inferencia de ~1B parametros activos y una cache KV limitada a 4 capas de atencion, lo que reduce VRAM y tiempo por token en contextos largos; la contrapartida es la dependencia de un backend `llama.cpp` reciente con soporte NVFP4.

## Limitaciones y advertencias

- Cuantizacion agresiva en los expertos: NVFP4 (4 bits E2M1) puede degradar tareas sensibles al detalle numerico o al razonamiento fino en comparacion con el modelo base en BF16; no se aportan evaluaciones comparativas que cuantifiquen la perdida.
- Requiere `llama.cpp` build 12840 o superior; versiones anteriores no cargan `GGML_TYPE_NVFP4`. La generacion directa con `llama-quantize` no esta expuesta upstream sin parcheo e inyeccion de tensores `.scale`.
- En GPUs anteriores a Blackwell (Ampere, Ada, Pascal) no hay ejecucion nativa W4A4: se usan kernels genericos de dequantizacion, con la consiguiente perdida de rendimiento respecto a tensor cores FP4.
- Soporte en Intel Arc con XMX/ESIMD aun en desarrollo (PR abierto); en Mesa Vulkan con `fp4: 0` la ejecucion pasa por shaders de dequantizacion en software.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue ni confirmar el castellano como idioma de entrenamiento.
- Riesgo de alucinacion inherente a los modelos generativos; no hay evaluaciones de fidelidad publicadas para esta cuantizacion.
- Soporte de tool calling y de agentes no confirmado en la documentacion proporcionada; conviene validarlo antes de usarlo en produccion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor de la cuantizacion no ofrece garantias sobre el artefacto.
- El repositorio tiene 661 descargas y 0 likes, con creacion y actualizacion el mismo dia (29 de noviembre de 2026): es un artefacto reciente y con poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stornic56/granite-4.0-h-tiny-NVFP4-GGUF
- Fichero GGUF: https://huggingface.co/stornic56/granite-4.0-h-tiny-NVFP4-GGUF/blob/main/granite-4.0-h-tiny-NVFP4.gguf
- Importance matrix: https://huggingface.co/stornic56/granite-4.0-h-tiny-NVFP4-GGUF/blob/main/granite-4.0-h-tiny-NVFP4-imatrix.gguf
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-tiny
- llama.cpp: https://github.com/ggml-org/llama.cpp
- PR de soporte Intel Arc NVFP4: https://github.com/ggml-org/llama.cpp/pull/32981
- Paper arXiv 2505.02390: https://arxiv.org/abs/2505.02390
- Paper arXiv 2608.27513: https://arxiv.org/abs/2608.27513
- Paper arXiv 2210.17323: https://arxiv.org/abs/2210.17323
