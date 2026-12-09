# Soulfate24/MiniCPM-OCR-Jev-Paretrix-GGUF

## Resumen

MiniCPM-OCR-Jev-Paretrix-GGUF es un conjunto de cuantizaciones GGUF del modelo openbmb/MiniCPM-OCR-Jev, un modelo de vision-lenguaje especializado en verificación OCR y decisión de corrección. Lo publica el usuario Soulfate24 bajo licencia Apache 2.0, empleando su propia suite de cuantización empírica denominada Paretrix. El modelo resuelve un problema concreto: dado un par imagen-texto, determinar si la transcripción OCR es correcta, lo que lo convierte en un verificador más que en un generador de texto libre.

El modelo base cuenta con 1.881.829.184 parámetros (aproximadamente 1,88 mil millones) y una ventana de contexto de 32.768 tokens, procesando una pregunta por ventana. La arquitectura subyacente se corresponde con `Qwen3_5ForConditionalGeneration` con una cabeza `score.weight`, que llama.cpp mapea a `MiniCPMOCRForSequenceClassification`. El repositorio ocupa 20,5 GB e incluye múltiples niveles de cuantización con distintos compromisos entre tamaño y fidelidad.

La relevancia actual reside en que permite ejecutar un verificador OCR multimodal de casi 2 mil millones de parámetros en GPUs de consumo (probado en una RTX 4060 de 8 GB) con latencias de aproximadamente 170-190 ms por petición en las cuantizaciones más ligeras, manteniendo una precisión prácticamente idéntica a la del modelo BF16 de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (`Qwen3_5ForConditionalGeneration` con cabeza `score.weight`, mapeado a `MiniCPMOCRForSequenceClassification` en llama.cpp) |
| Parámetros totales | 1.881.829.184 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (una ventana por pregunta, una pregunta a la vez) |
| Tipos de cuantización | Q8_0, Fidelity-48pc, Precision-42pc, Q6_K-imx, Q5_K_M-imx, Quality-36pc, Compact-33pc, IQ4_XS-imx, Mini-30pc, IQ3_M-imx, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión vía llama.cpp; repo también compatible con transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de visión-lenguaje orientado a clasificación/decisión, no a generación abierta. La arquitectura combina un codificador visual con un proyector de visión y un backbone de lenguaje, y culmina en una cabeza de puntuación (`score.weight`) que produce una decisión sobre la corrección de una transcripción OCR. En llama.cpp se expone como `MiniCPMOCRForSequenceClassification`. El proyector de visión del modelo base ocupa 640 MiB en BF16 y en estas cuantizaciones se reduce a 370 MiB mediante el esquema Paretrix-Balanced.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación técnica destacable no está en el entrenamiento del modelo base, sino en el proceso de cuantización: la suite Paretrix realiza una cuantización empírica sensible a activaciones, midiendo el efecto de mover cada clase de tensor a cada tipo de cuantización contra los logits del BF16, y planificando cada nivel mediante una mochila exacta (knapsack) que maximiza la fidelidad bajo un presupuesto de tamaño. Se emplea imatrix en los niveles stock y una planificación Pareto para evitar dominaciones estrictas entre niveles.

## Capacidades

- Verificación OCR: evalúa si una transcripción corresponde correctamente al contenido de una imagen.
- Decisión de corrección binaria/multiclase sobre pares imagen-texto (correctness-decision).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Extracción de características (feature-extraction) mediante la cabeza de puntuación.
- Soporte bilingüe inglés-chino.
- Ejecución en llama.cpp con cuantizaciones desde 804 MiB hasta 1919 MiB.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, audio ni modo thinking explícito.

## Casos de uso

- Verificación de pipelines OCR en producción: el modelo recibe la imagen original y el texto extraído por un motor OCR y emite una decisión de corrección, permitiendo filtrar automáticamente transcripciones erróneas antes de enviarlas a sistemas posteriores. Su latencia de ~180 ms en RTX 4060 lo hace viable en línea.
- Control de calidad en digitalización de documentos: en flujos de escaneo masivo, se puede usar la cuantización Mini-30pc (1111 MiB) para validar cada página con una precisión del 86,3% en JevOCRBench, prácticamente idéntica al BF16.
- Moderación de contenido transcrito: al verificar que el texto OCR coincide con la imagen, se detectan manipulaciones o desalineaciones en capturas y documentos.
- Despliegue en hardware de consumo: la variante Femto-21pc (804 MiB) permite ejecutar el verificador en GPUs de 8 GB o incluso en entornos con recursos muy limitados, manteniendo un AUROC de 0,941.
- Automatización de revisión de facturas y formularios: el modelo comprueba la fidelidad de la extracción de campos clave antes de registrarlos en sistemas contables.
- Preprocesamiento para pipelines RAG documentales: filtrar transcripciones OCR defectuosas antes de indexar evita propagar errores al recuperador y al generador.
- Evaluación comparativa de motores OCR: usar el verificador como juez para medir la calidad relativa de distintos motores sobre un mismo corpus de imágenes.

## Benchmarks y rendimiento

Resultados sobre JevOCRBench (300 filas, protocolo del propio verificador). Columnas: acc = precisión; same = respuestas idénticas al BF16; decisive = porcentaje mínimo de respuestas decisivas conservadas; opt KL = máximo KL medio entre distribuciones de opciones; p50 = latencia mediana en RTX 4060 8 GB.

| Modelo | MiB | acc | AUROC | same (%) | decisive (%) | opt KL | p50 (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 3601 | 85,7 | 0,942 | ref | — | — | 1004 |
| Q8_0 (stock) | 1919 | 86,0 | 0,941 | 98,3 | 100,0 | 0,0006 | 171 |
| Fidelity-48pc | 1737 | 85,7 | 0,941 | 99,3 | 100,0 | 0,0006 | 189 |
| Precision-42pc | 1521 | 86,3 | 0,942 | 98,7 | 100,0 | 0,0008 | 183 |
| Q6_K-imx (stock) | 1484 | 86,3 | 0,941 | 98,7 | 100,0 | 0,0009 | 187 |
| Q5_K_M-imx (stock) | 1351 | 86,0 | 0,940 | 98,3 | 100,0 | 0,0011 | 180 |
| Quality-36pc | 1317 | 86,3 | 0,940 | 98,7 | 100,0 | 0,0007 | 188 |
| Compact-33pc | 1214 | 86,7 | 0,941 | 99,0 | 100,0 | 0,0009 | 186 |
| IQ4_XS-imx (stock) | 1152 | 86,3 | 0,942 | 96,7 | 100,0 | 0,0022 | 177 |
| Mini-30pc | 1111 | 86,3 | 0,942 | 98,7 | 100,0 | 0,0015 | 184 |
| IQ3_M-imx (stock) | 1020 | 84,7 | 0,940 | 96,3 | 98,6 | 0,0081 | 176 |
| Nano-27pc | 1010 | 86,0 | 0,941 | 97,7 | 100,0 | 0,0020 | 180 |
| Pico-24pc | 907 | 85,7 | 0,938 | 97,3 | 99,6 | 0,0029 | 169 |
| Femto-21pc | 804 | 85,3 | 0,941 | 96,3 | 99,3 | 0,0070 | 179 |

Los niveles marcados con dos estrellas (Mini-30pc) cumplen los criterios de fidelidad "authentic" (98,5% de respuestas idénticas, 99,5% de decisivas, KL medio de opciones ≤ 0,003, KLD de dev ≤ 0,015). El nivel Femto-21pc cumple el criterio "robust" (97% de respuestas idénticas, 99% de decisivas, precisión dentro de 1,5 puntos, AUROC dentro de 0,015).

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~0,8 GB (Femto-21pc) hasta ~1,9 GB (Q8_0) para los pesos, más el espacio del proyector de visión (370 MiB en Paretrix-Balanced) y la caché KV para contexto de hasta 32.768 tokens.
- GPU recomendadas: RTX 4060 8 GB es suficiente para todos los niveles (validado en las mediciones p50); GPUs mayores (RTX 4090, A100, H100) aportan margen para contextos largos y mayor throughput.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs con 8 GB o menos.
- Opciones de despliegue: llama.cpp (build 12420 usado en las mediciones) y gguf-py; el repo también declara compatibilidad con transformers y endpoints compatibles.
- Latencia y throughput: latencia mediana de 169-189 ms por petición en RTX 4060 8 GB para las cuantizaciones ligeras, frente a 1004 ms del BF16. El modelo procesa una pregunta por ventana de 32.768 tokens, una pregunta a la vez; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión JevOCRBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM-OCR-Jev-Paretrix-GGUF | 1,88 B | 32.768 | 85,3-86,7 (según nivel) | Apache 2.0 | Hugging Face |
| MiniCPM-OCR-Jev (BF16, base) | 1,88 B | 32.768 | 85,7 | Apache 2.0 | Hugging Face |
| Q8_0 stock (misma base) | 1,88 B | 32.768 | 86,0 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos de la misma categoría (verificadores OCR multimodales) para establecer una comparación cruzada fiable.

## Limitaciones y advertencias

- El modelo está especializado en verificación OCR y decisión de corrección; no es un generador de texto general y no debe usarse como tal.
- Idiomas limitados a inglés y chino; no se documenta soporte para castellano ni otras lenguas.
- Procesa una pregunta por ventana de 32.768 tokens y una pregunta a la vez, lo que limita el paralelismo en un único proceso.
- Riesgo de alucinación en la decisión: aunque el AUROC es alto (0,94), la precisión ronda el 86%, por lo que existe un porcentaje no despreciable de decisiones erróneas.
- Las cuantizaciones más agresivas (IQ3_M-imx, Pico-24pc, Femto-21pc) pierden fidelidad respecto al BF16 (same 96,3-97,3%, opt KL hasta 0,0070); para producción crítica se recomienda Mini-30pc o superior.
- La información sobre sesgos del modelo base no está disponible en la documentación proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openbmb/MiniCPM-OCR-Jev por si añade restricciones adicionales.
- El repositorio ocupa 20,5 GB, por lo que la descarga completa de todos los niveles requiere espacio considerable en disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/MiniCPM-OCR-Jev-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-Jev
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp (motor): https://github.com/ggml-org/llama.cpp
