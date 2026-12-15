# Xylolabs/Ling-3.2-flash-GGUF

## Resumen

Ling-3.2-flash-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo inclusionAI/Ling-3.2-flash, publicadas por Xylolabs para su uso con llama.cpp. El modelo base es un modelo de generacion de texto de gran escala con 563.946.483.520 parametros totales (segun metadatos del Hub), orientado a inferencia conversacional y compatible con endpoints. La model card del autor indica que el modelo original soporta entradas de texto, imagen y video en una ventana de contexto de 1M tokens.

La relevancia de esta publicacion radica en que ofrece versiones cuantizadas de un modelo de mas de 560.000 millones de parametros en formatos que van de 3,75 a 8,51 bits por peso, con mediciones de calidad (KL sobre WikiText-2, chat y held-out) y de repeticion publicadas para cada preset. Esto permite desplegar el modelo en configuraciones de memoria limitada, manteniendo los expertos enrutados en RAM del host y descargando el resto de capas a la GPU.

El repositorio ocupa 2.574,1 GB y se distribuye en multiples splits por cuantizacion. La licencia declarada es MIT, heredada del modelo base. La arquitectura del modelo original no se detalla en la informacion disponible, aunque la referencia a "expertos enrutados" en las instrucciones de despliegue sugiere una arquitectura de mezcla de expertos (MoE).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona expertos enrutados, lo que sugiere MoE) |
| Parametros totales | 563.946.483.520 |
| Parametros activos | No disponible |
| Longitud de contexto | 1.000.000 tokens (segun extracto de la model card upstream); los presets de hardware se miden a 32.768 tokens |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q5_K_M, IQ3_M, Q3_K_M, Q8_0, y preset B200-RAM192 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), multiples splits por cuantizacion |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base inclusionAI/Ling-3.2-flash, ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de la cuantizacion menciona "expertos enrutados" (routed experts), "expertos compartidos" (shared experts) y "controles de enrutamiento", lo que indica que el modelo base emplea una arquitectura de mezcla de expertos con enrutamiento. Tambien se mencionan tensores recurrentes, lo que sugiere la presencia de capas recurrentes o hibridas, aunque no se especifica el tipo.

En cuanto al proceso de cuantizacion, Xylolabs utiliza una matriz de importancia (imatrix) para guiar la cuantizacion de los expertos enrutados (Q4_K y Q5_K), expertos compartidos (Q5_K), proyecciones de atencion (Q6_K o Q5_0), tensores densos de feed-forward (Q4_K y Q6_K) y la cabeza LM (Q6_K). Los embeddings de tokens usan Q5_K, y los controles recurrentes y de enrutamiento se mantienen en F32. La conversion se realizo con llama.cpp PR #33360 y se ejecuta sobre llama.cpp b13072.

## Capacidades

- Generacion de texto conversacional (tag "conversational").
- Entradas multimodales de texto, imagen y video, segun el extracto de la model card upstream.
- Ventana de contexto de 1M tokens en el modelo base.
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Uso con llama.cpp mediante llama-cli y llama-server.
- Soporte de descarga parcial de capas a GPU con expertos enrutados en RAM del host.
- No se dispone de informacion sobre tool calling, function calling, agentes, modo thinking o capacidades multilingues especificas.

## Casos de uso

- Inferencia conversacional de largo contexto: el modelo base soporta 1M tokens de contexto, lo que permite mantener conversaciones multi-turno extensas o procesar documentos largos sin truncar. El preset B200-RAM192 se mide a 32K tokens, pero la ventana nominal del modelo es mayor.
- Analisis de video y imagen: segun la model card upstream, el modelo acepta entradas de imagen y video, lo que lo hace adecuado para tareas de descripcion, resumen o respuesta a preguntas sobre contenido visual.
- Despliegue en entornos con memoria limitada: las cuantizaciones IQ3_M (264,06 GB) y Q3_K_M (286,54 GB) permiten ejecutar el modelo en configuraciones con menos VRAM, manteniendo los expertos enrutados en RAM del host y descargando el resto a la GPU.
- Servicio de generacion de texto en produccion: la compatibilidad con endpoints y llama-server permite exponer el modelo como API HTTP para aplicaciones de generacion de texto.
- Evaluacion comparativa de cuantizaciones: las mediciones de KL y repeticion publicadas por preset permiten elegir el equilibrio entre tamano y calidad para un caso de uso concreto.
- Investigacion sobre modelos MoE de gran escala: el modelo, con mas de 560.000 millones de parametros, es un objeto de estudio para tecnicas de cuantizacion con imatrix y descarga parcial de capas.
- Procesamiento de documentos extensos: la ventana de 1M tokens del modelo base facilita tareas de resumen, extraccion de informacion o analisis sobre corpus largos.

## Benchmarks y rendimiento

La model card de la cuantizacion publica mediciones de divergencia KL y de repeticion por preset, no benchmarks estandar (MMLU, HumanEval, GSM8K). Se presentan a continuacion los datos disponibles:

| Cuantizacion | Tamano | Bits por peso | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Answers | Repetition |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| Q4_K_M | 345,84 GB | 4,91 | 0,052324 | 0,249029 | 0,034438 | 0,11193 | 39/40 | 0 loops a 16K/32K, 2 seeds, KV q8_0 |
| IQ4_XS | 317,92 GB | 4,51 | 0,059013 | 0,256225 | 0,039121 | 0,11812 | 39/40 | 0 loops a 16K/32K, 2 seeds, KV q8_0 |
| Q5_K_M | 415,23 GB | 5,89 | 0,036748 | 0,218555 | 0,027223 | 0,09418 | 38/40 | 0 loops a 16K/32K, 2 seeds, KV q8_0 |
| IQ3_M | 264,06 GB | 3,75 | 0,126236 | 0,391846 | 0,074430 | 0,19750 | 38/40 | 0 loops a 16K/32K, 2 seeds, KV q8_0 |
| Q3_K_M | 286,54 GB | 4,06 | 0,097887 | 0,331764 | 0,058487 | 0,16271 | 39/40 | 0 loops a 16K/32K, 2 seeds, KV q8_0 |
| Q8_0 | 599,64 GB | 8,51 | pending | pending | pending | pending | pending | pending |
| B200-RAM192 | 344,88 GB | 4,89 | no disponible | no disponible | no disponible | 0,13852 | 38/40 | 0 loops a 16K/32K, 2 seeds, KV q8_0 |

Las mediciones de precision y repeticion se realizaron en una NVIDIA H200 con los expertos enrutados en RAM del host. El preset B200-RAM192 tiene 8 splits y su ajuste de memoria se calculo con llama-fit-params sin asignacion real en una H200; no se midio en una B200 ni en una B300. Con KV cache q8_0, el ajuste del preset B200-RAM192 es de 173,56 GB en CUDA0 (modelo 172,88 GB, KV cache 0,46 GB, computo 0,21 GB), dentro de los 180 GB de la B200 con un margen de 5,4 GB; la RAM del host es de 171,99 GB.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Las versiones IQ3_M (264,06 GB) y Q3_K_M (286,54 GB) son las mas ligeras; Q4_K_M (345,84 GB), IQ4_XS (317,92 GB) y Q5_K_M (415,23 GB) son intermedias; Q8_0 (599,64 GB) es la mas pesada. El preset B200-RAM192 ocupa 173,56 GB en CUDA0 con KV cache q8_0 y 171,99 GB de RAM del host.
- GPU recomendadas: NVIDIA B200 para el preset B200-RAM192 (180 GB de VRAM). Las mediciones de precision y repeticion se hicieron en NVIDIA H200. Los presets B200 y B300 se calcularon en una H200, no se midieron en esas GPUs.
- Cabe en consumer GPU: no, por el tamano de las cuantizaciones (minimo 264,06 GB), que excede la VRAM de cualquier GPU de consumo. El despliegue requiere mantener los expertos enrutados en RAM del host y descargar el resto de capas a la GPU.
- Opciones de despliegue: llama.cpp b13072 (llama-cli, llama-server); conversion con llama.cpp PR #33360. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. La model card no incluye comparativas con otras alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.2-flash-GGUF (Xylolabs) | 563.946.483.520 | 1M tokens (base); 32K en presets | KL y repeticion publicados por preset; sin benchmarks estandar | MIT | Hugging Face (13.482 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos conocidos del modelo base.
- Riesgo de alucinacion: no evaluado en la informacion disponible; las mediciones publicadas se centran en KL y repeticion, no en exactitud factual.
- Limitaciones de contexto o idioma: no se especifican los idiomas soportados; la ventana de 1M tokens corresponde al modelo base, pero los presets de hardware se miden a 32.768 tokens.
- Restricciones de licencia: la licencia MIT permite uso comercial, pero se recomienda revisar los archivos LICENSE y NOTICE del repositorio.
- Caveats de produccion: el tamano minimo de las cuantizaciones (264,06 GB) impide el despliegue en GPUs de consumo; se requiere RAM del host para los expertos enrutados. El preset B200-RAM192 no se ha medido en B200 ni B300, solo se calculo su ajuste en una H200. Q8_0 tiene mediciones pendientes. Los splits de cada cuantizacion deben mantenerse juntos; el MANIFEST lista tamanos y hashes SHA-256.
- La arquitectura del modelo base no se detalla en la informacion disponible, lo que limita la evaluacion de sus capacidades tecnicas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revision upstream: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- llama.cpp PR #33360: https://github.com/ggml-org/llama.cpp/pull/33360
- llama.cpp b13072: https://github.com/ggml-org/llama.cpp/releases/tag/b13072
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de benchmark: BENCHMARKS.md, accuracy-by-size.csv, MANIFEST (en el repositorio de Hugging Face)
- Recibos de medicion: IQ4_XS-KL.json, IQ4_XS-ANSWERS-GRADED.json, B200-RAM192-FIT.json, B200-RAM192-KL.json, B200-RAM192-ANSWERS-GRADED.json (en el repositorio de Hugging Face)
