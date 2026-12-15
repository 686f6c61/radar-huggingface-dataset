# webtile/scavenge-270m-GGUF

## Resumen

`webtile/scavenge-270m-GGUF` es la coleccion de cuantizaciones en formato GGUF del modelo de embeddings `webtile/scavenge-270m`, un encoder de 271 millones de parametros especializado en recuperacion de codigo (code retrieval) y extraccion de caracteristicas. Lo desarrolla el usuario `webtile` como derivado modificado de `google/embeddinggemma-2`, y se distribuye bajo licencia Apache 2.0.

El modelo emplea la arquitectura `gemma-embedding2` y produce embeddings de 768 dimensiones con soporte Matryoshka Representation Learning (MRL), lo que permite truncar el vector a 512, 256 o 128 dimensiones segun el compromiso entre calidad y coste de almacenamiento. Su ventana de contexto es de 8.192 tokens, adecuada para indexar ficheros de codigo completos en una sola pasada.

La relevancia de esta publicacion es practica: ofrece conversiones GGUF verificadas numericamente contra el checkpoint original en float32, con cinco niveles de cuantizacion que van de 558 MB (BF16) a 182 MB (Q4_K_M), lo que permite desplegar un buscador semantico de codigo en CPU o en GPU de consumo sin dependencias de Python mediante `llama.cpp`, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma-embedding2` (encoder transformer bidireccional para embeddings) |
| Parametros totales | 271.002.648 (~271 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Dimension de embedding | 768 (MRL: 768, 512, 256, 128) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 1,5 GB con los cinco ficheros) |
| Modelo base | `webtile/scavenge-270m`, derivado de `google/embeddinggemma-2` |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia `gemma-embedding2` con 271 millones de parametros y atencion bidireccional, orientado a `feature-extraction` y no a generacion autoregresiva. La salida es un vector de 768 dimensiones entrenado con Matryoshka Representation Learning, de modo que las dimensiones iniciales del vector son informativas por si mismas y permiten truncar a 512, 256 o 128 sin reentrenar.

Las conversiones GGUF se generaron con `llama.cpp` build `b13335` y se validaron frente al checkpoint PyTorch en float32 mediante `llama-server --embeddings`, comparando similitud coseno media sobre consultas cortas de codigo y un fichero de 856 tokens. Los datos concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada y se remiten a la model card del modelo base.

## Capacidades

- Generacion de embeddings de texto y codigo para busqueda semantica y recuperacion (code retrieval).
- Extraccion de caracteristicas (`feature-extraction`) con pooling bidireccional sobre la secuencia completa.
- Embeddings Matryoshka truncables a 768, 512, 256 y 128 dimensiones.
- Procesamiento de ficheros de codigo de hasta 8.192 tokens en una unica micro-batch bidireccional (con `-b 8192 -ub 8192` en `llama.cpp`).
- Convencion de prefijos de prompt diferenciada para consulta (`task: code retrieval | query: ...`) y documento (`title: none | text: ...`).
- Servidor compatible con la API `/v1/embeddings` de OpenAI a traves de `llama-server`, con tag `endpoints_compatible`.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Busqueda semantica de codigo en un repositorio: indexar cada fichero o funcion con el prefijo de documento y las consultas en lenguaje natural con el prefijo de query; el modelo devuelve vectores comparables por similitud coseno, y el truncado MRL a 256 o 128 dimensiones reduce el coste del indice vectorial sin reindexar.
- Asistente de autocompletado de rutas y APIs: dada una descripcion funcional ("parse unix timestamp into RFC3339 string in Go"), recuperar las funciones candidatas del codebase antes de pasarlas a un LLM generador, reduciendo el contexto inyectado.
- Deduplicacion y agrupacion de fragmentos de codigo: calcular embeddings de 8.192 tokens por fichero y agrupar por similitud para detectar copias o refactors casi identicos entre modulos.
- RAG sobre documentacion tecnica y codigo combinados: usar los dos prefijos de prompt para mezclar consultas en lenguaje natural con fragmentos de codigo en el mismo indice y recuperar ambos tipos de evidencia.
- Filtrado previo en pipelines de CI/CD: comparar el embedding de un diff contra el indice del repositorio para localizar los modulos afectados y decidir que tests ejecutar.
- Despliegue en portatil o equipo sin GPU: con la cuantizacion Q4_K_M (182 MB) o Q5_K_M (213 MB) el modelo corre en CPU via `llama.cpp` u Ollama, con calidad coseno frente a FP32 de 0,984 y 0,995 respectivamente.
- Servicio de embeddings en produccion: `llama-server` expone `/v1/embeddings` compatible con OpenAI, de modo que se puede sustituir un endpoint de embeddings sin cambiar el codigo cliente.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de recuperacion (MTEB, CoIR u otros). Lo unico disponible son las metricas de fidelidad de cuantizacion frente al checkpoint PyTorch en float32:

| Fichero | Cuantizacion | Tamano | Similitud coseno media vs PyTorch FP32 |
|---|---|---:|---:|
| `scavenge-270m-BF16.gguf` | BF16 | 558 MB | 0,99999 |
| `scavenge-270m-Q8_0.gguf` | Q8_0 | 310 MB | 0,99972 |
| `scavenge-270m-Q6_K.gguf` | Q6_K | 246 MB | 0,99777 |
| `scavenge-270m-Q5_K_M.gguf` | Q5_K_M | 213 MB | 0,99481 |
| `scavenge-270m-Q4_K_M.gguf` | Q4_K_M | 182 MB | 0,98446 |

No se han publicado resultados de benchmarks de tarea en la informacion disponible. La model card remite a `webtile/scavenge-270m` para las puntuaciones completas.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,2 GB y 0,6 GB segun cuantizacion (Q4_K_M 182 MB, Q8_0 310 MB, BF16 558 MB), mas el overhead de la ventana de 8.192 tokens.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en iGPU con memoria unificada.
- Funciona en CPU sin GPU: es el escenario principal de las cuantizaciones Q4_K_M y Q5_K_M.
- Opciones de despliegue: `llama.cpp` (build `b11454+` para `llama-server`; las conversiones se generaron con `b13335`), Ollama (requiere una version cuyo `llama.cpp` incluya `gemma-embedding2`), LM Studio, y cualquier runtime que acepte GGUF con la arquitectura `gemma-embedding2`.
- Comando de referencia: `llama-server -hf webtile/scavenge-270m-GGUF:Q8_0 --embeddings -c 8192 -b 8192 -ub 8192`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato GGUF |
|---|---:|---:|---|---|---|
| `webtile/scavenge-270m-GGUF` | 271 M | 8.192 | 768 (MRL 768/512/256/128) | Apache 2.0 | Si |
| `google/embeddinggemma-2` (modelo de origen) | no disponible | no disponible | no disponible | no disponible | no disponible |
| `webtile/scavenge-270m` (base PyTorch) | 271 M | 8.192 | 768 (MRL 768/512/256/128) | Apache 2.0 | No (safetensors/PyTorch) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; las cifras de `google/embeddinggemma-2` no aparecen en el material consultado.

## Limitaciones y advertencias

- Es un modelo de embeddings, no un generador: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se han publicado benchmarks de recuperacion en la informacion disponible, por lo que la calidad en tareas reales de code retrieval no esta cuantificada aqui.
- La cuantizacion Q4_K_M baja la similitud coseno media a 0,98446 frente a FP32; para indices sensibles a la precision conviene Q8_0 (0,99972) o superior.
- La model card advierte explicitamente de evitar la cuantizacion F16 en `EmbeddingGemma 2`; usar BF16 como referencia sin perdida.
- Los prefijos de prompt (`task: code retrieval | query:` y `title: none | text:`) son parte del contrato del modelo; usarlos de forma distinta degrada la recuperacion.
- Para ficheros largos hay que pasar `-b 8192 -ub 8192` en `llama.cpp`; con valores por defecto el fichero no se embebe en una unica micro-batch bidireccional.
- Ollama solo funciona en versiones cuyo `llama.cpp` incluya la arquitectura `gemma-embedding2`; en versiones antiguas la carga falla.
- Los idiomas soportados no estan declarados en los metadatos del repo; no se puede asumir cobertura multilingue.
- Al ser un derivado modificado de `google/embeddinggemma-2`, pueden aplicar avisos adicionales del `NOTICE` del modelo original; revisar `LICENSE` y `NOTICE` antes de uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni evidencia de uso en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/webtile/scavenge-270m-GGUF
- Modelo base: https://huggingface.co/webtile/scavenge-270m
- Modelo de origen: https://huggingface.co/google/embeddinggemma-2
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- LM Studio: https://lmstudio.ai
