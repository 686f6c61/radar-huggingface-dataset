# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix

## Resumen

Gemma 4 E2B Tenstorrent Tensix es una distribucion cuantizada del modelo base google/gemma-4-E2B, publicada por Xylolabs y optimizada especificamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo ni de un fine-tune, sino de una reempaquetado de los pesos originales en formatos de bloque de coma flotante (block floating point, BFP) que el hardware Tensix puede ejecutar de forma nativa a traves de las pilas tt-metal, ttnn y tt-forge.

El repositorio ofrece dos niveles de cuantizacion: BFP4 (MLP en bfloat4_b, atencion en bfloat8_b y resto en bf16) y BFP8 (atencion y MLP en bfloat8_b, resto en bf16), cada uno en version descomprimida y en version empaquetada en tiles Tensix. La version BFP4 ocupa 6,778 GB empaquetada y presenta una divergencia media de KL de 0,03708 frente a BF16, mientras que BFP8 ocupa 7,556 GB con una KL media de 0,00151. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal any-to-any de Google sobre aceleradores Tensix sin reentrenamiento, algo poco habitual en el ecosistema open source, donde la mayoria de las cuantizaciones estan pensadas para GPU (GGUF, AWQ, GPTQ). El pipeline declarado es any-to-any, lo que sugiere capacidades multimodales, aunque la model card no detalla las modalidades concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base google/gemma-4-E2B); pesos cuantizados en block floating point para Tensix |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), bf16 para capas residuales |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/) |
| Tamano del repositorio | 18,8 GB |
| Tamano empaquetado BFP4 | 6,778 GB |
| Tamano empaquetado BFP8 | 7,556 GB |
| Divergencia KL media BFP4 | 0,03708 |
| Divergencia KL media BFP8 | 0,00151 |
| Hardware objetivo | Tenstorrent Wormhole y Blackhole (Tensix) |
| Pipeline | any-to-any |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E2B es un transformer de la familia Gemma 4 de Google, descrito en el informe tecnico arXiv:2607.02770. La model card de esta distribucion no detalla la arquitectura interna del base (numero de capas, dimension oculta, atencion, etc.), por lo que esos datos no estan disponibles en la informacion proporcionada. Tampoco se especifican los datos de entrenamiento originales, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica de esta publicacion no esta en el entrenamiento sino en la cuantizacion: Xylolabs aplica block floating point (BFP) mediante su herramienta tensix-bfp-gptq, que convierte las matrices del modelo a formatos bfloat4_b y bfloat8_b compatibles con las tiles de la NPU Tensix. La cuantizacion BFP agrupa bloques de valores con un exponente compartido, lo que reduce el ancho de bits por elemento sin perder rango dinamico. El repositorio incluye scripts (pack_tensix.py y verify_grid.py) para empaquetar y verificar los pesos, y la verificacion tensor a tensor confirma que las versiones empaquetadas son identicas a las descomprimidas salvo por el signo del cero (-0.0 se carga como +0.0).

## Capacidades

- Generacion de texto y continuacion de secuencias: el modelo es la version preentrenada, sin plantilla de chat, por lo que completa texto en lugar de mantener conversaciones.
- Pipeline any-to-any declarado: sugiere entrada y salida multimodal, aunque la model card no especifica que modalidades estan activas en esta distribucion.
- Inferencia sobre NPU Tensix: ejecucion nativa en Wormhole y Blackhole mediante ttnn y tt-metal.
- Compatibilidad con transformers: los pesos descomprimidos se cargan con AutoModelForCausalLM en bfloat16 y device_map="auto".
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la evaluacion KL solo cubre ingles y coreano.
- Modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal es ejecutar Gemma 4 E2B en servidores con NPU Wormhole o Blackhole, aprovechando los formatos BFP nativos para reducir el consumo energetico frente a GPU equivalentes.
- Investigacion en cuantizacion BFP: el repositorio incluye scripts de empaquetado y verificacion, lo que permite reproducir y auditar el proceso de cuantizacion sobre tiles Tensix.
- Prototipado de pipelines any-to-any en hardware no NVIDIA: util para equipos que quieren evaluar modelos multimodales sin depender de CUDA.
- Generacion de texto por lotes: al ser un modelo preentrenado sin plantilla de chat, encaja en tareas de continuacion de texto, resumen o generacion de documentos en pipelines batch.
- Educacion y formacion: la combinacion de pesos abiertos, licencia Apache 2.0 y scripts de verificacion lo hace util para ensenar cuantizacion y despliegue en aceleradores especializados.
- Benchmarking de hardware: sirve como carga de referencia para medir latencia y throughput de las NPU Tensix con un modelo de tamano medio.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL frente a BF16 sobre 8.176 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M.

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| BFP4 | 6,778 | 0,03708 |
| BFP4 packed | 8,585 | 0,03708 |
| BFP8 | 7,556 | 0,00151 |
| BFP8 packed | 9,364 | 0,00151 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole con soporte Tensix.
- VRAM: no aplica; el modelo se ejecuta en memoria DRAM de la NPU Tensix. El tamano empaquetado es de 6,778 GB (BFP4) y 7,556 GB (BFP8), por lo que se necesita una NPU con al menos esa capacidad de DRAM.
- GPU: no es el hardware objetivo. La carga con transformers en bfloat16 requiere una GPU con memoria suficiente para el modelo en precision completa, cuyo tamano no esta especificado.
- Consumer GPU: no disponible; la distribucion esta pensada para Tensix, no para GPU de consumo.
- Despliegue: ttnn/tt-metal para Tensix, transformers para los pesos descomprimidos, tensix-runner 1cd8d64 o posterior para los pesos empaquetados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix | no disponible | no disponible | BFP4 / BFP8 | Apache 2.0 | Tenstorrent Tensix |
| google/gemma-4-E2B | no disponible | no disponible | bf16 original | Apache 2.0 (segun la card) | GPU / TPU |
| Cuantizaciones GGUF de Gemma 4 E2B | no disponible | no disponible | Q4_K_M, Q5_K_M, etc. | depende del publicador | CPU / GPU consumer |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. La referencia Q4_K_M que aparece en la model card se usa solo como umbral de calidad, no como modelo comparable publicado.

## Limitaciones y advertencias

- Es la version preentrenada: no incluye plantilla de chat ni ajuste por instrucciones, por lo que no es adecuada para asistencia conversacional directa sin un fine-tune posterior.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03708 frente a BF16, superior a la de BFP8 (0,00151); para tareas sensibles a la precision conviene usar BFP8.
- La evaluacion de calidad solo cubre ingles y coreano; el rendimiento en castellano no esta verificado.
- No se publican benchmarks de tareas, por lo que no se puede comparar su rendimiento downstream con el modelo base.
- Dependencia de hardware Tenstorrent: los pesos empaquetados requieren tensix-runner 1cd8d64 o posterior y no funcionan en GPU sin conversion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a los modelos de lenguaje preentrenados.
- Sesgos: no documentados en la model card; se heredan los del modelo base google/gemma-4-E2B.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el NOTICE y la licencia del modelo base antes de redistribuir.
- El repositorio pesa 18,8 GB porque incluye cuatro carpetas con los mismos pesos en distintos formatos; descargar solo la carpeta necesaria reduce el consumo de disco.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix/blob/main/LICENSE
