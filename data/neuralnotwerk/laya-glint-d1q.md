# NeuralNotwerk/laya-Glint-d1q

## Resumen

Laya-Glint-d1q es una conversión cuantizada del modelo base `convaiinnovations/laya`, publicada por NeuralNotwerk el 27 de diciembre de 2026, destinada exclusivamente al Glint Decision Server (`gds`), un servidor ligero de decisiones que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. No es un modelo generativo de propósito general, sino un clasificador de texto orientado a la toma de decisiones, empaquetado en el formato entero propietario `d1q` que el servidor ejecuta sobre hardware de matriz entera de Intel, AMD y NVIDIA, o en CPU.

El repositorio ocupa 7,9 GB e incluye varias variantes de cuantización calibradas con GPTQ (escalas de pesos resueltas contra estadísticas de activaciones de peticiones reales, no redondeo directo). La variante recomendada por el autor es `laya-w8a8.d1q.safetensors` (pesos y activaciones int8, 586 MB), descrita como la única que cumple los límites de fidelidad establecidos; las demás (int4, mxfp4, nvfp4, w4a8) quedan marcadas como "fuera de nuestros límites" o "no recomendadas" por el número de respuestas alteradas frente al modelo float32.

Es relevante ahora por su enfoque poco habitual: cuantización entera nativa con calibración por matriz y medidas explícitas de deriva de respuestas (de 545 respuestas de validación retenidas) y de rendimiento (tokens/s) en CPU, SYCL, HIP, CUDA, Vulkan y Metal, lo que permite evaluar el compromiso precisión/multiplataforma antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo base es un encoder con cabeza de clasificación; 120 matrices/148 lineales según la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | d1q: int8 x int8 (`laya-w8a8`), int4 x int8 (`laya-w4a8`), int4 x int4 mixto (`laya-int4`, `laya-int4-all`), float8 (`laya-fp8`), MXFP4 (`laya-mxfp4`, `laya-mxfp4-all`), NVFP4 (`laya-nvfp4`, `laya-nvfp4-ffn`, `laya-nvfp4-all`); todas calibradas con GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.d1q.safetensors` (safetensors con codificación entera d1q) más carpeta `release/` con los ficheros del original que lee `gds` |

## Arquitectura y entrenamiento

No hay información disponible sobre la arquitectura interna de `convaiinnovations/laya` más allá de que se compone de un encoder y una cabeza, con 120 matrices (almacenadas como 148 operaciones lineales) re-codificadas a 8 o 4 bits en esta conversión. El proceso de cuantización es GPTQ por matriz: cada código de peso se resuelve contra estadísticas de activación de peticiones reales y las escalas de peso se obtienen mediante búsqueda sobre esas mismas estadísticas; en los ficheros enteros el factor de paso de las entradas se calibra por matriz, y en los ficheros float (FP8, MXFP4, NVFP4) la escala por fila se toma en tiempo de ejecución del valor máximo, contando ese ruido en la resolución de pesos. No se detalla composición del dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO.

Las secciones críticas (atención y otras) permanecen en 8 bits en las variantes con nombre simple (`int4`, `mxfp4`, `nvfp4`), mientras que las variantes `-all` cuantizan todas las matrices a 4 bits. El autor documenta mediciones de fidelidad con peor ejecución sobre 545 respuestas retenidas: `w8a8` altera 16 (2,9%), `int4` altera 24 (4,4%), `mxfp4` 28, `nvfp4` 33, `w4a8` 49 (9,0%), `mxfp4-all` y `nvfp4-ffn` 62 (11,4%), `nvfp4-all` 76 (13,9%) y `int4-all` 112 (20,6%). También documenta rendimiento en inferencia: 317 tokens/s en CPU (w8a8), 22 914 tokens/s en SYCL Intel, 37 285 en HIP AMD, 26 827 en CUDA hasta Ada, 26 188 en Vulkan AMD, 24 174 en Vulkan NVIDIA, y 492 tokens/s en NPU Rockchip RK3588 (139 tokens sobre HTTP).

## Capacidades

- Clasificación de texto y toma de decisiones tipada: responde preguntas de tipo `noul` (booleano), `choice` (selección entre opciones) y `score` (puntuación) sobre un estado.
- Integración con agentes y sistemas de decisión mediante el Glint Decision Server, no como modelo generativo autónomo.
- Multilingüismo: no disponible (el campo de idiomas no aparece informado).
- Ejecución multiplataforma de inferencia entera nativa en hardware de Intel, AMD y NVIDIA, así como en CPU, Apple Metal (shader) y NPU Rockchip RK3588.
- No es un modelo de chat, generación libre de texto, código, matemáticas, visión ni audio, dentro de la información disponible.

## Casos de uso

- Enrutamiento de peticiones en un servicio de decisión: el modelo recibe un estado serializado y devuelve una elección o puntuación concreta; al ejecutarse con `laya-w8a8` en GPU HIP o CUDA a decenas de miles de tokens/s, es adecuado para filtrar tráfico de entrada en tiempo real.
- Políticas de moderación o control de acceso booleano: usando preguntas `noul`, el servidor decide si un estado cumple o no una condición, con 16 respuestas alteradas sobre 545 frente al modelo float32 como referencia de fidelidad.
- Clasificación en servidor CPU sin GPU: la variante w8a8 corre en CPU a 317 tokens/s, lo que la hace viable para despliegues en máquinas sin aceleradores con carga moderada.
- Inferencia en dispositivo o borde con NPU: la variante RK3588 en CPU/NPU de Rockchip ejecuta 492 tokens/s sobre 139 tokens vía HTTP, apta para flujos de decisión en dispositivos embebidos.
- Comparación y pruebas de cuantización: las variantes `int4-all`, `nvfp4-all`, `mxfp4-all` y `w4a8` están incluidas pese a quedar fuera de los límites del autor, por lo que sirven como material de benchmarking para evaluar deriva de respuestas antes de adoptar una variante.
- Arbitraje ligero dentro de un pipeline mayor: el servidor Glint puede actuar como guardia previo (gate) a un modelo generativo, resolviendo preguntas `score` o `choice` a bajo coste antes de invocar un LLM más grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor sólo publica métricas de fidelidad frente al modelo float32 y de rendimiento medido:

| Variante | Size | Respuestas cambiadas (peor ejecución, de 545) | SYCL Intel | HIP AMD | CUDA hasta Ada | Vulkan NVIDIA | CPU |
|---|---|---|---|---|---|---|---|
| `laya-w8a8` | 586 MB | 16 (2,9%) | 22 914 tok/s | 37 285 tok/s | 26 827 tok/s | 24 174 tok/s | 317 tok/s |
| `laya-int4` | 0,54 GB | 24 (4,4%) | sin juzgar | 17 | 20 | sin probar | sin juzgar |
| `laya-w4a8` | 0,40 GB | 49 (9,0%) | 43 | 46 | 43 | sin probar | 49 |
| `laya-mxfp4` | no disponible | 28 | no disponible | no disponible | no disponible | no disponible | 24 |
| `laya-nvfp4` | no disponible | 33 | no disponible | no disponible | no disponible | no disponible | no disponible |

Métricas adicionales mencionadas en la model card: `laya-mxfp4` cambió 28 respuestas tanto en Arc Pro como en CPU (frente a 30 y 34 de la versión anterior); `laya-int4` cambió 24 respuestas frente a 51 de la variante `laya-w8a4-mix` que sustituye; `laya-nvfp4` no se ha probado en NVIDIA Blackwell porque el autor no dispone de esa tarjeta.

## Requisitos de hardware

- VRAM: el fichero `laya-w8a8` ocupa 586 MB; `laya-w4a8` 0,40 GB; `laya-int4` 0,54 GB. No se especifican requisitos adicionales de memoria de activaciones.
- GPU recomendadas: el autor reporta ejecución limpia con núcleo nativo en SYCL (Intel), HIP (AMD), CUDA (NVIDIA hasta Ada) y Vulkan (Intel, AMD, NVIDIA); en Blackwell (CUDA) está sin probar; en Rockchip RK3588 (NPU) se ejecuta a 492 tokens/s sobre HTTP.
- GPU de consumo: cabe con holgura en cualquier tarjeta cuyo driver soporte los formatos enteros nativos; no hay datos específicos de RTX 4090, A100 o H100 en la información disponible.
- Despliegue: exclusivamente en Glint Decision Server (`gds`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: valores medidos en la tabla de benchmarks; en Metal (Apple) no hay datos y en Vulkan Intel/AMD algunas variantes se ejecutan sin driver nativo y caen a int8.

## Comparativa con modelos similares

No disponible: no se ofrecen en la información modelos comparables de la misma categoría o tamaño. La única referencia directa es el modelo base `convaiinnovations/laya` frente al que se mide la deriva, así como las propias variantes cuantizadas entre sí (`w8a8` frente a `int4`, `w4a8`, `mxfp4`, `nvfp4`, `fp8`), cuyos datos están en la sección de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan análisis de sesgo.
- Riesgo de deriva de respuestas: la variante recomendada `w8a8` cambia 16 de 545 respuestas (2,9%); las variantes `-all` superan el 11% y `laya-int4-all` llega al 20,6%, por lo que el autor las desaconseja para uso real en decisiones.
- Dependencia exclusiva de Glint: los pesos no son utilizables fuera de `gds`; no hay soporte declarado para transformers, vLLM, llama.cpp u Ollama.
- Restricciones de licencia: Apache 2.0, permisiva, sin restricciones de uso comercial conocidas; sí conviene conservar avisos de atribución y el aviso de modificaciones sobre el modelo base.
- Sin cobertura probada en NVIDIA Blackwell (CUDA), Metal (Apple) ni en varias combinaciones Vulkan; en esas plataformas el rendimiento o la fidelidad están sin verificar o quedan rebajados a int8.
- Soporte multilingüe no documentado: no hay garantía de comportamiento en castellano ni en otros idiomas.
- No apto como modelo generativo: su función es responder preguntas tipadas sobre un estado, no mantener conversaciones ni generar texto libre.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/laya-Glint-d1q
- Modelo base: https://huggingface.co/convaiinnovations/laya
- Repositorio del servidor: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de conversión: `RECIPE.md` dentro del repositorio de Hugging Face
