# Soulfate24/d3-mini-Paretrix-GGUF

## Resumen

d3-mini-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo vllm-sr/d3-mini, un modelo multimodal de 4.841.450.496 parámetros orientado a la toma de decisiones tipadas y a la clasificación con calibración. Lo publica Soulfate24 bajo licencia Apache 2.0 y está pensado para ejecutarse con llama.cpp en hardware de consumo, con una ventana de contexto declarada de 262.144 tokens. El modelo base combina procesamiento de imagen y texto (pipeline image-text-to-text), y esta variante añade un conjunto de cuantizaciones planificadas de forma empírica mediante la suite Paretrix.

La relevancia de esta ficha no está en el modelo base, sino en el método de cuantización: en lugar de aplicar un único ancho de bits a toda la red, Paretrix mide la respuesta de cada clase de tensores al cambio de tipo y reparte el presupuesto de bits donde la pérdida de fidelidad respecto a BF16 es menor. El resultado son catorce variantes que van desde 9.247 MiB en BF16 hasta 2.062 MiB, con métricas de acuerdo con la referencia (respuestas idénticas, KL entre distribuciones de opciones, AUROC y Brier) medidas sobre conjuntos de decisión tipada y OCR visual.

El modelo está etiquetado como "system-one", con soporte de decisiones tipadas, calibración y flujos de agente, y se distribuye en formato GGUF listo para llama.cpp. La model card incluye latencias medidas en una RTX 4060 de 8 GB, lo que sitúa el objetivo de despliegue en estaciones de trabajo modestas y no en clústeres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base vllm-sr/d3-mini; multimodal image-text-to-text) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (según model card) |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y variantes Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería declarada transformers; motor de inferencia llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base vllm-sr/d3-mini en la documentación proporcionada: no se especifica si es un transformer denso, un modelo híbrido o una variante con atención lineal, ni se detallan los datos de entrenamiento, el número de tokens, la composición del corpus o si hubo fases de RLHF o DPO. Lo que sí se documenta es el pipeline multimodal: el modelo recibe imagen y texto y produce salida conversacional, con un proyector visual que en esta colección se cuantiza de forma independiente (Paretrix-Balanced, de 644 a 374 MiB).

La innovación técnica destacable de esta publicación es el método de cuantización Paretrix. Alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensores se mueve de forma aislada a cada tipo disponible y se mide contra los logits de BF16; después, un problema de mochila exacto planifica cada escalón y un duelo en el régimen de veredicto (contexto 4096, configuración de evaluación declarada) decide si el plan sustituye al campeón. Las métricas de fidelidad se miden sobre JevBench (231 decisiones tipadas), un conjunto de decisiones tipadas, las primeras 1.000 preguntas de cuatro flujos de agente y JevOCRBench (300 filas de pregunta visual sí/no).

## Capacidades

- Clasificación y toma de decisiones tipadas: el modelo está etiquetado como decision-model y produce veredictos con distribución de opciones, lo que permite medir calibración (Brier, AUROC, KL entre opciones).
- Procesamiento multimodal imagen-texto: responde preguntas de sí/no sobre imágenes, evaluado en JevOCRBench.
- Conversación multi-turno: la etiqueta conversational y el pipeline image-text-to-text indican uso en diálogo.
- Razonamiento de un solo paso (system-one): el modelo está diseñado para decidir sin cadenas de pensamiento largas, lo que reduce latencia.
- Integración con flujos de agente: la model card evalúa sobre las primeras 1.000 preguntas de cuatro flujos de agente.
- Soporte de contexto largo: 262.144 tokens declarados, con lectura del prompt completo en un solo lote si se configura el tamaño de batch adecuado.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo thinking, audio u otras modalidades: no disponible.

## Casos de uso

- Clasificación documental con veredicto calibrado: el modelo emite una distribución sobre opciones tipadas, de modo que un pipeline puede fijar umbrales de confianza y derivar a revisión humana los casos con KL alta o baja decisividad; encaja en triaje de facturas, contratos o formularios.
- Verificación visual sí/no en control de calidad: con JevOCRBench como referencia, puede responder preguntas binarias sobre imágenes (presencia de sello, legibilidad de un campo, coincidencia de datos) en una línea de inspección.
- Enrutado dentro de flujos de agente: al evaluarse sobre las primeras 1.000 preguntas de cuatro flujos de agente, es adecuado como nodo de decisión que elige la siguiente acción o herramienta a invocar, con latencias de 105-129 ms en una RTX 4060 para la variante Precision-42pc.
- Asistente conversacional con contexto largo: la ventana de 262.144 tokens permite mantener historiales extensos o adjuntar documentación completa sin trocear, útil en soporte técnico especializado.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las variantes de 2-4 GB caben en GPUs de consumo de 8 GB junto con el proyector visual, lo que habilita prototipos y entornos de desarrollo locales.
- Evaluación de robustez de cuantizaciones: el repositorio sirve como banco de pruebas para comparar fidelidad frente a BF16 con métricas reproducibles (acuerdo de respuestas, KL de opciones, Brier, AUROC) antes de fijar una variante en producción.
- Moderación o filtrado binario de contenido: la naturaleza de decisión tipada y la calibración medida permiten usarlo como clasificador de políticas con umbral ajustable.

## Benchmarks y rendimiento

Datos de la model card. La columna "same" indica el porcentaje de respuestas idénticas a BF16; "decisive" es la menor proporción de respuestas decisivas conservadas; "opt KL" es el máximo KL medio entre distribuciones de opciones; "p50" es la latencia mediana en una RTX 4060 de 8 GB.

| Modelo | MiB | JevBench acc (same) | typed acc (same) | JevOCRBench acc / AUROC (same) | decisive | opt KL | p50 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 9247 | 81,4 (ref) | 72,3 (ref) | 64,0 / 0,869 (ref) | — | — | 1607 |
| Q8_0 (stock) | 4919 | 81,8 (99,6) | 72,4 (98,6) | 63,3 / 0,870 (98,7) | 100,0 | 0,0003 | 235 |
| Fidelity-48pc | 4444 | 82,3 (99,1) | 72,3 (98,7) | 63,7 / 0,868 (99,0) | 100,0 | 0,0004 | 109 |
| Precision-42pc | 3910 | 82,3 (99,1) | 72,0 (98,7) | 64,7 / 0,869 (99,3) | 100,0 | 0,0006 | 129 |
| Q6_K-imx (stock) | 3801 | 81,4 (99,1) | 72,0 (98,7) | 64,0 / 0,871 (99,3) | 100,0 | 0,0008 | 125 |
| Quality-36pc | 3383 | 81,0 (98,3) | 72,0 (98,0) | 63,3 / 0,868 (98,7) | 100,0 | 0,0019 | 120 |
| Q5_K_M-imx (stock) | 3365 | 80,1 (98,7) | 72,6 (97,3) | 63,3 / 0,868 (99,3) | 100,0 | 0,0017 | 115 |
| Compact-33pc | 3120 | 80,5 (98,7) | 71,9 (97,7) | 63,3 / 0,870 (99,3) | 100,0 | 0,0018 | 125 |
| Mini-30pc | 2856 | 81,0 (98,3) | 71,3 (95,5) | 63,7 / 0,867 (98,3) | 99,7 | 0,0052 | 110 |
| IQ4_XS-imx (stock) | 2757 | 81,8 (97,8) | 72,7 (94,9) | 63,3 / 0,873 (97,3) | 99,6 | 0,0075 | 105 |
| Nano-27pc | 2593 | 81,8 (97,8) | 72,8 (94,1) | 65,0 / 0,863 (97,7) | 99,2 | 0,0093 | 110 |
| IQ3_M-imx (stock) | 2355 | 80,5 (94,8) | 71,8 (90,9) | 64,3 / 0,872 (95,0) | 98,1 | 0,0241 | 116 |
| Pico-24pc | 2329 | 81,8 (96,1) | 73,5 (94,6) | 63,3 / 0,864 (96,7) | 98,9 | 0,0100 | 107 |
| Femto-21pc | 2062 | 78,8 (94,8) | 73,3 (93,0) | 63,3 / 0,846 (94,7) | 97,8 | 0,0180 | 108 |

Criterios de selección declarados: dos estrellas (authentic) exige conservar el 98,5 % de las respuestas propias de BF16 y el 99,5 % de las decisivas, con KL media de opciones ≤ 0,003 (p95 ≤ 0,015), KLD de desarrollo ≤ 0,015 y Brier/AUROC dentro de 0,005. Una estrella (robust) exige el 97 % de las respuestas y el 99 % de las decisivas, precisión dentro de 1,5 puntos, Brier dentro de 0,015, AUROC dentro de 0,015, KL p95 ≤ 0,045 y KLD de desarrollo ≤ 0,05.

## Requisitos de hardware

- VRAM estimada: entre 2.062 MiB (Femto-21pc) y 9.247 MiB (BF16) para los pesos; el proyector visual cuantizado ocupa 374 MiB adicionales.
- GPU de consumo: las variantes de 2-3 GB (Femto-21pc, Pico-24pc, IQ3_M-imx, Nano-27pc) caben en GPUs de 4-6 GB; hasta Precision-42pc (3.910 MiB) caben en 8 GB, que es la configuración medida en la model card (RTX 4060 8 GB).
- GPU profesionales: A100, H100 y RTX 4090 son sobredimensionadas para los pesos, pero necesarias si se quiere explotar la ventana completa de 262.144 tokens, ya que la KV cache crece con el contexto y no se documenta su tamaño.
- Despliegue: llama.cpp es el motor declarado y validado (build 12420); también se etiqueta gguf-py. No se documenta soporte de vLLM, TGI u Ollama para esta variante GGUF.
- Latencia: p50 de 105-235 ms por petición de JevBench (una pregunta, dos slots) en RTX 4060 8 GB, según la cuantización; BF16 tarda 1.607 ms. No se publica throughput en tokens por segundo.
- Configuración de contexto: la model card indica que el prompt completo se lee en un solo lote si los parámetros de batch cubren sus tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Notas |
|---|---:|---|---|---|
| d3-mini-Paretrix-GGUF (Precision-42pc) | 4,84 B | 262.144 | GGUF / Apache 2.0 | Fidelidad medida frente a BF16: 99,1 % respuestas idénticas en JevBench, 98,7 % en decisiones tipadas |
| d3-mini-Paretrix-GGUF (Q8_0 stock) | 4,84 B | 262.144 | GGUF / Apache 2.0 | Referencia de cuantización uniforme: 99,6 % y 98,6 %, pero 4.919 MiB frente a 3.910 MiB |
| vllm-sr/d3-mini (BF16) | 4,84 B | 262.144 | safetensors / no disponible | Modelo base sin cuantizar; 9.247 MiB y 1.607 ms de latencia |
| Otros modelos de decisión de ~4-5 B | no disponible | no disponible | no disponible | No se dispone de comparativas con modelos de otras familias en la información proporcionada |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación por idioma; los idiomas soportados figuran como no disponibles.
- El modelo está orientado a decisiones tipadas y clasificación; no hay evidencia publicada de calidad en generación abierta, código o matemáticas, por lo que no debe asumirse un rendimiento generalista.
- Las métricas de fidelidad comparan cada cuantización con BF16 del mismo modelo, no con la verdad de referencia: un 99 % de respuestas idénticas indica preservación de la cuantización, no corrección de las respuestas.
- Los conjuntos de evaluación (JevBench, JevOCRBench, decisiones tipadas) son específicos del autor y no estándar; la comparación con otros modelos de la literatura no es directa.
- Las latencias se midieron en una RTX 4060 de 8 GB con una petición de una pregunta y dos slots; no extrapolan a contextos largos ni a lotes grandes.
- La ventana de 262.144 tokens exige memoria de KV cache no cuantificada en la documentación; en GPUs de consumo solo es viable con contextos muy reducidos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base vllm-sr/d3-mini, que no se detalla en la información proporcionada.
- El repositorio tiene 0 likes y 1.934 descargas, con fecha de creación de 2026-11-29; se trata de una publicación reciente y sin validación independiente.
- El soporte de tool calling, agentes multi-paso y modo thinking no está confirmado en la documentación; las etiquetas de agente se refieren al conjunto de evaluación, no a una capacidad declarada del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/d3-mini-Paretrix-GGUF
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Sección de benchmarks de Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Resumen de dominaciones Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- Motor llama.cpp: https://github.com/ggml-org/llama.cpp
