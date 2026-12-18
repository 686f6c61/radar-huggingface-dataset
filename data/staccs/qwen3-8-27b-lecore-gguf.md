# staccs/Qwen3.8-27B-lecore-GGUF

## Resumen

staccs/Qwen3.8-27B-lecore-GGUF es un repositorio de cuantizaciones GGUF derivado del modelo base Qwen/Qwen3.8-27B, publicado por el usuario staccs bajo licencia Apache 2.0. El repositorio se presenta como un "open bake", es decir, un espacio de trabajo abierto en el que el autor documenta el estado de una conversión experimental del modelo base a formatos GGUF con cuantizaciones propias (`lecore-mix` y `Q4_K_M`), junto con un conjunto de circuitos y comprobaciones de integridad que, segun la propia model card, no han superado las puertas de validacion.

El modelo base declarado tiene 26.895.998.464 parametros (aproximadamente 27B) y pertenece a la familia `Qwen3_5ForConditionalGeneration` (`model_type: qwen3_5`), segun los metadatos del repositorio. El repositorio ocupa 35,1 GB y acumula 1.994 descargas. Su relevancia actual es limitada y condicionada: la model card indica explicitamente que la conversion no ha superado el gate de validacion (`stock-loader: fail`, `forward-reads-circuit: fail`), que no existe manifiesto de circuitos y que los benchmarks publicados se midieron sobre una exportacion MLX distinta, no sobre estos ficheros GGUF.

Se trata, por tanto, de un artefacto experimental y no verificado, util como referencia tecnica sobre el proceso de cuantizacion y sobre la familia Qwen3.5, pero no recomendable para despliegue en produccion sin una validacion independiente de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`, `model_type: qwen3_5`), con capas de atencion lineal Gated DeltaNet y SwiGLU segun la model card |
| Parametros totales | 26.895.998.464 (aproximadamente 27B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `lecore-mix` (14,41 GiB de pesos, 14,91 GiB totales) y `Q4_K_M` (15,41 GiB de pesos, 15,91 GiB totales) |
| Idiomas soportados | ingles (`en` en los metadatos del Hub y de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`); el modelo base se distribuye en `safetensors` |

## Arquitectura y entrenamiento

La model card identifica el modelo base como perteneciente a la familia `Qwen3_5ForConditionalGeneration` con `model_type: qwen3_5`, y menciona un host de atencion lineal Gated DeltaNet combinado con SwiGLU. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El repositorio no incluye plantilla de chat (`Chat template: none upstream`), lo que condiciona el formato de las conversaciones.

El elemento diferencial de este repositorio no es el entrenamiento, sino la conversion: el autor describe un proceso de "bake" en el que se intentan incorporar circuitos ejecutables (SHA-256, QWork/1 y Leanify/1) en los pesos y exponerlos mediante el slot nativo de tool calling de la familia (`qwen_hermes`/`qwen35_xml`, con sintaxis `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`). Segun la propia tabla de gate, ninguno de estos circuitos esta verificado: `stock-loader` falla porque la configuracion declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`; `forward-reads-circuit` falla porque el checkpoint preparado no tiene mapa de pesos; y las trazas SHA-256, Leanify y de invariantes de nodo estan pendientes por ausencia de los ficheros de conformidad correspondientes. El repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ningun manifiesto cubre.

## Capacidades

- Generacion de texto conversacional en ingles, con pipeline `text-generation` y etiqueta `conversational`.
- Razonamiento y matematicas: la model card reporta resultados en MMLU y GSM8K, aunque medidos sobre una exportacion MLX distinta de los GGUF publicados.
- Tool calling: la familia base define un slot nativo de herramientas (`qwen_hermes`/`qwen35_xml`), pero en este repositorio el cableado de las llamadas `sha256(hex)` y `leanify(fragment)` figura como tarea abierta (`tool-slot`).
- Capacidades de agente y razonamiento multi-paso: no disponible de forma verificada en este repositorio.
- Multilingue: limitado a ingles segun los metadatos.
- Capacidades especiales (modo thinking, vision, audio): no disponible. La model card no documenta ninguna.

## Casos de uso

- Evaluacion de cuantizaciones GGUF: el repositorio permite comparar `lecore-mix` (14,41 GiB) frente a `Q4_K_M` (15,41 GiB) en terminos de tamano y encaje en memoria, util para decidir que fichero cargar en un equipo de 24 GB, 36 GB o un Strix Halo de 128 GB.
- Inferencia local en equipos de consumo: con 14,91 GiB totales para `lecore-mix`, el modelo cabe en GPU de 24 GB y en Mac de 36 GB, lo que permite ejecutar un modelo de 27B en hardware no de datacenter mediante llama.cpp, Ollama o LM Studio.
- Pruebas de integracion con llama.cpp: el repositorio documenta el uso con `llama-cli -hf staccs/Qwen3.8-27B-lecore-GGUF -p "Hello" -n 256`, lo que sirve como caso de prueba para validar builds de llama.cpp con soporte HIP, Vulkan y Metal.
- Investigacion sobre circuitos en pesos: el autor plantea incorporar circuitos ejecutables de SHA-256 y Leanify en el forward pass; el repositorio es un caso de estudio sobre como disenar y verificar ese tipo de intervencion, aunque el estado actual es fallido.
- Referencia para pipelines de cuantizacion: la tabla de gate y la lista de trabajo abierta documentan los puntos de fallo tipicos (desajuste entre config y receta, ausencia de mapa de pesos, falta de manifiestos de conformidad), utiles para quien disene procesos de conversion propios.
- Benchmarking de subconjuntos con lm-eval-harness: la model card describe una metodologia concreta (MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas, greedy, 320 tokens nuevos, sin plantilla de chat), replicable para comparar cuantizaciones.

## Benchmarks y rendimiento

La model card advierte explicitamente de que los numeros se midieron sobre una exportacion MLX de los pesos, no sobre estos ficheros GGUF, y que se usaron subconjuntos con un ruido de muestreo estimado de ±2 a 4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore MLX export (no son estos GGUF) | 84,9% | 91,0% | 89,0% |
| stock 3-bit affine, grupo 64 (simulado) | 81,4% | 60,0% | 62,0% |

No se han publicado resultados de benchmarks sobre los ficheros GGUF de este repositorio. La model card retira ademas las afirmaciones de la version anterior de la tarjeta sobre circuitos SHA-256, QWork/1 y Leanify/1 presentes en los pesos.

## Requisitos de hardware

- VRAM estimada: 14,91 GiB totales para `lecore-mix` y 15,91 GiB para `Q4_K_M`, segun la tabla de la model card.
- GPU compatibles segun la model card: encaja en GPU de 24 GB, en equipos de 36 GB y en un Strix Halo de 128 GB. No se detallan modelos concretos como A100, H100 o RTX 4090.
- GPU de consumo: si, cabe en cualquier GPU con al menos 24 GB de VRAM con los ficheros indicados.
- Opciones de despliegue: llama.cpp (builds HIP, Vulkan y Metal), Ollama (`ollama run hf.co/staccs/Qwen3.8-27B-lecore-GGUF:Q4_K_M`) y LM Studio. El soporte de TensorFold para ROCm, MLX y MPS esta en pull requests abiertos y, segun la model card, no se ha generado ningun token desde ningun checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Estado |
|---|---|---|---|---|---|
| staccs/Qwen3.8-27B-lecore-GGUF | 26,9B | no disponible | MMLU 84,9% y GSM8K 91,0% strict, medidos en exportacion MLX, no en estos GGUF | Apache 2.0 | Gate de validacion fallido en dos filas |
| Qwen/Qwen3.8-27B (base) | 26,9B | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Modelo base de referencia |
| stock 3-bit affine, grupo 64 (simulado) | 26,9B | no disponible | MMLU 81,4%; GSM8K 60,0% strict | no disponible | Cuantizacion de comparacion en la model card |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de validacion: la model card declara `stock-loader: fail` y `forward-reads-circuit: fail`; las filas `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` estan pendientes. No hay evidencia de que los pesos carguen correctamente con el loader estandar.
- Desajuste de configuracion: la config declara `Qwen3_5ForConditionalGeneration` mientras la receta nombra `Qwen3_5ForCausalLM`, lo que puede impedir la carga en llama.cpp con la arquitectura `qwen35`.
- Manifiesto de circuitos ausente: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra; la model card indica que no hay `qwencoin-circuits.json`.
- Benchmarks no aplicables: los resultados de MMLU y GSM8K se midieron sobre una exportacion MLX, no sobre los GGUF publicados, y sobre subconjuntos con ruido de ±2 a 4 puntos.
- Plantilla de chat ausente: `Chat template: none upstream`, por lo que el formato conversacional no esta definido y el modelo puede comportarse de forma inconsistente en modo chat.
- Idiomas: solo ingles declarado; no hay soporte multilingue documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el estado experimental y los fallos de gate hacen desaconsejable su uso en produccion sin validacion propia.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al tratarse de un modelo de 27B sin datos de evaluacion en los GGUF, no hay medida de fiabilidad.
- Contenido de la model card: incluye promocion de un sitio externo (radio en streaming) y referencias a "Qwencoin" y "Leanify" sin respaldo tecnico verificado; debe tratarse como material no fiable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen3.8-27B-lecore-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Pull requests de TensorFold mencionados en la model card: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio promocionado en la model card (no relacionado tecnicamente): https://fullstacc.fun
- Resultados de busqueda web: todos corresponden a un juego de cartas homonimo (BoardGameGeek, STICCY, Amazon) y no guardan relacion con el modelo.
