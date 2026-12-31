# netprojects/Clef-2-LayerFit-MLX-8bit

## Resumen

Clef-2 LayerFit MLX 8-bit es una cuantizacion de 8 bits del modelo Cloudflare/clef-2, un "modelo de decision" construido sobre el backbone Qwen4-35B-A3B (MoE con 35B parametros totales y 3B activos) al que Cloudflare anade una cabeza de esquema conjunta (*joint schema head*). En lugar de generar texto, el modelo recibe un estado (cualquier JSON o texto) y un conjunto de preguntas tipadas (`noul` si/no, `choice`, `score`) y devuelve una probabilidad para cada opcion permitida de cada pregunta en un unico forward pass.

Esta variante la publica netprojects el 12 de diciembre de 2026 y esta optimizada para Apple Silicon mediante MLX. Aplica la receta LayerFit: mantiene en 8 bits los pesos que usa cada token (atencion, expertos compartidos, hiperconexiones y embeddings) y comprime unicamente los expertos enrutados, redondeados con una matriz de importancia medida sobre los pesos BF16 originales de Clef-2. Incluye el runtime `clef2_mlx` (v0.2.0) con un servidor `/v1/systemone` que acepta texto y una imagen PNG o JPEG por peticion.

Su relevancia practica radica en que ofrece inferencia de clasificacion estructurada y decisiones multi-pregunta sobre un MoE de 35B en un Mac, con una brecha media de probabilidad de 0,008 frente a la referencia MLX BF16 y un 100 % de coincidencia en la opcion top, a cambio de un peso en disco de 61,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con cabeza de esquema conjunta (*joint schema head*), el backbone sin cabeza MTP |
| Parametros totales | 35B (heredados del backbone Qwen4-35B-A3B; recuento de parametros del repo no verificado) |
| Parametros activos | 3B (A3B del backbone) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit (MLX): atencion, expertos compartidos, hiperconexiones y embeddings a 8 bits; expertos enrutados comprimidos por LayerFit; cabeza conjunta en BF16. Variantes del mismo autor en 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (`joint_head.safetensors` en BF16); runtime `clef2_mlx` en Python |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Cloudflare/clef-2, no un entrenamiento nuevo. Clef-2 parte de un backbone Qwen4-35B-A3B afinado por Cloudflare y le anade una cabeza de esquema conjunta que puntua las opciones de varias preguntas tipadas simultaneamente. La cabeza lee las filas de tokens-opcion de la capa de salida del backbone, que en este build se mantiene en 8 bits. Los pesos de la cabeza conjunta se distribuyen sin modificar en BF16 dentro de `joint_head.safetensors`.

La receta LayerFit de netprojects, derivada de sus builds Qwen4-35B-A3B LayerFit MLX, deja a 8 bits los pesos compartidos y comprime solo los expertos enrutados, con un redondeo guiado por una matriz de importancia medida sobre los pesos BF16 propios de Clef-2. La cabeza MTP (multi-token prediction) se elimina porque Clef-2 no genera texto. Ademas del backbone y la cabeza, el repo incluye pesos de vision y el runtime `clef2_mlx`, que ejecuta el backbone en MLX y la cabeza de Cloudflare encima; en MLX no hace falta descargar `mmproj`. Si oMLX esta instalado, `clef2_mlx` usa su runtime Qwen4. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Clasificacion y decision estructurada: responde preguntas tipadas `noul` (si/no), `choice` (criterios con etiquetas) y `score` (criterios ordenados) devolviendo probabilidades, sin generar texto.
- Multi-pregunta en un unico forward pass: permite evaluar varias preguntas sobre el mismo estado y obtener todas las distribuciones de probabilidad a la vez.
- Entrada de estado flexible: acepta cualquier JSON o texto como estado, lo que permite meter en el prompt contexto de negocio, historial o campos de un ticket.
- Tool calling / function calling: no disponible; el modelo no genera texto ni llamadas a herramientas.
- Agentica y razonamiento multi-paso: no disponible como tal; el bucle de decision deberia implementarse fuera del modelo a partir de las probabilidades devueltas.
- Vision: acepta una imagen PNG o JPEG en linea por peticion (data URI en la lista `images`), con pesos de vision incluidos y sin `mmproj`. El autor la probo en el build de 4 bits.
- Multilingue: no disponible.
- Capacidades especiales: servidor HTTP `/v1/systemone`, API Python `ClefMLX('Clef-2-8bit').systemone(request)`, compatibilidad con `mlx-vlm` 0.8.4; video no soportado.

## Casos de uso

- Triaje de tickets de soporte: el ejemplo de la model card envia el mensaje del cliente como estado y pregunta por `intent` (`refund`, `shipping`, `other`), enfado (`noul`) y urgencia (`score`). El modelo devuelve las probabilidades de cada opcion, que se pueden enrutar a colas por umbral.
- Deteccion de fraude o abuso en transacciones: con el registro de la operacion como estado JSON, se preguntan condiciones si/no y una puntuacion de riesgo; al devolver probabilidades calibradas, se fija un umbral sin depender de texto libre.
- Moderacion de contenido: preguntas `choice` sobre categoria de la infraccion y `noul` sobre si requiere revision humana, con una sola llamada por elemento y latencia menor que un LLM generativo.
- Clasificacion documental con imagen: para una captura o escaneo (una imagen PNG/JPEG por peticion), preguntas como tipo de documento, signo de importe o color de estado; util en validacion de formularios y recibos.
- Enrutado de correo o solicitudes internas: `choice` entre departamentos y `score` de prioridad, integrado en un webhook que consulte `/v1/systemone`.
- Anotacion semiautomatica de datasets: generar etiquetas con probabilidad asociada y filtrar por confianza para revision humana, aprovechando que el modelo evalua varias preguntas en el mismo pass.
- Control de calidad de pipelines de datos: preguntas si/no sobre si un campo cumple formato o si un texto contiene datos personales, con probabilidad por regla en lugar de heuristicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (el autor remite a la model card de Cloudflare/clef-2 para su evaluacion). Los unicos datos de control son de humo, medidos por netprojects:

| Prueba | Resultado |
|---|---|
| Coincidencia con la opcion top de MLX BF16 (este build, 8-bit) | 100,0 % |
| Brecha media de probabilidad frente a MLX BF16 (8-bit) | 0,008 |
| Brecha media de probabilidad frente a MLX BF16 (4-bit) | 0,022 |
| Brecha media de probabilidad frente a MLX BF16 (6-bit) | 0,012 |
| Brecha media de probabilidad frente a MLX BF16 (3-bit) | 0,034 |
| Suite de texto, build 4-bit (36 de 37 opciones iguales a la referencia MLX BF16) | brecha maxima media de 0,0218 |
| Imagen (solido rojo/azul, 4-bit, M5 Max) | 0,998 de probabilidad en la opcion correcta; control de facturacion en 0,9964 antes y despues de las imagenes |
| Validacion de la cabeza | mismas puntuaciones de opcion entre la cabeza MLX y la de PyTorch de Cloudflare sobre los mismos estados ocultos |

El autor advierte que estas pruebas de humo no miden precision general de imagen y que no ejecuto el modelo completo en PyTorch (la referencia BF16 se paso capa a capa en MLX).

## Requisitos de hardware

- El repo ocupa 61,4 GB en disco; el autor no publica cifras de VRAM ni de memoria unificada.
- Plataforma objetivo: Apple Silicon con MLX. Probado por el autor en un MacBook Pro M5 Max con MLX 0.32.5.
- El recuento de parametros del repo no esta verificado y el autor pide no inferir tamano de pesos ni VRAM a partir de el; con un backbone de 35B en 8 bits y una cabeza BF16, se necesita un Mac con memoria unificada amplia, aunque no hay cifras oficiales.
- Alternativas del mismo autor mas ligeras: 3-bit (30,6 GB), 4-bit (34,9 GB) y 6-bit (48,2 GB), todas con el 97,3 % de coincidencia en la opcion top frente a BF16.
- Despliegue: `mlx-vlm>=0.8.4` y el paquete `clef2_mlx` (comando `clef2 serve --model Clef-2-8bit --port 8091`), servidor HTTP `/v1/systemone` y API Python `ClefMLX`. Para imagenes en llama.cpp, el autor remite a `netprojects/Clef-2-GGUF` (Q4_K_M nativo con proyector BF16 opcional).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Notas |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-8bit (este repo) | 35B totales / 3B activos (sin verificar) | No disponible | Apache 2.0 | MLX (Apple Silicon) | 61,4 GB; coincidencia top 100,0 % con BF16; brecha media 0,008 |
| Clef-2-LayerFit-MLX-4bit | 35B totales / 3B activos | No disponible | Apache 2.0 | MLX | 34,9 GB; coincidencia top 97,3 %; brecha media 0,022; imagen probada |
| Clef-2-LayerFit-MLX-3bit | 35B totales / 3B activos | No disponible | Apache 2.0 | MLX | 30,6 GB; coincidencia top 97,3 %; brecha media 0,034 |
| Cloudflare/clef-2 (original) | 35B totales / 3B activos | No disponible | No disponible en la informacion | PyTorch (original) | Pesos BF16 sin cuantizar; referencia de calidad |
| Clef-2-GGUF (Q4_K_M) | 35B totales / 3B activos | No disponible | No disponible en la informacion | llama.cpp | Proyector BF16 opcional para imagenes |

No hay en la informacion disponible datos de modelos de decision comparables de otros fabricantes ni cifras de benchmark que permitan comparar rendimiento de tarea.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no hace tool calling y no soporta bucles de agente por si mismo; la cabeza MTP se elimino expresamente.
- Recuento de parametros sin verificar: el propio autor advierte de no inferir tamano de pesos ni VRAM a partir de el.
- Validacion parcial: la referencia BF16 se ejecuto capa a capa en MLX y no se ejecuto el modelo completo en PyTorch; las pruebas de humo (20 peticiones, 37 preguntas en el conjunto citado) no miden precision general, y la prueba de imagen es un caso trivial de color.
- Idiomas y contexto maximo no estan documentados: conviene validar el comportamiento multilingue antes de usarlo en produccion.
- Vision: solo una imagen PNG o JPEG por peticion y sin soporte de video; el autor solo probo la entrada de imagen en el build de 4 bits, no en este de 8 bits.
- Licencia Apache 2.0 en este repo, pero la licencia del modelo base Cloudflare/clef-2 no consta en la informacion disponible; hay que verificarla antes de un uso comercial.
- El runtime requiere `mlx-vlm>=0.8.4` y Apple Silicon; no hay ruta de despliegue en GPU NVIDIA documentada para este build (solo GGUF en llama.cpp).
- Los avisos de actualizacion del autor indican que el servidor HTTP `/v1/systemone` tenia fallos corregidos en versiones posteriores del runtime: si se actualiza, hay que refrescar los ficheros del runtime y detener el servidor previo.
- No hay informacion sobre sesgos, riesgo de alucinacion (no aplica generacion, pero las probabilidades no estan documentadas como calibradas) ni limites de contexto.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build 3-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build 6-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Clef-2-GGUF
- Receta LayerFit de referencia: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Sitio del autor: https://netprojects.com
