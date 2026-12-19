# Xylolabs/Qwen3-Reranker-4B-DEEPX

## Resumen

Qwen3-Reranker-4B-DEEPX es una cuantizacion mixta de 6 y 8 bits del modelo Qwen/Qwen3-Reranker-4B, publicada por Xylolabs, compilada como grafos DXNN v9 para la NPU DEEPX DX-M1 y ejecutable mediante el runtime abierto dx-open-runtime. El modelo original es un reranker de texto de 4.000 millones de parametros desarrollado por el equipo Qwen (Alibaba), disenado para reordenar documentos candidatos en pipelines de recuperacion (RAG, busqueda semantica y clasificacion de texto).

La relevancia de esta variante es que traslada un reranker de 4B a hardware de borde con aceleracion NPU: los 56 grafos (capa QKV, 36 bloques transformer fusionados y 19 fragmentos de LM-head) residen de forma permanente en 3,35 GiB de DRAM de la NPU sin intercambios de banco. El modelo base hereda las capacidades multilingues de Qwen3 (mas de 100 idiomas), una ventana de contexto de 32k tokens y la posibilidad de definir instrucciones de usuario para adaptar el ranking a tareas concretas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), compilado como grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 4B (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32k tokens (modelo base) |
| Tipos de cuantizacion | Mixta 6/8 bits (DXNN v9) |
| Idiomas soportados | Mas de 100 idiomas (modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN v9 (runtime dxrt / dx-open-runtime), no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3-Reranker-4B es un transformer denso de la familia Qwen3, especializado en tareas de ranking de texto. Se construye sobre los modelos fundacionales densos de Qwen3 y hereda de ellos la comprension de textos largos, el razonamiento y las capacidades multilingues (mas de 100 idiomas, incluidos lenguajes de programacion). La model card del modelo base no detalla el numero de tokens de entrenamiento ni la composicion del dataset, y no se menciona el uso de RLHF o DPO en la informacion disponible.

La variante DEEPX anade una capa de compilacion especifica: el modelo se convierte en 56 grafos DXNN v9 (una capa QKV inicial, 36 bloques transformer fusionados y 19 fragmentos de LM-head) que se ejecutan integramente en la NPU DX-M1 con el runtime dx-open-runtime. La inferencia se realiza con `--trace-logits --max-new 0` y el score de ranking se obtiene aplicando softmax sobre los logits de los tokens `yes` (9693) y `no` (2152) en la ultima posicion.

## Capacidades

- Reranking de texto: reordena pares consulta-documento mediante una puntuacion de probabilidad binaria yes/no.
- Recuperacion de informacion: soporta busqueda de texto, recuperacion de codigo y mineria de bitextos.
- Clasificacion de texto y clustering: el modelo base se evalua en tareas de clasificacion y agrupamiento.
- Multilingue: mas de 100 idiomas, con capacidades cross-linguales.
- Instrucciones de usuario: tanto el modelo de embedding como el reranker admiten instrucciones definidas por el usuario para adaptar el comportamiento a tareas, idiomas o escenarios concretos.
- Contexto largo: ventana de 32k tokens para pares consulta-documento extensos.
- Ejecucion en NPU de borde: inferencia completa en DX-M1 sin intercambios de banco de memoria.

## Casos de uso

- RAG en produccion: reordenar los documentos recuperados por un retriever vectorial antes de pasarlos al LLM generador, usando la puntuacion yes/no como criterio de filtrado y ordenacion; la ventana de 32k permite incluir documentos largos.
- Busqueda empresarial multilingue: ordenar resultados de busqueda en mas de 100 idiomas con un unico modelo, aprovechando las capacidades cross-linguales del modelo base.
- Despliegue en borde sin GPU: ejecutar el reranker en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) en equipos con CPU de consumo, con 3,35 GiB de huella en NPU y carga de grafos de 2,44-2,57 s.
- Recuperacion de codigo: reordenar fragmentos de codigo recuperados en asistentes de programacion, ya que el modelo base cubre lenguajes de programacion.
- Clasificacion y deduplicacion de documentos: usar la probabilidad yes/no como score de relevancia para tareas de clasificacion binaria o agrupamiento.
- Mineria de bitextos: emparejar frases paralelas entre idiomas mediante el score de ranking del modelo.
- Filtrado previo a generacion en pipelines de atencion al cliente: descartar respuestas candidatas irrelevantes antes de mostrarlas al usuario.

## Benchmarks y rendimiento

Resultados medidos en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X y `dxm1-open` (dx-open-runtime `d4af7ab3`, `--fast --spin-us 2000`, placa a <= 70 C). Las puntuaciones comparan la probabilidad yes/no de 16 pares EN/KO frente a PyTorch FP32:

| Metrica | Valor |
|---|---:|
| Pearson r / ROC-AUC (16 pares, silicio real) | 0,999997 / 1,0000 |
| Coincidencia pairwise / binaria | 8/8 / 16/16 (MAE 0,00066) |
| KL medio de vocabulario / coseno (16 pares) | 0,0029 / 0,9982 |
| Latencia media de reranking (106,1 tok/par) | 9,40 s/par (88,6 ms/tok) |
| Huella en NPU | 3,35 GiB (56 grafos, carga 2,44-2,57 s) |
| Timing 128-in/128-out (FP32 KV / `--async-reap` / INT8 KV) | 9,44 / 9,52 / 9,69 tok/s |

No se han publicado resultados de benchmarks del modelo base Qwen3-Reranker-4B (MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4); el modelo ocupa 3,35 GiB de DRAM de la NPU.
- No requiere GPU: la inferencia se ejecuta en la NPU con el driver dxm1-open y el runtime dx-open-runtime (Linux).
- Carga de grafos: 2,44-2,57 s para los 56 grafos.
- Despliegue: compilar `dx_open_llm` desde dx-open-runtime (`d4af7ab3` o posterior) con Cargo; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Rendimiento: 9,40 s por par de media (88,6 ms/token) con 106,1 tokens por par; throughput de 9,44-9,69 tok/s en el test 128-in/128-out segun la configuracion de KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Qwen3-Reranker-4B-DEEPX | 4B | 32k | Apache 2.0 | Grafos DXNN v9 para NPU DX-M1 |
| Qwen/Qwen3-Reranker-4B | 4B | 32k | Apache 2.0 | Pesos originales (Hugging Face) |
| Qwen3-Reranker-0.6B / 8B | 0,6B / 8B | 32k | Apache 2.0 | Pesos originales (Hugging Face) |

La comparativa con otros rerankers de terceros no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta compilado exclusivamente para la NPU DEEPX DX-M1 y el runtime dx-open-runtime; no es portable a GPU ni a otros aceleradores sin recompilacion.
- La latencia en DX-M1 es alta para uso interactivo (9,40 s por par de media); es adecuada para procesos por lotes o pipelines asincronos.
- Los benchmarks publicados cubren solo 16 pares EN/KO; no hay evaluacion exhaustiva en otros idiomas ni en tareas de codigo.
- El modelo base puede presentar sesgos y alucinaciones en la puntuacion de relevancia; no se documentan analisis de sesgo en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso NOTICE y respetar las marcas registradas de DEEPX Co., Ltd.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.
- No se documentan requisitos de version de driver ni de firmware de la NPU mas alla del commit `d4af7ab3` del runtime.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Reranker-4B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen3 Embedding: https://qwenlm.github.io/blog/qwen3-embedding/
- GitHub Qwen3-Embedding: https://github.com/QwenLM/Qwen3-Embedding
- Paper (arxiv): https://arxiv.org/abs/2506.05176
