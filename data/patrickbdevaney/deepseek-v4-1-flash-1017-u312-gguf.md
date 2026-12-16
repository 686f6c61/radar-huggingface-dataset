# patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF

## Resumen
DeepSeek-V4.1-Flash-1017-U312-GGUF es una cuantización GGUF de un modelo MoE de DeepSeek (base `deepseek-ai/DeepSeek-V4.1-Flash-1017-1017`), publicada por el usuario patrickbdevaney. Se trata de un build con poda de expertos: conserva 312 de los 384 expertos enrutados por capa y cuantiza los pesos a unos 1,77 bits por peso de media (mayoritariamente IQ1_M, con slots MXFP4, IQ2_XXS, IQ2_XS y Q3_K), mientras que las rutas densas (atención, indexer, experto compartido) provienen de un overlay GPTQ NVFP4. El resultado son 6 shards GGUF que suman 104.842.865.344 bytes (unos 104,8 GB) para un modelo base de 449.944.496.952 parámetros.

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino un artefacto de despliegue experimental orientado a un único dispositivo (NVIDIA Jetson AGX Thor de 128 GB). Requiere un fork específico de llama.cpp (`patrickbdevaney/llama.cpp`, rama `deepseek-v4.1-reap-thor`) porque usa tensores de expertos por pool, NVFP4 con escala por tensor y un almacén de filas Engram que upstream no soporta. Incluye además un proyector de visión BF16 y un drafter DSpark opcional.

La licencia declarada es MIT, heredada del modelo base según los metadatos del Hub. El repositorio ocupa 113,8 GB e incluye pesos, proyector de visión, drafter y scripts de arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con expertos enrutados por capa, expertos compartidos, mecanismo Engram (almacén de filas `wkv`), hyper-connections y sinks; capas DSpark/MTP opcionales |
| Parametros totales | 449.944.496.952 (metadatos del Hub, modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona una medición a 16K de contexto, sin declarar el máximo) |
| Tipos de cuantizacion | GGUF: IQ1_M (mayoritario en expertos), MXFP4, IQ2_XXS, IQ2_XS, Q3_K, NVFP4 (overlay GPTQ), BF16, F32; media de 1,767 bpw en expertos enrutados |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF en 6 shards (máx. 20 GB cada uno, `llama-gguf-split`); proyector de visión GGUF BF16; drafter GGUF Q8_0 |

## Arquitectura y entrenamiento
El modelo base es un transformer de mezcla de expertos (MoE) de DeepSeek con 384 expertos enrutados por capa, de los cuales esta build conserva 312 tras poda (expert pruning). El router se guarda en BF16 con 312 filas por capa, correspondientes únicamente a los expertos retenidos. Las rutas densas —atención, indexer y experto compartido— se toman de un overlay GPTQ NVFP4 con reempaquetado bit-exacto y una escala F32 por tensor. Embeddings, salida, normas y compresor van en BF16; hyper-connections y sinks en F32. El mecanismo Engram aporta un almacén de filas `wkv` en BF16 (decodificación exacta desde la fuente FP8), pero las tablas Engram no están incluidas en el GGUF y deben construirse localmente.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset ni sobre fases de RLHF o DPO. La model card sí documenta innovaciones de despliegue: decodificación especulativa mediante el drafter DSpark (1,32× más rápido en mediana sobre 12 prompts, opcional y no activado por defecto), cuantización NVFP4 con escala por tensor y un formato de tensores de expertos por pool específico del fork. También se probaron cuatro mejoras candidatas (re-redondeo GPTQ de expertos IQ1_M, entrenamiento de ganancias de norma, detector de bucles con redibujado y un intercambio de 3 expertos); ninguna superó la puerta pre-registrada.

## Capacidades
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y generación de código: la model card menciona pruebas de bucles en código y un detector de bucles, lo que indica uso previsto en tareas de programación.
- Entrada de imagen mediante el proyector de visión `mmproj-DeepSeek-V4.1-Flash-1017-bf16.gguf` (ViT y aligner del modelo base en BF16). En la validación declarada respondió 12 de 12 preguntas sobre imágenes.
- Decodificación especulativa opcional con el drafter DSpark Q8_0 (`DSPARK=1`), con una mejora medida de 1,32×.
- Compatibilidad con endpoints del Hub (`endpoints_compatible`).
- Soporte multilingüe: no disponible.
- Tool calling y uso en agentes: no disponible en la información proporcionada.

## Casos de uso
- Inferencia local en Jetson AGX Thor: el artefacto está medido y validado exclusivamente en un dispositivo Thor de 128 GB, con `thor/build.sh` y `thor/start.sh`. Es el escenario para el que se construyó.
- Experimentación con poda de expertos en MoE: permite estudiar el efecto de retener 312 de 384 expertos por capa con cuantización agresiva a ~1,77 bpw, comparando con la variante REAP192 del mismo autor.
- Investigación sobre cuantización extrema: la combinación IQ1_M + MXFP4 + NVFP4 con escala por tensor sirve para medir degradación de calidad a bits por peso muy bajos (la model card reporta caídas de acuerdo top-1 de 0,025 al re-redondear con GPTQ, frente a un umbral de 0,005).
- Evaluación de decodificación especulativa: el drafter DSpark incluido permite medir ganancias de throughput (1,32× mediana) y el compromiso con el presupuesto de memoria (2,82 GiB libres con mmproj a 16K frente a un límite de 3 GiB).
- Prototipado multimodal con llama.cpp: el proyector BF16 habilita preguntas sobre imágenes en un entorno GGUF, útil para validar pipelines de visión antes de pasar a un modelo mayor.
- Banco de pruebas de portabilidad: el repositorio publica recetas investigadas (no probadas) para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU, lo que lo convierte en material de partida para validar despliegues en otras plataformas.
- Reproducción de builds GGUF: los hashes SHA-256 por shard y del archivo sin dividir permiten verificar artefactos en pipelines internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas de validación: 12 de 12 preguntas de imagen respondidas exactamente con el proyector de visión, 1,32× de aceleración con el drafter DSpark (mediana sobre 12 prompts), acuerdo top-1 de 0,025 al re-redondear expertos IQ1_M con GPTQ (límite permitido 0,005) y reducción de bucles de 136 a 118 con el detector de bucles (se exigía la mitad).

## Requisitos de hardware
- VRAM/ memoria estimada: los pesos GGUF ocupan 104,8 GB (6 shards). El proyector de visión añade 972.208.160 bytes y el drafter DSpark Q8_0 añade 7.976.903.072 bytes.
- Hardware validado: una NVIDIA Jetson AGX Thor de 128 GB. Con mmproj cargado a 16K de contexto quedaban 2,82 GiB libres, por debajo del límite de 3 GiB fijado antes de medir.
- GPU recomendadas: no disponible como recomendación oficial; la model card solo menciona recetas investigadas y no probadas para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- ¿Cabe en GPU de consumo? No hay datos medidos; con 104,8 GB de pesos no cabe en una GPU de consumo individual sin offload.
- Despliegue: exclusivamente llama.cpp con el fork `patrickbdevaney/llama.cpp`, rama `deepseek-v4.1-reap-thor`, commit `9d19db67f` o posterior (commits anteriores tienen un bug de MoE enrutado en CUDA que produce salidas incorrectas). Compilación con `thor/build.sh` (CUDA, sm_110). No compatible con llama.cpp upstream.
- Almacenamiento adicional: las tablas Engram no están en el GGUF; hay que construir dos ficheros de filas de ~101 GB cada uno en NVMe a partir de los shards 47/48 del checkpoint base sin podar, y ubicarlos en `engram_rows` o en `ENGRAM_DIR`.
- Latencia y throughput: no disponible (solo la mejora relativa de 1,32× del drafter).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-U312-GGUF (este) | 449.944.496.952 (base) | no disponible | GGUF IQ1_M/MXFP4/NVFP4, 1,767 bpw en expertos | MIT | Hub, 6 shards, 104,8 GB |
| DeepSeek-V4.1-Flash-1017-REAP192-GGUF | no disponible | no disponible | GGUF (mismo proyector y drafter) | MIT (según base) | Hub, mismo autor |
| DeepSeek-V4.1-Flash-1017-U312-Thor | no disponible | no disponible | build Thor (origen de este GGUF) | MIT (según base) | Hub, mismo autor |
| deepseek-ai/DeepSeek-V4.1-Flash-1017 (base) | 449.944.496.952 | no disponible | pesos originales | MIT | Hub |

La comparativa se limita a variantes del mismo modelo base; no hay datos de rendimiento que permitan comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias
- Requiere un fork de llama.cpp; upstream no puede cargar el modelo. Commits anteriores a `9d19db67f` en la rama producen salidas incorrectas por un bug de MoE enrutado en CUDA.
- Las tablas Engram no están incluidas: sin construir los dos ficheros de ~101 GB en NVMe el modelo no funciona correctamente.
- Cuantización muy agresiva (1,767 bpw de media en expertos): cabe esperar degradación de calidad; la propia model card documenta que el re-redondeo GPTQ de expertos IQ1_M empeora el acuerdo top-1 en 0,025.
- Problema de bucles en generación de código: la model card reporta 136 bucles y solo consiguió bajarlos a 118 con un detector, sin alcanzar el umbral exigido.
- Validación restringida a un único dispositivo (Jetson AGX Thor de 128 GB). Las recetas para otras plataformas están investigadas pero no probadas.
- Margen de memoria ajustado: con visión y drafter a 16K de contexto quedan 2,82 GiB libres, por debajo del límite de 3 GiB establecido por el autor.
- Idiomas soportados no disponibles; no hay información sobre sesgos, alucinación ni comportamiento multilingüe.
- Licencia MIT declarada en el Hub, pero conviene verificar los términos del modelo base antes de uso comercial.
- El repositorio tiene 0 likes y 1168 descargas; es un artefacto de autor individual, no una publicación oficial de DeepSeek.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF
- Build Thor de origen: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-Thor
- Variante REAP192 GGUF: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-REAP192-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor
- Repositorio de portabilidad y metodología: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Metodología: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/blob/main/docs/METHODOLOGY.md
