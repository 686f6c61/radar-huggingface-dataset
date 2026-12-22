# YannickGaspar/dots.mocr-FLARE

## Resumen

dots.mocr-FLARE es un build comunitario del modelo vision-language dots.mocr, publicado por YannickGaspar y optimizado específicamente para una GPU NVIDIA GB10 (arquitectura Blackwell, SM121) en un DGX Spark. El modelo original lo desarrolla dots-studio y está orientado al parseo de documentos: extrae el layout de una página (categorías de elementos y bounding boxes), el texto asociado, tablas en HTML y fórmulas en LaTeX.

El build mantiene los pesos en BF16 sin cuantización adicional ni fine-tuning, y emplea el runtime HyperFlare con un decodificador capa por capa, con 35 payloads firmados y 34 grafos capturados. La ventana de contexto es de 16.384 tokens incluyendo imagen, instrucciones y salida, con 4 slots de petición y 4 slots de imagen. Su relevancia radica en que permite servir un modelo OCR/parsing multimodal de forma local en hardware de escritorio Blackwell, con API compatible con OpenAI y verificación criptográfica de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (image-text-to-text); decodificador capa por capa en HyperFlare |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (imagen + instrucciones + salida) |
| Tipos de cuantizacion | BF16 (pesos y KV cache), sin cuantización adicional |
| Idiomas soportados | Multilingüe según la model card; lista concreta no disponible |
| Licencia | MIT (con acuerdo de licencia adicional de dots.mocr y avisos upstream de Xingyin Information Technology) |
| Formato de pesos | Core FLARE firmado (6,10 GB, rama `gb10`); metadatos y perfil de verificación en la rama principal |

## Arquitectura y entrenamiento

El modelo base es dots-studio/dots.mocr (revisión `6f8b484f2b2ab8f8fb7817ca41b38958776ca9aa`), un vision-language model de tipo image-text-to-text especializado en parsing de documentos. Este repositorio no es un reentrenamiento: es una exportación comunitaria a formato FLARE para un único GB10, con pesos BF16 sin modificar. El runtime HyperFlare ejecuta el decodificador capa por capa y captura 34 grafos de ejecución; la preparación incluye 4 slots de petición, 4 slots de imagen y chunks de prefill de 2.048 tokens.

La receta HyperFlare la aportó voipmonitor al repositorio local-inference-lab/hyperflare-recipes. La única diferencia respecto a la receta fuente es el valor por defecto de temperatura de muestreo: `0.01` en este build frente a `0.1` en la receta original. Los pesos son idénticos. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Extracción de layout de documentos: categoría de cada elemento y bounding box.
- Reconocimiento de texto dentro de cada región detectada.
- Conversión de tablas a HTML.
- Conversión de fórmulas matemáticas a LaTeX.
- Salida del texto restante en Markdown.
- Procesamiento de imágenes de página (PNG) junto con instrucciones en lenguaje natural.
- Capacidad multilingüe declarada en la model card (idiomas concretos no disponibles).
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`) con entrada de imagen en base64.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explícito.

## Casos de uso

- Digitalización de archivo histórico: procesar páginas escaneadas para obtener texto en Markdown, tablas en HTML y fórmulas en LaTeX, con bounding boxes que permiten reconstruir la posición original de cada elemento.
- Extracción de tablas de informes financieros: el modelo devuelve las tablas como HTML estructurado, lo que facilita su conversión posterior a CSV o bases de datos relacionales.
- Procesamiento de literatura científica: las fórmulas se emiten en LaTeX, lo que permite reutilizarlas directamente en documentos técnicos o en pipelines de publicación.
- Pipeline de RAG sobre PDFs: el parseo con layout y bounding boxes mejora la segmentación de chunks y permite citar la región exacta de la página de la que procede cada fragmento.
- Digitalización de formularios y facturas: la detección de categorías de layout ayuda a separar cabeceras, campos y texto libre antes de aplicar extracción estructurada.
- Despliegue local en DGX Spark: al servirse en un único GB10 con 16 GiB de límite de memoria y 4 peticiones concurrentes, es adecuado para entornos con requisitos de confidencialidad donde los documentos no pueden salir a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de verificación del build: `qualify.disposable_replay` superó 34/34 grafos con rellenos de scratch `0xa5` y `0x5a`, y el export BF16 sirvió 35 páginas distintas con `flare run --verify-weights` a concurrencia cuatro, finalizando las 35 respuestas con `stop`.

## Requisitos de hardware

- GPU: una NVIDIA GB10 (Blackwell, SM121) en un DGX Spark; despliegue `gb10-tp1`.
- VRAM estimada: el core ocupa 6,10 GB; la configuración probada fija un límite de memoria de 16 GiB.
- Concurrencia probada: 4 peticiones activas y 4 slots de imagen.
- No está pensado para GPUs consumer convencionales (RTX 4090, etc.): el build está compilado y firmado para SM121.
- Despliegue: runtime HyperFlare (`flare run`), probado con HyperFlare `21b6e4b6` y FlashInfer `84fa0d61`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YannickGaspar/dots.mocr-FLARE | no disponible | 16.384 | BF16 | MIT | Hugging Face, rama `gb10` |
| local-inference-lab/dots.mocr-FLARE | no disponible | no disponible | no disponible | no disponible | Hugging Face (build SM120) |
| dots-studio/dots.mocr | no disponible | no disponible | no disponible | MIT según model card | Hugging Face (modelo base) |

No se dispone de datos de rendimiento comparado entre estos tres builds ni frente a otros modelos OCR/parsing.

## Limitaciones y advertencias

- El core incluye código GPU ejecutable: la propia model card recomienda revisar `publisher.json` y la guía de firma de Flare antes de confiar en él. La huella SHA-256 de la clave pública es `0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`.
- Es un build específico para GB10/SM121; no es portable a otras GPUs sin recompilación.
- El límite de 16.384 tokens cubre imagen, instrucciones y salida, lo que restringe el tamaño de página o la longitud de salida en documentos densos.
- La licencia MIT del modelo base convive con un acuerdo de licencia adicional de dots.mocr y avisos upstream de Xingyin Information Technology; conviene revisar ambos para uso comercial.
- Riesgo de alucinación en texto, tablas y fórmulas no disponible como métrica publicada; no hay evaluación de fidelidad documentada.
- No hay información sobre sesgos, idiomas concretos soportados ni comportamiento fuera del dominio de documentos.
- La temperatura por defecto (`0.01`) difiere de la receta fuente (`0.1`); si se replica el ejemplo de Local Inference Lab hay que fijarla explícitamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/YannickGaspar/dots.mocr-FLARE
- Modelo base: https://huggingface.co/dots-studio/dots.mocr/tree/6f8b484f2b2ab8f8fb7817ca41b38958776ca9aa
- Build SM120 de Local Inference Lab: https://huggingface.co/local-inference-lab/dots.mocr-FLARE
- Perfil del publicador: https://huggingface.co/YannickGaspar/dots.mocr-FLARE/blob/main/publisher.json
- Receta HyperFlare (PR 593): https://github.com/local-inference-lab/hyperflare-recipes/pull/593
- Notas de test y serving en GB10 (PR 603): https://github.com/local-inference-lab/hyperflare-recipes/pull/603
- Receta fuente en `0da4325b`: https://github.com/local-inference-lab/hyperflare-recipes/tree/0da4325b350756e01972d7cd1cf0fbd34ac63e43
- HyperFlare Inference: https://github.com/NVIDIA/hyperflare-inference/commit/21b6e4b6e5e1defe5209631c7ce0748d4df79a97
- Guía de firma de Flare: https://github.com/NVIDIA/hyperflare-inference/blob/21b6e4b6e5e1defe5209631c7ce0748d4df79a97/docs/signing.md
- FlashInfer (fork de Local Inference Lab): https://github.com/local-inference-lab/flashinfer/commit/84fa0d615efcf8432e3884a4983c3f2909bc15b6
- Prompt de ejemplo de Local Inference Lab: https://huggingface.co/local-inference-lab/dots.mocr-FLARE/blob/39ccd026a970e5ac3dbcd1eb9cd6fffd47c0d86a/README.md
