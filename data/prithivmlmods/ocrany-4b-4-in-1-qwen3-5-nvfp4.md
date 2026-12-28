# prithivMLmods/OCRany-4B-4-in-1-Qwen3.5-NVFP4

## Resumen

OCRany-4B-4-in-1-Qwen3.5-NVFP4 es un checkpoint cuantizado en 4 bits en formato NVFP4, calibrado con GPTQ, del modelo multimodal OCRany-4B-4-in-1-Qwen3.5. Lo publica el usuario prithivMLmods sobre la base Qwen/Qwen3.5-4B, un modelo de vision-lenguaje de aproximadamente 4.000 millones de parametros orientado a OCR y comprension de documentos. El checkpoint original fusiona cuatro modelos especializados en documentos (llamaindex/OCRia-1, lightonai/LightOnOCR-3-4B, datalab-to/chandra-ocr-2 y numind/NuExtract3) mediante una receta de mezcla de deltas DARE-TIES + DAREx.

La propuesta principal es reducir la huella de memoria y aumentar el throughput de decodificacion del merge original sin degradar la extraccion de caracteristicas visuales: las capas `Linear` del lado del lenguaje se comprimen a FP4 con calibracion por matriz de importancia (`imatrix_mse`), mientras que el vision tower (`re:.*visual.*`) y `lm_head` se mantienen sin cuantizar. Esta pensado para desplegarse en GPUs NVIDIA Blackwell (sm120, GB202, B200, B300, RTX Pro 6000) y conserva la prediccion multi-token (MTP) heredada de la base para decodificacion especulativa.

Es relevante en el momento actual porque combina tres tecnicas emergentes en un unico artefacto: la fusion de multiples modelos especializados de OCR en uno solo, la cuantizacion FP4 de cuarta generacion con calibracion GPTQ y la preservacion selectiva de modulos sensibles (vision y cabeza de salida) que suelen ser los puntos de ruptura en cuantizacion agresiva. El modelo se distribuye como experimental y con licencia "other", heredera de las licencias del modelo base y de los modelos fusionados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con vision tower propio y prediccion multi-token (MTP); derivado de Qwen3.5-4B |
| Parametros totales | No disponible (el nombre indica 4B, pero el recuento de parametros no ha sido verificado) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits, GPTQ con calibracion `imatrix_mse`, block size 128); vision tower y `lm_head` sin cuantizar en precision completa/BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | other (hereda las licencias del modelo base y de los modelos fusionados) |
| Formato de pesos | safetensors, compressed-tensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B y aplica una fusion de deltas en tres fases. Primero se extraen los deltas de cuatro modelos de OCR y documentos respecto a la base (`W_i - W_base`), se aplica una mascara top-k con densidad 0,53 (d=0.53) y un remapeo DAREx (q=0,75) con escalado de pesos 40/30/20/10 (OCRia-1, LightOnOCR-3-4B, chandra-ocr-2 y NuExtract3 respectivamente). Despues se resuelven los conflictos por eleccion de signo y magnitud maxima, generando el modelo fusionado OCRany-4B-4-in-1-Qwen3.5, que mantiene la MTP de la base.

Sobre ese merge se aplica una cuantizacion GPTQModifier en esquema NVFP4 usando `compressed-tensors`: observer `imatrix_mse`, block size 128, `dampening_frac` 0,01, cuantizacion por lotes automatica y datos de calibracion obligatorios. El objetivo de cuantizacion son todas las capas `[Linear]` del modelo, pero se excluyen explicitamente `lm_head` y todos los modulos que coinciden con `re:.*visual.*`. El resultado es un modelo de 4 bits en las proyecciones del lenguaje con el encoder visual intacto, orientado a reducir el uso de memoria y aumentar el throughput de decodificacion en GPUs Blackwell. Las etiquetas de multi-token-prediction, mtp-repacking y speculative-decoding indican que la MTP se conserva y puede aprovecharse para decodificacion especulativa. No se publica informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; la unica referencia a datos es HuggingFaceH4/ultrachat_200k en las etiquetas, sin aclarar su papel en el pipeline.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre imagenes y documentos: el modelo hereda capacidades de cuatro especialistas en extraccion de texto y comprension documental.
- Comprension de documentos ("document understanding"): tablas, formularios, documentos estructurados y layout, segun indican las etiquetas del autor.
- Generacion de texto multimodal (image-text-to-text) con Qwen3.5-4B como base.
- Prediccion multi-token (MTP) con reconversion y soporte de decodificacion especulativa para acelerar la inferencia.
- Posible soporte de tool calling y flujos de agentes: la etiqueta "tooling" aparece en el modelo, aunque la model card no detalla casos concretos.
- Capacidades conversacionales (etiqueta "conversational").
- Generacion de codigo, razonamiento o matematicas: no disponible informacion especifica.

## Casos de uso

- Digitalizacion masiva de archivostrabajo: procesamiento por lotes de PDFs escaneados y facturas donde el formato FP4 reduce la VRAM por instancia y permite servir varias copias del modelo en una sola GPU Blackwell.
- Extraccion estructurada de datos en pipelines de document intelligence: extraer campos de contratos, albaranes o historiales medicos combinando las capacidades de NuExtract3 y chandra-ocr-2 en un solo modelo, con `lm_head` en precision completa para mayor fidelidad en tokens de salida.
- Atencion al cliente con documentos adjuntos: integrar el modelo como componente de vision-lenguaje para leer capturas o facturas que envian los usuarios, aprovechando que el encoder visual no esta cuantizado.
- Automatizacion de backoffice con OCR + razonamiento: clasificar y resumir formularios dentro de un flujo de agentes, usando la MTP para acelerar la generacion de respuestas largas.
- Despliegue en estaciones de trabajo con RTX Pro 6000 o GPUs sm120: el checkpoint esta pensado explicitamente para esta clase de hardware, donde NVFP4 se ejecuta de forma nativa y libera VRAM para otros procesos.
- Evaluacion de pipelines de cuantizacion: como referencia practica para comparar un merge de OCR en BF16 frente a su version NVFP4 con vision tower exento, midiendo el impacto en precision OCR.
- Prototipado rapido de asistentes de lectura de documentos en ingles: al ser un unico modelo pequeño y cuantizado, permite iterar localmente sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 5,7 GB, por lo que la carga completa en BF16/FP16 no es el objetivo del checkpoint; el uso previsto NVFP4 reduce la huella del lado del lenguaje a 4 bits, aunque no se ofrece una cifra exacta de VRAM en inferencia.
- GPUs recomendadas: NVIDIA Blackwell nativas para NVFP4, en particular RTX Pro 6000 (sm120), GB202, B200 y B300, segun las etiquetas del autor.
- Encaje en GPU de consumo: no hay informacion sobre compatibilidad con RTX 4090 u otras generaciones; NVFP4 requiere soporte nativo de GPU Blackwell para su ejecucion mas eficiente.
- Opciones de despliegue: transformers con `compressed-tensors` y `llm-compressor`; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el autor menciona aumento de throughput de decodificacion y decodificacion especulativa con MTP, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OCRany-4B-4-in-1-Qwen3.5-NVFP4 | 4B (no verificado) | no disponible | NVFP4 GPTQ, vision/BF16 | other | Hugging Face (0 descargas) |
| OCRany-4B-4-in-1-Qwen3.5 (merge base) | 4B (no verificado) | no disponible | BF16 (sin cuantizar) | other | Hugging Face |
| Qwen/Qwen3.5-4B | 4B | no disponible | BF16 y otras | no disponible | Hugging Face |
| LightOnOCR-3-4B | 4B | no disponible | no disponible | no disponible | Hugging Face |
| chandra-ocr-2 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| NuExtract3 | no disponible | no disponible | no disponible | no disponible | Hugging Face |

Comparativa de rendimiento: no disponible, ningun modelo de la tabla publica datos comparables en el material proporcionado.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte de posibles derivas de formato y artefactos de generacion en entradas atipicas, agravados por la cuantizacion a 4 bits.
- Cuantizacion agresiva: aunque vision tower y `lm_head` se conservan en precision completa, las capas `Linear` del lenguaje en FP4 pueden introducir degradacion acumulada, especialmente en tareas de razonamiento largo.
- Licencia "other": hereda las restricciones de Qwen/Qwen3.5-4B y de los cuatro modelos fusionados (OCRia-1, LightOnOCR-3-4B, chandra-ocr-2, NuExtract3), por lo que el uso comercial requiere revisar cada licencia origen.
- Solo ingles: la model card declara el idioma en; no hay soporte documentado para castellano u otros idiomas, algo relevante si se aplica a documentos en espanol.
- Longitud de contexto no especificada: no hay garantia documentada de ventanas largas para documentos extensos.
- Recomendacion de inferencia: el autor aconseja inferencia con thinking deshabilitado (`enable_thinking=False`); usarlo en otro modo puede producir resultados no validados.
- Sin datos de benchmarks ni de sesgos: no hay evaluacion publicada de calidad OCR, ni analisis de sesgo o de riesgo de alucinacion.
- Repositorio con 0 descargas y 1 like: no hay evidencia comunitaria de uso en produccion.
- Requiere GPU Blackwell para ejecutarse con el maximo aprovechamiento de NVFP4; en hardware anterior el rendimiento no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/OCRany-4B-4-in-1-Qwen3.5-NVFP4
- Modelo base del merge: https://huggingface.co/prithivMLmods/OCRany-4B-4-in-1-Qwen3.5
- Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de referencia (ultrachat_200k): https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Papers, blogs, repositorios y demos adicionales: no disponible en la informacion proporcionada.
