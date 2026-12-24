# willyb23/NemoChonk-Nano-95B-RTX-PRO-6000-vLLM

## Resumen

NemoChonk-Nano-95B-RTX-PRO-6000-vLLM es una receta de despliegue para vLLM, no un modelo de pesos propio: el autor (willyb23) publica un Dockerfile, una serie de parches sobre vLLM y pruebas de rendimiento para servir el checkpoint Mistral 5 Nano 95B-A7B Preview (publicado por Mistral bajo el nombre de repositorio NemoChonk Nano) en tarjetas Blackwell de estación de trabajo (`sm_120`), en concreto la RTX PRO 6000. El repositorio no contiene una segunda copia de los pesos: descarga el checkpoint original de Mistral y aplica optimizaciones de kernel, cuantización y decodificación especulativa.

El problema que resuelve es el rendimiento de un modelo MoE de 95B parámetros totales y 7B activos en hardware de escritorio: la receta casi duplica el throughput de un solo request (de 107–109 a 208–210 tok/s en la Workstation Edition limitada a 400 W) y mejora el rendimiento agregado en lotes de 8 y 32 peticiones. Mantiene una ventana de contexto de 262.144 tokens, soporte de tool calling, JSON schema, imágenes y streaming, con una caché KV de 3,4 millones de tokens en una sola tarjeta.

Es relevante ahora porque demuestra que un modelo de la clase 95B-A7B puede servir cargas de agentes de programación con latencias de 0,12–0,16 s por paso en GPUs de estación de trabajo Blackwell, usando MXFP8, MXFP4 y decodificación especulativa con MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con capas de atención lineal (según los parches de "linear-attention projections"); modelo base Mistral 5 Nano |
| Parametros totales | 95B (según el nombre del checkpoint base) |
| Parametros activos | 7B (A7B, según el nombre del checkpoint base) |
| Longitud de contexto | 262.144 tokens (`--max-model-len 262144`) |
| Tipos de cuantizacion | MXFP8 (capas lineales y proyecciones de atención lineal), MXFP4/NVFP4 (copia del output layer para drafting), expertos en 4 bits con activaciones de 8 bits (formato b12x); BF16 disponible si se omite `VLLM_ML5_GDP` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint nativo de Mistral (`--load-format mistral`, `--config-format mistral`); no se distribuyen pesos en este repositorio |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano 95B-A7B Preview, un MoE de 95B parámetros totales con 7B activos por token, publicado por Mistral. La receta añade sobre la inferencia estándar de vLLM varios cambios: un kernel b12x para las capas MXFP8, una copia NVFP4 del output layer usada solo para drafting (la capa completa sigue verificando cada token), un kernel de baja latencia para el router y dos capas pequeñas, expertos b12x en 4 bits con activaciones de 8 bits, y proyecciones de atención lineal convertidas a MXFP8 en carga mediante `VLLM_ML5_GDP=mxfp8`. Este último paso es el único que altera la aritmética más allá de lo que distribuye Mistral y se valida con las pruebas de precisión incluidas; la regla de escalas de 8 bits se deriva del checkpoint y reproduce los 40,8 millones de escalas.

La decodificación especulativa usa MTP (multi-token prediction) con 2 tokens especulativos y `draft_lm_head_quantization` en NVFP4; dos drafts resultan el mejor ajuste en bucles de agentes (211 tok/s para un agente en la Max-Q, frente a 208 con tres y 190 con uno). Los parches también habilitan los niveles de razonamiento `medium`, `xhigh`, `minimal` y `none` para agentes de programación, y amplían la captura de CUDA graphs de prefill hasta 8.192 tokens nuevos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`minimal`, `medium`, `xhigh`, `none`).
- Generación de código y tareas de programación en contexto de repositorio (probado con un repositorio de 38K tokens en el contexto).
- Entrada de imagen y texto (`pipeline_tag: image-text-to-text`).
- Tool calling y function calling con parser nativo de Mistral (`--tool-call-parser mistral --enable-auto-tool-choice`).
- Salida estructurada con JSON schema.
- Streaming de respuestas.
- Razonamiento multi-paso y bucles de agentes (probado con hasta seis agentes concurrentes).
- Ventana de contexto de 262.144 tokens, con pruebas de prompts largos de hasta 163K tokens.
- Multilingüe: no disponible (no se especifican idiomas).

## Casos de uso

- Agentes de programación sobre repositorios: con 38K tokens de repositorio en contexto, tool calls y esfuerzo de razonamiento máximo, el modelo responde con esperas de 0,12 s por paso (un agente) y 0,16 s (seis agentes) en la Workstation Edition, lo que lo hace adecuado para bucles de edición y ejecución de tests.
- Servicio de chat con contexto largo: la ventana de 262.144 tokens y una caché KV de 3,4 millones de tokens en una tarjeta permiten conversaciones multi-turno con documentos extensos sin recortes agresivos.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer información de capturas, diagramas o páginas escaneadas combinadas con texto.
- Generación de código en producción con salida estructurada: el soporte de JSON schema y tool calling encaja en pipelines que necesitan respuestas parseables para invocar APIs o herramientas internas.
- Atención al cliente automatizada: el modelo mantiene el contexto de conversaciones largas y puede invocar herramientas (consultas a bases de datos, gestión de pedidos) mediante function calling.
- Evaluación de razonamiento matemático y aritmético: las pruebas del autor sobre GSM8K (1.319 preguntas) y aritmética con prompts largos muestran precisión estable tras las optimizaciones, útil para validar despliegues antes de producción.
- Servicio multi-cliente en una sola GPU: con 8 y 32 peticiones concurrentes de 2K tokens alcanza 782 y 1.613 tok/s en la Workstation a 500 W, adecuado para equipos pequeños con una única tarjeta.

## Benchmarks y rendimiento

Resultados medidos por el autor el 2026-12-18 en sus propias tarjetas. "Antes" es el mismo checkpoint con el pull request de vLLM, tres drafts y los expertos Humming.

| Prueba | Antes | Esta receta |
|---|---|---|
| RTX PRO 6000 Workstation (400 de 600 W), un request de código | 107–109 tok/s | 208–210 tok/s |
| RTX PRO 6000 Max-Q (300 de 325 W), un request de código | 93–94 tok/s | 180–183 tok/s |
| Max-Q, 8 requests, total | 427–471 tok/s | 659–666 tok/s |
| Max-Q, 32 requests, total | 906–935 tok/s | 1.278–1.287 tok/s |
| Ambas tarjetas como un motor, un request | no disponible | 231–242 tok/s |
| GSM8K (1.319) | 97,27 / 97,12 % | 97,12 % |
| MMLU-Pro (3.000) | 85,00 / 84,70 % | 85,03 % |
| Prompts largos hasta 163K tokens, aritmética y salida de programas (188) | 179 correctas | 177 correctas |

Agentes de programación (repositorio de 38K tokens, tool calls, esfuerzo máximo), frente a la primera versión de la receta:

| Workstation Edition | Primera versión | Ahora |
|---|---|---|
| Espera antes de cada paso, un agente | 0,32 s | 0,12 s |
| Espera antes de cada paso, seis agentes | 0,52 s | 0,16 s |
| Salida de un agente, esperas incluidas | 170 tok/s | 204 tok/s |
| Salida de seis agentes, esperas incluidas | 372 tok/s | 414 tok/s |

Escalado de potencia y doble tarjeta:

| | Workstation 400 W | Workstation 500 W | Ambas tarjetas (400 W + 300 W) |
|---|---|---|---|
| Un agente, esperas incluidas | 204 tok/s | 204–205 tok/s | 233 tok/s |
| Seis agentes, esperas incluidas | 414 tok/s | 440–450 tok/s | 518 tok/s |
| Lectura de un prompt nuevo de 10K tokens | 16.800 tok/s | 18.800–19.200 tok/s | 18.900 tok/s |
| 8 / 32 requests de 2K tokens, total | no disponible | 782 / 1.613 tok/s | no disponible |

## Requisitos de hardware

- VRAM estimada: no se indica cifra exacta; el modelo es un MoE de 95B con cuantización MXFP8/MXFP4 y el autor lo ejecuta en una RTX PRO 6000 (96 GB) con `--gpu-memory-utilization 0.90` y caché KV de 3,4 millones de tokens.
- GPU recomendadas: RTX PRO 6000 Workstation Edition (600 W, probada limitada a 400 y 500 W) y RTX PRO 6000 Max-Q (325 W, probada a 300 W); arquitectura Blackwell `sm_120`.
- Consumer GPU: no disponible; no se reportan pruebas en tarjetas de consumo y el tamaño del checkpoint con 95B parámetros hace improbable su ajuste en VRAM de consumo.
- Despliegue: vLLM nightly fijado por digest dentro de la imagen Docker del repositorio, con parches propios y del fork de FlashInfer; configuración de dos tarjetas con `--tensor-parallel-size 2`, `--gpus all --ipc host` y `VLLM_ALLREDUCE_USE_FLASHINFER_PCIE_IPC=1`.
- Latencia y throughput: 0,12–0,16 s de espera por paso de agente; 208–210 tok/s con un request en Workstation a 400 W; 233 tok/s con dos tarjetas; lectura de un prompt nuevo de 10K tokens a 16.800–19.200 tok/s.
- Muestreo recomendado por Mistral: `temperature 1.0`, `top_p 1.0`, `min_p 0.005`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano 95B-A7B Preview (base) | 95B totales / 7B activos | 262.144 tokens | 107–109 tok/s en un request (receta antes) | Apache 2.0 | Hugging Face |
| NemoChonk-Nano-95B-RTX-PRO-6000-vLLM (esta receta) | 95B / 7B activos | 262.144 tokens | 208–210 tok/s en un request; GSM8K 97,12 %; MMLU-Pro 85,03 % | Apache 2.0 | Hugging Face (receta, no pesos) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos comparables de la misma clase 95B-A7B con los que contrastar parámetros, contexto o licencia.

## Limitaciones y advertencias

- El repositorio no contiene pesos: es una receta de despliegue; los pesos se descargan del checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` en una revisión concreta (`734979ee6f2e51b194a223139ce58b00f7a6dde2`).
- Dependencia de hardware específico: los kernels b12x y las optimizaciones están dirigidas a Blackwell `sm_120` (RTX PRO 6000); no se garantiza su funcionamiento en otras arquitecturas.
- La conversión de proyecciones de atención lineal a MXFP8 (`VLLM_ML5_GDP=mxfp8`) altera la aritmética respecto a lo que distribuye Mistral; las pruebas muestran 177 correctas frente a 179 en la batería de prompts largos, una degradación leve pero medible. Se puede desactivar para mantener esas capas en BF16.
- Los benchmarks son mediciones del autor en sus propias tarjetas, sin publicación de metodología externa ni comparación con terceros.
- No se especifican idiomas soportados ni sesgos conocidos.
- Riesgo de alucinación: no evaluado en la información disponible.
- El modelo base es una versión "Preview", sujeta a cambios por parte de Mistral.
- Uso comercial permitido por la licencia Apache 2.0, pero sujeta a las condiciones del checkpoint base de Mistral.
- El despliegue requiere vLLM nightly fijado por digest más parches; actualizaciones de vLLM pueden romper la compatibilidad de los parches.

## Enlaces

- Repositorio de la receta: https://huggingface.co/willyb23/NemoChonk-Nano-95B-RTX-PRO-6000-vLLM
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pull requests de vLLM referenciados: https://github.com/vllm-project/vllm/pull/75326, https://github.com/vllm-project/vllm/pull/75384, https://github.com/vllm-project/vllm/pull/75378, https://github.com/vllm-project/vllm/pull/63161
- Pull requests del fork de FlashInfer: https://github.com/local-inference-lab/flashinfer/pull/591, https://github.com/local-inference-lab/flashinfer/pull/592, https://github.com/local-inference-lab/flashinfer/pull/593
