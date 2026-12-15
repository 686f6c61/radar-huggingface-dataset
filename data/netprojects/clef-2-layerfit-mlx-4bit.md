# netprojects/Clef-2-LayerFit-MLX-4bit

## Resumen

Clef-2-LayerFit-MLX-4bit es una cuantizacion en 4 bits para Apple Silicon (formato MLX) del modelo de decisiones Cloudflare/clef-2, publicada por NetProjects el 12 de diciembre de 2026. El modelo original es un "decision model": recibe un estado (texto o JSON arbitrario) y una bateria de preguntas tipadas (`noul` si/no, `choice`, `score`), y devuelve en un unico forward pass una probabilidad para cada opcion permitida de cada pregunta, sin generar texto.

El backbone es un Qwen4-35B-A3B (arquitectura MoE) afinado por Cloudflare, sobre el que se anade una cabeza de esquema conjunta ("joint schema head") en BF16 que lee filas de tokens de opcion de la capa de salida. NetProjects aplica su receta LayerFit: mantiene en 8 bits los pesos usados por todos los tokens (atencion, expertos compartidos, hyper-connections, embeddings) y comprime solo los expertos enrutados, con redondeo guiado por una matriz de importancia medida sobre los pesos BF16 originales.

Es relevante porque permite ejecutar un modelo de clasificacion estructurada de gran tamano en hardware Apple Silicon con un runtime propio (`clef2_mlx`) que expone un servidor compatible con `/v1/systemone`, manteniendo un 97,3 % de coincidencia en la opcion top respecto a la referencia BF16 y una brecha media de probabilidad de 0,022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (backbone Qwen4-35B-A3B) + joint schema head en BF16 |
| Parametros totales | no disponible (el recuento de parametros de la ficha de HF no esta verificado; no se infiere tamano) |
| Parametros activos | no disponible (el nombre del backbone sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX); builds hermanos en 3, 6 y 8 bits; GGUF en repo aparte |
| Idiomas soportados | no disponible (la model card menciona pruebas con texto en griego, sin lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); `joint_head.safetensors` en BF16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 combina un backbone Qwen4-35B-A3B (transformer MoE con expertos compartidos, hyper-connections y embeddings) con una cabeza de esquema conjunta que, dado un estado y un conjunto de preguntas tipadas, produce distribuciones de probabilidad sobre las opciones de cada pregunta en un solo paso hacia delante. No genera texto: la cabeza MTP del backbone se elimina en esta build porque no aplica a un modelo de decision.

La cuantizacion LayerFit de NetProjects deja en 8 bits los pesos que usa cada token (atencion, expertos compartidos, hyper-connections, embeddings) y comprime unicamente los expertos enrutados a 4 bits, con redondeo guiado por una matriz de importancia calculada sobre los pesos BF16 de Clef-2. La joint head se distribuye sin cambios en BF16 y la capa de salida permanece en 8 bits. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Clasificacion estructurada en un solo forward pass: preguntas de tipo `noul` (si/no), `choice` (seleccion entre opciones con criterios) y `score` (puntuacion ordinal).
- Entrada de estado arbitraria: texto libre o JSON.
- Salida de probabilidades por opcion para todas las preguntas simultaneamente.
- Sin generacion de texto (la cabeza MTP se omite deliberadamente).
- Soporte de multiples preguntas por peticion con esquemas tipados.
- Runtime `clef2_mlx` con servidor HTTP en `/v1/systemone` y API Python (`ClefMLX(...).systemone(request)`).
- Solo texto: no soporta imagenes ni video.
- Compatible con `mlx-vlm>=0.8.4`; usa el runtime Qwen4 de oMLX si esta instalado.
- Multilingue no documentado oficialmente; las pruebas de humo incluyen texto en griego.

## Casos de uso

- Enrutamiento de tickets de soporte: el ejemplo de la model card envia un mensaje de cliente ("me han cobrado dos veces el pedido #4411") con preguntas `choice` de intencion (`refund`, `shipping`, `other`), `noul` de enfado y `score` de urgencia, obteniendo las probabilidades de todas las etiquetas en una sola llamada.
- Moderacion de contenido y deteccion de spam: clasificacion binaria (`noul`) y multietiqueta sobre texto de usuario sin coste de generacion, adecuada para volumen alto en pipelines de moderacion.
- Triage de incidencias tecnicas: asignacion de categoria y severidad (`choice` + `score`) sobre descripciones de bugs o alertas, con umbral de confianza configurable a partir de las probabilidades devueltas.
- Analisis de resenas de producto: extraccion de sentimiento, tema y prioridad mediante varias preguntas tipadas en una unica peticion.
- Clasificacion de codigo: etiquetado de fragmentos (lenguaje, tipo de error, severidad) usando el estado como texto plano.
- Enrutamiento de correo o formularios: decision entre departamentos o colas con criterios explicitos en la pregunta `choice`.
- Clasificacion multilingue en local: el runtime MLX permite ejecutar el modelo en un MacBook Pro M5 Max sin GPU dedicada, util para procesar datos sensibles sin salir del dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo base en la informacion disponible. La model card solo reporta una comprobacion de fidelidad de la cuantizacion frente a la referencia BF16 sobre un conjunto de humo de 20 peticiones y 37 preguntas (tickets, resenas, spam, codigo, triage, texto griego):

| Build | Tamano | Coincidencia opcion top vs BF16 | Brecha media de probabilidad |
|---|---|---|---|
| 3 bits | 30,6 GB | 97,3 % | 0,034 |
| 4 bits (esta) | 34,9 GB | 97,3 % | 0,022 |
| 6 bits | 48,2 GB | 97,3 % | 0,012 |
| 8 bits | 61,4 GB | 100,0 % | 0,008 |

## Requisitos de hardware

- Repo de 34,9 GB en disco; la inferencia requiere cargar los pesos MLX en memoria unificada de Apple Silicon.
- Probado en un MacBook Pro M5 Max con MLX 0.32.5; no se documentan pruebas en otras configuraciones.
- No cabe en GPU consumer con VRAM dedicada convencional (24 GB o menos); esta orientado a Mac con memoria unificada amplia (>= 48 GB recomendable, no confirmado por el autor).
- Opciones de despliegue: `mlx-vlm>=0.8.4` con el runtime `clef2_mlx` (`clef2 serve --model ... --port 8091`), API Python `ClefMLX`, y runtime Qwen4 de oMLX si esta instalado. Existe una build GGUF para llama.cpp en `netprojects/Clef-2-GGUF`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-4bit | no disponible (backbone Qwen4-35B-A3B) | no disponible | Apache 2.0 | MLX safetensors 4-bit | Decision model, solo Apple Silicon |
| Cloudflare/clef-2 (BF16) | no disponible | no disponible | Apache 2.0 | safetensors BF16 | Referencia original, PyTorch |
| Clef-2-LayerFit-MLX-8bit | no disponible | no disponible | Apache 2.0 | MLX safetensors 8-bit | 100 % coincidencia top vs BF16, 61,4 GB |
| Clef-2-GGUF (NetProjects) | no disponible | no disponible | Apache 2.0 | GGUF | Para llama.cpp, no MLX |

No se dispone de comparativas con modelos de clasificacion de proposito general en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de decision: no genera texto; no debe usarse para tareas generativas.
- Solo entrada de texto; sin soporte de imagenes ni video.
- La comprobacion de fidelidad se basa en 20 peticiones y 37 preguntas, insuficiente para garantizar comportamiento en dominios no cubiertos.
- No hay datos publicados de sesgos, alucinacion (aplicable a las probabilidades), idiomas soportados ni contexto maximo.
- Requiere hardware Apple Silicon con MLX; no es portable a CUDA sin usar la build GGUF.
- El recuento de parametros de la ficha de HF no esta verificado; no debe inferirse VRAM a partir de el.
- Licencia Apache 2.0 con `NOTICE`; NetProjects no esta afiliado a Cloudflare, Alibaba Group ni al equipo Qwen. "LayerFit" es marca registrada de NetProjects.
- El modelo base y la cabeza de esquema son de Cloudflare; el runtime `clef2_mlx` es de NetProjects y su mantenimiento no esta garantizado.

## Enlaces

- Repo Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build 3 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Build 6 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Build 8 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Clef-2-GGUF
- Backbone de referencia: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- NetProjects: https://netprojects.com
