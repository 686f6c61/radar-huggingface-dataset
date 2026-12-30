# the-Xy/Ouro-1.4B-GGUF

## Resumen

Ouro-1.4B-GGUF es la conversion a formato GGUF del modelo ByteDance/Ouro-1.4B, un modelo de lenguaje de tipo looped language model desarrollado por ByteDance Seed (Zhu et al., arXiv:2510.25741). El modelo resuelve el problema de escalar el razonamiento latente sin multiplicar parametros: en lugar de apilar capas fisicas, reutiliza un bloque de capas a traves de multiples iteraciones (loops) antes de producir la salida. La arquitectura tiene una profundidad fisica de 24 capas con K=4 iteraciones (bucle), lo que equivale a 96 capas logicas, con parametros totales de unos 1.434.650.624 (1,4B) y normalizacion RMSNorm en configuracion sandwich.

Esta variante GGUF la publica the-Xy y esta etiquetada con arquitectura `nanbeige` para cargarse directamente en Geto y en el grafo looped de `llama.cpp` sin modificaciones de pesos. Su relevancia actual reside en que permite desplegar un modelo de razonamiento con bucles en hardware de consumo (moviles ARM64 con 8 GB, e incluso aceleracion por NPU ggml-hexagon) y en entornos con llama.cpp, algo poco comun para este tipo de arquitectura.

Nota: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en 2026-12-29, por lo que se trata de una publicacion nueva y sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (24 capas fisicas, K=4 loops, 96 capas logicas; RMSNorm sandwich) |
| Parametros totales | 1.434.650.624 (1,4B) |
| Parametros activos | no disponible (no es MoE; reutiliza el mismo bloque de capas) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (854,5 MB) y Q8_0 (1,46 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (herencia del modelo base) |
| Formato de pesos | GGUF |
| Modelo base | ByteDance/Ouro-1.4B |
| Etiqueta de arquitectura GGUF | `nanbeige` (`nanbeige.num_loops=4`, `nanbeige.skip_loop_final_norm=false`) |
| Tamaño total del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

Ouro-1.4B es un looped language model: la red ejecuta un bloque compartido de capas durante K=4 iteraciones antes de aplicar la cabeza de salida, de modo que la profundidad logica (96 capas) es cuatro veces la profundidad fisica (24 capas). El paper de referencia es *Scaling Latent Reasoning via Looped Language Models* (Zhu et al., arXiv:2510.25741), que enmarca esta estrategia como una forma de escalar el razonamiento latente sin incrementar el numero de parametros almacenados. La model card de la conversion menciona explicitamente normalizacion RMSNorm en configuracion sandwich y las claves de metadatos `nanbeige.num_loops = 4` y `nanbeige.skip_loop_final_norm = false`.

La conversion a GGUF conserva los pesos sin alteraciones y solo reetiqueta los metadatos al formato que entiende el grafo looped de `llama.cpp` y Geto, permitiendo ejecutar el bucle en NPU (ggml-hexagon) y CPU ARM64. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplico RLHF, DPO u otro ajuste alineado, ya que el repositorio es una conversion de terceros y recalca unicamente el detalle arquitectonico del modelo base.

## Capacidades

- Generacion de texto en formato conversacional (etiqueta `conversational` en el repositorio).
- Razonamiento iterativo latente mediante la ejecucion de 4 loops sobre un bloque compartido de 24 capas.
- Compatibilidad con `llama.cpp` y con el runtime Geto en su grafo looped `nanbeige`.
- Ejecucion en CPU ARM64 y aceleracion opcional en NPU via `ggml-hexagon` (no disponible la confirmacion de que este disponibilidad dependa de versiones especificas de `llama.cpp`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso explicito: no disponible en la informacion proporcionada (la iteracion del bucle es interna, no un modo de herramientas).
- Capacidades multilingues: no disponibles.
- Vision, audio o modalidades adicionales: no disponibles; el modelo base se describe solo como modelo de lenguaje.
- Modo "thinking" o etiquetas think explicitas: no disponible.

## Casos de uso

- Chat conversacional embebido en moviles ARM64: con la cuantizacion Q4_K_M (854,5 MB) puede cargarse en telefonos con 8 GB de RAM mediante llama.cpp o Geto, permitiendo un asistente local sin dependencias de red.
- Asistentes en tablets de 12-16 GB con Q8_0: la variante de 1,46 GB ofrece mayor precision a cambio de mas memoria, adecuada para dispositivos con mas espacio y uso continuado.
- Prototipado e investigacion de looped language models: permite reproducir el comportamiento de 96 capas logicas en un peso de 1,4B, util para estudiar eficacia de loops frente a profundidad fisica.
- Inferencia en CPU ARM64 en servidores ligeros o edge: al no requerir GPU discreta, puede integrarse en appliances o gateways on-premise.
- Experimentos con NPU via ggml-hexagon: permite evaluar el rendimiento del grafo `nanbeige` looped en aceleradores integrados, comparandolo con la ruta CPU.
- Distribucion de peso reducido en aplicaciones moviles offline: al ocupar entre 0,85 GB y 1,46 GB y estar en Apache 2.0, es viable integrarlo en aplicaciones comerciales sin redistribucion con copyleft.
- Evaluacion comparativa de cuantizaciones: util para caracterizar la perdida de calidad entre Q4_K_M y Q8_0 en una arquitectura que reutiliza pesos en bucle (donde los errores de cuantizacion se acumulan a lo largo de los 4 loops).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,9-1,1 GB para Q4_K_M (854,5 MB de pesos) y 1,5-1,8 GB para Q8_0 (1,46 GB de pesos), incluyendo overhead de KV cache y estado del runtime (estimacion orientativa, no publicada por el autor).
- GPUs recomendadas: no disponibles; el autor apunta a moviles ARM64 y CPU ARM64, no a GPUs discretas.
- Cabida en GPU de consumo: no hay datos especificos; por tamano es compatible con cualquier GPU con 2 GB de VRAM o mas, pero el soporte de la arquitectura looped `nanbeige` en GPUs por CUDA no esta documentado en el repositorio.
- Opciones de despliegue: `llama.cpp` (grafo looped `nanbeige`, con soporte `ggml-hexagon` para NPU y CPU ARM64) y Geto (https://github.com/mr-jones123/geto). Las etiquetas `endpoints_compatible` indican compatibilidad con endpoints tipo Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| the-Xy/Ouro-1.4B-GGUF | 1,43B | no disponible | Looped Transformer (24 fisicas x 4 loops) | Apache 2.0 | GGUF via llama.cpp / Geto |
| ByteDance/Ouro-1.4B | 1,43B | no disponible | Looped Transformer | Apache 2.0 | Hugging Face (formato original) |
| Modelos 1,5B tipo Qwen2.5-1.5B-Instruct | ~1,5B | 32k (segun version) | Transformer denso | Apache 2.0 | Hugging Face, GGUF, llama.cpp |
| Modelos 1,5B tipo Llama-3.2-1B-Instruct | ~1,2B | 128k | Transformer denso | Llama 3.2 community | Hugging Face, GGUF, llama.cpp |

No se dispone de comparativas publicadas en la informacion proporcionada; las filas de modelos densos son referencias de categoria por tamano y no implican datos de rendimiento medidos frente a Ouro-1.4B en este ficha.

## Limitaciones y advertencias

- Repositorio recien creado (2026-12-29) con 0 descargas y 0 likes: no existe validacion de la comunidad ni pruebas de calidad reportadas.
- Los metadatos GGUF usan la etiqueta `nanbeige`, distinta del nombre del modelo original; versiones de `llama.cpp` o Geto sin soporte para el grafo looped `nanbeige` no cargaran los pesos.
- La ejecucion por bucles amplifica el error de cuantizacion: las diferencias entre Q4_K_M y Q8_0 pueden ser mayores que en arquitecturas densas, dado que los pesos se reutilizan 4 veces.
- No hay informacion sobre sesgos, alineacion (RLHF/DPO) ni datos de entrenamiento, por lo que el riesgo de alucinacion no esta caracterizado.
- Idiomas soportados no disponibles; no se garantiza el rendimiento en castellano.
- Longitud de contexto no disponible; no se debe asumir soporte de ventanas largas.
- La licencia Apache 2.0 se hereda del modelo base; conviene verificar la informacion del repositorio ByteDance/Ouro-1.4B antes de uso comercial en produccion.
- Es una conversion de terceros: los pesos se obtienen del modelo base, no de entrenamiento propio, y su fidelidad depende del proceso de conversion usado por el autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/the-Xy/Ouro-1.4B-GGUF
- Modelo base: https://huggingface.co/ByteDance/Ouro-1.4B
- Paper: https://arxiv.org/abs/2510.25741
- Runtime Geto: https://github.com/mr-jones123/geto
- `llama.cpp`: https://github.com/ggml-org/llama.cpp
