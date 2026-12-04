# Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed

## Resumen

Qwen4-35B-A3B-MTPLX-Optimized-Speed es una cuantización de 4 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada por el usuario Youssofal para su uso con MTPLX, un runtime de inferencia nativo para Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, con una ventana de contexto nativa de 1.048.576 tokens y un codificador de visión multimodal completo. Esta versión concreta pesa 7.472.230.803 parámetros en los tensores safetensors del cuerpo principal, ya que los expertos enrutados están comprimidos a 4 bits.

La propuesta del paquete es ofrecer el mejor equilibrio calidad-velocidad para ejecutar Qwen 4 en un Mac. Combina cuantización dinámica de 4 bits (grupo de 32) en los expertos enrutados con 8 bits en las proyecciones de atención dispersa, proyecciones de salida GDN, embeddings, LM head, expertos compartidos, routers e indexadores QSA. La torre de visión (333 tensores) y los parámetros de recurrencia GDN se mantienen intactos en BF16.

Es relevante porque permite ejecutar un modelo MoE multimodal de 35B con contexto de 1M tokens en equipos Apple Silicon de memoria unificada a partir de 36-48 GB, usando decodificación especulativa nativa de múltiples tokens (MTP) y una tabla de n-gramas de 20B que se transmite desde SSD o reside en GPU según la memoria disponible. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atención dispersa QSA, proyecciones GDN y cabecera MTP de decodificación especulativa |
| Parametros totales | 35B en el modelo base; 7.472.230.803 en los tensores safetensors del cuerpo cuantizado |
| Parametros activos | 3B (modelo base 35B-A3B) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | 4-bit affine grupo 32 (expertos enrutados, cabecera MTP, tabla n-gramas); 8-bit affine grupo 64 (atención QSA, GDN, embeddings, LM head, expertos compartidos, routers, indexadores); BF16 (torre de visión, normas, recurrencia GDN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model-vision.safetensors, mtp.safetensors, ngram-table.safetensors) |
| Tamano de descarga total | 34,88 GiB (incluye 11,92 GiB de ngram-table.safetensors) |
| Pesos residentes | 22,93 GiB (21,56 cuerpo + 0,83 visión + 0,54 MTP) |
| Libreria | mtplx |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. Incorpora atención dispersa QSA (Qwen Sparse Attention), proyecciones de salida GDN, una cabecera nativa de predicción de múltiples tokens (MTP) de 2B para decodificación especulativa, una tabla de n-gramas de 20B y un codificador de visión multimodal completo. La ventana de contexto nativa es de 1.048.576 tokens.

Este paquete no reentrena el modelo: es una cuantización del checkpoint BF16 upstream. Los expertos enrutados se cuantizan a 4 bits affine con grupo de 32; las proyecciones de atención dispersa, GDN, embeddings, LM head, expertos compartidos, routers e indexadores QSA se promueven a 8 bits affine con grupo de 64; las normas, pesos de hiperconexión, parámetros de recurrencia y convolución GDN y la torre de visión completa (333 tensores) se conservan en BF16. La cabecera MTP se cuantiza a 4 bits (grupo 32) en `mtp.safetensors` y la tabla de n-gramas de 20B se distribuye en `ngram-table.safetensors` a 4 bits (grupo 32), transmitiéndose desde SSD en Macs de 32-48 GB o residiendo en GPU en equipos de 64 GB o más.

La innovación principal es la integración con MTPLX v3, que implementa decodificación especulativa MTP nativa en Apple Silicon, exacta a cualquier temperatura, con la torre de visión BF16 intacta. No se dispone de información sobre la composición del dataset de entrenamiento ni sobre si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en conversaciones multi-turno.
- Comprensión de imágenes y texto (pipeline image-text-to-text) con torre de visión completa en BF16.
- Codificación: la model card menciona una tarea de codificación de 768 tokens usada para medir la aceptación especulativa.
- Decodificación especulativa MTP nativa: aceptación del 45,6% con el sampler oficial (temperature=1.0, top_p=0.95, top_k=20) y del 54,2% en modo greedy.
- Ventana de contexto de 1M tokens para documentos largos y conversaciones extensas.
- Integración con herramientas del ecosistema MTPLX (opencode, pi, hermes según los tags).
- Capacidades multilingües: no disponible.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local: el modelo puede usarse a través de `mtplx serve` para completar y razonar sobre código en un Mac, con la cabecera MTP acelerando la generación; la model card reporta una tarea de codificación de 768 tokens como referencia de aceptación especulativa.
- Análisis de documentos largos: gracias a la ventana de 1M tokens, se puede cargar un repositorio completo, un libro técnico o un expediente extenso en una sola pasada sin fragmentar el contexto.
- Procesamiento multimodal de imágenes: con la torre de visión BF16 completa, el modelo puede describir, analizar o extraer información de capturas, diagramas y documentos escaneados en local.
- Privacidad y despliegue on-device: al ejecutarse en Apple Silicon sin enviar datos a la nube, es adecuado para entornos con requisitos de confidencialidad (legal, salud, investigación).
- Prototipado de agentes locales: la combinación de contexto largo y decodificación especulativa permite mantener sesiones de agente multi-paso en un MacBook Pro o Mac Studio sin depender de APIs externas.
- Evaluación de modelos MoE en investigación: sirve para estudiar el comportamiento de cuantizaciones dinámicas 4/8 bits frente al BF16 upstream, con métricas de divergencia KL y coincidencia top-1 publicadas.
- Desarrollo multiplataforma en macOS: integrable con herramientas CLI del ecosistema MTPLX para flujos de trabajo de desarrollo asistido en equipos Apple.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente al checkpoint BF16 upstream (`Qwen/Qwen4-35B-A3B`) medidas sobre 256 posiciones de completación de asistente:

| Pack | Pesos residentes (excl. SSD PLE) | KL media | KL mediana | Coincidencia top-1 | Torre de visión |
|---|---:|---:|---:|---:|---|
| Bare Speed | 21,0 GiB (+11,9 GiB PLE) | 0,04495 | 0,00012 | 94,53% | 333 / 333 BF16 |
| Optimized Speed (este pack) | 22,9 GiB (+11,9 GiB PLE) | 0,02937 | 0,00013 | 96,48% | 333 / 333 BF16 |
| Optimized Quality | 36,7 GiB (+11,9 GiB PLE) | 0,01542 | 0,00006 | 97,27% | 333 / 333 BF16 |

Aceptación especulativa MTP medida en un Apple M5 Max (128 GB) con `mtplx serve`:

| Comprobación | Resultado |
|---|---|
| Aceptación MTP con sampler oficial (temperature=1.0, top_p=0.95, top_k=20) | 45,6% (429/941) |
| Aceptación MTP en greedy (temperature=0.0) | 54,2% (449/828) |
| Verificación de torre de visión (turno con PNG real) | PASS (333/333 tensores BF16) |
| Ventana de contexto nativa | 1.048.576 tokens |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card indica que los benchmarks finales de velocidad de MTPLX v3 se publicarán en el lanzamiento.

## Requisitos de hardware

- Memoria unificada recomendada: 36 GB o 48 GB o más; con 64 GB o más la tabla de n-gramas de 20B se ejecuta residente en GPU automáticamente.
- Pesos residentes: 22,93 GiB (21,56 cuerpo + 0,83 visión + 0,54 MTP), más 11,9 GiB de tabla n-gramas transmitida desde SSD en equipos de 32-48 GB.
- Descarga total: 34,88 GiB.
- Plataforma: exclusivamente Apple Silicon (macOS); los tags incluyen M5, M5 Max, M4, M3, MacBook Pro y Mac Studio.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este paquete, que depende del runtime MTPLX para Apple Silicon.
- Despliegue: app MTPLX v3 (mtplx.com) o CLI mediante `pip install -U mtplx` y `mtplx serve --model Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed`.
- Otras opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles para este formato; el paquete está empaquetado específicamente para MTPLX.
- Latencia y throughput: no se han publicado cifras finales; la model card remite a los benchmarks de MTPLX v3 en su lanzamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MTPLX-Optimized-Speed (este) | 35B totales / 3B activos | 1M | 4/8-bit dinámica | Apache 2.0 | Apple Silicon (MTPLX) |
| Qwen4-35B-A3B-MTPLX-Bare-Speed | 35B totales / 3B activos | 1M | 4-bit g64 | Apache 2.0 | Apple Silicon (MTPLX) |
| Qwen4-35B-A3B-MTPLX-Optimized-Quality | 35B totales / 3B activos | 1M | 8-bit g64 | Apache 2.0 | Apple Silicon (MTPLX) |
| Qwen/Qwen4-35B-A3B (upstream BF16) | 35B totales / 3B activos | 1M | BF16 | Apache 2.0 | Multiplataforma |

Los tres packs MTPLX comparten arquitectura y contexto; difieren en el esquema de cuantización y en el equilibrio calidad-velocidad. El pack Optimized Speed ofrece una KL media de 0,02937 y coincidencia top-1 del 96,48%, frente a 0,04495/94,53% del Bare Speed y 0,01542/97,27% del Optimized Quality. No se dispone de comparación con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo entrenado desde cero: hereda los sesgos y limitaciones del Qwen4-35B-A3B upstream, que no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; la cuantización 4-bit puede incrementar la divergencia respecto al BF16 en algunas posiciones (KL media 0,02937, coincidencia top-1 del 96,48%).
- Dependencia exclusiva del runtime MTPLX v3, aún no lanzado en el momento de creación del repositorio (la model card indica "Coming in MTPLX v3"); el uso en producción requiere esperar a su disponibilidad.
- Plataforma limitada a Apple Silicon; no es desplegable en GPUs NVIDIA o AMD con los runtimes habituales (vLLM, TGI, llama.cpp).
- La tabla de n-gramas de 20B requiere transmisión desde SSD en equipos de 32-48 GB, lo que puede afectar la latencia; solo es residente en GPU con 64 GB o más.
- Idiomas soportados no documentados en la información disponible.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base upstream antes de un uso comercial.
- Repositorio con 0 descargas y 4 likes en el momento de la consulta: ecosistema y validación comunitaria todavía incipientes.
- No se han publicado benchmarks estándar de calidad (MMLU, HumanEval, GSM8K) que permitan comparar de forma independiente con alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pack Bare Speed: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Pack Optimized Quality: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality
- Runtime MTPLX: https://mtplx.com
