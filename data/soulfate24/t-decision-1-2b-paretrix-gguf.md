# Soulfate24/T-Decision-1-2B-Paretrix-GGUF

## Resumen

T-Decision-1-2B-Paretrix-GGUF es una familia de cuantizaciones GGUF del modelo t-tech/T-Decision-1-2B, un modelo de decisión multimodal de 2.390.384.448 parámetros (2,39 mil millones) desarrollado por t-tech y cuantizado por Soulfate24 mediante la suite Paretrix. El modelo no es un generador de texto conversacional al uso: está especializado en emitir decisiones tipadas (typed decisions), clasificación y reranking, con capacidad de visión (pipeline image-text-to-text). Su ventana de contexto declarada es de 262.144 tokens.

El interés de esta publicación reside en su metodología de cuantización. Paretrix es una suite empírica y activation-aware que, en lugar de aplicar un único ancho de bits a toda la red, mide la respuesta de cada clase de tensor a cada tipo de cuantización frente a los logits del BF16 de referencia y planifica cada nivel (rung) mediante una mochila exacta (knapsack). El resultado son 14 variantes que van desde 1.021 MiB (Femto-21pc) hasta 4.571 MiB (BF16), con métricas de fidelidad respecto al original.

La relevancia actual es doble: por un lado, ofrece un modelo de decisión compacto con contexto muy largo y visión, apto para despliegue en hardware de consumo; por otro, documenta con detalle inusual el compromiso entre tamaño, latencia y fidelidad de decisión, incluyendo latencias medidas en una RTX 4060 de 8 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención completa bidireccional; modelo de decisión con 254 etiquetas leídas en el siguiente token; proyector de visión |
| Parametros totales | 2.390.384.448 (2,39 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 262.144 tokens (declarado en la model card) |
| Tipos de cuantizacion | GGUF: BF16 de referencia, Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y variantes Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | Ruso (ru) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería transformers; conversión vía llama.cpp / gguf-py) |

## Arquitectura y entrenamiento

La model card describe un transformer multimodal con atención completa bidireccional, en el que las decisiones se leen como 254 etiquetas en la posición del siguiente token, con orden "false antes que true" (false before true). Incluye un proyector de visión que, en la variante Paretrix-Balanced, se cuantiza de 640 a 370 MiB. El modelo se presenta como "system-one", es decir, un modelo de respuesta directa sin cadena de razonamiento explícita, orientado a decisiones tipadas y calibradas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de RLHF o DPO. La información proporcionada se limita a la conversión y cuantización del modelo base t-tech/T-Decision-1-2B, no a su entrenamiento original. La innovación técnica documentada es la propia suite Paretrix: planificación por clases de tensor con medición contra los logits BF16, mochila exacta para asignar tipos por nivel y un duelo al régimen de veredicto (contexto 4096) para decidir si un plan sustituye al campeón. La suite reporta 27 dominaciones estrictas de Pareto.

## Capacidades

- Emisión de decisiones tipadas (typed decisions): 254 etiquetas evaluadas en el siguiente token, con calibración de probabilidades.
- Clasificación y reranking de opciones, con distribuciones de opción comparables al BF16 de referencia.
- Visión: pipeline image-text-to-text, con preguntas de sí/no sobre imágenes (evaluado en JevOCRBench, 300 filas).
- Razonamiento de un solo paso (system-one), sin modo de pensamiento extendido.
- Soporte multilingüe limitado a ruso e inglés.
- Compatibilidad con llama.cpp y con endpoints (tag endpoints_compatible).
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Enrutamiento y clasificación en pipelines de agentes: el modelo puede decidir entre opciones tipadas (por ejemplo, qué herramienta invocar o si continuar un flujo) con 254 etiquetas disponibles y contexto de 262.144 tokens, lo que permite incluir historiales largos en la decisión.
- Reranking de resultados de búsqueda o de recuperación: dado un conjunto de candidatos, el modelo puntúa opciones y devuelve una distribución calibrada, adecuada para reordenar antes de pasar a un generador.
- Verificación visual sí/no: con su proyector de visión puede responder preguntas binarias sobre imágenes (presencia de un objeto, legibilidad de un documento), un caso evaluado explícitamente en JevOCRBench.
- Moderación y filtrado de contenido: clasificación binaria o multietiqueta de textos e imágenes en ruso e inglés, con latencias de decenas de milisegundos en GPU de consumo.
- Control de calidad en pipelines de OCR: decidir si una fila extraída es válida o requiere revisión, usando la señal de calibración (AUROC documentado en torno a 0,87).
- Despliegue en el borde o en estaciones de trabajo modestas: las variantes Mini-30pc (1.412 MiB) y Nano-27pc (1.280 MiB) caben en GPUs de 8 GB y mantienen más del 94 % de respuestas idénticas al BF16 en decisiones tipadas, lo que permite ejecutar el modelo junto a otros servicios en la misma GPU.
- Evaluación de fidelidad de cuantizaciones: la tabla de niveles sirve como referencia para elegir el compromiso tamaño/fidelidad en producción, con latencias p50 medidas (54-62 ms) en una RTX 4060.

## Benchmarks y rendimiento

Datos publicados en la model card (JevBench: 231 decisiones tipadas; typed-decisions: primeras 1.000 preguntas de cuatro flujos de agente; JevOCRBench: 300 filas de pregunta visual sí/no). "same" indica el porcentaje de respuestas idénticas al BF16.

| Modelo | MiB | JevBench acc · same | typed acc · same | JevOCRBench acc · AUROC · same | p50 ms |
|---|---:|---:|---:|---:|---:|
| BF16 (referencia) | 4571 | 82,7 · ref | 69,6 · ref | 65,3 · 0,875 · ref | 62 |
| Q8_0 (stock) | 2434 | 82,3 · 99,1 | 69,9 · 99,2 | 66,7 · 0,874 · 98,7 | 55 |
| Fidelity-48pc | 2135 | 82,3 · 99,6 | 69,8 · 99,2 | 66,7 · 0,874 · 98,7 | 57 |
| Precision-42pc | 1933 | 82,3 · 99,6 | 69,9 · 98,4 | 67,3 · 0,876 · 98,0 | 58 |
| Q6_K-imx (stock) | 1882 | 82,3 · 99,1 | 70,6 · 97,9 | 66,7 · 0,877 · 98,0 | 60 |
| Q5_K_M-imx (stock) | 1684 | 82,7 · 98,7 | 69,7 · 97,0 | 65,3 · 0,877 · 96,7 | 60 |
| Quality-36pc | 1672 | 82,3 · 99,1 | 69,6 · 98,4 | 66,0 · 0,872 · 98,0 | 59 |
| Compact-33pc | 1542 | 82,3 · 99,1 | 69,5 · 97,6 | 66,3 · 0,876 · 97,7 | 59 |
| Mini-30pc | 1412 | 82,3 · 99,1 | 69,7 · 96,9 | 65,7 · 0,874 · 97,7 | 55 |
| IQ4_XS-imx (stock) | 1409 | 82,3 · 97,8 | 68,7 · 93,5 | 67,7 · 0,876 · 96,3 | 56 |
| Nano-27pc | 1280 | 81,8 · 98,3 | 69,9 · 94,7 | 67,0 · 0,872 · 97,7 | 57 |
| IQ3_M-imx (stock) | 1228 | 82,3 · 93,5 | 69,2 · 89,8 | 68,0 · 0,872 · 92,0 | 60 |
| Pico-24pc | 1151 | 81,8 · 97,8 | 67,5 · 94,0 | 69,7 · 0,886 · 94,3 | 57 |
| Femto-21pc | 1021 | 83,1 · 97,0 | 68,8 · 92,6 | 70,0 · 0,877 · 92,7 | 54 |

Criterios de los niveles destacados: Quality-36pc (dos estrellas) conserva el 98,5 % de las respuestas del BF16 y el 99,5 % de las decisivas, con KL medio de opción ≤ 0,003 (p95 ≤ 0,015) y KLD de desarrollo ≤ 0,015. Mini-30pc (una estrella) mantiene el 97 % de las respuestas y el 99 % de las decisivas, con precisión a menos de 1,5 puntos y Brier a menos de 0,015.

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 4,6 GB según variante (Femto-21pc 1.021 MiB; Quality-36pc 1.672 MiB; BF16 4.571 MiB), más el proyector de visión (370 MiB en Paretrix-Balanced).
- GPU recomendadas: cualquier GPU con 8 GB o más para las variantes compactas; A100/H100 solo necesarias si se busca máxima concurrencia o el contexto completo de 262.144 tokens.
- Cabe en GPU de consumo: sí; la model card reporta latencias medidas en una RTX 4060 de 8 GB (p50 de 54-62 ms por petición JevBench con una pregunta y dos slots).
- Opciones de despliegue: llama.cpp (build 12420 citado), gguf-py para conversión, y compatibilidad con endpoints.
- Latencia y throughput: p50 de 54-62 ms en RTX 4060 8 GB para el caso de referencia; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| T-Decision-1-2B-Paretrix-GGUF | 2,39 B | 262.144 | Decisión tipada multimodal, system-one | Apache 2.0 | GGUF en HF |
| t-tech/T-Decision-1-2B (base) | 2,39 B | 262.144 | Decisión tipada multimodal | Apache 2.0 (según modelo derivado) | Pesos originales en HF |
| Modelos generativos de ~2-3 B (p. ej. familias tipo Llama/Qwen pequeñas) | ~2-3 B | Variable | Generación de texto | Variable | Amplia |

No se dispone en la información proporcionada de resultados de benchmarks de modelos generativos comparables ejecutando las mismas tareas de decisión, por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- No es un modelo conversacional general: está diseñado para decisiones tipadas y clasificación; su uso como generador de texto libre no está documentado.
- Idiomas limitados a ruso e inglés; el rendimiento en castellano no está evaluado y previsiblemente será inferior.
- Riesgo de alucinación en las etiquetas de decisión cuando la entrada queda fuera de la distribución de entrenamiento; la calibración documentada (AUROC ~0,87) no elimina este riesgo.
- El contexto declarado de 262.144 tokens no está validado a longitud completa en las pruebas publicadas, que usan un régimen de veredicto de 4096 tokens.
- Las métricas de fidelidad se miden frente al BF16 del mismo modelo, no frente a una verdad de referencia externa; una cuantización fiel a un BF16 con sesgos hereda esos sesgos.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base t-tech/T-Decision-1-2B y de los datos de entrenamiento originales.
- El repositorio tiene 0 likes y fue creado y actualizado el mismo día (8 de diciembre de 2026), sin historial de mantenimiento; la autoría de la cuantización es de un tercero (Soulfate24), no del desarrollador del modelo.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso como núcleo de un agente autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Soulfate24/T-Decision-1-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-2B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
