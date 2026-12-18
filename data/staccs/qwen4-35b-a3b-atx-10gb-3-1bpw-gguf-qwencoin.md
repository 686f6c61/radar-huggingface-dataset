# staccs/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin

## Resumen

Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin es una cuantizacion GGUF de 3,1 bits por peso del modelo Qwen4-35B-A3B, un transformer MoE de 35.896.231.808 parametros totales con aproximadamente 3.000 millones de parametros activos (segun la nomenclatura A3B del modelo base). El autor de la cuantizacion es staccs, que la publica como "open bake" del modelo base Qwen/Qwen4-35B-A3B bajo licencia Apache 2.0. El objetivo declarado es comprimir el modelo hasta 12,99 GiB de pesos para que quepa en una GPU de 10 GB de VRAM manteniendo un contexto de 262.144 tokens (256K).

La ficha tecnica del autor describe un esquema de cuantizacion mixto denominado ATX-3.1bpw: atencion sensible, expertos compartidos y cabeza de salida en AI6.5NL (6,5 bits) y AmpInt+ (5 bits); mezcla hıbrida de expertos MoE enrutados con 80 tensores a 2,5 bits y 40 a 3 bits ponderados por Hessian; embeddings de tokens y hyper-connections en Q8_0; y normas y gates en BF16. Requiere una tabla externa de embeddings N-gram de 20B parametros por capa, alojada en el repositorio jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF, que se descarga una sola vez y se comparte entre tiers.

Su relevancia practica es que propone ejecutar un modelo MoE de 35,9B con 256K de contexto en GPUs consumer de 10 GB, delegando los expertos enrutados a RAM del sistema y cacheandolos en VRAM mediante llamAmpere (un fork no oficial de llama.cpp). El repositorio tiene 1.369 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con cabeza MTP integrada y tabla externa de embeddings N-gram por capa |
| Parametros totales | 35.896.231.808 (35,9B) |
| Parametros activos | A3B segun nomenclatura del modelo base (~3B; cifra exacta no disponible) |
| Longitud de contexto | 262.144 tokens (256K) segun la model card del cuantizador |
| Tipos de cuantizacion | ATX-3.1bpw (3,1 bits por peso); layout mixto AI6.5NL, AmpInt+, Q8_0, BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (13,95 GB / 12,99 GiB) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Tamano del repositorio | 17,0 GB |
| Pipeline | image-text-to-text (multimodal con mmproj externo) |
| SHA-256 del GGUF | 9746b635dee112c82112a34fbf166521d3125d42d5f2cb2367154b16ccac0cae |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 35,9B parametros totales con ~3B activos por token. La model card del cuantizador indica que el checkpoint incluye una cabeza MTP (multi-token prediction) integrada en el mismo archivo GGUF, y que el modelo separa una tabla de embeddings N-gram de 20B parametros por capa ("per-layer N-gram embedding table") que debe descargarse aparte. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO, porque la informacion proporcionada solo cubre la cuantizacion, no el entrenamiento del modelo base.

La innovacion tecnica principal de esta publicacion es el esquema de cuantizacion ATX-3.1bpw: atencion sensible, expertos compartidos y cabeza de salida en AI6.5NL y AmpInt+; expertos enrutados con mezcla de 80 tensores a 2,5 bits y 40 a 3 bits ponderados por Hessian; embeddings y hyper-connections en Q8_0; y normas y gates en BF16. La model card menciona tambien un cache KV de 4 bits denominado SJ-KVaRN y el uso de llamAmpere v0.8.1+ con streaming de la tabla N-gram desde NVMe SSD, sin ocupar VRAM. Hay que tener en cuenta que la propia model card retira afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 o Leanify/1 y declara el estado del bake como "pending", sin manifiesto de circuitos en el repositorio.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de modo thinking (la model card recomienda temperature=1.0, top_p=0.95, top_k=20).
- Procesamiento de imagen y texto (pipeline image-text-to-text) si se descarga el proyector multimodal mmproj-Qwen4-35B-A3B-BF16.gguf del repositorio de companions.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen4-35B-A3B, aunque no se detallan en la informacion disponible.
- Contexto largo de hasta 262.144 tokens, dimensionado para caber en 9.216 MiB de VRAM con cache KV de 4 bits.
- API compatible con OpenAI a traves de llama-server.
- Capacidades de tool calling, agentes y multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local con contexto largo en GPU de 10 GB: el modelo puede mantener conversaciones con hasta 256K tokens de contexto en tarjetas como RTX 3080 o RTX 4070, delegando los expertos enrutados a RAM del sistema y usando el cache de expertos en VRAM de llamAmpere.
- Analisis de documentos extensos: resumen y preguntas sobre contratos, informes o libros completos aprovechando la ventana de 262.144 tokens sin truncar el material.
- Procesamiento multimodal en local: con el mmproj BF16 descargado, el modelo puede describir imagenes o responder preguntas sobre capturas y fotografias en un entorno sin conexion.
- Prototipado de agentes conversacionales: la API OpenAI-compatible de llama-server permite integrar el modelo en frameworks de agentes existentes sin cambios de codigo en el cliente.
- Investigacion sobre cuantizacion extrema: util como referencia reproducible para estudiar el impacto de 3,1 bits por peso en un MoE de 35,9B, con tabla N-gram externa en 8, 5 o 4 bits y su efecto medido en KLD.
- Despliegue en hardware de 128 GB (Strix Halo): la model card confirma compatibilidad con 24 GB, 36 GB y 128 GB, lo que permite ejecutar el modelo con todos los expertos en memoria unificada.
- Evaluacion comparativa de calidad de cuantizaciones: las opciones de tabla N-gram (q8_0, q5_1, iq4_nl) permiten medir el compromiso entre tamano en disco y fidelidad frente a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo aporta metricas de fidelidad de la tabla N-gram frente a BF16, medidas en KLD:

| Tabla N-gram | Tamano | Diferencia KLD vs BF16 |
|---|---:|---:|
| qwen4_ple_q8_0.gguf (8 bits) | 21,76 GB (20,27 GiB) | dentro de 0,0003 KLD |
| qwen4_ple_q5_1.gguf (5 bits) | 15,36 GB (14,31 GiB) | ~0,0002 KLD |
| qwen4_ple_iq4_nl.gguf (4 bits) | 11,52 GB (10,73 GiB) | +0,0004 a +0,0008 KLD |

## Requisitos de hardware

- VRAM para inferencia: 12,99 GiB de pesos; la model card dimensiona el ajuste en 9.216 MiB de VRAM con escritorio activo (~1 GB reservado) y ~4,7 GB libres para el cache de expertos y la cache KV de 4 bits a 256K de contexto.
- RAM del sistema: al menos el tamano del archivo (13,95 GB) libre, ademas del sistema operativo; los expertos enrutados residen en RAM con cache automatico en VRAM.
- Almacenamiento: la tabla N-gram se transmite desde NVMe SSD por defecto (21,76 GB en 8 bits, 15,36 GB en 5 bits o 11,52 GB en 4 bits), sin ocupar VRAM.
- GPU compatibles: la model card confirma 24 GB, 36 GB y 128 GB (Strix Halo); el objetivo declarado es una GPU de 10 GB, con builds de llama.cpp para HIP, Vulkan y Metal.
- Despliegue: llama.cpp >= b12971 (PR #33626, soporte nativo qwen4) o llamAmpere v0.8.1+ para el esquema ATX; TensorFold (ROCm, MLX, MPS) esta en PRs abiertos y sin tokens generados aun.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de cuantizaciones alternativas en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable. Como referencia estructural:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-ATX-10GB-3.1bpw (esta ficha) | 35,9B totales, ~3B activos | 262.144 | Apache 2.0 | GGUF 3,1 bpw |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales, ~3B activos | no disponible | Apache 2.0 | safetensors (presumible) |
| Otras cuantizaciones GGUF del mismo base | 35,9B totales | no disponible | Apache 2.0 | GGUF (bpw no disponible) |

## Limitaciones y advertencias

- La model card retira explicitamente afirmaciones de versiones anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1; el estado del bake es "pending" y no hay manifiesto de circuitos en el repositorio.
- El repositorio incluye un archivo model-qwencoin-circuits.safetensors que ningun manifiesto cubre, lo que supone un riesgo de integridad y trazabilidad.
- Requiere una tabla N-gram externa obligatoria de 11,5 a 21,8 GB adicionales; sin ella el modelo no funciona correctamente.
- Depende de llamAmpere, un fork no oficial de llama.cpp; con llama.cpp estandar solo funciona con builds >= b12971 y no con el esquema ATX.
- Los loaders TensorFold (ROCm, MLX, MPS) estan en PRs abiertos y no han generado ningun token todavia.
- La cuantizacion a 3,1 bits por peso implica perdida de calidad frente al modelo base; no hay benchmarks publicados que cuantifiquen esa perdida.
- El modelo se ejecuta con expertos en RAM del sistema, por lo que el rendimiento depende del ancho de banda de memoria y del cache de expertos en VRAM.
- La model card no documenta idiomas soportados, sesgos conocidos ni tasas de alucinacion.
- Aunque la licencia es Apache 2.0, el modelo base y la tabla N-gram provienen de repositorios de terceros cuyos terminos deben verificarse por separado.
- El repositorio tiene 0 likes y 1.369 descargas; no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-ATX-10GB-3.1bpw-GGUF-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de companions (tabla N-gram y mmproj): https://huggingface.co/jakeatx/Qwen4-35B-A3B-ATX-Companions-GGUF
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor (FullStacc Radio): https://fullstacc.fun
