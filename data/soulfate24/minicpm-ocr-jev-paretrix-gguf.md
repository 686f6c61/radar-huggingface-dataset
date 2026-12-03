# Soulfate24/MiniCPM-OCR-Jev-Paretrix-GGUF

## Resumen

MiniCPM-OCR-Jev-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo multimodal openbmb/MiniCPM-OCR-Jev, publicada por el usuario Soulfate24 bajo la suite Paretrix. El modelo base es un vision-language de aproximadamente 1.880 millones de parámetros orientado a tareas de OCR y verificación de corrección de lecturas, con una cabeza de clasificación (`score.weight`) que emite un veredicto sobre la calidad del texto reconocido. Esta publicación no entrena un modelo nuevo: convierte el checkpoint original a formato GGUF y genera una escalera de cuantizaciones híbridas optimizadas por un procedimiento empírico de tipo knapsack.

La relevancia de esta ficha reside en su enfoque de cuantización. Frente a la cuantización uniforme, Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantización contra los logits BF16 de referencia, y planifica cada escalón con un problema de mochila exacto. El resultado es una familia de 12 archivos que van desde 1.737 MiB (Fidelity-48pc) hasta 804 MiB (Femto-21pc), con una retención de respuestas idénticas al BF16 entre el 96,3 % y el 99,3 % según el escalón.

El modelo está pensado para despliegue local en llama.cpp con una ventana de contexto de 32.768 tokens por pregunta y una pregunta por vez. Su ámbito lingüístico declarado es inglés y chino, y la licencia es Apache 2.0. La fortaleza declarada por el autor es la especialización: un AUROC de 0,94 en la tarea de verificación, frente al rango 0,79-0,87 de modelos generalistas comparables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer con cabeza de clasificación (`Qwen3_5ForConditionalGeneration` con `score.weight` en origen, mapeada a `MiniCPMOCRForSequenceClassification` en llama.cpp) |
| Parametros totales | 1.881.829.184 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens por pregunta, una pregunta a la vez |
| Tipos de cuantizacion | Escalera Paretrix híbrida: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; más referencias stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (conversión vía llama.cpp / gguf-py; el modelo base está en safetensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo vision-language con proyector visual, diseñado para recibir imagen y texto y producir una decisión de corrección sobre la lectura OCR. La conversión a GGUF reasigna la arquitectura de origen `Qwen3_5ForConditionalGeneration` con cabeza `score.weight` al tipo `MiniCPMOCRForSequenceClassification` de llama.cpp. El proyector visual se cuantiza de forma independiente como Paretrix-Balanced, reduciéndolo de 640 a 370 MiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica documentada en esta publicación es el procedimiento de cuantización: alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo y se mide contra los logits BF16; un knapsack exacto planifica cada escalón y un duelo en el régimen de veredicto decide si el plan sustituye al campeón. El autor declara 25 dominaciones estrictas de Pareto.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes, con salida de texto.
- Verificación de corrección: emite una decisión sobre si la lectura OCR es correcta, con distribución sobre opciones.
- Puntuación calibrada: la cabeza de clasificación produce probabilidades utilizables para AUROC y Brier score.
- Procesamiento multimodal imagen-texto en una sola pasada (`image-text-to-text`).
- Extracción de características (`feature-extraction`) según los tags del repositorio.
- Soporte de contexto largo: 32.768 tokens por pregunta.
- Idiomas: inglés y chino.
- Compatible con endpoints (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Verificación de pipelines OCR en producción: el modelo recibe la imagen original y el texto extraído por un motor OCR y emite una decisión de corrección, permitiendo filtrar lecturas erróneas antes de persistirlas en base de datos.
- Digitalización de documentos con control de calidad: en un flujo de escaneo masivo, cada página se evalúa con el modelo y las lecturas con baja confianza se derivan a revisión humana, usando la probabilidad de la cabeza de clasificación como umbral.
- Despliegue en hardware de gama baja: con Femto-21pc (804 MiB) el modelo cabe en GPUs consumer modestas y en entornos con VRAM limitada, manteniendo un 96,3 % de respuestas idénticas al BF16.
- Servicio de validación con latencia baja: la latencia mediana declarada es de 169-189 ms por petición en una RTX 4060 de 8 GB para los escalones cuantizados, adecuada para APIs de verificación síncrona.
- Procesamiento de documentos largos: la ventana de 32.768 tokens permite incluir contexto extenso junto a la imagen, útil para verificar lecturas en formularios o tablas de varias páginas.
- Evaluación comparativa de motores OCR: el modelo actúa como juez automático para comparar la calidad de distintos motores sobre el mismo corpus, usando AUROC y Brier como métricas agregadas.
- Investigación en cuantización: la escalera Paretrix sirve como caso de estudio reproducible para medir el impacto de cuantizaciones híbridas en modelos de decisión, con métricas de KL y retención de respuestas publicadas por escalón.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre JevOCRBench (300 filas, protocolo del propio verificador). La columna "same" indica el porcentaje de respuestas idénticas al BF16; "opt KL" es el máximo KL medio entre distribuciones de opciones; "p50" es la latencia mediana en una RTX 4060 de 8 GB.

| Modelo | MiB | Accuracy | AUROC | Same (%) | Decisive (%) | Opt KL | p50 (ms) |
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

## Requisitos de hardware

- VRAM estimada: entre 804 MiB (Femto-21pc) y 1.737 MiB (Fidelity-48pc) para los pesos, más el coste del contexto (hasta 32.768 tokens) y del encoder visual. El BF16 de referencia ocupa 3.601 MiB.
- GPU recomendadas: RTX 4060 de 8 GB es la referencia de medida del autor; cualquier GPU consumer con 6 GB o más puede alojar los escalones ligeros. Para el contexto máximo conviene 8-12 GB.
- Cabe en GPU consumer: sí, todos los escalones de la escalera Paretrix, incluidos los más ligeros en GPUs de 4-6 GB.
- Opciones de despliegue: llama.cpp (build 12420 citado por el autor) y gguf-py para la conversión; el repositorio declara compatibilidad con endpoints. No se documenta soporte explícito de vLLM, TGI ni Ollama.
- Latencia: mediana de 169-189 ms por petición en RTX 4060 8 GB para los escalones cuantizados, frente a 1.004 ms del BF16.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy / AUROC | Licencia | Formato |
|---|---|---:|---|---|---|
| MiniCPM-OCR-Jev (BF16, base) | ~1,88 B | 32.768 | 85,7 / 0,942 | Apache 2.0 | safetensors |
| MiniCPM-OCR-Jev-Paretrix Mini-30pc | ~1,88 B | 32.768 | 86,3 / 0,942 | Apache 2.0 | GGUF |
| MiniCPM-OCR-Jev-Paretrix Femto-21pc | ~1,88 B | 32.768 | 85,3 / 0,941 | Apache 2.0 | GGUF |

No se dispone en la información proporcionada de datos de otros modelos OCR o verificadores comparables (parámetros, contexto, benchmarks) para establecer una comparativa cruzada con alternativas de otros autores.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano ni de otras lenguas.
- Modelo especializado en OCR y verificación de corrección; no es un modelo de propósito general y no se documentan capacidades de generación libre, código o matemáticas.
- Una pregunta a la vez: el protocolo declarado procesa una única pregunta por ventana de 32.768 tokens, lo que limita el batching concurrente.
- Riesgo de alucinación no cuantificado: no se publican métricas de calibración fuera de JevOCRBench ni evaluaciones sobre dominios ajenos al conjunto de referencia.
- Sesgos: no se documenta ningún análisis de sesgos demográficos, lingüísticos ni de dominio.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la conversión deben verificarse de forma independiente antes de un despliegue en producción.
- Las métricas de retención (same, decisive, opt KL) proceden del autor y se miden contra el BF16 del propio modelo; no equivalen a una validación frente a anotación humana independiente.
- Los escalones por debajo de Mini-30pc pierden respuestas idénticas al BF16 (Nano-27pc baja a 97,7 %, Femto-21pc a 96,3 %), lo que puede afectar a decisiones sensibles a cambios de veredicto.
- El repositorio tiene 0 likes y fue creado y actualizado en noviembre de 2026; la madurez y el mantenimiento de la suite Paretrix no están contrastados externamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/MiniCPM-OCR-Jev-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-Jev
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
