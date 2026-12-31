# netprojects/Clef-2-LayerFit-MLX-3bit

## Resumen

Clef-2-LayerFit-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Cloudflare/clef-2, publicada por NetProjects el 12 de diciembre de 2026. Clef-2 no es un modelo generativo: es un "decision model" construido sobre un backbone Qwen4-35B-A3B (arquitectura MoE) más una cabeza de esquema conjunta de Cloudflare. El usuario envía un estado (texto o JSON arbitrario) y preguntas tipadas (`noul` sí/no, `choice`, `score`), y el modelo devuelve una probabilidad para cada opción permitida de cada pregunta en un único forward pass, sin generar texto.

La relevancia de esta build concreta es que permite ejecutar un modelo de decisión de gran tamaño en Apple Silicon con un consumo de memoria reducido (30,6 GB de repo frente a 61,4 GB de la build de 8 bits), manteniendo según el autor el 97,3 % de coincidencia con la opción top de la referencia MLX BF16 y una brecha media de probabilidad de 0,034. La receta LayerFit mantiene en 8 bits los pesos que usa cada token (atención, expertos compartidos, hyper-connections, embeddings) y solo comprime los expertos enrutados, redondeados con una matriz de importancia medida sobre los pesos BF16 originales de Clef-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (backbone Qwen4-35B-A3B) + cabeza de esquema conjunta de Cloudflare; runtime MLX |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (el backbone de referencia es A3B, pero no se confirma en esta ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (LayerFit: atención, expertos compartidos, hyper-connections y embeddings en 8 bits; solo expertos enrutados comprimidos a 3 bits; cabeza conjunta en BF16; capa de salida en 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repo de 30,6 GB |
| Pipeline | text-classification |
| Entrada multimodal | texto + una imagen PNG o JPEG inline por petición (pesos de visión incluidos; sin `mmproj` en MLX) |
| Modelo base | Cloudflare/clef-2 |
| Libreria | mlx (compatible con mlx-vlm >= 0.8.4) |

## Arquitectura y entrenamiento

Clef-2 parte de un backbone Qwen4-35B-A3B, un transformer con mezcla de expertos, y le añade una cabeza de esquema conjunta ("joint schema head") de Cloudflare que produce, en un solo forward pass, una distribución de probabilidad sobre las opciones de cada pregunta tipada. La cabeza conjunta se distribuye sin cambios en BF16 (`joint_head.safetensors`) y lee las filas de tokens de opción de la capa de salida, que permanece en 8 bits. La cabeza MTP (multi-token prediction) se elimina porque Clef-2 no genera texto.

La cuantización LayerFit de NetProjects sigue la receta aplicada a sus builds Qwen4-35B-A3B LayerFit MLX: los pesos que participan en cada token se mantienen en 8 bits y solo los expertos enrutados se comprimen a 3 bits, con redondeo guiado por una matriz de importancia medida sobre los propios pesos BF16 de Clef-2. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni sobre si hubo RLHF o DPO; el autor remite a la model card de Cloudflare para el entrenamiento y los benchmarks del modelo original.

## Capacidades

- Clasificación y decisión estructurada: devuelve probabilidades para cada opción de preguntas de tipo `noul` (sí/no), `choice` (elección entre criterios) y `score` (puntuación sobre una escala de criterios), todo en un único forward pass.
- Procesamiento de estado arbitrario: acepta como entrada cualquier texto o JSON, lo que permite pasar contexto estructurado (tickets, pedidos, mensajes) sin plantillas rígidas.
- Entrada de imagen: acepta una imagen PNG o JPEG inline (data URI) por petición junto al texto; los pesos de visión están incluidos y no requieren descargar `mmproj` en MLX. El autor probó la entrada de imagen en la build de 4 bits, no específicamente en la de 3 bits.
- Servidor HTTP local: el runtime `clef2_mlx` expone un endpoint `/v1/systemone` que recibe estado y preguntas en JSON y devuelve las respuestas con sus probabilidades.
- Integración Python: clase `ClefMLX` (`from clef2_mlx.engine_mlx import ClefMLX`) con método `systemone(request)`.
- Sin generación de texto: no produce respuestas en lenguaje natural, solo puntuaciones por opción.
- Sin soporte de vídeo ni de múltiples imágenes por petición.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo específico.

## Casos de uso

- Enrutamiento de tickets de soporte: se envía el mensaje del cliente como estado y preguntas `choice` sobre intención (reembolso, envío, otro) y `noul` sobre si el cliente está enfadado; el modelo devuelve probabilidades por opción en un solo paso, lo que permite umbralizar y escalar automáticamente los casos con baja confianza.
- Triaje de urgencia: con preguntas de tipo `score` sobre una escala (baja, media, alta, crítica), se obtiene una distribución de urgencia que puede alimentar una cola de priorización sin necesidad de generar texto explicativo.
- Moderación y clasificación de contenido: al aceptar JSON arbitrario como estado, se pueden pasar metadatos y texto de una publicación y preguntar por categorías de riesgo con probabilidades calibradas para decidir entre aprobar, revisar o bloquear.
- Inspección visual básica en local: con una imagen PNG o JPEG inline y una pregunta `choice` (por ejemplo, color o presencia de un objeto), el modelo clasifica la imagen sin salir del equipo; el autor verificó este flujo con imágenes rojas y azules en la build de 4 bits.
- Clasificación de documentos estructurados: pasar un JSON de pedido o factura como estado y preguntar por anomalías (`noul`) o categoría (`choice`) permite construir pipelines de auditoría que no dependen de un LLM generativo y evitan el coste de decodificación.
- Evaluación de decisiones en aplicaciones de Apple Silicon: al ejecutarse con MLX y ocupar 30,6 GB de repo, es adecuado para prototipos y servicios locales en Mac con memoria unificada amplia, con el servidor `/v1/systemone` como API interna.

## Benchmarks y rendimiento

El autor publica una comparativa entre builds MLX respecto a la referencia MLX BF16 (no se han publicado resultados de benchmarks estándar como MMLU o HumanEval en la información disponible):

| Build | Tamano | Coincidencia con opción top de MLX BF16 | Brecha media de probabilidad |
|---|---|---|---|
| LayerFit MLX 3-bit (este repo) | 30,6 GB | 97,3 % | 0,034 |
| LayerFit MLX 4-bit | 34,9 GB | 97,3 % | 0,022 |
| LayerFit MLX 6-bit | 48,2 GB | 97,3 % | 0,012 |
| LayerFit MLX 8-bit | 61,4 GB | 100,0 % | 0,008 |

Pruebas de humo adicionales reportadas por el autor: en la build de 4 bits sobre un MacBook Pro M5 Max, el servidor HTTP acertó el color en imágenes rojas, azules y rojas repetidas (0,998 cada una), mientras el control de facturación se mantuvo en 0,9964 antes y después de las imágenes. En la suite de texto, 36 de 37 elecciones coincidieron con la referencia MLX BF16 con una brecha máxima media de probabilidad de 0,0218. El propio autor advierte que esta prueba de humo no mide precisión general en imágenes.

## Requisitos de hardware

- Almacenamiento: 30,6 GB para los pesos de la build de 3 bits.
- Memoria: no se publica una cifra de VRAM; en Apple Silicon la memoria unificada debe cubrir los pesos más el overhead de MLX. El autor probó el runtime en un MacBook Pro M5 Max con MLX 0.32.5.
- GPU: orientado a Apple Silicon (MLX). No se documenta soporte para GPU NVIDIA ni CUDA.
- GPU de consumo: no hay datos de ejecución en GPU de consumo; en Mac, la viabilidad depende de la memoria unificada disponible.
- Despliegue: runtime `clef2_mlx` con servidor HTTP (`clef2 serve --model Clef-2-3bit --port 8091`), compatible con `mlx-vlm>=0.8.4`; si está instalado oMLX, `clef2_mlx` usa su runtime Qwen4. Para llama.cpp, el autor remite a la build GGUF `netprojects/Clef-2-GGUF` (Q4_K_M nativo con proyector BF16 opcional).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2-LayerFit-MLX-3bit | no disponible | no disponible | 97,3 % coincidencia top con MLX BF16; brecha media 0,034 | Apache 2.0 | Hugging Face (MLX) |
| Clef-2-LayerFit-MLX-4bit | no disponible | no disponible | 97,3 % coincidencia; brecha 0,022 | Apache 2.0 | Hugging Face (MLX) |
| Clef-2-LayerFit-MLX-8bit | no disponible | no disponible | 100,0 % coincidencia; brecha 0,008 | Apache 2.0 | Hugging Face (MLX) |
| Cloudflare/clef-2 (BF16, base) | no disponible | no disponible | referencia | Apache 2.0 | Hugging Face |
| Clef-2-GGUF (Q4_K_M) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (llama.cpp) |

No se dispone de datos de benchmarks ni de parámetros de otros modelos de decisión comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, solo probabilidades por opción; no sirve para tareas de generación, resumen o diálogo.
- La cabeza MTP se ha eliminado deliberadamente, por lo que no hay decodificación especulativa ni generación token a token.
- La brecha media de probabilidad de 0,034 frente a la referencia BF16 implica que las probabilidades no son idénticas a las del modelo original; en aplicaciones con umbrales ajustados conviene recalibrar.
- La entrada de imagen se probó en la build de 4 bits, no en la de 3 bits; el propio autor indica que la prueba de humo no mide precisión general en imágenes.
- Solo se admite una imagen PNG o JPEG inline por petición; no hay soporte de vídeo ni de rutas locales o URL web para imágenes.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- No se documentan idiomas soportados, sesgos conocidos ni riesgos de alucinación; al tratarse de un clasificador, el riesgo principal es la calibración incorrecta de probabilidades.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la model card de Cloudflare/clef-2 para condiciones del modelo base.
- El runtime requiere `mlx-vlm>=0.8.4` y está orientado a Apple Silicon; no hay soporte documentado para CUDA.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build MLX 4-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build MLX 6-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Build MLX 8-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Clef-2-GGUF
- Receta LayerFit de referencia: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Sitio del autor: https://netprojects.com
