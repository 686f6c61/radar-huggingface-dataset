# tanphongsudo/qwen35-2b-vlm-ocr-soup-exp10-050-exp11b-050-dn035

## Resumen
El modelo `tanphongsudo/qwen35-2b-vlm-ocr-soup-exp10-050-exp11b-050-dn035` es un ajuste fino (fine-tuning) de tipo vision-language (VLM) derivado de `Qwen/Qwen3.5-2B`, desarrollado por el usuario tanphongsudo. Su proposito es la extraccion estructurada de documentos vietnamitas, combinando dos tareas: generacion de JSON guiado por esquema (Part 1 Schema-Guided JSON) e induccion de esquemas (Part 2 Schema Induction). El modelo se distribuye como un "merge" en precision de 16 bits (`bfloat16`) de varios experimentos de entrenamiento, lo que sugiere una tecnica de model soup para combinar pesos.

Con 2.213.241.664 parametros totales (aproximadamente 2,2 mil millones) y un repositorio de 4,4 GB, se posiciona como un modelo compacto orientado a OCR y extraccion de documentos, no como un modelo de proposito general. Su pipeline es `image-text-to-text`, lo que indica que acepta imagenes de documentos como entrada y produce texto estructurado. Es relevante para desarrolladores que necesitan procesar documentos vietnamitas con un modelo pequeno que pueda desplegarse en hardware modesto, aunque su licencia no esta declarada y su adopcion actual es nula (0 descargas, 0 likes).

La nomenclatura del repositorio revela una mezcla de pesos: "0.50*Exp10 + 0.50*Exp11b-StructLoss (96 Attn/MLP) + 0.35*Exp10b (54 DeltaNet only)", lo que indica una combinacion de componentes de atencion/MLP y capas DeltaNet, una arquitectura hibrida. El modelo esta pensado para un caso de uso muy especifico y no para conversacion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas de atencion/MLP y DeltaNet (según la receta de mezcla); base Qwen3.5 |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en bfloat16 (merged-16bit); no se documentan otras cuantizaciones |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
El modelo parte de `Qwen/Qwen3.5-2B`, fijado en la revision `15852e8c16360a2fea060d615a32b45270f8a8fc`, y se exporta como un merge en `bfloat16`. La receta de mezcla descrita en la model card combina tres experimentos: 0,50 del Exp10, 0,50 del Exp11b con StructLoss aplicada a 96 capas de atencion/MLP, y 0,35 del Exp10b limitado a 54 capas DeltaNet. Esto sugiere una arquitectura hibrida que integra mecanismos DeltaNet junto con atencion y MLP convencionales, y un entrenamiento con una funcion de perdida estructural (StructLoss) orientada a la salida JSON.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La informacion disponible se limita a la receta de mezcla de pesos y a la metadata de sumision (`submission_config.json`), lo que indica que el modelo se preparo para una competicion o evaluacion especifica de extraccion de documentos. La innovacion principal es el uso de model soup con deltas quirurgicos sobre capas DeltaNet, una estrategia de fusion selectiva de pesos.

## Capacidades
- Extraccion estructurada de documentos vietnamitas: genera JSON guiado por un esquema predefinido a partir de imagenes de documentos.
- Induccion de esquemas: puede inferir la estructura de un documento cuando no se le proporciona un esquema previo.
- OCR y comprension de imagenes de documentos (pipeline image-text-to-text).
- Generacion de texto conversacional (tag `conversational`), aunque orientada al dominio documental.
- Soporte bilingue vietnamita-ingles.
- Tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision: si, limitadas a entrada de imagen para extraccion de texto y estructura.
- Modo thinking: no disponible en la informacion.

## Casos de uso
- Digitalizacion de facturas y recibos vietnamitas: el modelo recibe la imagen del documento y devuelve un JSON con campos como fecha, importe, proveedor e impuestos, gracias a su entrenamiento en JSON guiado por esquema.
- Extraccion de datos de formularios administrativos: se puede usar para convertir formularios escaneados en estructuras JSON normalizadas, reduciendo la transcripcion manual en flujos de back-office.
- Procesamiento de documentos de identidad y contratos: con la induccion de esquemas, puede inferir la estructura de documentos no vistos previamente y generar una representacion JSON util para su indexacion.
- Pipeline de ingestion documental: integrado en un sistema de gestion documental, el modelo puede clasificar y extraer contenido de lotes de imagenes antes de almacenarlas en una base de datos.
- Automatizacion de contabilidad: extraccion de lineas de detalle de facturas para conciliacion automatica, aprovechando el soporte de vietnamita para documentos locales.
- Investigacion en extraccion de documentos: sirve como modelo compacto de referencia para experimentar con tecnicas de model soup y capas DeltaNet en tareas de OCR estructurado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: con 2,2 mil millones de parametros en bfloat16, los pesos ocupan aproximadamente 4,4 GB; se necesita algo mas para el procesador de vision y las activaciones, estimandose en torno a 6-8 GB de VRAM.
- GPU recomendadas: tarjetas con al menos 8 GB de VRAM, como RTX 3060 Ti, RTX 4060 Ti, RTX 4070; para mayor throughput, A10G, L4 o A100.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas de VRAM; en cuantizacion de 8 bits o 4 bits (si se generan pesos GGUF, no documentados) podria caber en 4-6 GB.
- Opciones de despliegue: transformers (libreria declarada); vLLM, llama.cpp, Ollama o TGI no estan documentados para este modelo y requeririan conversion o verificacion.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| tanphongsudo/qwen35-2b-vlm-ocr-soup | 2,2 B | no disponible | vi, en | no disponible | Extraccion de documentos vietnamitas |
| Qwen/Qwen3.5-2B (base) | ~2 B | no disponible | multilingue | no disponible | Modelo base generalista |
| Alternativas OCR de ~2 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de modelos directamente equivalentes en la informacion proporcionada.

## Limitaciones y advertencias
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; es un riesgo importante para produccion.
- Adopcion nula: 0 descargas y 0 likes, sin validacion externa de la comunidad.
- Dominio muy restringido: entrenado para extraccion de documentos vietnamitas; su rendimiento fuera de ese dominio es incierto.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar campos o valores en el JSON si la imagen es ambigua o de baja calidad.
- Idiomas limitados a vietnamita e ingles; no se garantiza soporte para castellano.
- Contexto maximo no documentado, lo que dificulta planificar documentos de muchas paginas.
- No se documentan cuantizaciones alternativas ni formatos GGUF, lo que limita el despliegue en entornos con poca VRAM.
- Sin informacion sobre sesgos, datos de entrenamiento ni evaluacion de robustez.

## Enlaces
- Hugging Face: https://huggingface.co/tanphongsudo/qwen35-2b-vlm-ocr-soup-exp10-050-exp11b-050-dn035
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
