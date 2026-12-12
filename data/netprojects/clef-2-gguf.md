# netprojects/Clef-2-GGUF

## Resumen

Clef-2 es un modelo de decisión desarrollado por Cloudflare sobre una base Qwen4-35B-A3B. En lugar de generar texto, recibe un estado (cualquier JSON o texto libre) y un conjunto de preguntas tipadas (`noul` sí/no, `choice` de opciones cerradas, `score` sobre una escala) y devuelve, en un único forward pass, una probabilidad para cada opción permitida de cada pregunta. La arquitectura combina el backbone Qwen4-35B-A3B (MoE, ~56.400 millones de parámetros totales) con una cabeza de esquema conjunta propietaria de Cloudflare que se ejecuta junto al backbone.

La ficha que nos ocupa, `netprojects/Clef-2-GGUF`, es una conversión a GGUF del modelo original para su uso con llama.cpp, publicada por NetProjects el 12 de diciembre de 2026 bajo licencia Apache 2.0. Incluye una única cuantización Q4_K_XL de 38,8 GB, generada con la importance matrix del Qwen4-35B-A3B de NetProjects, y un parche de una línea (`clef2-embd-out.patch`) necesario para que llama.cpp b12974 exponga los hidden states de 2048 dimensiones que la cabeza necesita.

Su relevancia práctica es doble: permite ejecutar un modelo de decisión estructurado de escala 35B-A3B en hardware de consumo (Apple Silicon con Metal, GPU con suficiente VRAM) y ofrece una alternativa determinista y de baja latencia a los LLM generativos para tareas de clasificación, triaje y enrutado donde solo importa la decisión, no el texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) + cabeza de esquema conjunta de Cloudflare |
| Parametros totales | 56.376.690.560 (~56,4 mil millones) |
| Parametros activos | no disponible (el modelo base es Qwen4-35B-A3B; no se detalla el número exacto de parámetros activos en la información proporcionada) |
| Longitud de contexto | no disponible de forma explícita; los ejemplos de despliegue usan `-c 8192` y el servidor devuelve un hidden state por token |
| Tipos de cuantizacion | Q4_K_XL (recomendada); builds MLX LayerFit de 3, 4, 6 y 8 bits para Apple Silicon |
| Idiomas soportados | no disponible (el set de prueba incluye texto en griego, lo que sugiere cobertura multilingüe, pero no se documenta la lista) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_XL) + `joint_head.safetensors` en BF16 + `joint_head_config.json` + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo original, `Cloudflare/clef-2`, es un fine-tuning del backbone Qwen4-35B-A3B (arquitectura MoE) al que se le añade una cabeza de esquema conjunta que procesa los hidden states del backbone y produce directamente distribuciones de probabilidad sobre opciones tipadas. No genera tokens de texto: la salida es un vector de probabilidades por pregunta. El pipeline declarado en Hugging Face es `text-classification`, coherente con este diseño.

La conversión de NetProjects no reentrena nada: parte de los safetensors BF16 de Clef-2, los convierte con el conversor de llama.cpp para la arquitectura Qwen4 y aplica tipos de cuantización por tensor copiados exactamente de sus propios GGUF de Qwen4-35B-A3B, usando la misma importance matrix (Clef-2 comparte el backbone Qwen4). La cabeza conjunta se distribuye sin cambios en BF16 y el runtime lee las filas de tokens de opción de la capa de salida directamente del GGUF. El detalle técnico más relevante es el parche `clef2-embd-out.patch`: llama.cpp b12974 lee los hidden states de Qwen4 con un ancho incorrecto (4x, por su ruta de multi-token prediction), lo que provoca "tensor read out of bounds" con `--pooling none`; con `CLEF2_EMBD_OUT_BASE=1` el servidor devuelve el estado de 2048 dimensiones que la cabeza necesita. No se documentan en la información proporcionada los datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) del modelo original.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas tipadas (`noul` sí/no, `choice` entre opciones cerradas, `score` sobre una escala ordenada) devolviendo probabilidad para cada opción en un solo forward pass.
- Entrada de estado flexible: acepta cualquier JSON o texto como estado de entrada, lo que permite pasar tickets, reseñas, mensajes o registros estructurados.
- Sin generación de texto: la salida es probabilística y determinista respecto a la entrada, lo que reduce el riesgo de alucinación en la decisión.
- Multilingüe: el set de validación incluye texto en griego, además de casos en inglés (tickets de soporte, reseñas, spam, código, triaje).
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` y el servidor `clef2 serve` exponen una API HTTP (`/v1/systemone`) consumible por clientes estándar.
- Solo texto: la model card indica explícitamente "Text input only for now"; no hay soporte de visión ni audio.
- Tool calling / agentes: no disponible en la información proporcionada; el modelo no genera texto ni llamadas a herramientas, solo decisiones.

## Casos de uso

- Triaje de tickets de soporte: se envía el mensaje del cliente como estado y preguntas `choice` para intención (reembolso, envío, otro) y `score` para urgencia; el modelo devuelve probabilidades que permiten enrutar al equipo adecuado con umbrales configurables.
- Detección de enfado o riesgo en atención al cliente: pregunta `noul` ("¿el cliente está molesto?") sobre el texto del mensaje, útil para priorizar colas o activar escalado humano.
- Moderación y clasificación de spam: preguntas `choice` sobre categorías de contenido y `noul` para spam, con la ventaja de obtener una distribución de probabilidad en lugar de una etiqueta rígida.
- Enrutado de código o issues: clasificar issues de un repositorio por tipo (bug, feature, pregunta) y severidad usando el estado JSON del issue y preguntas `choice`/`score`.
- Análisis de reseñas de producto: extraer sentimiento (`score`), temática (`choice`) y recomendación (`noul`) en un único forward pass, apto para pipelines de analítica a gran escala.
- Enrutado de consultas en un sistema RAG o de agentes: usar Clef-2 como clasificador previo que decide qué herramienta o índice consultar, sustituyendo una llamada generativa por una decisión probabilística de menor latencia.
- Investigación en evaluación estructurada: al ser Apache 2.0 y ejecutable en local, sirve para reproducir y auditar decisiones de clasificación sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de NetProjects solo reporta una comprobación de fidelidad de la cuantización, no un benchmark: sobre un set de humo de 20 peticiones y 37 preguntas (tickets de soporte, reseñas, spam, código, triaje, texto griego), el build Q4_K_XL coincide con la referencia BF16 en la opción superior el 94,6% de las veces, con una diferencia media de probabilidad de 0,024. Para resultados de benchmark del modelo original hay que consultar la model card de `Cloudflare/clef-2`.

## Requisitos de hardware

- VRAM estimada: el GGUF Q4_K_XL ocupa 38,8 GB, por lo que la inferencia requiere al menos ~40 GB de memoria unificada o VRAM, más el overhead del servidor y de la cabeza conjunta en BF16.
- GPU recomendadas: A100 80 GB, H100, L40S 48 GB o RTX 6000 Ada 48 GB; en Apple Silicon, Macs con 48 GB o más de memoria unificada (probado en Metal).
- GPU de consumo: una RTX 4090 de 24 GB no puede cargar el Q4_K_XL completo; los builds MLX LayerFit de 3 y 4 bits para Apple Silicon reducen el requisito y son la vía práctica en equipos de consumo con memoria unificada.
- Opciones de despliegue: llama.cpp (build b12974 con el parche `clef2-embd-out.patch` y `CLEF2_EMBD_OUT_BASE=1`), servidor `clef2 serve` sobre llama-server, y builds MLX LayerFit para Apple Silicon. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada. El servidor devuelve un hidden state por token, por lo que `-b`/`-ub` deben ser al menos la longitud de la petición más larga en tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 (GGUF, NetProjects) | ~56,4 mil millones (MoE, backbone Qwen4-35B-A3B) | no disponible (ejemplos a 8192) | Probabilidades sobre opciones tipadas | Apache 2.0 | GGUF en HF, MLX LayerFit |
| Cloudflare/clef-2 (original) | ~56,4 mil millones | no disponible | Probabilidades sobre opciones tipadas | Apache 2.0 | Safetensors en HF |
| Qwen4-35B-A3B | 35B-A3B (MoE) | no disponible | Texto generativo | no disponible en la información | GGUF de NetProjects |
| Clasificadores BERT pequeños | 0,1-0,3 mil millones | 512 típicamente | Etiqueta / logits | variable | amplia |

La comparación relevante es frente al modelo original (mismas capacidades, distinto formato) y frente a clasificadores pequeños tipo BERT: Clef-2 ofrece decisiones multi-pregunta en un solo forward pass con un backbone de 35B-A3B, a cambio de un coste de hardware muy superior. No se dispone de datos de rendimiento comparativo para establecer diferencias de calidad.

## Limitaciones y advertencias

- No genera texto: no sirve para tareas generativas, resumen, diálogo abierto ni tool calling; su salida es exclusivamente probabilística sobre opciones predefinidas.
- Solo texto: la model card indica "Text input only for now"; sin visión ni audio.
- Requiere parche y build específicos: llama.cpp b12974 necesita `clef2-embd-out.patch` y la variable `CLEF2_EMBD_OUT_BASE=1`; sin ellas el servidor falla con "tensor read out of bounds" o devuelve hidden states con ancho incorrecto.
- Restricción de batching: `-b`/`-ub` deben cubrir la petición más larga en tokens, lo que limita la mezcla de peticiones de longitudes muy dispares.
- Fidelidad de cuantización: el 94,6% de coincidencia en la opción superior implica que aproximadamente 1 de cada 20 decisiones puede diferir de la referencia BF16; para decisiones críticas conviene validar con el modelo original.
- Idiomas: no se documenta la lista de idiomas soportados; el set de prueba solo cubre inglés y griego.
- Sesgos y alucinación: no se documentan sesgos conocidos en la información proporcionada; al no generar texto, el riesgo de alucinación textual es bajo, pero las probabilidades pueden estar mal calibradas en dominios alejados del entrenamiento.
- Licencia: Apache 2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE`; NetProjects no está afiliado a Cloudflare, Alibaba Group ni al equipo de Qwen. LayerFit es una marca registrada de NetProjects.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se publicó el 12 de diciembre de 2026; conviene tratarlo como reciente y validar en producción.

## Enlaces

- Repositorio GGUF: https://huggingface.co/netprojects/Clef-2-GGUF
- Modelo original: https://huggingface.co/Cloudflare/clef-2
- GGUF de referencia Qwen4-35B-A3B de NetProjects: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- Build MLX LayerFit 3-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Build MLX LayerFit 4-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build MLX LayerFit 6-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Build MLX LayerFit 8-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- llama.cpp (build b12974): https://github.com/ggml-org/llama.cpp
- NetProjects: https://netprojects.com
