# ron0201/NemoChonk-Flash-422B-A24B-Preview-oQ3h-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ3h-mtp es un checkpoint cuantizado en formato oQ3h mixto del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (Mistral 5 Flash Preview), generado por el usuario ron0201 con la herramienta oQ/oMLX v0.8.7. El modelo base es un transformer de mezcla de expertos (MoE) con 422,1B parámetros en el modelo de lenguaje y 24,1B parámetros activos por token, orientado a tareas multimodales de imagen y texto a texto.

La relevancia de este checkpoint reside en que reduce el peso original de ~845 GB en BF16 a 190,28 GiB mediante una combinación de códigos trellis con rotación Hadamard (oQh), MXFP4, cuantización afín de 8 bits y tensores sin cuantizar, con una media efectiva de 3,75 bits por parámetro lógico. Esto permite ejecutar un modelo MoE de 422B parámetros en hardware Apple Silicon con memoria unificada, algo inviable con los pesos originales. El checkpoint incluye el modelo de lenguaje, el codificador de visión y la cabeza de predicción multi-token (MTP) para decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MistralLarge5ForConditionalGeneration (transformer MoE con atención lineal) |
| Parámetros totales | 422,1B en el modelo de lenguaje; 435.472.274.731 parámetros lógicos totales incluyendo visión y MTP |
| Parámetros activos | 24,1B (512 expertos enrutados por capa, 10 activos por token, más 1 experto compartido) |
| Longitud de contexto | 1.048.576 tokens (posiciones máximas) |
| Tipos de cuantización | oQh Trellis 3,50/4,00/6,00 bits, MXFP4 4 bits (grupo 32), afín 8 bits (grupo 64), BF16 y FP32 sin cuantizar; media efectiva 3,75 bits por parámetro lógico |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | safetensors (31 shards, 190,28 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 52 capas en el modelo de lenguaje, 512 expertos enrutados por capa (10 activos por token más un experto compartido) y atención lineal en parte de las capas. Incluye una cabeza MTP de 1 capa con profundidad 3 para decodificación especulativa, un codificador de visión de 1,7B parámetros y embeddings/LM head de 2,95B parámetros. La ventana de contexto alcanza 1.048.576 posiciones.

La cuantización oQ3h se aplicó con oMLX v0.8.7 sobre el checkpoint original de Mistral. La calibración utilizó 128 muestras del dataset oqe_code_multilingual, con una cobertura de activación de expertos del 98,57% (36.338 de 36.864). Nueve módulos seleccionados por sensibilidad, incluidos lm_head y porciones de las capas 23, 44 y 49, recibieron almacenamiento de 8 bits. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto con razonamiento configurable en tres niveles: low, high (por defecto) y max.
- Entrada multimodal de imagen y texto, con salida de texto.
- Razonamiento multi-paso con modo de razonamiento extendido (etiquetas think).
- Soporte de tool calling y function calling, incluyendo argumentos JSON anidados.
- Generación de JSON estricto sin vallas de código.
- Decodificación especulativa mediante la cabeza MTP integrada.
- Capacidad multilingüe demostrada en pruebas (resumen en japonés), aunque la lista oficial de idiomas no está disponible.
- Cumplimiento de restricciones negativas (negative constraints) en prompts.

## Casos de uso

- Asistente multimodal en local para Apple Silicon: el checkpoint de 190,28 GiB cabe en equipos Mac con memoria unificada de 256 GB o superior, permitiendo procesar imágenes y texto sin enviar datos a la nube.
- Atención al cliente automatizada: la ventana de 1.048.576 tokens permite mantener conversaciones multi-turno con historiales extensos y documentos adjuntos sin truncamiento.
- Generación de código con tool calling: el modelo produce argumentos JSON anidados válidos y puede integrarse en pipelines de agentes que invocan herramientas externas.
- Procesamiento de documentos con imágenes: el codificador de visión permite extraer información de capturas, diagramas o formularios y devolver respuestas estructuradas en JSON.
- Agentes autónomos de múltiples pasos: los niveles de razonamiento low/high/max permiten ajustar el coste computacional según la complejidad de la tarea, con decodificación especulativa MTP para reducir latencia.
- Evaluación de modelos cuantizados en investigación: el checkpoint incluye informes de calibración (oq_imatrix_report.json) y distribución de bits, útil para estudiar el impacto de la cuantización mixta en modelos MoE de gran escala.
- Resúmenes multilingües: las pruebas muestran capacidad de generar resúmenes concisos en japonés con restricciones de longitud, aplicable a tareas de resumen controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor proporciona pruebas de calidad cualitativas:

| Prueba | Resultado inicial | Nota |
|---|---|---|
| strict_json | PASS | JSON válido sin valla de código |
| negative_constraint | PASS | Devolvió solo la declaración de incertidumbre requerida |
| nested_tool_calling | PASS | Generó argumentos JSON anidados para book_hotel |
| japanese_30char_summary | PASS | Resumen en japonés de 27 caracteres |
| launchdaemon_procedure | FAIL | finish_reason=length con 2.048 tokens |

La prueba fallida se repitió con max_tokens=8192 y pasó las cinco condiciones, con finish_reason=stop, 2.461 tokens de finalización (2.083 de razonamiento y 378 de respuesta visible) en 47,66 s. Cobertura combinada tras la repetición: 5/5. No se midió la divergencia KL frente a los pesos originales.

## Requisitos de hardware

- VRAM/memoria: 190,28 GiB de pesos más metadatos de cuantización (1,18 GiB); se recomienda al menos 200 GB de memoria unificada para inferencia con margen para caché KV.
- GPU recomendadas: Apple Silicon con memoria unificada de 256 GB o superior (Mac Studio M2/M3 Ultra). No es compatible con GPUs NVIDIA estándar mediante vLLM o Transformers genéricos.
- GPU de consumo: no cabe en ninguna GPU de consumo con 24 GB o 48 GB.
- Despliegue: requiere oMLX v0.8.7 o superior con el cargador oQh v2 trellis y soporte Lightning MTP. No usar cargadores genéricos de Transformers ni vLLM.
- Latencia: en la prueba de 2.461 tokens de finalización se registraron 47,66 s (aproximadamente 51,6 tokens/s) en el entorno del autor, con decodificación especulativa MTP activada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-oQ3h-mtp | 422,1B (24,1B activos) | 1.048.576 | oQ3h mixta (3,75 bits) | mistral-5-ecosystem-open-weight-license | Hugging Face, requiere oMLX |
| mistralai/NemoChonk-Flash-422B-A24B-Preview | 422,1B (24,1B activos) | 1.048.576 | BF16 original (~845 GB) | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Modelos MoE de ~400B en formato GGUF Q4 | ~400B | variable | 4 bits | variable | llama.cpp |

La comparativa con otros modelos de la misma categoría no está disponible en la información proporcionada. El único punto de referencia directo es el modelo base sin cuantizar, que requiere aproximadamente el cuádruple de almacenamiento.

## Limitaciones y advertencias

- Requiere obligatoriamente oMLX v0.8.7 o superior con el cargador oQh v2 trellis y soporte Lightning MTP; no funciona con Transformers, vLLM ni llama.cpp genéricos.
- La divergencia KL frente a los pesos originales no se ha medido, por lo que no hay garantía cuantitativa de la fidelidad de la cuantización.
- El modo de razonamiento high consume muchos tokens antes de la respuesta visible: una prueba agotó el límite de 2.048 tokens solo en razonamiento.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial que deben revisarse en LICENSE.md antes de desplegar en producción.
- La lista de idiomas soportados no está disponible; la capacidad multilingüe solo está evidenciada por una prueba en japonés.
- Riesgo de alucinación inherente a modelos de lenguaje de gran escala; no se han publicado evaluaciones de sesgo.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- El tamaño de 190,28 GiB limita el despliegue a estaciones de trabajo de gama muy alta con memoria unificada.

## Enlaces

- Hugging Face: https://huggingface.co/ron0201/NemoChonk-Flash-422B-A24B-Preview-oQ3h-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Herramienta oQ/oMLX: https://github.com/jundot/omlx
