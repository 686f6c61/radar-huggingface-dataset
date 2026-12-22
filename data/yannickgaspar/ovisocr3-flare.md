# YannickGaspar/OvisOCR3-FLARE

## Resumen

OvisOCR3-FLARE es un checkpoint de visión-lenguaje especializado en OCR y parseo de documentos (extracción de texto y tablas en Markdown a partir de imágenes de páginas completas). Es una exportación comunitaria del modelo base ATH-MaaS/OvisOCR3, publicada por YannickGaspar, adaptada específicamente para ejecutarse en una única GPU NVIDIA GB10 (arquitectura Blackwell, SM121) de un DGX Spark.

El modelo combina un codificador de visión de 12 capas con un decodificador híbrido de 24 capas, con pesos y caché KV en BF16 sin cuantización adicional. Su ventana de contexto es de 32.768 tokens, compartida entre las imágenes de entrada, las instrucciones y la salida generada, lo que permite procesar páginas documentales completas en una sola petición.

Su relevancia radica en que ofrece una vía de despliegue local y de baja huella (núcleo de 1,73 GB, límite de memoria de 12 GiB, 4 peticiones concurrentes) mediante el runtime HyperFlare, con verificación criptográfica de pesos y grafos de ejecución capturados, orientada a entornos de inferencia en hardware Blackwell de consumo o estación de trabajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language: codificador de visión de 12 capas + decodificador híbrido de 24 capas (tag `qwen3_5`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens (imagen + instrucciones + salida) |
| Tipos de cuantizacion | BF16 (pesos y caché KV); sin cuantización adicional |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Núcleo HyperFlare (31 payloads firmados, 35 grafos capturados); repositorio de 1,7 GB |
| Precision | BF16 |
| Revision del checkpoint | `5836ee09721235682afe7229595b688e7ba750bb` |
| Despliegue probado | `gb10-tp1` en un único DGX Spark |
| Configuracion de servicio | 4 slots de petición, 4 slots de imagen, chunks de prefill de 2.048 tokens, límite de memoria 12 GiB |
| Modelo base | ATH-MaaS/OvisOCR3 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de visión-lenguaje con un codificador visual de 12 capas que procesa la imagen de la página y un decodificador híbrido de 24 capas que genera la salida en Markdown. El tag `qwen3_5` sugiere una base de la familia Qwen 3.5, aunque la model card no detalla la composición exacta de capas (atención completa frente a mecanismos lineales o recurrentes) ni los datos de entrenamiento.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o supervisión adicional. La model card indica explícitamente que el checkpoint no incluye cuantización ni fine-tuning adicional respecto al modelo base: es una conversión y exportación de precisión BF16 preparada para el runtime HyperFlare. La innovación técnica destacable es el formato de despliegue HyperFlare, con grafos de ejecución capturados (35 grafos verificados con patrones de relleno `0xa5` y `0x5a`), pesos firmados y verificación criptográfica de la identidad del publicador.

## Capacidades

- Extracción de texto de documentos completos a partir de imágenes, con salida en Markdown.
- Parseo y reconstrucción de tablas en formato Markdown.
- Procesamiento de páginas documentales completas gracias a los 32.768 tokens de contexto compartido entre imagen, instrucción y salida.
- Interfaz OpenAI-compatible (`/v1/chat/completions`) con entrada multimodal `image_url` en base64.
- Servicio concurrente con hasta 4 peticiones activas y 4 slots de imagen.
- Temperatura recomendada de 0.01 para salida determinista en tareas de extracción.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Digitalización de archivo administrativo: el modelo convierte escaneos de páginas completas en Markdown estructurado, aprovechando el contexto de 32.768 tokens para procesar documentos densos en una sola petición sin fragmentar la página.
- Extracción de tablas financieras: la salida Markdown permite reconstruir tablas de balances, facturas o informes directamente en un formato consumible por pipelines de datos, con temperatura 0.01 para minimizar variabilidad.
- Alimentación de bases de conocimiento RAG: el Markdown generado se indexa en un sistema de recuperación documental, sustituyendo pipelines OCR tradicionales con reconstrucción de estructura más fiel.
- Procesamiento local en DGX Spark: despliegue en una única GPU GB10 con límite de 12 GiB y 4 peticiones concurrentes, adecuado para entornos con requisitos de soberanía de datos donde no se puede enviar documentación a servicios en la nube.
- Integración en flujos de back-office mediante API OpenAI-compatible: un cliente HTTP con `requests` envía la imagen en base64 y recibe el Markdown, lo que facilita la integración con orquestadores existentes.
- Verificación de integridad en entornos regulados: el núcleo firmado con huella SHA-256 del publicador (`0d0628998ef32bdd5c17c7b78a18ce858ac8cf76826c8e66239139b18d5303af`) y la verificación `--verify-weights` permiten auditar el código GPU ejecutado antes de confiar en él.
- Procesamiento por lotes de formularios y contratos: con 4 slots de petición y chunks de prefill de 2.048 tokens, el servicio puede atender colas de documentos de forma sostenida en un único nodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta métricas de verificación de despliegue: 35/35 grafos superados en `qualify.disposable_replay` con rellenos de scratch `0xa5` y `0x5a`, y 35 páginas distintas servidas con `flare run --verify-weights` a concurrencia cuatro, todas con `finish_reason` igual a `stop`. El autor aclara que estos conteos describen únicamente la finalización de peticiones, no la calidad de la extracción.

## Requisitos de hardware

- GPU: una única NVIDIA GB10 (SM121, Blackwell) en un DGX Spark; despliegue `gb10-tp1`.
- Memoria: límite de servicio probado de 12 GiB; núcleo de 1,73 GB.
- Precisión: BF16 en pesos y caché KV, sin cuantización adicional; no se documentan variantes GGUF, INT8 o INT4.
- Concurrencia: 4 peticiones activas y 4 slots de imagen, con chunks de prefill de 2.048 tokens.
- Runtime: HyperFlare `21b6e4b6` y FlashInfer `84fa0d61` (build de Local Inference Lab).
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; el único servidor descrito es `flare run` con API OpenAI-compatible en el puerto 8000.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| OvisOCR3-FLARE (GB10) | no disponible | 32.768 | BF16 | Apache 2.0 | GB10 / SM121 (DGX Spark) |
| OvisOCR3-FLARE (SM120, Local Inference Lab) | no disponible | no disponible | BF16 | Apache 2.0 | SM120 |
| ATH-MaaS/OvisOCR3 (base) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información disponible es la build SM120 publicada por Local Inference Lab, que comparte modelo base y licencia pero difiere en la arquitectura GPU objetivo. No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparados para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El núcleo incluye código GPU ejecutable: la model card recomienda revisar el perfil del publicador y la guía de firma de Flare antes de confiar en él.
- La verificación de 35 páginas solo mide finalización de peticiones (`finish_reason: stop`), no exactitud de la extracción; no hay evaluación de calidad OCR publicada.
- El contexto de 32.768 tokens es compartido entre imagen, instrucción y salida, por lo que páginas muy densas o salidas largas pueden agotar la ventana.
- No se documentan idiomas soportados ni sesgos conocidos.
- El despliegue está atado a hardware Blackwell (GB10/SM121) y al runtime HyperFlare; no hay rutas de despliegue alternativas documentadas.
- La licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base ATH-MaaS/OvisOCR3 no se detalla en la información disponible y conviene verificarla.
- El modelo es una exportación comunitaria sin fine-tuning adicional; su comportamiento depende íntegramente del checkpoint base.
- Repositorio con 14 descargas y 0 likes: ecosistema de validación muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YannickGaspar/OvisOCR3-FLARE
- Modelo base ATH-MaaS/OvisOCR3: https://huggingface.co/ATH-MaaS/OvisOCR3/tree/5836ee09721235682afe7229595b688e7ba750bb
- Build SM120 de Local Inference Lab: https://huggingface.co/local-inference-lab/OvisOCR3-FLARE
- Prompt de referencia de Local Inference Lab: https://huggingface.co/local-inference-lab/OvisOCR3-FLARE/blob/e70b828841421c88c6b5043f38b435e2530689f8/README.md
- Perfil del publicador: https://huggingface.co/YannickGaspar/OvisOCR3-FLARE/blob/main/publisher.json
- HyperFlare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference/commit/21b6e4b6e5e1defe5209631c7ce0748d4df79a97
- Guía de firma de Flare: https://github.com/NVIDIA/hyperflare-inference/blob/21b6e4b6e5e1defe5209631c7ce0748d4df79a97/docs/signing.md
- FlashInfer (fork de Local Inference Lab): https://github.com/local-inference-lab/flashinfer/commit/84fa0d615efcf8432e3884a4983c3f2909bc15b6
- Receta HyperFlare (PR 595): https://github.com/local-inference-lab/hyperflare-recipes/pull/595
- Notas de test y servicio GB10 (PR 600): https://github.com/local-inference-lab/hyperflare-recipes/pull/600
- Receta fuente (commit 0cbec307): https://github.com/local-inference-lab/hyperflare-recipes/tree/0cbec3072ccfbe772b5fc9d91ccdc629dc8f29e7
- Organización voipmonitor: https://github.com/voipmonitor
