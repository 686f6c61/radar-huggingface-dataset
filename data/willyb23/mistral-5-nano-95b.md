# willyb23/Mistral-5-Nano-95B

## Resumen
Mistral-5-Nano-95B es una receta de despliegue en vLLM publicada por el usuario willyb23 para servir el modelo Mistral 5 Nano (95B-A7B Preview, publicado por Mistral bajo el repositorio NemoChonk Nano) en GPUs Blackwell de estación de trabajo `sm_120`. No contiene pesos propios: incluye un Dockerfile sobre la nightly oficial de vLLM, parches a vLLM y a un fork de FlashInfer, un archivo `config.yaml` y scripts de pruebas de velocidad y precisión.

El problema que resuelve es el rendimiento en una sola GPU para un único request: según las mediciones del autor, pasa de 107-109 tok/s a 208-210 tok/s en una RTX PRO 6000 Workstation limitada a 400 W, y de 93-94 a 180-183 tok/s en la versión Max-Q. También reduce la latencia entre pasos de agentes de código (de 0,32 s a 0,12 s con un agente).

Es relevante ahora porque combina técnicas concretas de inferencia optimizada (kernels b12x para capas MXFP8, expertos en 4 bits con activaciones de 8 bits, decodificación especulativa con dos borradores, copia NVFP4 de la capa de salida solo para el drafter) con una ventana de contexto de 262.144 tokens y soporte de imágenes, tool calls y streaming. El modelo base es un Mixture of Experts de 95.000 millones de parámetros totales y 7.000 millones activos (95B-A7B), según su nombre de repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con proyecciones de atención lineal; modelo base Mistral 5 Nano 95B-A7B Preview (NemoChonk Nano) |
| Parametros totales | 95B (según nombre del repositorio 95B-A7B) |
| Parametros activos | 7B (según nombre del repositorio 95B-A7B) |
| Longitud de contexto | 262.144 tokens (ventana operativa en la receta); prompts medidos de hasta 163K tokens; caché KV de 3,4 millones de tokens en una tarjeta |
| Tipos de cuantizacion | MXFP8 (capas de atención lineal, `VLLM_ML5_GDP=mxfp8`), MXFP4 y 4 bits con activaciones de 8 bits en expertos (kernels b12x), NVFP4 solo en la copia del drafter, BF16 como opción al omitir `VLLM_ML5_GDP` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del modelo base descargados desde Hugging Face (snapshot `734979ee6f2e51b194a223139ce58b00f7a6dde2`); la receta no distribuye pesos y se ejecuta mediante vLLM en Docker |

## Arquitectura y entrenamiento
La receta empaqueta el modelo Mistral 5 Nano 95B-A7B Preview, un MoE con 95B de parámetros totales y 7B activos por token, que incluye proyecciones de atención lineal. No se dispone de información detallada sobre los datos de entrenamiento (número de tokens, composición del dataset o uso de RLHF/DPO) en la información proporcionada.

Las innovaciones de la receta se centran en la inferencia sobre Blackwell `sm_120`. Se aplican kernels b12x para las capas MXFP8 y kernels de baja latencia para el router y dos capas pequeñas; los expertos se ejecutan con pesos de 4 bits y activaciones de 8 bits, tal como los sirve Mistral. La capa de salida se copia a NVFP4 únicamente para el borrador de la decodificación especulativa, mientras que la capa completa verifica cada token. Las proyecciones de atención lineal se convierten a MXFP8 en carga mediante una regla de escalas de 8 bits deducida del checkpoint (reproduce sus 40,8 millones de escalas). También se prepara el parser de respuesta una sola vez en vez de por request y se amplía `max_prefill_cudagraph_capture_tokens` para que prompts de hasta 8.192 tokens nuevos usen la vía rápida.

## Capacidades
- Generación de texto y razonamiento de nivel alto, con niveles de esfuerzo de razonamiento configurables (`medium`, `xhigh`, `minimal`, `none` gracias al parche 0012).
- Entrada de imagen y texto (pipeline `image-text-to-text`).
- Tool calling y llamadas a funciones compatibles con agentes de código.
- Streaming de respuestas y salida con esquema JSON.
- Contexto largo de 262.144 tokens, verificado con prompts de hasta 163K tokens.
- Decodificación especulativa con configuración de borradores ajustable (dos borradores como opción óptima en bucles de agentes).
- Despliegue tensor-parallel en dos tarjetas como un único motor (hasta 233 tok/s por agente y 518 tok/s con seis agentes).

## Casos de uso
- Agente de código sobre repositorios grandes: con un repositorio de 38K tokens en contexto, tool calls y esfuerzo de razonamiento máximo, la receta reduce la espera entre pasos a 0,12 s con un agente y 0,16 s con seis, lo que permite bucles Eden de edición y ejecución sin penalización perceptible.
- Atención al cliente multi-turno: la ventana de 262.144 tokens y el formato JSON permiten mantener historiales largos y respuestas estructuradas en integraciones con CRM.
- Procesamiento de documentos largos con imágenes: el pipeline image-text-to-text y los prompts de 163K tokens facilitan la extracción y suma de información de informes, contratos o documentos escaneados.
- Validación de salidas con motor de razonamiento: GSM8K en 97,12% y MMLU-Pro en 85,03% permiten usar el modelo para preguntas de cálculo y evaluación en pipelines de QA.
- Generación de código en producción: el soporte de tool calls, JSON schema y streaming encaja con servidores de asistencia de programación locales sobre una sola GPU.
- Evaluación de prompts largos de forma rápida: el rendimiento de lectura de un prompt nuevo es de 16.800 tok/s (18.800-19.200 tok/s a 500 W), útil para análisis masivos de texto.
- Servicio local con alta concurrencia: el modo de 32 requests sumó 782 tok/s (8 requests) y 1.613 tok/s (32 requests) en la Workstation a 500 W, apto para equipos pequeños o despliegues on-premise.

## Benchmarks y rendimiento

| Prueba | Antes (vLLM base, 3 borradores, Humming) | Receta |
|---|---|---|
| GSM8K (1.319) | 97,27 / 97,12% | 97,12% |
| MMLU-Pro (3.000) | 85,00 / 84,70% | 85,03% |
| Prompts largos hasta 163K, aritmética y programas (188) | 179 correctos | 177 correctos |
| Workstation Edition (400 W), 1 request | 107-109 tok/s | 208-210 tok/s |
| Max-Q (300 W), 1 request | 93-94 tok/s | 180-183 tok/s |
| Max-Q, 8 requests total | 427-471 tok/s | 659-666 tok/s |
| Max-Q, 32 requests total | 906-935 tok/s | 1.278-1.287 tok/s |
| Dos tarjetas como un motor, 1 request | — | 231-242 tok/s |

| Espera en bucle de agentes (Workstation Edition) | Primera versión | Actual |
|---|---|---|
| Espera por paso, 1 agente | 0,32 s | 0,12 s |
| Espera por paso, 6 agentes | 0,52 s | 0,16 s |
| Salida de 1 agente, esperas incluidas | 170 tok/s | 204 tok/s |
| Salida de 6 agentes, esperas incluidas | 372 tok/s | 414 tok/s |

| Configuración | Workstation 400 W | Workstation 500 W | Dos tarjetas (400 W + 300 W) |
|---|---|---|---|
| 1 agente, esperas incluidas | 204 tok/s | 204-205 tok/s | 233 tok/s |
| 6 agentes, esperas incluidas | 414 tok/s | 440-450 tok/s | 518 tok/s |
| Lectura de un prompt nuevo de 10K | 16.800 tok/s | 18.800-19.200 tok/s | 18.900 tok/s |
| 8 / 32 requests de 2K tokens, total | — | 782 / 1.613 tok/s | — |

| Paso de optimización | 1 request, tok/s |
|---|---|
| Antes | 108 |
| Kernel b12x para capas MXFP8 | 130 |
| Copia NVFP4 de la capa de salida para drafter | 161 |
| Dos borradores en vez de tres | 163 |
| Kernel de baja latencia para router y dos capas | 178 |
| Expertos b12x, 4 bits con activaciones de 8 bits | 185 |
| Proyecciones de atención lineal en MXFP8 | 209 |

## Requisitos de hardware
- GPU objetivo: tarjetas Blackwell de estación de trabajo `sm_120`, en concreto RTX PRO 6000 Workstation Edition (600 W) y RTX PRO 6000 Max-Q (325 W).
- Un solo modelo requirió una RTX PRO 6000 para servir el 95B-A7B; no se indica VRAM exacta en la documentación.
- Configuración de dos tarjetas: tensor-parallel de 2 con `VLLM_ALLREDUCE_USE_FLASHINFER_PCIE_IPC=1`, `--ipc host` y `--shm-size 32g`; alcanza 231-242 tok/s con un request.
- La caché KV admite 3,4 millones de tokens en una tarjeta.
- Despliegue: vLLM ejecutado desde Docker sobre nightly fijada por digest; la receta incluye Dockerfile, config.yaml y parches; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: 0,12 s de espera por paso con un agente sobre un repositorio de 38K tokens; 16.800 tok/s de lectura de prompt nuevo (a 400 W); 782 y 1.613 tok/s con 8 y 32 requests de 2K tokens.
- Las mediciones se realizaron el 2026-12-18 con las tarjetas del autor; en la tarjeta Workstation se limitó a 400 W de sus 600 W.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral 5 Nano 95B-A7B (base, vLLM estándar) | 95B totales / 7B activos | 262.144 tokens | 107-109 tok/s (1 request, Workstation 400 W) | Apache 2.0 | Pesos en Hugging Face |
| Receta Mistral-5-Nano-95B (este repositorio) | mismo modelo base | 262.144 tokens | 208-210 tok/s (1 request); GSM8K 97,12%; MMLU-Pro 85,03% | Apache 2.0 | Dockerfile, parches y config en Hugging Face |
| Primera versión de la receta del autor | mismo modelo base | no disponible | 170 tok/s (1 agente, esperas incluidas); 0,32 s por paso | Apache 2.0 | Referida en la model card |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Solo se ha validado en GPUs Blackwell `sm_120`; los kernels b12x y los parches son específicos de esa arquitectura.
- El parche `0010` modifica la aritmética del modelo respecto a los pesos publicados por Mistral al convertir las proyecciones de atención lineal a MXFP8; las pruebas muestran pérdida mínima (177 correctos frente a 179 en la prueba de prompts largos), pero es un cambio de precisión en el camino de cálculo. Se puede omitir `VLLM_ML5_GDP` para mantener esas capas en BF16.
- Los resultados de velocidad y precisión son autoinformados por el autor (willyb23), con solo 30 descargas y 2 likes en el momento de la consulta; no hay validación independiente.
- La receta depende de una versión nightly de vLLM fijada por digest y de un fork de FlashInfer, lo que implica riesgo de deriva con actualizaciones.
- No se dispone de información sobre sesgos, idiomas soportados ni datos de entrenamiento.
- Uso de dos tarjetas requiere PCIe IPC y ajustes específicos de vLLM; puede fallar en configuraciones sin soporte de IPC.
- Riesgo de alucinación inherente a modelos de lenguaje: no hay datos de evaluación de seguridad ni de alineación en la información disponible.

## Enlaces
- Hugging Face del repositorio: https://huggingface.co/willyb23/Mistral-5-Nano-95B
- Modelo base Mistral 5 Nano 95B-A7B Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- PR de vLLM 75326: https://github.com/vllm-project/vllm/pull/75326
- PR de vLLM 75384: https://github.com/vllm-project/vllm/pull/75384
- PR de vLLM 75378: https://github.com/vllm-project/vllm/pull/75378
- PR de vLLM 63161: https://github.com/vllm-project/vllm/pull/63161
- PR de FlashInfer fork 591: https://github.com/local-inference-lab/flashinfer/pull/591
- PR de FlashInfer fork 592: https://github.com/local-inference-lab/flashinfer/pull/592
- PR de FlashInfer fork 593: https://github.com/local-inference-lab/flashinfer/pull/593
