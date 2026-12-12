# raahemnabeel/cohost-qwen38-27b-qwen3vl

## Resumen

cohost-qwen38-27b-qwen3vl es un paquete de servicio (no un modelo entrenado desde cero) publicado por el usuario raahemnabeel que empaqueta cuatro checkpoints de Qwen en un único proceso sobre hardware Tenstorrent. Concretamente, sirve Qwen/Qwen3.8-27B como modelo de lenguaje principal con decodificación especulativa DFlash2 (drafter incoai/Qwen3.8-27B-DFlash2), junto con Qwen/Qwen3-VL-Embedding-8B y Qwen/Qwen3-VL-Reranker-8B, cada uno en su propio endpoint. El objetivo es ofrecer a agentes de recuperación aumentada (RAG) y de investigación profunda un modelo de razonamiento y código de tamaño medio, un embedder y un reranker simultáneamente en una sola máquina.

El paquete está construido con tt-model-manager (esquema de manifiesto 5.1, tipo cohost) y se ejecuta sobre una QuietBox 2 con dos placas p300 (cuatro chips Blackhole). Los pesos se convierten a menor precisión en el momento de la carga, pero los checkpoints originales no se modifican. El repositorio ocupa 4,3 GB, pero los pesos reales se descargan aparte: unos 56 GB para Qwen3.8-27B, unos 34 GB para el drafter y los dos checkpoints de 8B, más unos 40 GB de caché de pesos fragmentada por chip que se genera en el primer arranque.

Es relevante ahora porque demuestra un patrón de despliegue multi-modelo co-alojado en aceleradores Tenstorrent, con perfiles de servicio seleccionables y métricas de rendimiento medidas en hardware real (fecha 2026-11-06). No es un modelo nuevo: es una receta de serving reproducible con licencia Apache 2.0, útil para quien quiera replicar un stack RAG completo en un único equipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.8-27B (transformer denso, con vision y decodificacion especulativa DFlash2) + Qwen3-VL-Embedding-8B + Qwen3-VL-Reranker-8B, co-alojados en un proceso |
| Parametros totales | 27B (LLM) + 8B (embedder) + 8B (reranker); drafter DFlash2 adicional de tamano no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens de pool KV compartido en el perfil `qwen38`; 131.072 tokens en `qwen38-vision` |
| Tipos de cuantizacion | Conversion a menor precision en carga; perfil `qwen38-lean` usa bfp4 para las MLP de los modelos 8B; pesos del LLM con cuantizacion q4kv segun el bundle de serving referenciado |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints sin modificar (formato original de Qwen); cache de pesos fragmentada por chip generada en el primer arranque; bundle de serving empaquetado en imagen Docker |

## Arquitectura y entrenamiento

El componente principal es Qwen3.8-27B, un transformer denso de 27.000 millones de parámetros con capacidades de visión, tool calling y razonamiento. Sobre él se aplica decodificación especulativa mediante el drafter incoai/Qwen3.8-27B-DFlash2, que acelera la generación y hace que la velocidad varíe según el texto. El bundle de serving emplea vLLM 0.30, ttnn 0.79.0 desde PyPI y sus propios plugins y wheels de operadores, todo horneado en la imagen Docker.

Los dos modelos de 8B (embedder y reranker) comparten una única torre de texto Qwen3-VL cuyos pesos se fragmentan por chip: los chips 0-1 ejecutan el embedder y los chips 2-3 el reranker, con una copia de 8B por chip. En el perfil `qwen38-vision` se añaden además ambas torres de visión, con paralelismo tensorial sobre los cuatro chips. Los modelos se turnan en el uso de los recursos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, ya que este repositorio no entrena modelos sino que empaqueta checkpoints existentes.

## Capacidades

- Generación de texto, razonamiento y código con Qwen3.8-27B, con modo de pensamiento opcional activable mediante la variable `TT_THINK_BUDGET` del bundle.
- Tool calling con el formato `qwen3_coder` en el endpoint de chat del LLM.
- Entrada de imágenes en el LLM: hasta 4 imágenes por petición.
- Embeddings de texto mediante Qwen3-VL-Embedding-8B en el puerto +5.
- Embeddings de imágenes de página en el perfil `qwen38-vision` (una imagen por entrada).
- Reranking de documentos de texto mediante Qwen3-VL-Reranker-8B en el puerto +4.
- Reranking de imágenes de página en el perfil `qwen38-vision`.
- Endpoint de estado del co-host en el puerto +6.
- API compatible con OpenAI para chat, completions, embeddings y rerank.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Agentes RAG de investigación profunda: el stack completo (LLM, embedder y reranker) vive en un solo equipo, de modo que un pipeline de recuperación y generación puede ejecutarse sin saltos de red entre servicios. El pool KV de 262.144 tokens permite arrastrar mucho contexto recuperado en una misma conversación.
- Búsqueda semántica sobre documentación técnica: el embedder procesa 64 documentos en 0,59 s con los demás miembros inactivos, lo que permite indexar lotes medianos de forma interactiva.
- Reordenación de resultados de recuperación: el reranker puntúa 30 documentos en 0,44 s, adecuado para insertar una etapa de reranking en línea sin penalizar la latencia percibida.
- Procesamiento de documentos escaneados: con el perfil `qwen38-vision`, el embedder genera embeddings de imágenes de página (612x792 en 0,15 s) y el reranker ordena 8 imágenes de página en 1,56 s, útil para archivos PDF digitalizados sin OCR previo.
- Asistente de código en producción: el tool calling con formato `qwen3_coder` y el modo de razonamiento permiten integrar el LLM en pipelines de CI/CD o en editores que necesiten invocar funciones externas.
- Evaluación de calidad de recuperación en laboratorio: los perfiles `qwen38-solo` y `qwen3vl-solo` sirven como líneas base de validación para comparar el comportamiento del co-host frente al de cada miembro por separado.
- Despliegue en el borde o en laboratorio con hardware Tenstorrent: útil para equipos que ya dispongan de una QuietBox 2 y quieran un stack RAG completo sin GPUs convencionales.

## Benchmarks y rendimiento

Rendimiento medido en una QuietBox 2 (4x Blackhole p300c) el 2026-11-06, con los tres miembros cargados y en caliente. Qwen3.8 con hasta 128 tokens de salida por petición, en streaming y greedy.

| Metrica | Otros miembros inactivos | Con 8 streams de Qwen3.8 decodificando |
|---|---:|---:|
| Qwen3.8-27B, 1 usuario | 72,6 tok/s (`qwen38`); 76,4 tok/s (`qwen38-vision`); TTFT 0,16 s | no disponible |
| Qwen3.8-27B, 8 usuarios | 340 tok/s total (`qwen38`); 354 tok/s (`qwen38-vision`); TTFT 1,2-1,4 s | no disponible |
| Embedder, 1 consulta | 0,067 s | 0,131 s |
| Embedder, 64 documentos | 0,59 s | 0,64 s |
| Embedder, 1 imagen de pagina 612x792 (`qwen38-vision`) | 0,15 s | 0,19 s |
| Reranker, 30 documentos | 0,44 s | 0,51 s |
| Reranker, 8 imagenes de pagina (`qwen38-vision`) | 1,56 s | 2,08 s |

| Metrica de recursos | Valor |
|---|---:|
| DRAM por chip tras arranque, `qwen38-vision` | 27,91 GiB (par Qwen3-VL con ambas torres de vision 8,55; pesos de Qwen3.8 + drafter + vision 10,91; pool KV de 131.072 tokens con almacen de estado recurrente 5,99; calentamiento y trazas 2,43) |
| L1 retenida por nucleo | 94,1 KiB |
| Tiempo hasta listo con caches calientes | unos 4,5 min |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: QuietBox 2 con dos placas p300 y los cuatro chips Blackhole libres. No es un despliegue para GPU convencional.
- Almacenamiento: unos 56 GB para Qwen3.8-27B, unos 34 GB para el drafter y los dos checkpoints de 8B, más unos 40 GB de cache de pesos fragmentada por chip en el primer arranque.
- Memoria por chip: 27,91 GiB tras el arranque en el perfil `qwen38-vision`; el perfil `qwen38-lean` reduce unos 2,6 GiB por chip al pasar las MLP de los modelos 8B a bfp4.
- Software: Docker, tt-model con soporte de grupos co-host mixtos (rama `raahem/cohost-mixed-groups` de rnabeelTT/tt-kernel-package-manager, commit 1008ca2 o posterior).
- Despliegue: `tt-model pull` con `--with-weights` y `tt-model serve --port 8000`; seleccion de perfil con `--profile`.
- Puertos: LLM en +0, reranker en +4, embedder en +5, estado del co-host en +6.
- Throughput y latencia: ver la tabla de benchmarks; TTFT de 0,16 s con un usuario y de 1,2-1,4 s con ocho.
- GPU de consumo: no aplica; este paquete no esta pensado para GPU NVIDIA ni para llama.cpp, Ollama o TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cohost-qwen38-27b-qwen3vl | 27B + 8B + 8B co-alojados | 262.144 tokens (pool KV compartido) | 72,6-76,4 tok/s con 1 usuario; 340-354 tok/s con 8 usuarios | Apache 2.0 | Solo hardware Tenstorrent QuietBox 2 |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-Embedding-8B | 8B | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3-VL-Reranker-8B | 8B | no disponible | no disponible | no disponible en la informacion | Hugging Face |

La comparativa con alternativas de la misma categoria (stacks RAG co-alojados en un solo equipo) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Validacion limitada: los datos de hardware corresponden al 2026-11-06. No se ejecutaron evaluaciones de calidad, pruebas de soak ni el perfil `qwen38-lean`.
- Compilacion tardia en Qwen3.8: el modelo compila programas despues de capturar sus trazas (4 tras una docena de peticiones, 54 tras una ejecucion mixta mas larga, en ambos perfiles). Las salidas se mantuvieron correctas, pero el calentamiento del runtime co-host no cubre todas sus formas de serving.
- El perfil `qwen38-lean` altera ligeramente los embeddings y las puntuaciones de rerank al usar bfp4 en las MLP de los modelos 8B.
- En el perfil `qwen38-vision` el pool KV se reduce a 131.072 tokens para hacer sitio a las torres de vision.
- Entradas rechazadas: conjuntos de imagenes y videos devuelven HTTP 400; solo se admite una imagen por entrada en embedder y reranker.
- Fidelidad de embeddings de imagen: coseno medio 0,9948 (minimo 0,9883) frente al embedder de un solo modelo en 12 paginas; embeddings de texto con coseno 0,9995.
- Dependencia de una rama no principal de tt-kernel-package-manager y de un bundle de serving concreto; la reproducibilidad depende de fijar esas versiones.
- No hay informacion sobre sesgos, riesgo de alucinacion ni restricciones adicionales de la licencia Apache 2.0 mas alla de las condiciones habituales de atribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el pipeline no esta declarado; conviene tratarlo como un artefacto experimental.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/raahemnabeel/cohost-qwen38-27b-qwen3vl
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3.8-27B
- Drafter especulativo: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Embedder: https://huggingface.co/Qwen/Qwen3-VL-Embedding-8B
- Reranker: https://huggingface.co/Qwen/Qwen3-VL-Reranker-8B
- Bundle de serving: https://huggingface.co/mando2222/qwen3.8-27b-dflash2-vision-p300x2-q4kv-v6-thin-cp4
- Herramienta de empaquetado: https://github.com/tenstorrent/tt-model-manager
