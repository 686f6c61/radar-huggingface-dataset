# netprojects/Clef-2-LayerFit-MLX-4bit

## Resumen

Clef-2-LayerFit-MLX-4bit es una cuantizacion de 4 bits del modelo de decision Cloudflare/clef-2, preparada por NetProjects para Apple Silicon mediante la libreria MLX. El modelo base es un Qwen4-35B-A3B ajustado por Cloudflare al que se le anade una cabeza de esquema conjunta (joint schema head) que devuelve, en un unico forward pass, una probabilidad para cada opcion permitida de cada pregunta tipada (`noul` si/no, `choice`, `score`) sin generar texto libre.

La relevancia de esta variante es practica: permite ejecutar un modelo de decision de gran tamano en equipos Mac con memoria unificada, manteniendo los pesos criticos (atencion, expertos compartidos, hyper-connections y embeddings) en 8 bits y comprimiendo solo los expertos enrutados con la receta LayerFit. Incluye pesos de vision para aceptar una imagen PNG o JPEG junto al texto, y un runtime propio (`clef2_mlx`) con servidor HTTP en `/v1/systemone`.

El repositorio ocupa 34,9 GB y se distribuye en formato safetensors para MLX. La model card reporta que, frente a la referencia MLX BF16, mantiene la misma opcion top en el 97,3% de las preguntas con una brecha media de probabilidad de 0,022.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) con joint schema head; tag `qwen4_moe` |
| Parametros totales | no disponible (la model card no declara el recuento; el tag de arquitectura indica Qwen4-35B-A3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (LayerFit: pesos de uso por token en 8-bit, expertos enrutados comprimidos a 4-bit con matriz de importancia; joint head en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existe variante GGUF en netprojects/Clef-2-GGUF |
| Libreria | mlx |
| Pipeline | text-classification |
| Tamano del repo | 34,9 GB |
| Modelo base | Cloudflare/clef-2 |
| Fecha de creacion | 12 de diciembre de 2026 |
| Ultima actualizacion | 16 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-2 es un backbone Qwen4-35B-A3B (arquitectura MoE) ajustado para funcionar como modelo de decision, al que Cloudflare anade una joint schema head. En lugar de generar texto, el modelo recibe un estado (cualquier JSON o texto) y un conjunto de preguntas tipadas, y devuelve en un solo forward pass una distribucion de probabilidad sobre las opciones permitidas de cada pregunta. La cabeza lee filas de tokens de opcion de la capa de salida.

La variante de NetProjects aplica la receta LayerFit de sus builds Qwen4-35B-A3B: los pesos que usa cada token (atencion, expertos compartidos, hyper-connections y embeddings) permanecen en 8 bits, y solo los expertos enrutados se comprimen a 4 bits, redondeados con una matriz de importancia medida sobre los pesos BF16 de Clef-2. La joint schema head se distribuye sin cambios en BF16 (`joint_head.safetensors`) y la capa de salida permanece en 8 bits. La cabeza MTP se omite porque Clef-2 no genera texto.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; esa informacion corresponde a la model card de Cloudflare/clef-2, no incluida en la informacion disponible.

## Capacidades

- Clasificacion y decision estructurada: responde preguntas tipadas (`noul` si/no, `choice` multiclase y `score` con criterios ordenados) devolviendo probabilidades por opcion.
- Evaluacion conjunta: todas las preguntas de una peticion se resuelven en un unico forward pass, sin generacion de texto.
- Entrada multimodal: acepta una imagen PNG o JPEG en linea junto al texto (pesos de vision incluidos, sin `mmproj` en MLX); no admite video.
- Entrada de estado flexible: el estado puede ser texto libre o JSON arbitrario.
- Servidor HTTP local: runtime `clef2_mlx` con endpoint `/v1/systemone`.
- Integracion con `mlx-vlm` 0.8.4 y, si esta instalado oMLX, uso de su runtime Qwen4.
- No soporta tool calling, agentes multi-paso ni generacion de texto; la model card indica explicitamente que Clef-2 no genera texto.

## Casos de uso

- Triaje de tickets de soporte: el ejemplo de la model card envia el mensaje del cliente como estado y pregunta por `intent` (refund, shipping, other), `angry` (si/no) y `urgency` (score de cuatro niveles), obteniendo todas las etiquetas en una sola pasada.
- Clasificacion de resenas y feedback: el smoke set de la model card incluye resenas; el modelo permite etiquetar sentimiento, categoria y severidad con probabilidades calibradas por opcion.
- Enrutado de peticiones en un backend: usar `choice` para decidir a que cola o endpoint derivar una solicitud JSON, aprovechando que la salida es una probabilidad y no texto libre.
- Moderacion y deteccion de riesgo: preguntas `noul` sobre presencia de contenido prohibido o `score` de gravedad, con umbral configurable sobre la probabilidad devuelta.
- Inspeccion visual ligera: el ejemplo de la model card clasifica el color dominante de una imagen PNG o JPEG adjunta; sirve para verificaciones simples de imagen combinadas con texto.
- Extraccion de campos estructurados desde JSON: pasar un registro como estado y preguntas `choice`/`score` para normalizar campos (tipo, prioridad, categoria) sin necesidad de un LLM generativo.
- Servicio local en Mac: desplegar en un MacBook Pro con `clef2 serve` para prototipos o procesamiento offline de datos sensibles que no deben salir de la maquina.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comprobaciones internas de fidelidad frente a la referencia MLX BF16:

| Build | Tamano | Misma opcion top que MLX BF16 | Brecha media de probabilidad |
|---|---|---|---|
| LayerFit MLX 3-bit | 30,6 GB | 97,3% | 0,034 |
| LayerFit MLX 4-bit (este repo) | 34,9 GB | 97,3% | 0,022 |
| LayerFit MLX 6-bit | 48,2 GB | 97,3% | 0,012 |
| LayerFit MLX 8-bit | 61,4 GB | 100,0% | 0,008 |

En el smoke test de texto del runtime, 36 de 37 opciones coincidieron con la referencia MLX BF16, con una brecha maxima media de probabilidad de 0,0218. En la prueba de imagen en un M5 Max, el servidor selecciono el color correcto en imagenes rojas, azules y rojas repetidas (0,998 cada una), y el control de facturacion se mantuvo en 0,9964 antes y despues de las imagenes. La propia model card advierte que este smoke test no mide precision general en imagenes.

## Requisitos de hardware

- VRAM/memoria: el repo ocupa 34,9 GB en disco; en Apple Silicon se carga en memoria unificada. No se dispone de una cifra oficial de VRAM pico.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente para 34,9 GB de pesos mas overhead del runtime; la model card cita pruebas en un MacBook Pro M5 Max con MLX 0.32.5.
- GPU consumer: no esta pensado para GPU NVIDIA; el formato es MLX (Apple Silicon). Para llama.cpp existe la variante GGUF Q4_K_M en netprojects/Clef-2-GGUF.
- Despliegue: `clef2 serve` (runtime `clef2_mlx` incluido en el repo), `mlx-vlm>=0.8.4`, oMLX si esta instalado. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La model card no publica cifras de latencia ni tokens por segundo (el modelo no genera texto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-4bit (este repo) | no disponible (backbone Qwen4-35B-A3B) | no disponible | Modelo de decision multimodal (texto + imagen), 4-bit MLX | Apache 2.0 | Hugging Face, 259 descargas, 3 likes |
| Cloudflare/clef-2 | no disponible | no disponible | Modelo de decision original en BF16 | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| Clef-2-LayerFit-MLX-8bit | no disponible | no disponible | Misma receta, 8-bit, 61,4 GB | Apache 2.0 | Hugging Face (netprojects) |
| Clef-2-GGUF | no disponible | no disponible | Variante GGUF Q4_K_M para llama.cpp | no disponible en la informacion proporcionada | Hugging Face (netprojects) |

No se dispone de datos de benchmarks ni de modelos comparables de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- No genera texto: es un modelo de decision que devuelve probabilidades por opcion; no sirve para tareas generativas, tool calling ni agentes.
- Solo admite una imagen PNG o JPEG en linea por peticion; no soporta video ni rutas locales o URL web para imagenes (debe enviarse data URI).
- El smoke test de imagen es muy limitado (colores solidos) y la model card advierte explicitamente que no mide precision general en imagenes.
- La verificacion frente a PyTorch se hizo capa a capa comparando la cabeza de decision con la de Cloudflare usando los mismos hidden states; no se ejecuto el modelo completo en PyTorch.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base Cloudflare/clef-2, no disponibles en la informacion proporcionada.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Requiere Apple Silicon y MLX; en otros entornos hay que usar la variante GGUF.
- Al ser una cuantizacion de 4 bits, existe una brecha media de probabilidad de 0,022 frente a BF16 y un 2,7% de preguntas donde la opcion top difiere; en decisiones sensibles a umbrales conviene validar con el build de 8 bits.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de calibracion deficiente de probabilidades en dominios fuera de distribucion; no hay datos publicados al respecto.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Variante 3-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Variante 6-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- Variante GGUF: https://huggingface.co/netprojects/Clef-2-GGUF
- Build de referencia Qwen4-35B-A3B LayerFit MLX: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Sitio del autor: https://netprojects.com
