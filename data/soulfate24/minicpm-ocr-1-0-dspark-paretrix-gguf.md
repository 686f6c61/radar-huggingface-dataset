# Soulfate24/MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF

## Resumen

MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF es una distribución cuantizada en formato GGUF del modelo multimodal MiniCPM-OCR-1.0 de OpenBMB, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. El modelo base es un vision-language model especializado en OCR y parsing de documentos (reconocimiento de tablas, fórmulas y texto en imágenes), con 752.167.744 parámetros totales según los pesos en safetensors del modelo original. Esta versión añade el módulo draft DSpark del autor original, pensado para decodificación especulativa, y ofrece un abanico de cuantizaciones híbridas planificadas empíricamente.

La relevancia de esta ficha no está en el modelo base (que es un OCR compacto de ~750M de parámetros con licencia Apache 2.0), sino en la metodología de cuantización aplicada: Paretrix mide la respuesta de cada clase de tensor a cada tipo de cuantización y planifica cada nivel mediante un problema de mochila exacto, en lugar de aplicar un único bitwidth uniforme. El resultado es una familia de 13 cuantizaciones con métricas explícitas de perplejidad (PPL), divergencia KL (KLD) y RMS de diferencia de probabilidad frente a los logits BF16, lo que permite elegir el compromiso tamaño/fidelidad con datos medidos.

El repositorio ocupa 9,0 GB e incluye múltiples variantes desde Q8_0 stock (774 MiB) hasta Femto-21pc (323 MiB), con la variante Quality-36pc marcada como recomendada por el autor. Está pensado para despliegue con llama.cpp y comparte el pipeline image-text-to-text del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language transformer (MiniCPM-OCR); detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 752.167.744 (según safetensors del modelo base) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF híbridos Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc; además de stock Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio); el modelo base en safetensors |
| Tamaño del repositorio | 9,0 GB (conjunto de todas las variantes) |
| Rango de tamaño por variante | 323 MiB (Femto-21pc) a 774 MiB (Q8_0 stock) |
| Motor de cuantización | llama.cpp build 12420, gguf-py |
| Régimen de verificación | ctx 4096, según la suite Paretrix |

## Arquitectura y entrenamiento

El modelo base MiniCPM-OCR-1.0 es un vision-language model de OpenBMB orientado a OCR y parsing de documentos, con pipeline image-text-to-text. La información disponible no detalla la arquitectura interna (número de capas, dimensión oculta, mecanismo de atención, encoder visual), el número de tokens de entrenamiento ni la composición del dataset. Tampoco se documenta si hubo RLHF, DPO u otras fases de alineación. Lo que sí se indica es la existencia de un módulo DSpark (openbmb/MiniCPM-OCR-1.0-DSpark) descrito como draft para decodificación especulativa, que se incluye en esta distribución.

La innovación técnica destacable de esta ficha es la metodología Paretrix. Según la model card, alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) se mueve cada clase de tensor de forma aislada a cada tipo de cuantización y se mide contra los logits BF16; después, un problema de mochila exacto planifica cada nivel a partir de esas celdas, y un duelo en el régimen de verificación (ctx 4096) decide si el plan sustituye al campeón. La suite reporta 25 dominaciones estrictas de Pareto. Esto contrasta con la cuantización uniforme estándar, que aplica un mismo bitwidth a toda la red.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes y documentos.
- Parsing de documentos estructurados.
- Reconocimiento de tablas (table-recognition, según los tags del repositorio).
- Reconocimiento de fórmulas (formula-recognition, según los tags).
- Procesamiento multimodal imagen-texto (pipeline image-text-to-text).
- Conversación multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Decodificación especulativa mediante el draft DSpark incluido.
- Soporte de los idiomas inglés y chino.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles en la información proporcionada.
- Vision, sí; audio, no documentado.

## Casos de uso

- Digitalización de facturas y albaranes: el modelo puede extraer campos estructurados de documentos escaneados, y las variantes Compact-33pc o Mini-30pc (446-487 MiB) permiten ejecutarlo en entornos con poca memoria manteniendo un ΔPPL de +0,35 a +0,45 frente a BF16.
- Extracción de tablas de informes financieros: el tag table-recognition indica soporte específico; conviene usar Quality-36pc (528 MiB) o superior para preservar la estructura de celdas, dado que las variantes por debajo de 30pc degradan la fidelidad de forma notable (KLD de 0,0883 en Nano-27pc frente a 0,0178 en Quality-36pc).
- Conversión de fórmulas matemáticas en artículos a LaTeX: el tag formula-recognition sugiere esta capacidad; para publicaciones científicas se recomienda Fidelity-48pc o Precision-42pc, con KLD de 0,0027 y 0,0055 respectivamente.
- Procesamiento por lotes en CPU o GPU de gama baja: con variantes de 323-446 MiB y despliegue en llama.cpp, es viable procesar grandes volúmenes de imágenes en hardware modesto, aceptando el incremento de PPL de Femto-21pc (+3,88).
- Servicio de OCR en un endpoint HTTP: el tag endpoints_compatible y el pipeline image-text-to-text permiten exponerlo como servicio; el draft DSpark acelera la generación mediante decodificación especulativa.
- Preprocesado de corpus para RAG documental: extraer texto, tablas y fórmulas de PDFs antes de indexarlos, usando Quality-36pc como compromiso entre tamaño (528 MiB) y fidelidad (KLD 0,0178).
- Asistencia a la lectura de documentos en inglés y chino: el modelo soporta ambos idiomas, útil para entornos bilingües; no hay soporte documentado de castellano.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de cuantización frente a los logits BF16 (PPL, ΔPPL, KLD, RMS Δp, top-p), no benchmarks de tareas como MMLU o HumanEval. Se reproducen a continuación:

| Modelo | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 774 | 15,3214 | +0,0821 | 0,0014 | 0,98% | 98,0% |
| Fidelity-48pc | 704 | 15,3345 | +0,0952 | 0,0027 | 1,36% | 97,4% |
| Precision-42pc | 611 | 15,3745 | +0,1351 | 0,0055 | 1,98% | 96,0% |
| Q6_K-imx (stock) | 600 | 15,3864 | +0,1471 | 0,0064 | 2,13% | 95,7% |
| Q5_K_M-imx (stock) | 554 | 15,5728 | +0,3335 | 0,0145 | 3,25% | 93,2% |
| Quality-36pc ⭐ | 528 | 15,5348 | +0,2955 | 0,0178 | 3,58% | 92,5% |
| Compact-33pc | 487 | 15,5880 | +0,3487 | 0,0305 | 4,60% | 90,6% |
| IQ4_XS-imx (stock) | 486 | 15,5595 | +0,3202 | 0,0483 | 5,63% | 88,8% |
| Mini-30pc | 446 | 15,6881 | +0,4487 | 0,0528 | 5,90% | 87,5% |
| IQ3_M-imx (stock) | 438 | 16,3886 | +1,1493 | 0,1470 | 9,88% | 81,1% |
| Nano-27pc | 405 | 16,1149 | +0,8756 | 0,0883 | 7,83% | 84,0% |
| Pico-24pc | 364 | 17,2935 | +2,0541 | 0,1777 | 11,04% | 78,2% |
| Femto-21pc | 323 | 19,1170 | +3,8777 | 0,3136 | 14,60% | 70,6% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso va de 323 MiB (Femto-21pc) a 774 MiB (Q8_0), por lo que el modelo cabe holgadamente en cualquier GPU consumer; el consumo adicional corresponde al encoder visual, la caché KV y el draft DSpark, cuyo tamaño no se detalla.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM libre debería bastar; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU consumer: sí, en todas las variantes, incluidas iGPU y CPU por el reducido tamaño.
- Opciones de despliegue: llama.cpp (build 12420, motor usado para cuantizar); el formato GGUF es también compatible con Ollama y otros runners basados en llama.cpp. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; el draft DSpark está orientado a decodificación especulativa, lo que debería reducir la latencia de generación, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de tareas para comparar con alternativas de la misma categoría (por ejemplo, otros OCR compactos multimodales). La comparación interna relevante es entre las propias variantes de cuantización:

| Variante | Tamaño | ΔPPL | KLD | Compromiso |
|---|---:|---:|---:|---|
| Q8_0 stock | 774 MiB | +0,0821 | 0,0014 | Máxima fidelidad, mayor tamaño |
| Fidelity-48pc | 704 MiB | +0,0952 | 0,0027 | Casi idéntico a Q8_0 con 9% menos peso |
| Quality-36pc | 528 MiB | +0,2955 | 0,0178 | Recomendado por el autor |
| Mini-30pc | 446 MiB | +0,4487 | 0,0528 | Equilibrio para hardware limitado |
| Femto-21pc | 323 MiB | +3,8777 | 0,3136 | Solo para máxima compresión |

Comparativa con modelos alternativos de la misma categoría: no disponible.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay soporte documentado de castellano ni de otros idiomas.
- El modelo base tiene ~752M de parámetros, por lo que su capacidad de razonamiento general es limitada frente a modelos mayores; está especializado en OCR y parsing de documentos.
- Las cuantizaciones por debajo de 30pc muestran degradación notable: Nano-27pc tiene KLD 0,0883 y Femto-21pc llega a ΔPPL +3,8777, lo que puede afectar a la precisión de transcripción en documentos densos.
- Riesgo de alucinación: no cuantificado en la información proporcionada; es un riesgo inherente a los modelos generativos de OCR, especialmente con imágenes de baja calidad.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0 en el modelo base y en esta distribución, lo que permite uso comercial; conviene verificar los términos del modelo base y del draft DSpark en sus repositorios originales.
- Las métricas de PPL y KLD se midieron en un régimen de contexto de 4096; el comportamiento con contextos mayores o imágenes de alta resolución no está documentado.
- El repositorio tiene 0 likes y fue creado en noviembre de 2026; es una distribución de terceros, no oficial de OpenBMB, por lo que la reproducibilidad de las cuantizaciones depende de la metodología Paretrix del autor.
- No se documentan capacidades de tool calling ni de agente, lo que limita su integración en pipelines complejos sin capas adicionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/MiniCPM-OCR-1.0-DSpark-Paretrix-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-1.0
- Draft DSpark: https://huggingface.co/openbmb/MiniCPM-OCR-1.0-DSpark
- Suite Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp
