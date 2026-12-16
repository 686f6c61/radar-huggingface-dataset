# patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-U312-GGUF es una cuantizacion GGUF del modelo DeepSeek-V4.1-Flash-1214, publicada por el usuario patrickbdevaney. El modelo base pertenece a la familia DeepSeek V4.1 Flash, con arquitectura MoE (Mixture of Experts) de 449.944.496.952 parametros totales segun los metadatos del Hub, y esta distribuido en seis shards GGUF que suman 104.842.044.864 bytes (aproximadamente 104,8 GB en disco).

La particularidad de esta variante es que aplica una poda de expertos (expert pruning) que conserva 312 de los 384 expertos enrutados por capa, junto con una capa densa procedente de un overlay GPTQ NVFP4. Los pesos de los expertos se almacenan mayoritariamente en IQ1_M, con algunos slots en MXFP4, IQ2_XXS, IQ2_XS y Q3_K, a una media de 1,767 bits por peso. El modelo requiere un fork especifico de llama.cpp, ya que la version upstream no puede cargarlo.

Es relevante porque demuestra una via de despliegue de un MoE de gran tamano en un formato GGUF de baja precision y con soporte de vision (proyector mmproj separado) y de decodificacion especulativa (drafter DSpark opcional), orientado a hardware con memoria limitada como Jetson Thor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con enrutado por capa; incluye capa densa, tower de vision ViT y modulos Engram y DSpark/MTP |
| Parametros totales | 449.944.496.952 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | IQ1_M (mayoritario en expertos), MXFP4, IQ2_XXS, IQ2_XS, Q3_K; NVFP4 (GPTQ overlay en atencion, indexer y experto compartido); BF16 y F32 en otras componentes; media de 1,767 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards de hasta 20 GB, 104.842.044.864 bytes en total), mas mmproj BF16 y drafter Q8_0 opcional |

## Arquitectura y entrenamiento

El modelo base es un MoE con 384 expertos enrutados por capa, de los cuales esta variante conserva 312 tras la poda. La arquitectura incluye atencion, indexer, experto compartido, modulos de hyper-connections y sinks, y una componente denominada Engram con matrices `wkv` decodificadas de forma exacta desde FP8 a BF16. El tower de vision (ViT y aligner del modelo base) se distribuye como archivo `mmproj` separado en BF16, y las capas DSpark/MTP (drafter de decodificacion especulativa, capas objetivo 37, 38 y 39) se ofrecen como archivo opcional en Q8_0.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, ya que la model card proporcionada corresponde a la cuantizacion y no al modelo base. La innovacion tecnica destacable de esta variante es el formato de almacenamiento: tensores de expertos en pools por capa, NVFP4 con escala por tensor, y un almacen de filas Engram (`Engram row store`) que debe construirse localmente a partir del checkpoint 1214 mediante el script `ops/s09_engram_rowfile.py`. La conversion se realizo directamente desde el layout `thor-v1`, sin recuantizar desde otro GGUF.

## Capacidades

- Generacion de texto conversacional, con plantilla de chat propia del modelo 1214 (`chat_template.jinja`) embebida en el GGUF.
- Capacidades multimodales: el tower de vision se carga mediante el archivo `mmproj-DeepSeek-V4.1-Flash-1214-bf16.gguf`.
- Decodificacion especulativa opcional mediante el drafter DSpark (`dspark-DeepSeek-V4.1-Flash-1214-Q8_0.gguf`), con parametros `--spec-type draft-dspark`, `--spec-draft-n-max 3` y `--spec-draft-p-min 0.5`.
- Razonamiento y codigo: no disponible de forma explicita en la informacion proporcionada; la model card no detalla capacidades especificas de tool calling, agentes ni matemeticas.
- Soporte multilingue: no disponible.
- Integracion con llama.cpp mediante fork especifico (tag `v41-1214-u312`, commit `f40d8b978ea5`), con soporte de `--jinja` y `--no-prefill-assistant`.

## Casos de uso

- Despliegue en dispositivos edge con memoria limitada: la cuantizacion a 1,767 bpw y la poda de expertos permiten cargar un MoE de ~450.000 millones de parametros en hardware como Jetson Thor, donde una version en BF16 no cabria. El ejemplo de ejecucion de la model card usa `-ngl 999` con CUDA sm_110.
- Inferencia multimodal en local: combinando el GGUF con el `mmproj` BF16 se puede procesar imagen y texto en un servidor llama.cpp propio, util para prototipos de analisis de documentos o imagenes sin depender de APIs externas.
- Aceleracion de generacion con decodificacion especulativa: el drafter DSpark opcional permite reducir la latencia en tareas de generacion larga, a costa de memoria adicional (en la version 1017 el drafter y el mmproj dejaban menos de 3 GiB libres a 16K de contexto, por lo que se recomienda omitir `--mmproj` si se usa el drafter).
- Servidor de chat conversacional: con `llama-server`, `--jinja` y la plantilla embebida se puede exponer un endpoint compatible con la API de chat para aplicaciones conversacionales, usando `-np 1` para una unica ranura de procesamiento.
- Investigacion sobre poda de expertos y cuantizacion extrema: el repositorio documenta recetas de portabilidad a DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU, lo que lo convierte en una referencia para estudiar el impacto de conservar 312 de 384 expertos a baja precision.
- Evaluacion comparativa de cuantizaciones: al existir una version previa (1017 U312 GGUF) con el mismo pipeline de conversion, sirve como punto de comparacion para medir el efecto de la poda y del formato IQ1_M frente a otras configuraciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las evaluaciones comparativas frente a la release 1017 aun no se han ejecutado, y remite a la Thor card para lo medido sobre esa build.

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF completo ocupa 104.842.044.864 bytes (unos 97,6 GiB) en disco; el mmproj BF16 anade 972.208.160 bytes (~0,9 GiB) y el drafter DSpark Q8_0 anade 7.976.913.344 bytes (~7,4 GiB).
- GPU recomendadas: la build de referencia usa CUDA sm_110 (Jetson Thor). La model card incluye recetas investigadas, no probadas, para DGX Spark, RTX 50/40/30-series, configuraciones multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- Cabe en GPU consumer: no disponible como dato confirmado; las recetas para RTX 50/40/30 estan investigadas pero no testadas. Dado el tamano de ~97,6 GiB, no cabria en una unica GPU consumer de 24 GB sin tecnicas adicionales no documentadas.
- Opciones de despliegue: exclusivamente el fork `patrickbdevaney/llama.cpp` (rama `deepseek-v4.1-reap-thor`, tag `v41-1214-u312`). Upstream llama.cpp no puede cargarlo porque usa tensores de expertos en pools por capa, NVFP4 con escala por tensor y el almacen de filas Engram. No hay soporte documentado para vLLM, TGI, Ollama ni otros motores.
- Latencia y throughput estimados: no disponibles. La model card no publica cifras de rendimiento; solo indica que con el drafter y el mmproj activos en la version 1017 quedaban menos de 3 GiB de memoria libre a 16K de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-U312-GGUF (este) | 449.944.496.952 totales | no disponible | GGUF, 6 shards, 1,767 bpw | MIT | Poda a 312/384 expertos, requiere fork de llama.cpp |
| DeepSeek-V4.1-Flash-1214-U312-Thor | mismos pesos que este GGUF | no disponible | layout `thor-v1` | MIT | Version de referencia para Jetson Thor; mismo pipeline de conversion |
| DeepSeek-V4.1-Flash-1017-U312-GGUF | no disponible | no disponible | GGUF | MIT | Release previa del mismo autor, validada con commit `9d19db67f`; las evaluaciones comparativas con la 1214 aun no se han ejecutado |
| DeepSeek-V4.1-Flash-1214 (base) | 449.944.496.952 totales | no disponible | checkpoint original (incluye overlay GPTQ NVFP4) | no disponible en la informacion | Modelo base sin poda de expertos ni cuantizacion IQ1_M |

## Limitaciones y advertencias

- Requiere un fork especifico de llama.cpp: la version upstream no carga el modelo. Sin el tag `v41-1214-u312` (commit `f40d8b978ea5`) la inferencia falla.
- Las tablas Engram no estan incluidas en el GGUF: hay que construir los archivos de filas `.v41rows` localmente a partir del checkpoint 1214 con `ops/s09_engram_rowfile.py` y apuntar `LLAMA_ENGRAM_ROWFILE_DIR` al directorio resultante.
- Las recetas de portabilidad a otras GPU (DGX Spark, RTX, H100/H200/B200, Apple Silicon, AMD, Intel Arc, CPU) estan investigadas pero no testadas; solo la build CUDA sm_110 esta validada.
- La cuantizacion IQ1_M a 1,767 bpw implica una perdida de precision considerable en los expertos; no hay evaluaciones comparativas publicadas frente a la release 1017 ni frente al modelo base sin poda, por lo que el impacto en calidad no esta cuantificado.
- La poda de 72 de los 384 expertos por capa puede degradar el rendimiento en dominios poco representados; no se documenta que criterio de seleccion se uso ni que tareas se ven afectadas.
- El uso conjunto del drafter DSpark y del mmproj deja poco margen de memoria (en la version 1017, menos de 3 GiB libres a 16K de contexto); se recomienda omitir `--mmproj` si se activa el drafter.
- No se dispone de informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni restricciones adicionales de uso comercial mas alla de la licencia MIT.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card indica que las evaluaciones comparativas con la release 1017 aun no se han ejecutado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Version Thor (mismos pesos, layout `thor-v1`): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-Thor
- Release previa 1017 U312 GGUF: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1017-U312-GGUF
- Fork de llama.cpp: https://github.com/patrickbdevaney/llama.cpp/tree/deepseek-v4.1-reap-thor (tag `v41-1214-u312`, commit `f40d8b978ea5`)
- Recetas de portabilidad: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Script de filas Engram: `ops/s09_engram_rowfile.py` (referenciado en la model card; la URL completa no esta disponible en la informacion proporcionada)
