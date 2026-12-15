# netprojects/Clef-2-GGUF

## Resumen

Clef-2-GGUF es la versión cuantizada en formato GGUF de Cloudflare/clef-2, un modelo de decisión (decision model) desarrollado por Cloudflare sobre el backbone Qwen4-35B-A3B. A diferencia de un modelo generativo convencional, Clef-2 recibe un estado (cualquier JSON o texto) junto con preguntas tipadas (`noul` sí/no, `choice`, `score`) y devuelve, en un único forward pass, una probabilidad para cada opción permitida de cada pregunta, sin generar texto. La cuantización y el runtime auxiliar `clef2_mlx` han sido producidos por NetProjects el 12 de diciembre de 2026.

El modelo combina el backbone Qwen4-35B-A3B (arquitectura MoE) con una cabeza de esquema conjunta (joint schema head) de Cloudflare que se ejecuta en paralelo. El repositorio incluye 9 builds GGUF con cuantizaciones desde IQ2_M (27,1 GB) hasta Q8_0 (60,0 GB), además de builds MLX LayerFit para Apple Silicon. La relevancia actual radica en que permite ejecutar un modelo de decisión estructurado de 56.376.690.560 parámetros totales en llama.cpp con cuantizaciones agresivas que preservan entre el 94,6 % y el 100 % de la opción top respecto al BF16 de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4) con joint schema head |
| Parámetros totales | 56.376.690.560 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 8192`) |
| Tipos de cuantización | IQ2_M, Q2_K_XL, IQ3_XXS, Q3_K_XL, Q4_K_M, Q4_K_XL (recomendada), Q5_K_XL, Q6_K_XL, Q8_0; builds MLX LayerFit 3/4/6/8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), safetensors (cabeza conjunta BF16), MLX |

## Arquitectura y entrenamiento

Clef-2 se construye sobre el backbone Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE), al que Cloudflare añade una cabeza de esquema conjunta que procesa los estados ocultos por token. El modelo no genera texto: el backbone produce representaciones y la cabeza conjunta evalúa en un solo paso todas las preguntas y opciones definidas en la petición. El prompt encoder y la cabeza conjunta se ejecutan mediante el runtime `clef2_mlx` (NumPy, multiplataforma), que expone el endpoint `/v1/systemone`.

La cuantización se realizó con el conversor de llama.cpp a partir de los safetensors BF16 originales, copiando por tensor los tipos de cuantización exactos del GGUF Qwen4-35B-A3B de NetProjects y aplicando la misma matriz de importancia (imatrix) de Qwen4, dado que Clef-2 comparte el backbone. La cabeza conjunta se distribuye sin cambios en BF16 y el runtime lee las filas de tokens de opción de la capa de salida directamente desde el GGUF. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Evaluación estructurada de decisiones: devuelve probabilidades por opción para preguntas de tipo sí/no (`noul`), elección (`choice`) y puntuación (`score`) en un único forward pass.
- Procesamiento de estado arbitrario: acepta JSON o texto libre como entrada de estado.
- Salida sin generación de texto: reduce latencia y elimina el riesgo de divagación en tareas de clasificación y enrutamiento.
- Endpoint compatible con la API de OpenAI (`/v1/systemone`) mediante `clef2 serve`.
- Soporte de cuantizaciones GGUF para llama.cpp y builds MLX para Apple Silicon.
- Capacidad multilingüe: no disponible (el conjunto de humo incluye texto en griego, pero no se documenta cobertura de idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el modelo está orientado a decisión puntual.

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe el mensaje del cliente como estado y preguntas tipadas (intención, enfado, urgencia) y devuelve probabilidades por opción, lo que permite enrutar tickets sin generar texto y con latencia baja.
- Moderación de contenido y detección de spam: se envían publicaciones o correos como estado y preguntas `noul` o `choice` para obtener una puntuación calibrada por categoría.
- Enrutamiento de consultas en pipelines RAG: antes de recuperar documentos, el modelo decide la intención y el dominio de la consulta en un solo paso, evitando la generación de texto intermedia.
- Triaje de incidencias en producción: con entradas JSON de eventos o alertas, el modelo asigna severidad (`score`) y categoría (`choice`) para priorizar colas de atención.
- Análisis de reseñas y encuestas: extracción de sentimiento, tema y urgencia mediante preguntas tipadas sobre el texto de la reseña, con salida probabilística agregable.
- Evaluación de código y clasificación de parches: el estado puede incluir fragmentos de código y las preguntas tipadas determinan si un cambio es seguro, qué tipo de cambio es o si requiere revisión.
- Filtrado previo en pipelines de agentes: usar Clef-2 como router de bajo coste que decide si una petición debe ir a un modelo generativo mayor o resolverse con una respuesta plantilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor reporta únicamente una comprobación de fidelidad de la cuantización frente al BF16 de referencia sobre un conjunto de humo de 20 peticiones y 37 preguntas (tickets de soporte, reseñas, spam, código, triaje y texto en griego):

| Build | Tamaño | Misma opción top que BF16 | Brecha media de probabilidad |
|---|---|---|---|
| IQ2_M | 27,1 GB | 94,6 % | 0,032 |
| Q2_K_XL | 28,0 GB | 97,3 % | 0,027 |
| IQ3_XXS | 28,7 GB | 94,6 % | 0,032 |
| Q3_K_XL | 30,9 GB | 97,3 % | 0,016 |
| Q4_K_M | 37,7 GB | 94,6 % | 0,024 |
| Q4_K_XL (recomendada) | 38,8 GB | 94,6 % | 0,024 |
| Q5_K_XL | 41,9 GB | 100,0 % | 0,013 |
| Q6_K_XL | 44,5 GB | 100,0 % | 0,010 |
| Q8_0 | 60,0 GB | 100,0 % | 0,009 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 27,1 GB (IQ2_M) y 60,0 GB (Q8_0) solo para los pesos; hay que sumar el estado KV y la cabeza conjunta en BF16.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con 40-80 GB para los builds Q4_K_XL y superiores; los builds IQ2_M y Q2_K_XL (27-28 GB) pueden caber en GPUs de 32 GB.
- GPU de consumo: los builds de 27-31 GB no caben en RTX 4090 (24 GB) sin descarga parcial a RAM; los builds MLX LayerFit de 3 y 4 bits están pensados para Apple Silicon con memoria unificada.
- Opciones de despliegue: llama.cpp (build b12974 con el parche `clef2-embd-out.patch`), `clef2 serve` como servidor del endpoint `/v1/systemone`, y builds MLX LayerFit en Apple Silicon (Metal).
- Latencia y throughput: no disponibles. El despliegue de ejemplo usa `-c 8192 -b 8192 -ub 8192 -ngl 99`; `-b` y `-ub` deben ser al menos la longitud de la petición más larga en tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-GGUF (esta ficha) | 56.376.690.560 totales | no disponible | Modelo de decisión MoE + joint head | Apache 2.0 | GGUF y MLX en Hugging Face |
| Cloudflare/clef-2 (original) | no disponible en la información | no disponible | Modelo de decisión (safetensors BF16) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (backbone) | no disponible en la información | no disponible | LLM generativo MoE | no disponible | Hugging Face / GGUF de NetProjects |

No se dispone de datos de benchmarks comparativos ni de otros modelos de decisión equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: reducido por diseño al no generar texto, pero las probabilidades por opción dependen de la calidad de las preguntas y opciones definidas por el usuario.
- Limitaciones de contexto: la longitud de contexto no está documentada; el ejemplo usa 8192 tokens y `-b`/`-ub` deben cubrir la petición más larga.
- Entrada solo de texto: la model card indica "Text input only for now".
- Requiere un parche en llama.cpp: el build b12974 lee los estados ocultos de Qwen4 con un ancho incorrecto (4x) y `--pooling none` falla con "tensor read out of bounds"; es necesario aplicar `clef2-embd-out.patch` y definir `CLEF2_EMBD_OUT_BASE=1`.
- Dependencia de dos procesos: llama-server sirve los embeddings y `clef2_mlx` sirve `/v1/systemone`; el despliegue es más complejo que un servidor único.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE`; NetProjects no está afiliado a Cloudflare, Alibaba Group ni al equipo Qwen.
- Los datos de fidelidad de cuantización provienen de un conjunto de humo de 20 peticiones y 37 preguntas, no de un benchmark representativo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Clef-2-GGUF
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- GGUF Qwen4-35B-A3B de NetProjects: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- MLX LayerFit 3-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- MLX LayerFit 4-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- MLX LayerFit 6-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- MLX LayerFit 8-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- llama.cpp (rama b12974): https://github.com/ggml-org/llama.cpp
- Sitio de NetProjects: https://netprojects.com
