# Qtensor/gemma-4-12b-it-qtensor-GGUF

## Resumen

QTensor Gemma 4 12B IT es una cuantización GGUF de tipo post-training quantization (PTQ) del modelo google/gemma-4-12B-it, publicada por el usuario Qtensor y orientada a despliegue en hardware de gama baja (portátiles con 6 GB de VRAM y GPUs de escritorio con 8 GB). El modelo conserva la naturaleza multimodal image-text-to-text del modelo base y se distribuye en dos variantes (QTensor-6G-IQ3 y QTensor-8G-IQ3) más un proyector de visión separado (mmproj-Q8_0.gguf) que preserva el peso v.patch_embd.weight en F32.

La relevancia de esta ficha radica en que demuestra que un modelo de 11.907.350.576 parámetros puede ejecutarse íntegramente en GPU (49/49 capas descargadas) en tarjetas de 6 GB mediante cuantización IQ3 combinada con KV cache cuantizada (q8_0). El autor reporta mejoras de entre +5% y +6% en MATH-500 y de +6% a +8% en HumanEval frente a la cuantización Unsloth UD-IQ3_XXS, con una divergencia KL (KLD) de 1.0392 en la variante 8G y 1.2570 en la 6G respecto al modelo en BF16.

La licencia declarada en el repositorio es Apache 2.0, aunque conviene verificar la licencia del modelo base google/gemma-4-12B-it antes de uso comercial, ya que los términos de Gemma suelen incluir cláusulas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), cuantizado en GGUF; arquitectura interna del modelo base no detallada en la información disponible |
| Parametros totales | 11.907.350.576 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configuración recomendada en los ejemplos de llama-server; el modelo base podría soportar más, no confirmado) |
| Tipos de cuantizacion | IQ3 (variantes QTensor-6G-IQ3 y QTensor-8G-IQ3); proyector de visión mmproj-Q8_0.gguf con v.patch_embd.weight en F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (declarada en el repo; verificar licencia del modelo base) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El repositorio contiene cuantizaciones GGUF del modelo google/gemma-4-12B-it, un modelo multimodal de 11.9 mil millones de parámetros. La técnica empleada es una cuantización post-training (PTQ) sin reentrenamiento, descrita por el autor como "Fisher-weighted 0-1 Knapsack PTQ", es decir, una asignación de bits por capa basada en la importancia de Fisher y resuelta como problema de mochila 0-1. El objetivo declarado es evitar capas FFN en 2 bits ("zero 2-bit FFNs") y lograr descarga completa en GPU (49/49 capas) en tarjetas de 6 GB.

El componente de visión se distribuye por separado como mmproj-Q8_0.gguf (0.1481 GiB). El autor señala que los proyectores F16 habituales cuantizan v.patch_embd.weight a F16, lo que provoca saturación en visión (salidas "white" o tokens no válidos), mientras que su proyector mantiene ese peso en F32. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO. La modalidad de audio nativa de Gemma 4 (gemma4ua) se describe como experimental en llama.cpp y no forma parte del alcance de esta release.

## Capacidades

- Generación de texto conversacional (pipeline image-text-to-text, tag conversational).
- Comprensión de imágenes mediante el proyector mmproj-Q8_0.gguf (visión multimodal).
- Razonamiento matemático: el autor reporta 67%/70% en MATH-500 (estricto/SymPy) para la variante 6G y 67%/71% para la 8G.
- Generación de código: 96.0% (48/50) en HumanEval para 6G y 94.0% (47/50) para 8G.
- Razonamiento de cadena larga: se reporta cierre de CoT a 4K en 3/5 casos (6G) y 2/5 (8G).
- Ejecución local en llama.cpp, LM Studio y Ollama.
- Soporte de plantilla Jinja (flag --jinja en llama-server).
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente local en portátiles de 6 GB: el modelo cabe con 5.34 GiB de VRAM pico a 8K de contexto usando KV cache q8_0 y visión en GPU, lo que permite desplegar un asistente multimodal sin conexión en equipos de gama media.
- Análisis de documentos con imágenes en escritorio: la variante 8G con KV f16 y visión en GPU (5.89 GiB pico) es adecuada para extraer información de capturas, diagramas o formularios escaneados en un PC con GPU de 8 GB.
- Generación de código asistida en IDE: con 94-96% en HumanEval, el modelo puede integrarse como backend local de autocompletado o revisión de código en pipelines de desarrollo sin depender de APIs externas.
- Resolución de problemas matemáticos y razonamiento paso a paso: los resultados de MATH-500 (70-71% en modo SymPy) y el cierre de CoT a 4K lo hacen viable para tutoría o verificación de cálculos en entornos educativos.
- Prototipado de aplicaciones multimodales con llama-server: la compatibilidad con endpoints y la plantilla Jinja permiten montar un servidor HTTP local para pruebas de concepto de visión + texto.
- Evaluación comparativa de cuantizaciones: el repositorio incluye trazas de evaluación verificadas (2.945 filas) en el dataset Qtensor/gemma-4-edge-benchmarks, útil para investigadores que comparan técnicas de PTQ.
- Despliegue en edge AI con Ollama o LM Studio: los archivos GGUF y las instrucciones de Modelfile permiten distribuir el modelo a usuarios finales con un solo comando.

## Benchmarks y rendimiento

| Metrica | QTensor-6G-IQ3 | QTensor-8G-IQ3 | Unsloth UD-IQ3_XXS |
|---|---|---|---|
| Tamano en disco (GiB / GB) | 4.2997 / 4.6168 | 4.5997 / 4.9389 | 4.3211 / 4.6397 |
| KLD vs BF16 | 1.2570 | 1.0392 | no disponible |
| Perplejidad (PPL) | no disponible | 75.81 | no disponible |
| Top-1 agreement | no disponible | 68.13% | no disponible |
| MATH-500 (estricto / SymPy) | 67% / 70% | 67% / 71% | no disponible |
| HumanEval (50) | 96.0% (48/50) | 94.0% (47/50) | no disponible |
| Cierre CoT 4K | 3/5 | 2/5 | no disponible |
| VRAM pico 8K (q8_0 KV + visión GPU) | 5.3378 GiB | no disponible | no disponible |
| VRAM pico 8K (f16 KV + visión GPU) | 5.5934 GiB | 5.8947 GiB | no disponible |
| Velocidad decodificación 8K | 110.0 tok/s (q8_0) / 114.2 tok/s (f16) | 109.3 tok/s (f16) / 105.5 tok/s (q8_0 con CPU mmproj) | no disponible |

Las mediciones se realizaron con llama-server (CUDA 13.5, RTX 5080, Windows 11), --ubatch-size 512, decodificación greedy determinista (temperature=0.0, top_k=1, seed=42) y paridad 1:1 en /tokenize. El autor afirma mejoras de +5% a +6% en MATH-500 y +6% a +8% en HumanEval frente a Unsloth UD-IQ3_XXS, aunque la tabla comparativa mostrada no incluye los valores numéricos de Unsloth para esas métricas.

## Requisitos de hardware

- VRAM estimada: 5.03-5.34 GiB pico a 8K de contexto para QTensor-6G-IQ3 (según si la visión se descarga en GPU o CPU); 5.33-5.89 GiB para QTensor-8G-IQ3.
- GPU recomendadas: RTX 5080 (usada en las pruebas del autor), GPUs de escritorio con 8 GB (serie RTX 30/40 de gama media), portátiles con 6 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas de 6 GB con KV q8_0 y visión en GPU (5.34 GiB) o con visión en CPU (5.03 GiB); en 8 GB con KV f16 (5.59-5.89 GiB).
- Opciones de despliegue: llama.cpp (llama-server), LM Studio, Ollama. Flags recomendados: -ngl 99 --fit off -c 8192 --ubatch-size 512 --jinja; para 6 GB con visión en GPU añadir -ctk q8_0 -ctv q8_0; para visión en CPU añadir --no-mmproj-offload.
- Latencia y throughput: 110.0 tok/s (6G, q8_0 KV, visión GPU), 114.2 tok/s (6G, f16 KV), 109.3 tok/s (8G, f16 KV), 105.5 tok/s (8G, q8_0 KV con visión en CPU), medidos en RTX 5080 a 8K de contexto.
- Advertencia de runtime: usar --ubatch-size 512; con 2048 se añaden +0.4073 GiB de buffer CUDA0 sin ganancia en tarjetas de 6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QTensor Gemma 4 12B IT (6G/8G IQ3) | 11.9B | 8192 (recomendado) | MATH-500 67-71%, HumanEval 94-96% | apache-2.0 (verificar base) | GGUF en Hugging Face |
| Unsloth UD-IQ3_XXS (Gemma 4 12B) | 11.9B | no disponible | no disponible en la información | no disponible | GGUF |
| google/gemma-4-12B-it (BF16) | 11.9B | no disponible | referencia (KLD 0) | licencia Gemma (verificar) | Hugging Face |
| QTensor Gemma 4 26B A4B IT | no disponible | no disponible | no disponible | no disponible | GGUF en Hugging Face (otra variante de la serie) |

La comparativa directa con Unsloth UD-IQ3_XXS se limita al tamaño en disco (4.2997 GiB frente a 4.3211 GiB) y a las afirmaciones cualitativas del autor sobre MATH-500 y HumanEval; no se han publicado en la información disponible los valores numéricos de Unsloth para esas métricas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos del modelo base google/gemma-4-12B-it.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización IQ3 introduce distorsión (KLD 1.0392-1.2570 frente a BF16), lo que puede degradar la fidelidad en tareas sensibles.
- Limitaciones de contexto: los ejemplos de despliegue usan 8192 tokens; no se confirma si el modelo base soporta contextos mayores en esta cuantización.
- Idiomas: no se especifican los idiomas soportados.
- Restricciones de licencia: el repo declara apache-2.0, pero el modelo base es de Google y su licencia (Gemma) puede imponer condiciones adicionales para uso comercial; es necesario verificar los términos del modelo base.
- Visión: requiere el proyector mmproj-Q8_0.gguf incluido; los proyectores F16 de terceros pueden provocar saturación en visión según el autor.
- Audio: la modalidad de audio nativa de Gemma 4 (gemma4ua) es experimental en llama.cpp y no está soportada en esta release.
- Runtime: con --ubatch-size 2048 se añaden +0.4073 GiB de VRAM sin mejora de rendimiento en tarjetas de 6 GB.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia comunitaria extensa de validación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de benchmarks: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Variante MoE 26B A4B: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Colección QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
