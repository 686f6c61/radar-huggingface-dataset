# YannickGaspar/PaddleOCR-VL-1.8-FLARE

## Resumen

PaddleOCR-VL-1.8-FLARE es una exportación comunitaria del modelo PaddleOCR-VL-1.8 de PaddlePaddle, empaquetada en formato HyperFlare para su despliegue en una única GPU NVIDIA GB10 (arquitectura Blackwell, SM121), como la integrada en el DGX Spark. El modelo original es un vision-language especializado en OCR y parsing de documentos: transcribe texto de imágenes y también reconoce tablas y fórmulas mediante prompts específicos. Esta build mantiene los pesos en BF16 sin cuantización adicional ni fine-tuning, y añade un núcleo compilado con grafos capturados y payloads firmados.

La relevancia de esta exportación es de despliegue: permite ejecutar un modelo de visión y lenguaje para OCR en hardware de escritorio con 12 GiB de límite de memoria y hasta cuatro peticiones concurrentes, con una ventana de 8.192 tokens que incluye imagen, instrucciones y salida. El publicador de esta build es YannickGaspar, con receta HyperFlare aportada por voipmonitor y una build SM120 publicada por Local Inference Lab. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (modelo base PaddleOCR-VL-1.8); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (imagen, instrucciones y salida incluidos) |
| Tipos de cuantizacion | BF16 (pesos y KV cache), sin cuantizacion adicional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Núcleo HyperFlare firmado (25 payloads, 55 grafos capturados); tamaño del repo 1,8 GB |

## Arquitectura y entrenamiento

El modelo subyacente es PaddleOCR-VL-1.8, un modelo de visión y lenguaje orientado a OCR y parsing de documentos. Esta exportación no modifica los pesos: se limita a un checkpoint en BF16 (revisión `7ce6ff8e4aac449e61f6086641912161b09216ae`) con KV cache también en BF16 y sin fine-tuning ni cuantización adicional. El núcleo HyperFlare ocupa 1,83 GB e incluye 25 payloads firmados y 55 grafos capturados para ejecución en GB10.

La build incorpora optimizaciones de inferencia específicas: visión RGB por lotes, prefill empaquetado de imágenes en bloques de 2.048 tokens, posiciones 3D Bracketed y decodificación especulativa desactivada. La configuración reserva 32 slots de petición (para acomodar los grafos de visión de 32 filas) y 4 slots de imagen; el servicio se probó con 4 peticiones activas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transcripción de texto en imágenes mediante el prompt directo `OCR:`, sin detector de layout externo.
- Reconocimiento de tablas mediante el prompt `Table Recognition:` sobre un recorte de la tabla.
- Reconocimiento de fórmulas mediante el prompt `Formula Recognition:` sobre un recorte de la fórmula.
- Procesamiento de imágenes RGB por lotes con prefill empaquetado.
- Interfaz compatible con la API de chat de OpenAI (`/v1/chat/completions`) con entrada multimodal imagen más texto.
- Ventana de 8.192 tokens compartida entre imagen, instrucciones y salida.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, audio ni modo de razonamiento explícito.

## Casos de uso

- Digitalización masiva de documentos escaneados: el modelo transcribe páginas completas con el prompt `OCR:` y un límite de 12 GiB de memoria, adecuado para procesar lotes de facturas, contratos o formularios en un DGX Spark sin GPU de centro de datos.
- Extracción de tablas de informes financieros: con `Table Recognition:` sobre recortes de tabla, se obtiene la estructura tabular para alimentar pipelines de ETL o bases de datos.
- Conversión de artículos científicos a texto estructurado: combinando `OCR:` para el cuerpo y `Formula Recognition:` para las ecuaciones, se digitalizan papers con fórmulas matemáticas.
- Servicio de OCR interno con API compatible con OpenAI: el endpoint `/v1/chat/completions` permite integrar el modelo en aplicaciones existentes que ya hablan el protocolo de chat, con temperatura baja (0,01 en el ejemplo) para salidas deterministas.
- Procesamiento concurrente de páginas en un servidor de oficina: la configuración probada con 4 peticiones activas y 32 slots de petición permite atender varios documentos simultáneamente en hardware de escritorio.
- Archivado y búsqueda de documentos históricos: la transcripción a texto habilita indexación y búsqueda full-text sobre fondos escaneados, ejecutándose en local sin enviar documentos a servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los únicos datos de rendimiento aportados son de verificación funcional: `qualify.disposable_replay` superó 55/55 grafos con rellenos de scratch `0xa5` y `0x5a`; la exportación BF16 sirvió 35 páginas distintas con `flare run --verify-weights` a concurrencia cuatro, de las cuales 34 terminaron con `stop` y una alcanzó el límite de 8.192 tokens (1.253 tokens de entrada y 6.939 generados).

## Requisitos de hardware

- GPU objetivo: una única NVIDIA GB10 (Blackwell, SM121), como la del DGX Spark; despliegue `gb10-tp1`.
- Memoria: límite de servicio probado de 12 GiB; núcleo de 1,83 GB más pesos BF16 y KV cache.
- Consumer GPU: no se documenta compatibilidad con GPUs de consumo (RTX 4090, etc.); la build está compilada para SM121 y existe una build SM120 separada publicada por Local Inference Lab.
- Despliegue: runtime HyperFlare (`flare run`), con soporte obligatorio de posiciones 3D Bracketed, visión RGB por lotes y prefill empaquetado; build probada con HyperFlare `21b6e4b6` más los PR #1297 y #1298 y FlashInfer #643.
- Concurrencia: 4 peticiones activas probadas, 32 slots de petición reservados, 4 slots de imagen, bloques de prefill de 2.048 tokens.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PaddleOCR-VL-1.8-FLARE (esta build) | no disponible | 8.192 tokens | Apache 2.0 | Hugging Face, build GB10/SM121 |
| PaddleOCR-VL-1.8 (modelo base) | no disponible | no disponible | Apache 2.0 | Hugging Face (PaddlePaddle) |
| PaddleOCR-VL-1.8-FLARE SM120 (Local Inference Lab) | no disponible | no disponible | Apache 2.0 | Hugging Face, build SM120 |

No se dispone de datos de benchmarks ni de especificaciones detalladas del modelo base en la información proporcionada para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- El núcleo incluye código GPU ejecutable y payloads firmados; el autor recomienda revisar el perfil del publicador (`publisher.json`) y la guía de firma de Flare antes de confiar en él. Huella SHA-256 de la clave pública: `0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`.
- La build está compilada específicamente para GB10/SM121; no es portable a otras GPUs sin la build correspondiente.
- La decodificación especulativa está desactivada en esta configuración.
- El contexto de 8.192 tokens es compartido entre imagen, instrucciones y salida; una página densa puede agotarlo (se observó un caso con 6.939 tokens generados que alcanzó el límite).
- El OCR directo no usa detector de layout externo; tablas y fórmulas requieren recortes y prompts específicos.
- No hay información sobre sesgos, idiomas soportados ni tasas de alucinación.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes HyperFlare tienen sus propias atribuciones (NVIDIA y contribuidores de Flare).
- El repositorio tiene 14 descargas y 0 likes: es una exportación comunitaria reciente, sin validación amplia de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/YannickGaspar/PaddleOCR-VL-1.8-FLARE
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8/tree/7ce6ff8e4aac449e61f6086641912161b09216ae
- Build SM120 de Local Inference Lab: https://huggingface.co/local-inference-lab/PaddleOCR-VL-1.8-FLARE
- Perfil del publicador: https://huggingface.co/YannickGaspar/PaddleOCR-VL-1.8-FLARE/blob/main/publisher.json
- Receta HyperFlare (PR #592): https://github.com/local-inference-lab/hyperflare-recipes/pull/592
- Notas de test y servicio GB10 (PR #602): https://github.com/local-inference-lab/hyperflare-recipes/pull/602
- Receta en el commit ab971e72: https://github.com/local-inference-lab/hyperflare-recipes/tree/ab971e721afe4538a0c509c51cdc4b1dd06838b4
- HyperFlare inference: https://github.com/NVIDIA/hyperflare-inference
- Guía de firma de Flare: https://github.com/NVIDIA/hyperflare-inference/blob/21b6e4b6e5e1defe5209631c7ce0748d4df79a97/docs/signing.md
- FlashInfer (PR #643): https://github.com/local-inference-lab/flashinfer/pull/643
- Perfil de voipmonitor: https://github.com/voipmonitor
