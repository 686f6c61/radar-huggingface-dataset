# shardiolabs/Gemma-4-26B-A4B-NVFP4

## Resumen

Gemma-4-26B-A4B-NVFP4 es una cuantización de precisión reducida del modelo multimodal `google/gemma-4-26B-A4B-it` de Google, publicada por el usuario shardiolabs bajo el proyecto Keystone. Se trata de un checkpoint derivado (no oficial) que aplica cuantización NVFP4 a los expertos enrutados y FP8 a las capas densas de MLP, atención y cabeza de salida, manteniendo en BF16 el embedding de entrada, el router, las normas, los escalares de capa y el codificador de visión.

El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, con una ventana de contexto declarada de 131.072 tokens y capacidad image-text-to-text. La cuantización reduce el payload de tensores del repo a 17,875 GB (frente a 18,782 GB de la build NVFP4 de NVIDIA) y la estimación de lectura de pesos por token a 3,208 GB/token, lo que permite servir el modelo en hardware de un solo nodo con memoria limitada, como una NVIDIA GB10.

Su relevancia radica en que demuestra que una cuantización agresiva (NVFP4 en expertos, FP8 en el resto) mantiene una alta concordancia con el modelo original —97,177 % de acuerdo greedy en la ablación— y ofrece un rendimiento medido de hasta 79,56 tokens/s en un solo stream y 302,29 tokens/s agregados con 8 streams sobre una GB10, superando a la build NVFP4 de NVIDIA en el mismo hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal, derivado de google/gemma-4-26B-A4B-it |
| Parámetros totales | 26B (según el nombre del modelo base; recuento no verificado) |
| Parámetros activos | ~4B (según el nombre del modelo base; no verificado) |
| Longitud de contexto | 131.072 tokens (declarada) |
| Tipos de cuantización | NVFP4 W4A4 (grupo 16) en expertos enrutados; FP8 E4M3 W8A8 en MLP denso, atención y cabeza de salida; BF16 en embedding, router, normas, escalares de capa y visión |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 17,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | google/gemma-4-26B-A4B-it (commit 4d7ae4984b7db7de8f8457170b3f1a419ee76d52) |
| Herramienta de cuantización | NVIDIA Model Optimizer 0.47.0 |
| KV cache | Declaración de metadatos FP8; sin tensores de escala K/V calibrados |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal de Google con 30 capas y 128 expertos por capa, cada uno con tres proyecciones (11.520 matrices de expertos enrutados en total). La cuantización se aplica de forma diferenciada: los expertos enrutados usan NVFP4 W4A4 con grupo 16 y escalas de bloque buscadas; el MLP denso (90 proyecciones) y la atención (115 proyecciones) usan FP8 E4M3 W8A8 por tensor con escala FP32 de pesos y escala de entrada estática calibrada; la cabeza de salida está desacoplada (`tie_word_embeddings=false`) y en FP8 E4M3 W8A8. El embedding de entrada, el router, las normas, los escalares de capa y el codificador de visión permanecen en BF16 original.

La elección del layout proviene de una ablación familiar documentada en el repositorio del autor: con los mismos expertos NVFP4, mantener MLP denso y atención en BF16 da un 97,397 % de acuerdo greedy con el siguiente token; cuantizar solo el MLP denso a NVFP4 lo baja al 96,455 % y solo la atención al 95,512 %; usar FP8 en ambos da 97,151 %. La build final (r3) con cabeza FP8 por tensor mide 97,177 %. No se dispone de información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional e instruccional (variante `-it` del modelo base).
- Procesamiento multimodal image-text-to-text: entrada de imágenes junto con texto.
- Razonamiento y matemáticas (evaluado en GSM8K con 244/250 aciertos en el conjunto de prueba fijado de 250 preguntas).
- Soporte de function calling / tool calling (30/30 en casos automáticos a través del parser de Gemma4).
- Capacidad de contexto largo: ventana declarada de 131.072 tokens, con TTFT medido a 24.000 tokens de entrada.
- Compatibilidad con decodificación especulativa mediante drafters (Google MTP depth 3 y DFlash width 8).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos, fotos de producto) gracias a su pipeline image-text-to-text y a una ventana de 131.072 tokens que permite mantener historiales largos sin truncar.
- Asistentes de código con tool calling: su soporte verificado de function calling (30/30 en el conjunto de pruebas) permite integrarlo en agentes que invocan herramientas externas, ejecutan comandos o consultan APIs en pipelines de CI/CD.
- Análisis de documentos largos con imágenes: la combinación de contexto de 131k tokens y entrada visual lo hace adecuado para extraer información de informes, facturas o contratos escaneados junto con su texto asociado.
- Despliegue en hardware de borde o estación de trabajo: con 17,9 GB de pesos y una lectura estimada de 3,208 GB/token, cabe en GPUs de un solo nodo con memoria moderada (por ejemplo, una GB10), lo que permite servir el modelo en entornos locales sin clúster.
- Servicio de inferencia de alto rendimiento con decodificación especulativa: usando vLLM 0.32.0 con Google MTP depth 3 se alcanzan 79,56 tokens/s en un stream y 302,29 tokens/s agregados con 8 streams, adecuado para aplicaciones interactivas con múltiples usuarios concurrentes.
- Evaluación y prototipado de cuantización: el checkpoint y sus notas de build sirven como referencia reproducible para investigadores que quieran comparar layouts de cuantización NVFP4/FP8 en modelos MoE multimodales.
- Razonamiento matemático asistido: con 244/250 en GSM8K sobre el conjunto fijado, es viable para tutores o asistentes de resolución de problemas paso a paso, siempre con verificación humana.

## Benchmarks y rendimiento

Rendimiento medido en una NVIDIA GB10 con Keystone 0.1.12, TP1, temperatura 0, hasta 512 tokens de salida, tres rondas tras warm-up:

| Checkpoint y receta | 1 stream (tokens/s) | 8 streams (tokens/s total) | TTFT 24k, 1 / 4 streams | GSM8K | Tools |
|---|---:|---:|---|---|---|
| Este checkpoint, vLLM 0.32.0 + Google MTP depth 3 | 79,56 | 302,29 | 7,277 / 18,857 s | 244/250 | 30/30 |
| Este checkpoint, SGLang 0.5.22 + DFlash width 8 | 72,04 | 254,05 | 5,348 / 13,836 s | 244/250 | 30/30 |
| Este checkpoint, SGLang + Google MTP depth 3 | 62,24 | 278,11 | 5,227 / 13,760 s | 242/250 | 30/30 |
| Este checkpoint, vLLM sin drafts | 58,53 | 216,26 | 6,540 / 16,373 s | 244/250 | 30/30 |
| Este checkpoint, SGLang sin drafts | 56,99 | 210,78 | 5,414 / 13,402 s | 244/250 | 30/30 |
| Build NVFP4 de NVIDIA en SGLang 0.5.22 sin drafter | 29,47 | 167,67 | 5,738 / 14,221 s | 243/250 | 30/30 |
| Build NVFP4 de NVIDIA en vLLM sin drafts | 29,73 | 164,89 | 7,129 / 17,779 s | 244/250 | 30/30 |
| Unsloth NVFP4 en vLLM sin drafts | 45,74 | 202,29 | 6,602 / 16,463 s | 244/250 | 30/30 |

Barrido completo de las recetas de despliegue incluidas:

| Receta | 1 stream (decode tokens/s) | 8 streams (agregado tokens/s) | TTFT objetivo 32k | Cold / warm ready |
|---|---:|---:|---:|---|
| vLLM MTP3 | 76,36 | 297,10 | 13,118 s | 261,79 / 184,99 s |
| SGLang DFlash8 | 71,69 | 255,15 | 7,836 s | 148,99 / 120,67 s |

Advertencias del autor: una respuesta de GSM8K equivale a 0,4 puntos porcentuales, por lo que estos resultados no establecen una ventaja de precisión; la concordancia greedy exacta no es una prueba de ausencia de pérdida, ya que las salidas sin drafter cambian con la forma de ejecución y, en vLLM, entre procesos.

## Requisitos de hardware

- VRAM estimada para inferencia: el payload de tensores es de 17,875 GB, por lo que se necesita al menos ~18 GB solo para pesos; con activaciones, KV cache y buffers conviene contar con 24 GB o más.
- GPU recomendadas: NVIDIA GB10 (hardware de referencia medido); por tamaño, cabría en GPUs con 24 GB o más (RTX 4090, A5000, L4, L40S) siempre que el soporte NVFP4/FP8 esté disponible en el motor de inferencia.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) si el runtime soporta NVFP4/FP8; en GPUs con menos de 24 GB requeriría cuantización adicional o descarga parcial.
- Opciones de despliegue: vLLM 0.32.0 y SGLang 0.5.22 (con soporte de drafters MTP y DFlash), Keystone 0.1.12 como capa de servicio; no se documenta soporte de llama.cpp u Ollama en la información disponible.
- Latencia y throughput: 79,56 tokens/s en un stream y 302,29 tokens/s con 8 streams en GB10 con vLLM + MTP3; TTFT de 7,277 s (1 stream) y 18,857 s (4 streams) para prompts de 24.000 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (GB10, 1 stream) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-NVFP4 (este) | 26B (MoE, ~4B activos) | 131.072 | 79,56 tokens/s (vLLM + MTP3) | apache-2.0 | Hugging Face |
| NVIDIA NVFP4 de gemma-4-26B-A4B | 26B (MoE, ~4B activos) | 131.072 | 29,73 tokens/s (vLLM sin drafts) | no disponible | Hugging Face |
| Unsloth NVFP4 de gemma-4-26B-A4B | 26B (MoE, ~4B activos) | no disponible | 45,74 tokens/s (vLLM sin drafts) | no disponible | Hugging Face |
| google/gemma-4-26B-A4B-it (BF16) | 26B (MoE, ~4B activos) | 131.072 | no disponible | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; al ser una cuantización del modelo base, hereda los sesgos de `google/gemma-4-26B-A4B-it`, no documentados en la información proporcionada.
- Riesgo de alucinación: no evaluado específicamente en la documentación; la cuantización reduce la concordancia greedy al 97,177 % frente al modelo original, lo que puede introducir divergencias en tareas sensibles.
- Limitaciones de contexto o idioma: los idiomas soportados no están disponibles; el contexto declarado es de 131.072 tokens pero el TTFT crece notablemente con prompts largos (13,118 s a 32k en vLLM MTP3).
- Restricciones de licencia: apache-2.0 según los metadatos, pero la licencia del modelo base de Google debe verificarse antes de uso comercial; el autor no documenta términos adicionales.
- Caveat de producción: la concordancia greedy no es prueba de ausencia de pérdida; las salidas sin drafter cambian con la forma de ejecución y entre procesos en vLLM. La estimación de lectura de pesos (3,208 GB/token) excluye activaciones, tráfico KV, buffers temporales y reutilización de caché, y no es un modelo completo de tráfico del motor.
- Dependencia de hardware: NVFP4 requiere soporte específico en el runtime y la GPU; sin él, el checkpoint no puede servirse en su forma nativa.
- Checkpoint derivado no oficial: publicado por shardiolabs, no por Google; el recuento de parámetros no está verificado y el tamaño del repo (17,9 GB) no debe usarse para inferir VRAM adicional.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/Gemma-4-26B-A4B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Notas de build: https://github.com/shardiolabs/recipes/blob/main/vllm/gemma-4-26b-a4b-shardiolabs-nvfp4-gb10/convert/NOTES.md
- Ablación de layout: https://github.com/shardiolabs/recipes/blob/main/comparisons/gemma-4-26b-a4b-nvfp4-builds-gb10/tensors/ablation/results/summary.md
- Matriz final de benchmarks: https://github.com/shardiolabs/recipes/blob/main/comparisons/gemma-4-26b-a4b-nvfp4-builds-gb10/bench/final-matrix.json
- Keystone: https://github.com/shardiolabs/keystone
