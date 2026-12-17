# netprojects/Clef-2-LayerFit-MLX-8bit

## Resumen

Clef-2-LayerFit-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo Cloudflare/clef-2, un modelo de decision disenado para clasificar estados (texto o JSON) respondiendo a preguntas tipadas (si/no, eleccion multiple y puntuacion) en un unico pase forward, sin generar texto. El modelo base combina un backbone Qwen4-35B-A3B ajustado con una cabeza de esquema conjunta de Cloudflare que devuelve una probabilidad para cada opcion permitida de cada pregunta. La version publicada por NetProjects el 12 de diciembre de 2026 anade un runtime propio (`clef2_mlx`) con un servidor HTTP en `/v1/systemone` y soporte experimental de entrada de imagen (PNG o JPEG, una por peticion).

La relevancia de esta variante radica en que permite ejecutar el modelo en Apple Silicon con MLX manteniendo el 100 % de coincidencia con la opcion top del modelo BF16 de referencia y una brecha media de probabilidad de 0,008, gracias a la receta LayerFit: las ponderaciones que usa cada token (atencion, expertos compartidos, hyper-connections y embeddings) se mantienen en 8 bits, mientras que solo los expertos enrutados se comprimen con una matriz de importancia medida sobre los pesos BF16 originales. La cabeza de esquema conjunta se distribuye sin cambios en BF16.

El repositorio ocupa 61,4 GB y esta pensado para Mac con chip Apple Silicon; la model card indica pruebas realizadas en un MacBook Pro M5 Max con MLX 0.32.5 y `mlx-vlm` 0.8.4. No es un modelo generativo: no produce texto, solo probabilidades sobre opciones definidas por el usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (backbone Qwen4-35B-A3B ajustado) con cabeza de esquema conjunta de Cloudflare |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | no disponible (el backbone base es Qwen4-35B-A3B, segun la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (variante publicada); el autor ofrece tambien builds de 3, 4 y 6 bits en repos separados |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); cabeza conjunta en BF16 (`joint_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un modelo de decision construido sobre un backbone Qwen4-35B-A3B (arquitectura MoE) ajustado, al que se anade una cabeza de esquema conjunta que evalua simultaneamente todas las preguntas tipadas de una peticion en un solo pase forward. Las preguntas pueden ser de tipo `noul` (si/no), `choice` (eleccion entre opciones con criterios) y `score` (puntuacion sobre una escala de criterios). La salida es una distribucion de probabilidad por opcion, no texto generado.

La variante LayerFit MLX 8-bit aplica una receta de cuantizacion selectiva: las ponderaciones que intervienen en cada token (atencion, expertos compartidos, hyper-connections y embeddings) permanecen en 8 bits, y solo los expertos enrutados se comprimen, redondeados con una matriz de importancia medida sobre los pesos BF16 de Clef-2. La cabeza de esquema conjunta se conserva en BF16 y lee las filas de tokens de opcion de la capa de salida, que si esta en 8 bits. La cabeza MTP (multi-token prediction) se elimina porque Clef-2 no genera texto. El autor verifico la equivalencia de la cabeza de decision frente a la cabeza PyTorch de Cloudflare usando los mismos estados ocultos, y comprobo que el codificador de prompt produce los mismos token IDs que el procesador de Cloudflare. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion y decision estructurada: responde preguntas tipadas (`noul`, `choice`, `score`) devolviendo probabilidades por opcion en un unico pase forward.
- Entrada de estado flexible: acepta texto libre o cualquier JSON como estado de entrada.
- Entrada de imagen: `clef2_mlx` v0.2.0 acepta una imagen PNG o JPEG por peticion junto al texto; los pesos de vision estan incluidos y no requieren descargar un `mmproj` en MLX.
- Servidor HTTP local: runtime `clef2_mlx` con endpoint `/v1/systemone` y API Python (`ClefMLX(...).systemone(request)`).
- Compatibilidad con `mlx-vlm` 0.8.4 y, si esta instalado oMLX, uso de su runtime Qwen4.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de decision, no un LLM conversacional.
- No soporta video (solo una imagen PNG o JPEG por peticion).
- Capacidades multilingues: no disponible.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo recibe el mensaje del cliente como estado y preguntas de tipo `choice` (intencion: reembolso, envio, otro) y `noul` (cliente enfadado), devolviendo probabilidades por opcion que permiten enrutar el ticket y priorizar por urgencia con umbrales configurables.
- Moderacion de resenas y spam: con preguntas `noul` (es spam, es ofensivo) y `score` (toxicidad en escala low/medium/high/critical), el modelo evalua lotes de textos sin generar contenido y con salida calibrada por probabilidad.
- Enrutamiento de correo y formularios: dado un JSON con metadatos y cuerpo del mensaje, se definen preguntas de eleccion multiple para departamento, prioridad y accion requerida, obteniendo una decision en un solo pase.
- Analisis de imagenes en flujos de inspeccion: la entrada de imagen permite preguntas como el color o la categoria de un objeto en una imagen adjunta (la model card reporta 0,998 de probabilidad en la opcion correcta para imagenes rojas y azules en la prueba de humo con el build de 4 bits).
- Clasificacion de codigo o incidencias tecnicas: con el estado en JSON (snippet, metadatos) y preguntas `choice` sobre tipo de error o severidad, se integra en pipelines de triaje sin coste de generacion.
- Evaluacion de calidad de contenido en produccion: preguntas `score` con criterios ordenados permiten puntuar articulos, respuestas o resenas y almacenar la distribucion completa de probabilidades para auditoria.
- Control de calidad en atencion al cliente: la model card muestra un control de facturacion con probabilidad estable (0,9964) antes y despues de adjuntar imagenes, util para detectar derivas cuando se anaden entradas multimodales.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos de rendimiento disponibles son comparativas internas entre builds LayerFit y la referencia MLX BF16:

| Build | Tamano | Misma opcion top que MLX BF16 | Brecha media de probabilidad |
|---|---|---|---|
| LayerFit MLX 3-bit | 30,6 GB | 97,3 % | 0,034 |
| LayerFit MLX 4-bit | 34,9 GB | 97,3 % | 0,022 |
| LayerFit MLX 6-bit | 48,2 GB | 97,3 % | 0,012 |
| LayerFit MLX 8-bit (este repo) | 61,4 GB | 100,0 % | 0,008 |

Prueba de humo del runtime (build de 4 bits, M5 Max): 36 de 37 elecciones coincidieron con la referencia MLX BF16, con una brecha media de probabilidad maxima de 0,0218. En la prueba de imagen, el servidor HTTP selecciono el color correcto en imagenes rojas y azules repetidas (0,998 cada una). El autor advierte que esta prueba de humo no mide precision general en imagenes.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 61,4 GB en disco; en Apple Silicon los pesos se cargan en memoria unificada, por lo que se necesita un Mac con al menos ~64 GB de memoria unificada para el build de 8 bits (los builds de 3, 4 y 6 bits reducen el requisito a 30,6, 34,9 y 48,2 GB respectivamente).
- GPU recomendadas: Apple Silicon con MLX; el autor probo en un MacBook Pro M5 Max con MLX 0.32.5. No hay datos de ejecucion en GPU NVIDIA porque el formato es MLX, no CUDA.
- Cabe en GPU consumer: si, en Macs Apple Silicon con memoria unificada suficiente; no aplica a RTX 4090 u otras GPU consumer NVIDIA en este formato.
- Opciones de despliegue: runtime `clef2_mlx` con servidor HTTP (`clef2 serve --model Clef-2-8bit --port 8091`), libreria `mlx-vlm>=0.8.4`, oMLX (si esta instalado). Para llama.cpp el autor remite a la variante GGUF `netprojects/Clef-2-GGUF` con Q4_K_M y proyector BF16 opcional.
- Latencia y throughput: no disponible (solo se indica un timeout de 120 s en el ejemplo de peticion con imagen).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-8bit (este) | no disponible (backbone Qwen4-35B-A3B) | no disponible | 100 % coincidencia top vs BF16, brecha 0,008 | Apache 2.0 | Hugging Face, MLX |
| Clef-2-LayerFit-MLX-4bit | no disponible | no disponible | 97,3 % coincidencia top, brecha 0,022 | Apache 2.0 | Hugging Face, MLX |
| Cloudflare/clef-2 (base) | no disponible | no disponible | referencia BF16 | Apache 2.0 | Hugging Face |
| Clef-2-GGUF (NetProjects) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, llama.cpp |

No se dispone de datos de benchmarks publicos para comparar con modelos de clasificacion o decision de otros autores; la comparativa se limita a las variantes del mismo modelo.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; solo responde preguntas tipadas predefinidas.
- La prueba de imagen es una prueba de humo (colores rojos y azules) y no mide precision general en vision; el autor lo advierte explicitamente.
- Solo se admite una imagen PNG o JPEG por peticion; no hay soporte de video.
- El recuento de parametros del repo no esta verificado y no debe usarse para inferir tamano de pesos o VRAM.
- El modelo esta empaquetado para MLX (Apple Silicon); no es directamente ejecutable en CUDA sin pasar por la variante GGUF.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser un modelo de decision, el riesgo se traslada a la calibracion de las probabilidades por opcion.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- La model card menciona un aviso de actualizacion del runtime para instalaciones existentes (reiniciar el servidor y reinstalar el kit para la entrada de imagen y la correccion del servidor HTTP).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build 3-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Variante GGUF: https://huggingface.co/netprojects/Clef-2-GGUF
- Receta LayerFit de referencia: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Sitio del autor: https://netprojects.com
