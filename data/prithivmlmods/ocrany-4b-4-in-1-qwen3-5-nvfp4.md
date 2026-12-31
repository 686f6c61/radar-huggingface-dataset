# prithivMLmods/OCRany-4B-4-in-1-Qwen3.5-NVFP4

## Resumen

OCRany-4B-4-in-1-Qwen3.5-NVFP4 es un checkpoint cuantizado en NVFP4 de OCRany-4B-4-in-1-Qwen3.5, un modelo vision-language de 4B parámetros orientado a OCR y comprensión de documentos. El checkpoint original fusiona cuatro modelos de documento derivados de Qwen3.5-4B (OCRia-1, LightOnOCR-3-4B, chandra-ocr-2 y NuExtract3) mediante una receta de delta-merging DARE-TIES + DAREx con pesos 40/30/20/10. Esta versión comprime las capas `Linear` del lado del lenguaje a 4 bits en coma flotante (NVFP4) usando GPTQ con calibración por matriz de importancia (`imatrix_mse`), manteniendo sin cuantizar el `lm_head` y todos los módulos del tower de visión (`re:.*visual.*`) para preservar la fidelidad de extracción visual.

El modelo está pensado para despliegue en GPUs NVIDIA Blackwell (sm120, GB202, B200, B300, RTX Pro 6000) y soporta decodificación especulativa mediante multi-token prediction (MTP) repacking. Es un release experimental: al tratarse de una cuantización de un merge experimental, puede mostrar derivas de formato o artefactos de generación en entradas límite. La inferencia se recomienda con el modo de razonamiento desactivado (`enable_thinking=False`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language con MTP (multi-token prediction) |
| Parámetros totales | 4B (según nombre del modelo; recuento sin verificar) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (4-bit floating point) con GPTQ; block size 128; calibración `imatrix_mse`, dampening 0.01; `lm_head` y visión sin cuantizar |
| Idiomas soportados | inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (compressed-tensors / llm-compressor) |

## Arquitectura y entrenamiento

Modelo base Qwen3.5-4B, un transformer vision-language con tower de visión y proyección de salida. Sobre él se aplicó un pipeline de delta-merging DARE-TIES + DAREx: extracción de deltas (W_i - W_base), máscara top-k con d=0.53, DAREx con q=0.75, escalado de pesos 40/30/20/10 y resolución de conflictos por elección de signo y magnitud máxima. El resultado (OCRany-4B-4-in-1-Qwen3.5) conserva el MTP del modelo base.

Posteriormente se cuantizaron las capas `Linear` a NVFP4 con `GPTQModifier` (observer `imatrix_mse`, block size 128, dampening 0.01, cuantización por lotes automática), excluyendo `lm_head` y `re:.*visual.*`. El dataset de calibración es requerido pero no se especifica su composición en la información disponible. El dataset listado en la model card es HuggingFaceH4/ultrachat_200k. No se detalla el número de tokens de entrenamiento ni si hubo RLHF/DPO.

## Capacidades

- OCR y comprensión de documentos (document understanding, document intelligence).
- Generación de texto y conversación multilingüe limitada al inglés.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Extracción estructurada de información de documentos (heredada de NuExtract3).
- Soporte de tool calling y function calling (tags de tooling).
- Decodificación especulativa mediante MTP repacking.
- Modo de razonamiento configurable (recomendado desactivado con `enable_thinking=False`).
- Compatible con endpoints y text-generation-inference.

## Casos de uso

- Digitalización de facturas y recibos: el modelo extrae campos estructurados (importes, fechas, emisores) combinando las capacidades de OCR y extracción de NuExtract3, con el tower de visión sin cuantizar para mantener fidelidad en texto pequeño.
- Procesamiento de documentos escaneados en pipelines de archivo: al estar cuantizado a NVFP4, reduce el consumo de VRAM y permite procesar lotes de páginas en GPUs Blackwell de gama profesional.
- Atención al cliente con capturas de pantalla: el modelo puede interpretar imágenes adjuntas en conversaciones multi-turno y responder en inglés.
- Extracción de datos de formularios y contratos: uso de tool calling para volcar los campos extraídos a una API o base de datos en un flujo automatizado.
- Generación de resúmenes de informes con tablas e imágenes: el modelo combina comprensión visual y generación de texto para producir resúmenes estructurados.
- Despliegue en edge/estación de trabajo con RTX Pro 6000: la cuantización NVFP4 y el soporte sm120 permiten inferencia local de un VLM de 4B con decodificación especulativa MTP para reducir latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo ocupa 5.7 GB, por lo que la inferencia en NVFP4 debería caber en GPUs con al menos ~6-8 GB de VRAM libre, aunque no se confirma en la model card.
- GPUs recomendadas: NVIDIA Blackwell (sm120, GB202), B200, B300, RTX Pro 6000. La cuantización NVFP4 está orientada a estas arquitecturas.
- Compatibilidad con consumer GPU: no confirmada; NVFP4 requiere soporte de hardware Blackwell, por lo que GPUs anteriores (Ampere, Ada) no son el objetivo declarado.
- Opciones de despliegue: transformers, text-generation-inference, endpoints compatibles; soporte de compressed-tensors y llm-compressor.
- Latencia y throughput: no disponibles; se menciona que la cuantización busca aumentar el throughput de decodificación y que MTP habilita decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OCRany-4B-4-in-1-Qwen3.5-NVFP4 | 4B | no disponible | other | Cuantizado NVFP4, merge de 4 modelos OCR, experimental |
| OCRany-4B-4-in-1-Qwen3.5 (base) | 4B | no disponible | other | Versión sin cuantizar del mismo merge |
| Qwen/Qwen3.5-4B | 4B | no disponible | no disponible | Modelo base sobre el que se construye el merge |
| LightOnOCR-3-4B | 4B | no disponible | no disponible | Uno de los cuatro modelos fusionados (peso 30%) |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: puede presentar derivas de formato o artefactos de generación en entradas límite.
- Solo soporta inglés según la model card; no se garantiza rendimiento en otros idiomas.
- Licencia "other": es necesario revisar las licencias de los modelos fuente (Qwen3.5-4B, OCRia-1, LightOnOCR-3-4B, chandra-ocr-2, NuExtract3) antes de uso comercial.
- La cuantización NVFP4 requiere hardware Blackwell; no se garantiza funcionamiento en GPUs anteriores.
- Riesgo de alucinación inherente a modelos de 4B en tareas de extracción de documentos; se recomienda validación en producción.
- El modo de razonamiento está recomendado desactivado; activarlo puede degradar la calidad en esta cuantización.
- No se especifican la longitud de contexto ni los datos de calibración de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/OCRany-4B-4-in-1-Qwen3.5-NVFP4
- Modelo base del merge: https://huggingface.co/prithivMLmods/OCRany-4B-4-in-1-Qwen3.5
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de referencia: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
