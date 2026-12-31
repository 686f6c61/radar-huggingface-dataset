# netprojects/Clef-2-LayerFit-MLX-4bit

## Resumen

Clef-2-LayerFit-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo de decisión Cloudflare/clef-2, publicada por netprojects el 12 de diciembre de 2026 y pensada para Apple Silicon. Clef-2 no es un modelo generativo: recibe un estado (texto o JSON) y un conjunto de preguntas tipadas (`noul` sí/no, `choice` de opción múltiple y `score` ordinal) y devuelve, en un único pase hacia delante, una probabilidad para cada opción permitida de cada pregunta, sin generar texto.

El modelo parte de un backbone Qwen4-35B-A3B (arquitectura MoE) afinado por Cloudflare sobre el que se añade una cabeza de esquema conjunta ("joint schema head") que produce las distribuciones de probabilidad sobre las opciones. La receta LayerFit de netprojects mantiene en 8 bits los pesos que usa cada token (atención, expertos compartidos, hyper-connections y embeddings) y comprime únicamente los expertos enrutados a 4 bits, con una matriz de importancia medida sobre los pesos BF16 originales de Clef-2.

La relevancia práctica está en el despliegue local en Mac: el repo ocupa 34,9 GB y, según el autor, conserva el 97,3 % de las respuestas top respecto a la referencia MLX BF16 con una brecha media de probabilidad de 0,022. Incluye además el runtime `clef2_mlx`, con un servidor HTTP `/v1/systemone` y soporte experimental de una imagen PNG o JPEG por petición. La cabeza de esquema se distribuye sin cambios en BF16 y la cabeza MTP se omite porque el modelo no genera texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) con cabeza de esquema conjunta para clasificación multi-pregunta |
| Parametros totales | 35B (denominación del backbone Qwen4-35B-A3B; recuento de parámetros del repo sin verificar) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según la denominación del backbone) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (LayerFit: expertos enrutados a 4 bits, resto de pesos a 8 bits, cabeza conjunta en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca MLX); existe build GGUF Q4_K_M en netprojects/Clef-2-GGUF para llama.cpp |
| Tarea | text-classification (modelo de decisión, no generativo) |
| Entrada multimodal | Texto más una imagen PNG o JPEG por petición (pesos de visión incluidos; vídeo no soportado) |
| Runtime | `clef2_mlx` v0.2.0, servidor `/v1/systemone`, compatible con mlx-vlm 0.8.4 |
| Tamaño del repositorio | 34,9 GB |
| Hardware probado | MacBook Pro M5 Max, MLX 0.32.5 |

## Arquitectura y entrenamiento

Clef-2 se construye sobre un backbone Qwen4-35B-A3B (transformer con mezcla de expertos, 35B de parámetros totales y aproximadamente 3B activos) afinado por Cloudflare. Sobre el backbone se coloca una cabeza de esquema conjunta que lee las filas de tokens de opción de la capa de salida y devuelve, en un solo pase, las probabilidades de todas las opciones de todas las preguntas enviadas. El modelo no dispone de decodificación generativa; por eso netprojects elimina la cabeza MTP (multi-token prediction) del artefacto cuantizado.

La cuantización sigue la receta LayerFit de netprojects, ya aplicada a sus builds de Qwen4-35B-A3B: atención, expertos compartidos, hyper-connections y embeddings permanecen en 8 bits, mientras que solo los expertos enrutados se comprimen a 4 bits. El redondeo se guía con una matriz de importancia medida sobre los propios pesos BF16 de Clef-2. La cabeza conjunta se distribuye intacta en BF16 (`joint_head.safetensors`) y la capa de salida permanece en 8 bits. En cuanto a datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO), la información disponible no los detalla y remite a la model card de Cloudflare/clef-2.

## Capacidades

- Modelo de decisión: responde preguntas tipadas `noul` (sí/no), `choice` (opción múltiple con criterios definidos) y `score` (escala ordinal, por ejemplo low/medium/high/critical) con una probabilidad por opción en un único pase.
- Clasificación multi-pregunta conjunta: varias preguntas se resuelven simultáneamente sobre el mismo estado, con la cabeza de esquema compartida.
- Entrada de estado flexible: acepta texto libre o cualquier JSON como estado de entrada.
- Multimodalidad de entrada limitada: admite una imagen PNG o JPEG por petición (data URI en la lista `images`), con pesos de visión incluidos en la build de 4 bits; no soporta vídeo.
- Servidor HTTP: el runtime `clef2_mlx` expone `/v1/systemone` para integración vía API, y también API Python (`ClefMLX('Clef-2-4bit').systemone(request)`).
- Compatibilidad de ecosistema: funciona con mlx-vlm 0.8.4 estándar; si oMLX está instalado, usa su runtime de Qwen4.
- No soporta generación de texto, tool calling, agentes multi-paso ni modo de razonamiento textual: no es un modelo de chat ni de instrucciones.

## Casos de uso

- Enrutamiento de tickets de soporte: con el ejemplo de la model card, el modelo clasifica en un solo pase la intención (reembolso, envío, otro), si el cliente está enfadado (`noul`) y la urgencia en una escala `score`, lo que permite asignar colas sin generar texto.
- Moderación de contenido: definir preguntas `noul` (por ejemplo, "¿contiene insultos?") y `choice` sobre categorías con umbrales de probabilidad calibrados para filtrar en tiempo real.
- Triaje en dispositivos Apple: el build de 4 bits (34,9 GB) está orientado a Mac con Apple Silicon, por lo que puede ejecutarse localmente en MacBook Pro de gama alta para tareas de clasificación sensibles sin enviar datos a la nube.
- Extracción estructurada de atributos: enviar un JSON de producto o reseña como estado y preguntar la opinión de cada campo con preguntas `choice` o `score`, evitando la fragilidad de los parsers sobre salidas generativas.
- Control de calidad en pipelines de datos: puntuar con `score` la calidad o toxicidad de documentos antes de entrenar o indexar, aprovechando que toda la decisión sale en un único forward pass.
- Verificación mínima de imágenes: para cribar imágenes simples (por ejemplo, etiquetar color o presencia de contenido) junto con preguntas de texto; el autor recuerda que la prueba publicada (acierto de color con 0,998 y control de texto con 0,9964) es un smoke test y no mide precisión general de visión.
- Evaluación de decisiones como componente en sistemas RAG o de agentes: usar las probabilidades por opción como señal para ramificar flujos deterministas en lugar de pedir texto a un LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de calidad publicados son pruebas internas de la cuantización frente a la referencia MLX BF16:

| Metrica | Resultado (build 4-bit) |
|---|---|
| Opción top coincidente con MLX BF16 | 97,3 % |
| Brecha media de probabilidad | 0,022 |
| Suite de smoke test de texto (36 de 37 aciertos) | Brecha media máxima de 0,0218 |
| Prueba de imagen en M5 Max (rojo, azul y rojo repetido) | 0,998 de probabilidad en la opción correcta |
| Control de texto durante la prueba de imagen | 0,9964 antes y después |

Comparativa entre builds LayerFit MLX del mismo modelo (según el autor):

| Build | Tamaño | Opción top igual que BF16 | Brecha media |
|---|---|---|---|
| 3-bit | 30,6 GB | 97,3 % | 0,034 |
| 4-bit (este repo) | 34,9 GB | 97,3 % | 0,022 |
| 6-bit | 48,2 GB | 97,3 % | 0,012 |
| 8-bit | 61,4 GB | 100,0 % | 0,008 |

## Requisitos de hardware

- VRAM/unificada estimada: el repo ocupa 34,9 GB, por lo que se necesita un Mac con memoria unificada holgada por encima de esa cifra; el autor no publica cifras exactas de memoria en ejecución.
- Hardware probado: MacBook Pro M5 Max con MLX 0.32.5; la build está orientada exclusivamente a Apple Silicon (MLX).
- GPU consumer: no es un build para GPU NVIDIA/AMD; en ese otro contexto habría que usar la versión GGUF de netprojects/Clef-2-GGUF (Q4_K_M nativo con proyector BF16 opcional) con llama.cpp.
- Opciones de despliegue: servidor HTTP incluido `clef2 serve --model Clef-2-4bit --port 8091` (endpoint `/v1/systemone`), API Python `clef2_mlx.engine_mlx.ClefMLX`, y compatibilidad con mlx-vlm 0.8.4 estándar.
- Latencia y throughput: no disponibles; el autor solo indica que el modelo resuelve todas las preguntas en un único forward pass, lo que reduce el coste frente a esquemas generativos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / despliegue |
|---|---|---|---|---|
| Clef-2-LayerFit-MLX-4bit (este repo) | 35B totales, ~3B activos (denominación Qwen4-35B-A3B) | no disponible | Apache 2.0 | MLX safetensors, 34,9 GB, Apple Silicon |
| Cloudflare/clef-2 (BF16 original) | mismo backbone y cabeza conjunta | no disponible | no disponible en la información proporcionada | PyTorch/safetensors |
| Clef-2-LayerFit-MLX-3bit / 6bit / 8bit | mismos parámetros, distinta cuantización | no disponible | Apache 2.0 | MLX, 30,6 / 48,2 / 61,4 GB |
| netprojects/Clef-2-GGUF | mismo backbone, Q4_K_M | no disponible | no disponible en la información proporcionada | GGUF para llama.cpp |

No se han encontrado en la información disponible modelos de decisión comparables de la misma categoría (salida de probabilidades sobre esquemas tipados sin generación de texto) para ampliar la comparativa.

## Limitaciones y advertencias

- No es un modelo generativo ni de chat: no produce texto, no soporta tool calling ni razonamiento multi-paso; debe usarse exclusivamente para las preguntas tipadas (`noul`, `choice`, `score`).
- La licencia Apache 2.0 cubre este artefacto cuantizado, pero el modelo base Cloudflare/clef-2 remite a su propia model card para condiciones y resultados; no se dispone de detalles adicionales sobre la licencia del base en la información proporcionada.
- Sesgos conocidos: no disponibles; los sesgos heredados del backbone Qwen4 y de los datos de entrenamiento de Cloudflare no están documentados aquí.
- Riesgo de alucinación/no calibración: el modelo emite probabilidades; sin umbrales calibrados por dominio, las respuestas pueden ser inseguras. Las cifras de coincidencia del 97,3 % y las brechas de 0,022 se refieren solo a una suite de smoke test de 20 peticiones, no a una evaluación amplia.
- Visión limitada: una sola imagen PNG o JPEG por petición, sin vídeo; la prueba de imagen publicada (0,998 en color rojo/azul) no mide precisión general de visión y el propio autor lo advierte.
- Idiomas: no disponible el listado de idiomas soportados.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; para llama.cpp se requiere el repo GGUF Q4_K_M.
- Riesgo de valores desactualizados: los datos son de diciembre de 2026 y el repo se actualizó el 30 de diciembre de 2026; revisar la model card del autor ante cambios de runtime.
- Al actualizar una instalación existente hay que reemplazar los archivos de runtime para incorporar la entrada de imágenes y el arreglo del servidor HTTP, parando antes el servidor anterior.

## Enlaces

- Repo Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build 3-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Build 6-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Clef-2-GGUF
- Receta LayerFit aplicada a Qwen4-35B-A3B: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Sitio del autor: https://netprojects.com
