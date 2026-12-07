# vcruz305/Qwen4-35B-A3B-SAGE-REXL3-5.64bpw

## Resumen

Qwen4-35B-A3B-SAGE-REXL3-5.64bpw es una cuantización de precisión mixta del modelo multimodal Qwen4-35B-A3B, publicada por el usuario vcruz305 bajo licencia Apache 2.0. Se trata de un empaquetado en formato EXL3 (librería exllamav3) que reduce los pesos residentes en GPU a 5,64 bits por peso, con el objetivo de hacer viable el despliegue del modelo original en GPUs de 32 GB (RTX 5090) y 48 GB (RTX 6000 Ada, L40S), así como en un único DGX Spark, manteniendo el contexto nativo de 262.144 tokens y la posibilidad de extenderse hasta 1.048.576 tokens.

El modelo base es un MoE multimodal de tipo `Qwen4MoeForConditionalGeneration` con 40 capas que combina Gated DeltaNet (atención lineal) y QSA (atención completa dispersa), 256 expertos enrutados con top-8 más un experto compartido, codificador de visión ViT, cabeza especulativa MTP integrada y una tabla n-gram hasheada en BF16 sin cuantizar. El pack ocupa 25,66 GiB en dispositivo (27,55 GB) más un sidecar de 38,15 GiB (40,96 GB) para la tabla n-gram que reside en host/NVMe y no consume VRAM.

La relevancia de esta ficha radica en que demuestra una ruta práctica para servir un modelo multimodal de gran contexto en hardware de consumo y estaciones de trabajo, con métricas de fidelidad declaradas frente al checkpoint BF16 original (94,95 % de acuerdo top-1 y KLD media de 0,0256). El método de cuantización SAGE es propietario y no está publicado, lo que limita la reproducibilidad del proceso, aunque los pesos resultantes sí son distribuibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForConditionalGeneration: 40 capas híbridas Gated DeltaNet + QSA (atención completa dispersa) con MoE, ViT y MTP |
| Parámetros totales | 13.769.517.552 (según safetensors del repo) |
| Parámetros activos | 256 expertos enrutados top-8 + 1 experto compartido (no se detalla el recuento activo exacto) |
| Longitud de contexto | 262.144 tokens nativo; hasta 1.048.576 tokens de forma nativa |
| Tipos de cuantización | EXL3 a 5,64 bpw (precisión mixta SAGE); tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors EXL3 (4 shards de tronco + parche MTP + `ngram_embedding.safetensors`), librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de 40 capas que alterna 30 capas de Gated DeltaNet (atención lineal con estado recurrente fijo de ~0,10 GiB por slot, independiente de la longitud de contexto) con 10 capas de QSA de atención completa dispersa, más una capa MTP para decodificación especulativa. La componente MoE consta de 256 expertos enrutados con activación top-8 y un experto compartido. Incorpora además un codificador de visión ViT para entrada imagen-texto y una tabla n-gram hasheada en BF16 que actúa como memoria léxica externa.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo original. La innovación técnica destacable de este pack es el método SAGE de cuantización de precisión mixta sobre EXL3, que asigna distintos valores de `K` por tensor (autodescriptivos en el trellis) y mantiene la tabla n-gram sin cuantizar en BF16. El método SAGE no está publicado, por lo que no puede auditarse ni reproducirse a partir de la información disponible.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto muy largo (hasta 1M tokens).
- Procesamiento multimodal imagen-texto (`image-text-to-text`) mediante codificador ViT integrado.
- Razonamiento multi-paso y soporte de agentes gracias a la ventana de contexto extendida.
- Decodificación especulativa nativa mediante la cabeza MTP integrada, que acelera la generación.
- Capacidades multilingües (etiqueta `multilingual`), con inglés como idioma principal declarado.
- Aprovechamiento de la tabla n-gram BF16 como memoria léxica/factual externa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia conversacional de contexto largo: el modelo puede mantener conversaciones multi-turno con documentos extensos gracias a sus 262.144 tokens nativos (hasta 1M), adecuado para atención al cliente con historial amplio.
- Análisis de documentos e imágenes combinados: al ser `image-text-to-text`, permite extraer información de capturas, diagramas o PDFs escaneados junto con texto, en un único flujo.
- Generación y revisión de código en pipelines: su contexto extendido permite cargar repositorios completos o múltiples ficheros para tareas de refactorización y revisión, aunque no se confirma soporte explícito de tool calling.
- Investigación y síntesis bibliográfica: la ventana de 1M tokens permite ingerir artículos completos y generar resúmenes cruzados con la tabla n-gram como apoyo léxico.
- Despliegue en estaciones de trabajo con RTX 5090 o RTX 6000 Ada: el footprint de 25,66 GiB en dispositivo hace viable servir el modelo en una sola GPU de 32 GB o 48 GB con contexto de cientos de miles de tokens.
- Prototipado en DGX Spark: el pack está dimensionado para un único DGX Spark a contexto completo (262K–1M), lo que facilita experimentación local con modelos multimodales grandes.
- Evaluación de cuantizaciones: útil como referencia para comparar fidelidad (94,95 % top-1, KLD 0,0256) frente al BF16 en flujos de investigación sobre compresión de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas de fidelidad de la cuantización frente al checkpoint BF16 de origen:

| Métrica | Valor |
|---|---:|
| Acuerdo top-1 (greedy) | 94,95 % |
| KLD media (float64, vocabulario completo) | 0,0256 |

## Requisitos de hardware

- VRAM de pesos: 25,66 GiB con visión (24,82 GiB solo texto) residentes en dispositivo.
- Sidecar n-gram: 38,15 GiB (40,96 GB) en BF16, alojado en host RAM o NVMe; consume 0 bytes de VRAM.
- Estado recurrente GDN/conv y scratch de runtime: ~1,75 GiB fijos por slot activo.
- GPU de 32 GB (RTX 5090, ~30,8 GiB usables): contexto máximo ~459K en Q4 y ~295K en Q8; 524K en Q4 solo texto.
- GPU de 48 GB (RTX 6000 Ada / L40S, ~46,5 GiB usables): 1M+ en Q4/Q8 y ~840K en FP16.
- DGX Spark / 96 GB: 1M+ en FP16, Q8 y Q4, con margen para la tabla n-gram en RAM y DFlash2.
- Caché KV por token: 7.744 B/tok en Q4, 12.012 B/tok en Q8 y 23.232 B/tok en BF16/FP16 (incluye plano de índice QSA de 704 B/tok).
- Despliegue: librería exllamav3 (carga vía `Model.from_config` y `Cache`), con receta de servicio publicada en el repositorio del autor. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SAGE-REXL3-5.64bpw (este) | 13,77 B (MoE) | 262K nativo / 1M | EXL3 5,64 bpw | Apache 2.0 | Hugging Face (exllamav3) |
| Qwen4-35B-A3B (BF16 original) | 13,77 B (MoE) | 262K nativo / 1M | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones EXL3 del mismo base | no disponible | 262K / 1M | variable | Apache 2.0 | no disponible |

No se dispone de datos de rendimiento comparado con modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El método SAGE no está publicado, lo que impide auditar el proceso de cuantización y reproducirlo.
- La fidelidad declarada (94,95 % top-1, KLD 0,0256) implica una degradación medible frente al BF16; en tareas sensibles puede traducirse en errores acumulados.
- El repositorio registra 0 descargas y 0 likes en el momento de la ficha, por lo que no hay validación comunitaria del pack.
- El sidecar n-gram de 38,15 GiB debe residir en host RAM o NVMe; en equipos con poca RAM o almacenamiento lento puede degradar la latencia.
- Idiomas: solo inglés y multilingüe genérico; no se garantiza calidad en castellano ni en lenguas minoritarias.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible.
- Dependencia exclusiva de exllamav3: no hay confirmación de compatibilidad con otros runtimes de inferencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de producción.
- El contexto máximo práctico depende de la VRAM y del formato de caché KV elegido; en 32 GB el límite baja a ~295K–459K según cuantización.

## Enlaces

- Hugging Face del pack: https://huggingface.co/vcruz305/Qwen4-35B-A3B-SAGE-REXL3-5.64bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de servicio (RTX 4090 y DGX Spark): https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
- Librería exllamav3: no disponible enlace directo en la información proporcionada
- Paper o blog del método SAGE: no disponible (método no publicado)
