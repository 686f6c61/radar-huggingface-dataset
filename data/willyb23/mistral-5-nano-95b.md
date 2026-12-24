# willyb23/Mistral-5-Nano-95B

## Resumen

Mistral-5-Nano-95B es una receta de despliegue para vLLM, publicada por el usuario willyb23, orientada al modelo Mistral 5 Nano 95B-A7B Preview de Mistral AI (publicado bajo el repositorio NemoChonk Nano). No contiene pesos duplicados: el repositorio aporta un Dockerfile, parches de vLLM y de un fork de FlashInfer, y pruebas de validación para ejecutar el modelo base en tarjetas Blackwell de estación de trabajo (`sm_120`), en concreto RTX PRO 6000 Workstation Edition y RTX PRO 6000 Max-Q.

El problema que resuelve es el bajo rendimiento de la configuración base de vLLM para este checkpoint en GPUs Blackwell de consumo profesional: según las mediciones del autor, la receta casi duplica el throughput de una petición de código, pasando de 107–109 tok/s a 208–210 tok/s en la Workstation Edition, y de 93–94 tok/s a 180–183 tok/s en la Max-Q, con una ligera mejora en cargas concurrentes (de 427–471 a 659–666 tok/s con 8 peticiones y de 906–935 a 1.278–1.287 tok/s con 32). Las mejoras se consiguen con kernel b12x para capas MXFP8, expertos en 4 bits con activaciones de 8 bits, una copia NVFP4 de la capa de salida solo para decodificación especulativa, dos borradores en lugar de tres y proyecciones de atención lineal convertidas a MXFP8 en carga.

Es relevante ahora porque permite servir un modelo MoE de ~95B parámetros con ~7B activos, ventana de 262.144 tokens y entrada de imágenes en una única GPU de estación de trabajo, con soporte de tool calling, JSON schema, streaming y niveles de razonamiento configurables. Es una contribución de la comunidad sin publicar como paquete oficial y con 0 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixto de Expertos (MoE), con capas de atención lineal y niveles de razonamiento configurables; detalles internos no disponibles |
| Parametros totales | 95B (según el nombre del modelo) |
| Parametros activos | 7B (según el nombre del modelo) |
| Longitud de contexto | 262.144 tokens (KV cache de 3,4 millones de tokens en una tarjeta) |
| Tipos de cuantizacion | MXFP8 (capas lineales y proyecciones de atención lineal), expertos en 4 bits con activaciones de 8 bits (b12x), copia NVFP4 de la capa de salida solo para borrado especulativo; BF16 por defecto si se omite `VLLM_ML5_GDP` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No aplica al repositorio (no contiene pesos); el modelo base se descarga desde `mistralai/NemoChonk-Nano-95B-A7B-Preview` en formato de pesos Mistral |
| Libreria / motor | vLLM (imagen Docker sobre vLLM nightly fijada por digest) |
| Modalidad | image-text-to-text (entrada de imagen y texto) |
| GPU objetivo | NVIDIA Blackwell `sm_120`; RTX PRO 6000 Workstation Edition y RTX PRO 6000 Max-Q |
| Decodificacion especulativa | Metodo MTP con 2 tokens especulativos y `draft_lm_head_quantization: nvfp4` |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano 95B-A7B Preview (NemoChonk Nano), un modelo Mixto de Expertos con 95B parámetros totales y 7B activos, capaz de procesar texto e imágenes y con niveles de razonamiento seleccionables (`medium`, `xhigh`, `minimal` y `none` según los parches aplicados). La model card del repositorio no detalla la composición del dataset, el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

Las innovaciones del repositorio son de inferencia, no de arquitectura del modelo. Se aplican parches sobre vLLM (pull requests 75326, 75384, 75378, 63161 y varios propios) y sobre un fork de FlashInfer (pull requests 591, 592 y 593) para introducir: kernel b12x para las capas MXFP8; una copia NVFP4 de la capa de salida usada solo para el borrado, mientras la capa completa verifica cada token; kernel de baja latencia para el router y dos capas pequeñas; expertos b12x en 4 bits con activaciones de 8 bits; y proyecciones de atención lineal en MXFP8 convertidas en la carga. Este último paso es el único que altera la aritmética del modelo respecto a lo publicado por Mistral, y reproduce los 40,8 millones de escalas de 8 bits del checkpoint. Además, el parser de respuestas se prepara una sola vez por petición y `max_prefill_cudagraph_capture_tokens` se amplía a 8.192 tokens para acelerar prefijos largos.

## Capacidades

- Generación de texto y razonamiento con niveles configurables (`medium`, `xhigh`, `minimal`, `none`).
- Comprensión de imágenes junto con texto (pipeline `image-text-to-text`).
- Razonamiento matemático y de larga distancia: las pruebas del autor cubren GSM8K, MMLU-Pro y prompts de hasta 163K tokens con aritmética y salida de programa.
- Tool calling y function calling, con `--enable-auto-tool-choice` y parser de llamadas de Mistral.
- Salida estructurada mediante JSON schema.
- Streaming de respuestas.
- Ventana de contexto de 262.144 tokens, adecuada para repositorios completos y documentos extensos.
- Decodificación especulativa mediante MTP con dos borradores, lo que reduce la latencia por token.
- Servicio concurrente con `--max-num-seqs 32` y agregación de dos tarjetas mediante tensor parallel de grado 2.

## Casos de uso

- **Agentes de programación sobre repositorios completos**: con 262.144 tokens de contexto y tool calling activado, el modelo puede recibir un repositorio de 38K tokens junto con el historial de herramientas; el autor mide 204 tok/s por agente y 414 tok/s con seis agentes simultáneos en una Workstation Edition, frente a los 170 y 372 tok/s de la primera versión.
- **Asistente de código en IDE con baja latencia**: la reducción del tiempo de espera entre pasos de agente de 0,32 s a 0,12 s con un agente y de 0,52 s a 0,16 s con seis hace viable la interactividad en edición de código sobre una GPU de escritorio.
- **Atención al cliente automatizada**: la ventana de 262K tokens permite mantener conversaciones multi-turno con historial amplio y documentos adjuntos; además admite entrada de imágenes, útil para capturas o facturas, y salida estructurada en JSON para integrarse con sistemas de ticketing.
- **Procesamiento documental multimodal con salida estructurada**: el modelo acepta imágenes y texto y puede emitir JSON con esquema fijo, adecuado para extracción de campos en facturas, formularios o informes.
- **Búsqueda y razonamiento sobre grandes volúmenes de código o normativa**: los tests del autor sobre prompts de hasta 163K tokens indican estabilidad en el manejo de entradas extensas, lo que permite incluir libros de estilo, contratos o conjuntos de archivos completos sin fragmentar.
- **Despliegue en estación de trabajo para equipos pequeños**: con dos tarjetas RTX PRO 6000 en un solo motor se obtienen 233 tok/s por agente y 518 tok/s con seis agentes; el coste es hardware de escritorio en lugar de clúster.

## Benchmarks y rendimiento

Mediciones del autor, tomadas el 2026-12-18 sobre sus propias tarjetas. "Antes" es el mismo checkpoint con la configuración base de vLLM (PR del modelo, tres borradores y expertos Humming).

| Metrica | Antes | Esta receta |
|---|---|---|
| RTX PRO 6000 Workstation Edition (400 de 600 W), una petición de código | 107–109 tok/s | 208–210 tok/s |
| RTX PRO 6000 Max-Q (300 de 325 W), una petición de código | 93–94 tok/s | 180–183 tok/s |
| Max-Q, 8 peticiones, total | 427–471 tok/s | 659–666 tok/s |
| Max-Q, 32 peticiones, total | 906–935 tok/s | 1.278–1.287 tok/s |
| Ambas tarjetas como un motor, una petición | — | 231–242 tok/s |
| GSM8K (1.319) | 97,27 / 97,12 % | 97,12 % |
| MMLU-Pro (3.000) | 85,00 / 84,70 % | 85,03 % |
| Prompts largos hasta 163K tokens, aritmética y salida de programa (188) | 179 aciertos | 177 aciertos |

Desglose del aumento de velocidad en una petición (Workstation Edition):

| Paso | Un petición, tok/s |
|---|---|
| Antes | 108 |
| Kernel b12x para capas MXFP8 (patch 0004) | 130 |
| Copia NVFP4 de la capa de salida solo para borrado (0005) | 161 |
| Dos borradores en lugar de tres | 163 |
| Kernel de baja latencia para router y dos capas pequeñas (0009) | 178 |
| Expertos b12x, 4 bits con activaciones de 8 bits (0006, patches-b12x) | 185 |
| Proyecciones de atención lineal en MXFP8 convertidas en carga (VLLM_ML5_GDP=mxfp8) | 209 |

Coste por paso del agente y consumo de potencia:

| Escenario | Workstation, 400 W | Workstation, 500 W | Dos tarjetas (400 W + 300 W) |
|---|---|---|---|
| Un agente, esperas incluidas | 204 tok/s | 204–205 tok/s | 233 tok/s |
| Seis agentes, esperas incluidas | 414 tok/s | 440–450 tok/s | 518 tok/s |
| Prefijo nuevo de 10K tokens | 16.800 tok/s | 18.800–19.200 tok/s | 18.900 tok/s |
| 8 / 32 peticiones de 2K tokens, total | — | 782 / 1.613 tok/s | — |

Con el primer borrador de la receta (Workstation Edition, 38K tokens de repositorio en contexto, nivel de razonamiento máximo): espera entre pasos de 0,32 s (un agente) y 0,52 s (seis agentes); tras las mejoras, 0,12 s y 0,16 s, con 204 y 414 tok/s respectivamente frente a 170 y 372 tok/s. Niveles de razonamiento multimodales, tool calls, JSON schema, imágenes, streaming y la ventana de 262.144 tokens funcionan según la model card. Dos borradores resultan la mejor configuración en bucles de agente: 211 tok/s para un agente en la Max-Q, frente a 208 con tres y 190 con uno.

No hay enlaces a resultados independientes ni tablas comparativas oficiales de Mistral dentro de la información proporcionada; más allá de los datos anteriores, no se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. Con 95B parámetros totales y pesos en 4–8 bits se puede estimar el rango de decenas de GB, pero la model card no lo indica; la KV cache declarada es de 3,4 millones de tokens en una sola tarjeta RTX PRO 6000, con `--gpu-memory-utilization 0.90`.
- **GPU recomendadas**: RTX PRO 6000 Workstation Edition (600 W, limitada a 400 W o 500 W en las pruebas) y RTX PRO 6000 Max-Q (325 W, limitada a 300 W). Ambas son Blackwell `sm_120`.
- **Consumer GPU**: no hay datos que indiquen que quepa en tarjetas de consumo doméstico; el hardware probado es de estación de trabajo profesional.
- **Configuraciones de despliegue**: imagen Docker propia sobre vLLM nightly con los parches; `--tensor-parallel-size 2` y `--ipc host` para dos tarjetas; `--shm-size 32g`; carga offline con `HF_HUB_OFFLINE=1`.
- **Ajustes clave de servicio**: `--tokenizer-mode mistral`, `--config-format mistral`, `--load-format mistral`, `--reasoning-parser mistral`, `--tool-call-parser mistral`, `--enable-auto-tool-choice`, `--max-model-len 262144`, `--max-num-seqs 32`, `--moe-backend b12x`, `--compilation-config '{"max_prefill_cudagraph_capture_tokens":8192}'`, `--speculative-config '{"method":"mtp","num_speculative_tokens":2,"draft_lm_head_quantization":"nvfp4"}'`.
- **Latencia y throughput medidos**: de 107–109 a 208–210 tok/s en una petición en la Workstation; de 93–94 a 180–183 tok/s en la Max-Q; hasta 1.287 tok/s agregados con 32 peticiones; prefijo nuevo de 10K tokens a 16.800–19.200 tok/s; espera entre pasos de 0,12–0,16 s en bucles de agente.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-5-Nano-95B (receta willyb23) | 95B / 7B | 262.144 tokens | 208–210 tok/s por petición en RTX PRO 6000 Workstation; GSM8K 97,12 %; MMLU-Pro 85,03 % | Apache 2.0 | Repositorio de receta con Dockerfile y parches; requiere descargar el modelo base por separado |
| Mistral NemoChonk-Nano-95B-A7B-Preview (modelo base, mistralai) | 95B / 7B | 262.144 tokens | 107–109 tok/s por petición con la configuración base de vLLM | No disponible en la información proporcionada | Hugging Face, revisión `734979ee6f2e51b194a223139ce58b00f7a6dde2` |
| Primera versión de esta receta (receta anterior del autor) | 95B / 7B | 262.144 tokens | 0,32 s de espera por paso con un agente y 170 tok/s con esperas incluidas | Apache 2.0 | Sustituida por la versión actual |
| Otros modelos MoE de ~100B con ~7B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Estado del repositorio**: se trata de una receta de inferencia sin pesos; el modelo base está marcado como Preview y puede cambiar o desaparecer. El repositorio tenía 0 descargas en el momento de la consulta.
- **Compatibilidad de hardware restringida**: los parches están orientados a Blackwell `sm_120` y a tarjetas RTX PRO 6000; no hay evidencia en la información disponible de que funcionen en otras arquitecturas.
- **Dependencia de vLLM nightly**: la imagen se construye sobre una versión nightly de vLLM fijada por digest, además de parches propios y de un fork de FlashInfer; cualquier actualización aguas arriba puede romper la receta.
- **Cambio aritmético opcional**: activar `VLLM_ML5_GDP=mxfp8` altera la aritmética del modelo respecto a lo publicado por Mistral al convertir las proyecciones de atención lineal. Las pruebas de precisión muestran caídas pequeñas (GSM8K de 97,27/97,12 % a 97,12 %; prompts largos de 179 a 177 aciertos sobre 188), pero es un cambio a valorar en producción.
- **Riesgo de alucinación y sesgos**: no hay evaluación publicada de sesgos ni de tasas de alucinación en la información proporcionada; al ser un modelo base de Mistral, se aplican las limitaciones habituales de un modelo de lenguaje, que deben mitigarse con validación de salida.
- **Idiomas**: no se especifican idiomas soportados; no se debe asumir cobertura multilingüe sin verificación previa.
- **Consumo energético y ruido térmico**: las pruebas se hicieron limitando la Workstation a 400 W y la Max-Q a 300 W; a mayor potencia las mejoras marginales son pequeñas (204–205 tok/s frente a 204 tok/s).
- **Licencia**: la receta se publica con Apache 2.0, pero la licencia del modelo base no está confirmada en la información proporcionada; verificar antes de uso comercial.

## Enlaces

- Repositorio de la receta: https://huggingface.co/willyb23/Mistral-5-Nano-95B
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Pull requests de vLLM citados: https://github.com/vllm-project/vllm/pull/75326, https://github.com/vllm-project/vllm/pull/75384, https://github.com/vllm-project/vllm/pull/75378, https://github.com/vllm-project/vllm/pull/63161
- Pull requests de FlashInfer (fork local-inference-lab): https://github.com/local-inference-lab/flashinfer/pull/591, https://github.com/local-inference-lab/flashinfer/pull/592, https://github.com/local-inference-lab/flashinfer/pull/593
