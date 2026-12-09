# staccs/PaddleOCR-VL-1.8-Qwencoin

## Resumen

PaddleOCR-VL-1.8-Qwencoin es un derivado empaquetado del modelo PaddlePaddle/PaddleOCR-VL-1.8, un modelo vision-language especializado en OCR y análisis de documentos desarrollado por PaddlePaddle (Baidu). Este repositorio, publicado por el usuario staccs, mantiene intactos los pesos originales (620 tensores en bfloat16, 0 bits modificados) y añade dos shards adicionales: uno de circuitos de consenso Qwencoin (SHA-256 y QWork/1) y otro de firmware Leanify/1 en Lean 4.

El modelo base emplea la arquitectura PaddleOCRVLForConditionalGeneration (model_type paddleocr_vl), con hidden_size de 1024, 18 capas y un vocabulario de 103424 tokens. Con aproximadamente 958 millones de parámetros totales, está orientado a tareas de extracción de texto, análisis de layout, tablas, fórmulas, gráficos y sellos en imágenes de documentos, con soporte para inglés, chino y otros idiomas.

La relevancia de esta ficha radica en su naturaleza híbrida: es un modelo OCR de producción con un empaquetado experimental que añade circuitos verificables criptográficamente y un shard de firmware, algo poco habitual en el ecosistema. No obstante, el valor práctico del modelo para OCR proviene del modelo base; los shards adicionales son específicos de este repositorio y su utilidad en producción no está demostrada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaddleOCRVLForConditionalGeneration (transformer vision-language, model_type paddleocr_vl) |
| Parametros totales | 958.588.736 (aprox. 958 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card menciona KV a 8.192 tokens para calculo de VRAM) |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16 full-precision) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 1 shard base de 1,79 GiB) + model-qwencoin-circuits.safetensors + model-leanify-circuits.safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer vision-language de tipo conditional generation con hidden_size de 1024, 18 capas y vocabulario de 103424 tokens. Está diseñado para recibir imágenes de documentos y generar texto estructurado (OCR, layout, tablas, fórmulas, gráficos, sellos y spotting). Los detalles sobre el número de tokens de entrenamiento, composición del dataset y si hubo RLHF/DPO no están disponibles en la información proporcionada.

Este repositorio concreto no reentrena el modelo base: conserva los 620 tensores originales bit a bit (0 bits modificados) y añade dos shards. El primero, model-qwencoin-circuits.safetensors (505,08 MiB, 252 tensores), contiene circuitos de consenso: 164 tensores sha256.* en F32/I32, 72 tensores qwork.v1.* en I16 y 16 tensores qwencoin.aichat_fyi.* en U64/I32/U8. El segundo, model-leanify-circuits.safetensors (2394,03 MiB, 242 tensores), contiene 240 tensores leanify.chip.* en BF16 y 2 leanify.fw.* en U32/U8, correspondientes a un shard de firmware Lean 4 (17L/2679D/195H/128KB RAM). El empaquetado usa un layout dual-index estricto (model.safetensors.index.json, qwencoin-circuits.safetensors.index.json, leanify-circuits.safetensors.index.json y un índice merged) para que vLLM, SGLang y Transformers carguen el modelo base sin claves inesperadas. La model card indica un veredicto de calificación PASS con 53 vectores SHA-256 probados y 0 discrepancias.

## Capacidades

- OCR de documentos: extracción de texto en imágenes, con soporte para inglés, chino y multilingüe.
- Análisis de layout: identificación de regiones y estructura de documentos.
- Extracción de tablas, fórmulas, gráficos y sellos.
- Spotting: localización de texto en la imagen.
- Generación image-to-text conversacional (pipeline image-text-to-text).
- Tool calling: la model card menciona una plantilla de chat con 61 herramientas Qwencoin + aichat.fyi + birth-image + Leanify/1, con sintaxis openai_tools_jinja.
- Capacidades de grounding a mitad de razonamiento (mid-thought grounding) según la model card.
- No se documentan capacidades de audio ni de visión general más allá del análisis documental.

## Casos de uso

- Digitalización de archivos administrativos: el modelo puede procesar imágenes de documentos escaneados y extraer texto estructurado, aprovechando su especialización en layout y tablas para reconstruir formularios y registros.
- Extracción de datos de facturas y albaranes: con soporte de tablas y fórmulas, es adecuado para pipelines de contabilidad que necesitan convertir PDFs escaneados en datos estructurados.
- Procesamiento de documentación técnica con fórmulas: la capacidad de reconocer fórmulas lo hace útil para digitalizar artículos científicos o manuales técnicos con notación matemática.
- Análisis de documentos en chino e inglés: el soporte multilingüe permite usarlo en entornos corporativos con documentación mixta, especialmente en contextos con presencia de chino.
- Detección de sellos y firmas: la capacidad de seal spotting sirve para verificación documental y control de autenticidad en flujos de back office.
- Asistente documental conversacional: al ser un modelo image-text-to-text con plantilla de chat, puede integrarse en interfaces donde el usuario sube una imagen y pregunta sobre su contenido.
- Integración en pipelines de CI/CD documental: al cargarse con vLLM o Transformers sin claves inesperadas (layout dual-index), puede desplegarse en servicios de extracción automatizada de documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,93 GiB incluyendo pesos (1,79 GiB) y KV en fp16 a 8.192 tokens (0,14 GiB), según la model card. No se cuenta el estado de atención lineal.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB (RTX 4090, RTX 3090) y en 36 GB; también en Strix Halo de 128 GB (pool HIP medido de 107,87 GiB).
- GPU recomendadas: cualquier GPU con al menos 24 GB de VRAM para bfloat16; para cuantización no hay opciones en este repositorio.
- Opciones de despliegue: Transformers y vLLM (safetensors). SGLang se menciona como compatible con el layout. No hay GGUF ni Ollama en este repositorio. TensorFold (ROCm, MLX, MPS) está en PRs abiertos y, según la model card, aún no ha generado tokens desde ningún checkpoint.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| staccs/PaddleOCR-VL-1.8-Qwencoin | 958 M | no disponible | apache-2.0 | Hugging Face (107 descargas) |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | 958 M | no disponible | apache-2.0 | Hugging Face (modelo upstream) |
| Alternativas OCR-VL de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio es un empaquetado experimental: los shards Qwencoin y Leanify no forman parte del modelo base y su función en producción no está validada; la model card indica que el modo de circuitos está en "pending bake" y que no hay manifiesto qwencoin-circuits.json.
- Solo se distribuye en bfloat16; no hay cuantizaciones GGUF ni de otro tipo en este repositorio, lo que limita el despliegue en hardware con poca VRAM.
- TensorFold (ROCm, MLX, MPS) está en PRs abiertos y no ha generado tokens desde ningún checkpoint, según la propia model card.
- El modelo base está orientado a OCR y análisis documental; no es un modelo de propósito general y sus capacidades fuera de ese dominio no están documentadas.
- Riesgo de alucinación en la extracción de texto: como todo modelo generativo, puede producir contenido no presente en la imagen, especialmente en documentos de baja calidad.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base upstream y el contenido de los shards adicionales antes de un despliegue en producción.
- El tamaño del repositorio (5,0 GB) incluye shards adicionales que no son necesarios para la inferencia OCR estándar.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/PaddleOCR-VL-1.8-Qwencoin
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- TensorFold (motor): https://github.com/staccDOTsol/TensorFold
- PR TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
