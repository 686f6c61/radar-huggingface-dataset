# skkut/qwen3-embedding-0.6b-q4f16_1-MLC

## Resumen

`skkut/qwen3-embedding-0.6b-q4f16_1-MLC` es una compilacion con MLC-LLM del modelo de embeddings `Qwen/Qwen3-Embedding-0.6B` (Apache-2.0), empaquetada para ejecutarse en el navegador mediante WebGPU con la libreria `@mlc-ai/web-llm`. El autor del repositorio es `skkut` y la conversion se realizo con mlc-llm y emsdk 3.1.56; los scripts de build y parches estan publicados en el repositorio de GitHub `skkut/qwen3-embedding-webllm`.

El artefacto resuelve la necesidad de calcular embeddings de texto sin salir del cliente: evita servidores de inferencia y mantiene los datos dentro del navegador. El modelo produce vectores de 1024 dimensiones con pooling sobre el ultimo token y normalizacion L2, ambos integrados en el propio modelo compilado. La longitud de contexto configurada es de 2048 tokens, con prefill en bloques de 2048 y un tamano de lote maximo de 2.

Es relevante porque la ruta de cuantizacion q4f16_1 permite un consumo estimado de unos 1,5 GB de VRAM (estimacion de compilacion de ~1248 MB) y la tabla de embeddings en fp16 ocupa unos 310 MB, por debajo del limite de bufer de 1 GiB de WebGPU, por lo que no requiere adaptadores para `requestDevice`. El repositorio ocupa 0,4 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de Qwen3-Embedding-0.6B, compilado con MLC-LLM para WebGPU |
| Parametros totales | 0,6B |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens (prefill chunk 2048, max batch 2) |
| Tipos de cuantizacion | q4f16_1 (pesos en 4 bits con activaciones fp16); la ruta fp8 no compila para WebGPU |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | ficheros `params_shard_0–8.bin` de MLC, manifiestos `tensor-cache.json` y `ndarray-cache.json`, y librerias WASM para WebGPU |

## Arquitectura y entrenamiento

El modelo subyacente es `Qwen/Qwen3-Embedding-0.6B`, un transformer de 0,6B parametros del proyecto Qwen3 orientado a extraccion de caracteristicas. En la model card se indica que el checkpoint 0.6B tiene `tie_word_embeddings=true`, es decir, pesos realmente compartidos entre la capa de entrada y la de salida; el parche de atado aplicado en la variante de 8B es un no-op en este modelo.

La compilacion con MLC-LLM fija la longitud de contexto en 2048 tokens, el chunk de prefill en 2048 y el tamano maximo de lote en 2. El pooling sobre el ultimo token y la normalizacion L2 se ejecutan dentro del modelo compilado, de modo que la salida ya es un embedding de 1024 dimensiones listo para usar. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto de 1024 dimensiones con pooling en el ultimo token y normalizacion L2 integrada.
- Extraccion de caracteristicas para recuperacion de informacion (pipeline `feature-extraction`).
- Ejecucion en el navegador con WebGPU mediante `@mlc-ai/web-llm`, sin servidor de inferencia.
- Soporte de lote de hasta 2 textos por paso (max batch 2).
- Compatibilidad con dos librerias WASM: una para web-llm 0.2.89 (web-runtime 0.28.0-dev2) y otra para web-llm 0.2.84.
- Prefijo de instruccion en el lado de la consulta para busqueda: los documentos se embeben en crudo y las consultas deben usar la plantilla `Instruct: Given a web search query, retrieve relevant passages that answer the query` seguida de `Query: <query text>`.
- No es un modelo generativo: no clona texto ni realiza razonamiento conversacional.

## Casos de uso

- Busqueda semantica en el navegador: el modelo embebe documentos y consultas en local y permite crear un indice vectorial del lado del cliente, de modo que los textos no salen del dispositivo. Es adecuado por sus 1024 dimensiones, contexto de 2048 tokens y ejecucion via WebGPU.
- Asistentes y chat integrados en la pagina: la recuperacion de pasajes relevantes se realiza en el mismo contexto del navegador, sin enviar consultas del usuario a un servidor de embeddings.
- Deteccion de duplicados y similitud de documentos: con vectores normalizados en L2, la similitud coseno es el producto escalar, lo que simplifica el calculo en JavaScript.
- Extension de navegador para busqueda personal: indexation de historial o notas locales usando el modelo q4f16_1, con un consumo estimado de 1,5 GB de VRAM y una tabla de embeddings de ~310 MB.
- Clasificacion y clustering de textos en el cliente: agrupar mensajes, comentarios o tickets de forma local antes de cualquier envio, aprovechando el lote maximos de 2.
- Recomendacion de contenido en aplicaciones web: comparacion de embeddings de articulos o productos para ofrecer recomendados sin backend vectorial.
- Prototipos de RAG integrados en paginas estaticas: el modelo escriba los documentos en crudo y aplica la plantilla de instruccion solo en las consultas, lo que permite un despliegue sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~1,5 GB segun la model card (estimacion de compilacion ~1248 MB).
- Tabla de embeddings en fp16: ~310 MB, por debajo del limite de 1 GiB de WebGPU, por lo que no necesita `requestDevice` shim.
- GPU recomendadas: cualquier GPU con soporte WebGPU y al menos 1,5 GB de VRAM utilizable por el navegador; no se publican测试 con modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: cabe en tarjetas de gama media mediante WebGPU en el navegador, pero no se especifican modelos exactos.
- Opciones de despliegue: `@mlc-ai/web-llm` (0.2.89 con la libreria `v0_2_87` o 0.2.84 con la libreria generica `...-webgpu.wasm`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Los pesos estan en 9 shards (`params_shard_0–8.bin`) que suman ~335 MB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ejecucion en WebGPU | Observaciones |
|---|---|---|---|---|---|
| `skkut/qwen3-embedding-0.6b-q4f16_1-MLC` | 0,6B | 2048 | Apache-2.0 | Si (web-llm) | Compilacion comunitaria, no oficial; 0 descargas y 0 likes registrados |
| `Qwen/Qwen3-Embedding-0.6B` | 0,6B | no disponible en esta ficha | Apache-2.0 | No (pesos originales) | Modelo base del que deriva |
| Variante 8B de Qwen3-Embedding mencionada en la model card | no disponible | no disponible | Apache-2.0 | Si, con `requestDevice` shim | La tabla de embeddings fp16 supera el limite de 1 GiB de WebGPU |
| Otras alternativas de embeddings de ~0,6B | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos |

## Limitaciones y advertencias

- El repositorio es una compilacion comunitaria de `skkut`, no una publicacion oficial de Qwen; en el momento de la consulta tiene 0 descargas y 0 likes.
- El contexto esta limitado a 2048 tokens, inferior al que suelen manejar los modelos de embeddings originales de Qwen3; los documentos mas largos deben truncarse o trocearse.
- El tamano de lote maximo es 2, lo que limita el throughput en indexaciones grandes.
- La ejecucion depende de WebGPU y de la version exacta de web-llm: la libreria `v0_2_87` es obligatoria en web-llm 0.2.89 y no carga con el wasm anterior; en 0.2.84 debe usarse el fue `...-webgpu.wasm`.
- Los documentos deben embeberse sin prefijo y las consultas con la plantilla `Instruct: ... Query: ...`; no aplicar esta convencion degrada la recuperacion.
- La ruta de cuantizacion fp8 no compila para WebGPU, por lo que q4f16_1 es la unica opcion disponible en este repositorio.
- La licencia Apache-2.0 permite uso comercial, pero conviene conservar las atribuciones de Qwen y del repositorio de build.
- No se especifican los idiomas soportados ni datos de sesgo o alucinacion; al ser un modelo de embeddings no genera texto, pero sus vectores pueden heredar sesgos del modelo base.
- El modelo no es adecuado para generacion libre de texto ni para tareas conversacionales.

## Enlaces

- Hugging Face: https://huggingface.co/skkut/qwen3-embedding-0.6b-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Repositorio de scripts y parches: https://github.com/skkut/qwen3-embedding-webllm
- Libreria web-llm: https://github.com/mlc-ai/web-llm
