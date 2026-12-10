# tanphongsudo/qwen3vl-2b-vlm-ocr-exp7-repaired3614-wise065

## Resumen

El modelo `tanphongsudo/qwen3vl-2b-vlm-ocr-exp7-repaired3614-wise065` es un ajuste fino (fine-tuning) del modelo vision-lenguaje Qwen3-VL-2B-Instruct, desarrollado por el usuario tanphongsudo. Está especializado en extracción estructurada de documentos en vietnamita, concretamente en dos tareas: generación de JSON guiado por esquema (Schema-Guided JSON) y inducción de esquemas (Schema Induction). El modelo se distribuye como un merge de pesos en precisión completa `bfloat16`, no como un adaptador LoRA separado.

El modelo parte de Qwen3-VL-2B-Instruct, un transformer multimodal de aproximadamente 2.130 millones de parámetros que procesa imágenes y texto para generar respuestas. El ajuste se ha realizado con LoRA de rango 16 sobre las capas del modelo de lenguaje (llm_only), con un factor de escala alpha de 0.65, resolución nativa y un dataset de 3.614 ejemplos etiquetados como HTML30_repaired más V2. El resultado se ha fusionado en un checkpoint único de 16 bits.

La relevancia de este modelo es acotada: se trata de un experimento de ajuste fino orientado a una tarea muy específica (OCR y extracción de documentos vietnamitas) publicado sin métricas de evaluación, sin licencia declarada y sin descargas. Es útil como referencia para quienes trabajen en pipelines de extracción documental en vietnamita o quieran reproducir la receta de fine-tuning sobre Qwen3-VL-2B, pero no debe considerarse un modelo listo para producción sin una evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL), 28 capas con self-attention completa |
| Parametros totales | 2.127.532.032 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Solo se distribuye en bfloat16 (merged 16-bit); no se publican versiones GGUF, AWQ ni GPTQ |
| Idiomas soportados | Vietnamita (vi) e ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct (revision 89644892e4d85e24eaac8bacfd4f463576704203) |
| Tipo de exportacion | merged (no adaptador LoRA) |
| Tamano del repositorio | 4,3 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL en su variante de 2B parámetros: un encoder visual acoplado a un transformer de lenguaje de 28 capas con self-attention completa. El ajuste fino se realizó exclusivamente sobre el componente de lenguaje (`llm_only`), manteniendo el encoder visual congelado, mediante LoRA de rango 16 y alpha 0.65. Los pesos resultantes se fusionaron en un checkpoint `bfloat16` de precisión completa, de ahí el tamaño de 4,3 GB del repositorio.

El entrenamiento se llevó a cabo sobre un conjunto de 3.614 ejemplos denominado "HTML30_repaired + V2", a resolución nativa de imagen y con la semilla S0. La model card no especifica el número total de tokens, la composición detallada del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio ajuste LoRA fusionado.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline `image-text-to-text`).
- Extracción estructurada de documentos: conversión de imágenes de documentos a JSON guiado por esquema.
- Inducción de esquemas: inferencia de la estructura de un documento sin esquema previo.
- OCR orientado a documentos en vietnamita, con soporte secundario de inglés.
- Conversación multi-turno (tag `conversational`).
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documenta soporte explícito de tool calling, function calling ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Digitalización de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con los campos definidos por el esquema, lo que permite alimentar directamente sistemas de contabilidad o ERP.
- Extracción de datos de formularios administrativos: útil para pipelines de back-office que necesitan convertir formularios escaneados en vietnamita a estructuras de datos normalizadas.
- Inducción de esquemas en documentos desconocidos: cuando no existe un esquema predefinido, el modelo puede proponer la estructura de campos del documento para su posterior validación humana.
- Procesamiento de documentos en pipelines OCR + LLM: puede actuar como etapa de estructuración sobre la salida de un motor OCR clásico o directamente sobre la imagen.
- Prototipado rápido de extracción documental: al ser un modelo de 2B parámetros, permite iterar en local sobre conjuntos pequeños de documentos antes de escalar a modelos mayores.
- Investigación en fine-tuning multimodal: sirve como referencia reproducible de una receta LoRA r16 con alpha 0.65 sobre Qwen3-VL-2B para tareas de extracción estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,3 GB solo para pesos, más el overhead del encoder visual, caché KV y activaciones; en la práctica se recomienda un mínimo de 8 GB de VRAM.
- GPU recomendadas: NVIDIA RTX 3090, RTX 4090, A100 o H100 para mayor throughput; el modelo cabe en GPUs de consumo con 8-12 GB.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en bfloat16; en cuantizaciones de 8 o 4 bits (no publicadas) cabría en GPUs de 6 GB.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI si soportan la arquitectura Qwen3-VL; llama.cpp u Ollama requerirían conversión a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Qwen3-VL-2B fine-tuned) | 2,13 B | No disponible | vi, en | No disponible | safetensors (bf16) |
| Qwen/Qwen3-VL-2B-Instruct | 2,13 B | No disponible en la informacion | Multilingue | No disponible en la informacion | safetensors |
| Qwen2.5-VL-3B-Instruct | ~3 B | 32k (segun documentacion publica de Qwen) | Multilingue | Apache 2.0 (segun Qwen) | safetensors, GGUF |

La comparación con alternativas de la misma categoría queda limitada porque la model card no aporta datos de contexto, licencia ni rendimiento del modelo base. El modelo base Qwen3-VL-2B-Instruct es la referencia directa; cualquier comparación cuantitativa exigiría evaluar ambos sobre el mismo conjunto de documentos vietnamitas.

## Limitaciones y advertencias

- No se declara licencia: el uso comercial queda en un limbo legal hasta que el autor o el titular de los derechos del modelo base lo aclaren.
- Sin métricas de evaluación publicadas: no hay evidencia cuantitativa de la calidad de la extracción ni de posibles regresiones frente al modelo base.
- Especialización estrecha: el ajuste se centra en documentos vietnamitas; el rendimiento en otros idiomas o dominios no está documentado.
- Riesgo de alucinación en campos JSON: como todo modelo generativo, puede inventar valores o claves no presentes en el documento, por lo que requiere validación posterior.
- Dataset de entrenamiento pequeño (3.614 ejemplos) y no documentado en detalle: posible sobreajuste al formato HTML30_repaired y sesgo hacia ese tipo de documentos.
- Sin versiones cuantizadas publicadas: dificulta el despliegue en entornos con VRAM limitada sin trabajo adicional de conversión.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- El tag `endpoints_compatible` no garantiza que el modelo funcione en producción sin pruebas previas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanphongsudo/qwen3vl-2b-vlm-ocr-exp7-repaired3614-wise065
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Revision fijada del modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct/tree/89644892e4d85e24eaac8bacfd4f463576704203
- Configuracion de la submission: https://huggingface.co/tanphongsudo/qwen3vl-2b-vlm-ocr-exp7-repaired3614-wise065/blob/main/submission_config.json
