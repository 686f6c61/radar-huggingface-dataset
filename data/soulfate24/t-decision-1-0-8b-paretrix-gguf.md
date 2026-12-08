# Soulfate24/T-Decision-1-0.8B-Paretrix-GGUF

## Resumen

T-Decision-1-0.8B-Paretrix-GGUF es una familia de cuantizaciones GGUF del modelo t-tech/T-Decision-0.8B, un modelo de decisión multimodal de aproximadamente 1.006 millones de parámetros (0,8B) orientado a clasificación, reranking y toma de decisiones tipadas ("typed decisions"). Lo publica el usuario Soulfate24 bajo licencia Apache 2.0, y su interés reside en que no es una cuantización uniforme al uso: aplica la Paretrix Quantization Suite, un esquema de cuantización híbrida guiado por activaciones y por un problema de mochila (knapsack) que asigna bits de forma distinta a cada clase de tensor según su impacto medido en los logits del modelo BF16 de referencia.

El modelo base es un transformer multimodal (pipeline image-text-to-text) con ventana de contexto de 262.144 tokens, entrenado para emitir decisiones tipadas leyendo 254 etiquetas en el siguiente token, con atención bidireccional completa y orden "falso antes que verdadero". El autor describe el modelo como "system-one", es decir, un decisor rápido de un solo paso, no un generador de razonamiento de varios pasos. Los idiomas declarados son ruso e inglés.

La relevancia de esta publicación es doble. Por un lado, demuestra que una cuantización planificada por clase de tensor puede conservar el 98-99% de las respuestas del BF16 en un archivo de 812 MiB (×2,4 más pequeño), superando en fidelidad a un Q8_0 estándar de 1032 MiB. Por otro, ofrece una escalera de 13 variantes (desde 1931 MiB del BF16 hasta 431 MiB del Femto-21pc) con métricas de fidelidad, calibración (KL, Brier, AUROC) y latencia medidas sobre un conjunto propio de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención bidireccional completa; modelo de decisión "system-one" |
| Parametros totales | 1.006.672.704 (0,8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (BF16 de referencia); régimen de veredicto medido a 4096×8 |
| Tipos de cuantizacion | BF16 (referencia), Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock llama.cpp) y variantes Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | Ruso (ru), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / gguf-py); repo de 5,5 GB con múltiples archivos |

## Arquitectura y entrenamiento

El modelo base t-tech/T-Decision-0.8B es un transformer multimodal con proyector de visión. La model card especifica que las cuantizaciones se convierten a través de las etiquetas de decisión del modelo (su `new256-profile.json`: 254 etiquetas leídas en el siguiente token, falso antes que verdadero, atención bidireccional completa). El proyector de visión se cuantiza por separado como Paretrix-Balanced, pasando de 198 a 122 MiB.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La innovación técnica destacable no está en el entrenamiento sino en el proceso de cuantización: Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx, Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo y mide el efecto contra los logits del BF16; después un problema de mochila exacto planifica cada escalón y un duelo en el régimen de veredicto decide si el plan sustituye al campeón. El autor reporta 27 dominaciones estrictas de Pareto en el conjunto.

## Capacidades

- Clasificación y decisión tipada: emite decisiones sobre 254 etiquetas leídas en el siguiente token, con calibración medida (KL entre distribuciones de opciones, Brier, AUROC).
- Reranking: etiquetado como modelo de reranking en los tags del repo.
- Visión: pipeline image-text-to-text con proyector de visión cuantizado; el benchmark JevOCRBench evalúa preguntas de sí/no sobre imágenes.
- Multimodalidad imagen-texto: entrada conjunta de imagen y texto para producir una decisión.
- Decisiones binarias calibradas: el orden "falso antes que verdadero" y la atención bidireccional permiten leer probabilidades de opción.
- Soporte multilingüe limitado a ruso e inglés.
- Integración con llama.cpp y gguf-py para inferencia local.
- No se documenta soporte de tool calling, function calling ni razonamiento agéntico multi-paso; el modelo se define explícitamente como "system-one".

## Casos de uso

- Clasificación de documentos y tickets: usar el modelo como clasificador de 254 etiquetas sobre texto o pares imagen-texto, aprovechando la lectura de etiquetas en el siguiente token y la calibración medida para fijar umbrales de confianza.
- Reranking de resultados de búsqueda: reordenar candidatos con las probabilidades de opción del modelo, que el autor mide con KL frente al BF16 para garantizar que la cuantización no altera el orden.
- Verificación OCR y de capturas: responder preguntas de sí/no sobre imágenes (JevOCRBench) para validar extracciones de texto en pipelines de digitalización.
- Filtrado previo en flujos agénticos: como decisor "system-one" de un solo paso, decidir si una consulta requiere una herramienta o una respuesta directa antes de invocar un modelo mayor, reduciendo coste y latencia.
- Moderación y gatekeeping de contenido: decisiones binarias calibradas sobre texto e imagen para aceptar, rechazar o escalar casos, con umbrales ajustados mediante Brier y AUROC.
- Despliegue en hardware de consumo: la variante Precision-42pc (812 MiB) o Compact-33pc (651 MiB) cabe en GPUs de 8 GB como la RTX 4060 empleada en las mediciones (p50 de 39-41 ms por petición), lo que permite clasificación local de baja latencia.
- Evaluación de cuantizaciones: usar la escalera de 13 variantes como banco de pruebas para comparar fidelidad, calibración y latencia antes de elegir un tamaño para producción.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (JevBench: 231 decisiones tipadas; typed-decisions; JevOCRBench: 300 filas de pregunta sí/no sobre imagen; latencia p50 en RTX 4060 8 GB):

| Modelo | MiB | JevBench acc · same | typed acc · same | JevOCRBench acc · AUROC · same | decisive | opt KL | p50 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 1931 | 77,9 · ref | 61,8 · ref | 61,3 · 0,857 · ref | — | — | 50 |
| Q8_0 (stock) | 1032 | 77,9 · 100,0 | 62,4 · 98,2 | 61,0 · 0,855 · 99,0 | 100,0 | 0,0003 | 41 |
| Fidelity-48pc | 911 | 77,5 · 99,6 | 62,5 · 97,8 | 61,0 · 0,856 · 99,0 | 100,0 | 0,0005 | 40 |
| Precision-42pc | 812 | 77,9 · 99,1 | 62,7 · 97,5 | 60,3 · 0,856 · 98,3 | 100,0 | 0,0005 | 39 |
| Q6_K-imx (stock) | 799 | 77,9 · 98,7 | 61,3 · 95,6 | 60,0 · 0,857 · 98,7 | 100,0 | 0,0019 | 41 |
| Q5_K_M-imx (stock) | 721 | 77,9 · 98,3 | 61,1 · 95,0 | 58,7 · 0,848 · 96,0 | 99,5 | 0,0030 | 40 |
| Quality-36pc | 705 | 77,9 · 99,1 | 61,3 · 95,8 | 59,7 · 0,855 · 98,3 | 100,0 | 0,0024 | 41 |
| Compact-33pc | 651 | 78,4 · 99,1 | 61,7 · 95,3 | 60,3 · 0,851 · 97,0 | 100,0 | 0,0026 | 41 |
| IQ4_XS-imx (stock) | 615 | 75,8 · 97,0 | 62,1 · 91,0 | 62,0 · 0,848 · 94,0 | 99,2 | 0,0136 | 40 |
| Mini-30pc | 596 | 77,9 · 98,7 | 62,5 · 94,4 | 60,3 · 0,848 · 97,0 | 100,0 | 0,0033 | 42 |
| IQ3_M-imx (stock) | 542 | 78,8 · 90,0 | 56,6 · 78,0 | 59,7 · 0,846 · 92,3 | 89,8 | 0,0734 | 42 |
| Nano-27pc | 541 | 77,5 · 98,7 | 60,8 · 93,7 | 58,3 · 0,847 · 95,7 | 100,0 | 0,0050 | 40 |
| Pico-24pc | 486 | 77,9 · 95,2 | 60,0 · 87,0 | 57,0 · 0,848 · 95,0 | 97,6 | 0,0186 | 40 |
| Femto-21pc | 431 | 77,5 · 93,9 | 60,5 · 88,5 | 61,3 · 0,840 · 91,3 | 97,1 | 0,0274 | 39 |

Según el autor, Fidelity-48pc se queda en 97,2% de respuestas idénticas en dev y 97,8% en typed-decisions, frente al 98,1% y 98,2% del Q8_0 estándar; Precision-42pc (812 MiB, ×2,4 más pequeño que BF16) es la variante destacada. Los criterios de estrellas son: "authentic" exige conservar el 98,5% de las respuestas del BF16 y el 99,5% de las decisivas en cada pasada, con KL medio de opción ≤ 0,003 (p95 ≤ 0,015), KLD en dev ≤ 0,015 y Brier/AUROC dentro de 0,005; "robust" exige el 97% de respuestas y el 99% de decisivas, precisión dentro de 1,5 puntos y Brier dentro de 0,015, AUROC dentro de 0,015, KL p95 ≤ 0,045 y KLD en dev ≤ 0,05.

## Requisitos de hardware

- VRAM estimada: entre 431 MiB (Femto-21pc) y 1931 MiB (BF16) para los pesos; el proyector de visión ocupa 122 MiB en la variante Balanced. El contexto de 262.144 tokens exige VRAM adicional proporcional a la caché KV, no cuantificada en los datos publicados.
- GPU recomendadas: RTX 4060 8 GB es la GPU usada por el autor para medir latencia (p50 de 39-50 ms por petición con una pregunta y dos slots); A100 y H100 no se mencionan, pero cualquier GPU con 2-8 GB libres es suficiente para los pesos.
- Cabe en GPU de consumo: sí, todas las variantes caben en GPUs de 4-8 GB; las variantes de 431-651 MiB caben incluso en GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp (build 12420 citado) y gguf-py; el repo está marcado como endpoints_compatible y con librería transformers.
- Latencia y throughput: p50 de 39-50 ms por petición en RTX 4060 8 GB según variante; no se publica throughput agregado ni latencia con contexto largo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| T-Decision-1-0.8B-Paretrix-GGUF | 1,006B | 262.144 | Apache 2.0 | GGUF | Cuantización híbrida por clase de tensor; 13 variantes |
| t-tech/T-Decision-1-0.8B (base) | 1,006B | 262.144 | Apache 2.0 (según modelo derivado) | safetensors / transformers | BF16 de referencia; mismas capacidades |
| Q8_0 estándar del mismo modelo | 1,006B | 262.144 | Apache 2.0 | GGUF | 1032 MiB, 98,2% de respuestas idénticas en typed-decisions |
| IQ4_XS-imx estándar del mismo modelo | 1,006B | 262.144 | Apache 2.0 | GGUF | 615 MiB, 91,0% de respuestas idénticas en typed-decisions |

No se dispone de datos de benchmarks de otros modelos de decisión de tamaño comparable en la información proporcionada, por lo que la comparativa se limita a las variantes del propio modelo y su base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al ser un modelo entrenado principalmente en ruso e inglés, el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación: el modelo emite decisiones tipadas, no texto libre; el riesgo se traslada a falsos positivos y negativos en la clasificación, mitigable con los umbrales de calibración publicados.
- Limitaciones de contexto: el contexto de 262.144 tokens es el del BF16; el autor mide el régimen de veredicto a 4096×8, y no se publican métricas de fidelidad con contextos largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base t-tech/T-Decision-1-0.8B, que la model card no detalla explícitamente.
- Caveat de producción: las variantes por debajo de Precision-42pc pierden fidelidad de forma medible (Pico-24pc baja al 87,0% de respuestas idénticas en typed-decisions y Femto-21pc al 88,5%), por lo que no deberían usarse sin validación propia.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria independiente.
- La fecha de creación del repo (2026-12-08) es posterior a la fecha actual, lo que sugiere un posible error de metadatos o una publicación programada; conviene contrastar la disponibilidad real de los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/Soulfate24/T-Decision-1-0.8B-Paretrix-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-0.8B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Sección de benchmarks de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones de Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
