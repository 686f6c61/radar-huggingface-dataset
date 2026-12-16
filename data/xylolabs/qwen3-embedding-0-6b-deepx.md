# Xylolabs/Qwen3-Embedding-0.6B-DEEPX

## Resumen

Qwen3-Embedding-0.6B-DEEPX es un paquete de cuantizacion INT8 en formato DXNN v9 del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicado por Xylolabs. No es un modelo nuevo: es una adaptacion del checkpoint original de Qwen (commit `97b0c614be4d`) para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime abierto `dx-open-runtime`.

El pack contiene 112 grafos de proyeccion con batch `S = 16` distribuidos en 28 capas, que se ejecutan en la NPU, mientras que los embeddings, la atencion y el pooling del ultimo token permanecen en el host. El objetivo es desplegar busqueda semantica y recuperacion de informacion en hardware de borde con bajo consumo, manteniendo una paridad numerica alta frente al modelo en FP32.

Es relevante porque demuestra un flujo de cuantizacion y compilacion para NPUs de borde aplicado a un modelo de embeddings pequeno (0.6B parametros), con metricas publicadas de latencia, memoria residente y calidad de recuperacion en ingles, coreano y codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3-Embedding-0.6B), compilado a grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 0.6B (segun el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponibles de forma oficial; los benchmarks cubren ingles, coreano y codigo |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-Embedding-0.6B) |
| Formato de pesos | Pack DXNN v9 con grafos compilados (`pack/` y `graphs/`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-Embedding-0.6B, un transformer encoder de 0.6B parametros orientado a generacion de embeddings de texto. Esta version no ha sido reentrenada: Xylolabs ha tomado el checkpoint original y lo ha cuantizado a INT8 y compilado a grafos DXNN v9 para el acelerador DEEPX DX-M1.

La particion de ejecucion es hibrida: las 112 proyecciones por lotes (`S = 16`) de las 28 capas se ejecutan en la NPU, y las operaciones de atencion, generacion de embeddings y pooling del ultimo token se mantienen en la CPU host. El runtime se distribuye como codigo C++ (`src/dxm1_new_rt.cpp`) que se compila contra `dx-open-runtime` (checkout `47ddb0f`). No se documentan datos de entrenamiento, dataset, ni tecnicas de RLHF/DPO porque el modelo no ha sido entrenado por el autor del pack.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica y recuperacion de informacion.
- Ejecucion en NPU de borde DEEPX DX-M1 con cuantizacion INT8.
- Procesamiento por lotes con grafos `S = 16` (hasta 16 secuencias por grafo).
- Soporte multilingue parcial demostrado en benchmarks: ingles, coreano y codigo.
- Pooling del ultimo token en host para producir el vector de embedding final.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica en dispositivos de borde: el pack permite indexar y consultar documentos en un DX-M1 con 0.415 GiB de memoria residente, adecuado para cajas industriales o gateways sin GPU.
- Recuperacion aumentada (RAG) en local: generar embeddings de fragmentos de documentacion en el propio dispositivo antes de enviar solo los fragmentos relevantes a un LLM remoto, reduciendo ancho de banda y exposicion de datos.
- Clasificacion y deduplicacion de textos: usar la similitud coseno entre embeddings para agrupar tickets, incidencias o articulos duplicados en pipelines de ingestion.
- Filtrado previo en pipelines de moderacion: calcular embeddings de mensajes y comparar contra vectores de referencia para descartar contenido antes de un analisis mas costoso.
- Recomendacion de contenido en el borde: indexar catalogos pequenos (productos, articulos, FAQs) y servir recomendaciones por similitud sin salida a la nube.
- Procesamiento multilingue en coreano e ingles: los benchmarks muestran 8/8 de acierto top-1 en recuperacion EN/KO/codigo, util para sistemas de soporte en mercados asiaticos.
- Evaluacion de similitud en tiempo casi real: con 2.34 embeddings/s a 128 tokens, es viable para consultas interactivas en aplicaciones de escritorio o embedded.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con `dxm1_new_rt` sobre driver `v2.7.0`, con 16 elementos EN/KO/codigo y 10 ejecuciones cronometradas de 128 tokens.

| Metrica | Valor |
|---|---:|
| Memoria residente DX-M1 | 0.415 GiB (112 grafos `S = 16`) |
| Latencia 128 tokens | 427.44 ms wall (100.84 ms NPU FW) |
| Throughput (128 tokens) | 299.5 tokens/s (2.34 embeddings/s) |
| Similitud coseno vs FP32 (16 items) | 0.996603 media (0.995427 minima) |
| Recuperacion top-1 EN / KO / codigo | 8/8 (100.0%, error maximo de similitud 0.0195) |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4), con 0.415 GiB de memoria residente para los 112 grafos.
- Firmware y driver: firmware 2.7.6 y driver `v2.7.0` documentados en los benchmarks.
- Host: CPU x86-64 con soporte C++20 y OpenMP; el benchmark uso un Ryzen 5 9600X.
- No cabe en GPU consumer ni en GPU de datacenter: el formato DXNN v9 es especifico de la NPU DX-M1.
- Despliegue: compilacion de `src/dxm1_new_rt.cpp` contra `dx-open-runtime` (checkout `47ddb0f`) con `g++ -O3 -std=c++20 -march=native -fopenmp`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 427.44 ms wall por ejecucion de 128 tokens, 299.5 tokens/s y 2.34 embeddings/s en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-DEEPX | 0.6B | No disponible | DXNN v9 (INT8) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3-Embedding-0.6B | 0.6B | No disponible | Safetensors (FP/BF16) | Apache 2.0 | Hugging Face, modelo base |
| Otros modelos de embeddings de 0.6B | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa mas relevante es con el modelo base Qwen/Qwen3-Embedding-0.6B: misma arquitectura y licencia, pero el pack DEEPX anade cuantizacion INT8 y compilacion para NPU a cambio de perder portabilidad fuera de DX-M1. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El pack solo se ejecuta en NPU DEEPX DX-M1 con `dx-open-runtime`; no es portable a GPU, CPU generica ni otros aceleradores.
- La cuantizacion INT8 introduce una degradacion medible: similitud coseno media de 0.996603 y minima de 0.995427 frente a FP32, con error maximo de similitud de 0.0195 en recuperacion.
- La atencion y el pooling se ejecutan en host, por lo que el rendimiento depende tambien de la CPU del sistema.
- No hay informacion publicada sobre sesgos, idiomas oficialmente soportados ni evaluacion en conjuntos estandar como MTEB.
- El proyecto es una iniciativa comunitaria independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- La licencia Apache 2.0 permite uso comercial, pero se debe respetar el NOTICE y la atribucion al modelo base Qwen.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No es un modelo generativo: no puede usarse para chat, razonamiento ni generacion de codigo, solo para producir embeddings.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Embedding-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets y cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-Embedding-0.6B-DEEPX/blob/main/BENCHMARKS.md
