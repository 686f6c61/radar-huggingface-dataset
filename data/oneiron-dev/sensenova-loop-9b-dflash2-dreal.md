# oneiron-dev/SenseNova-Loop-9B-DFlash2-DREAL

## Resumen

SenseNova-Loop-9B-DFlash2-DREAL es un paquete de pesos y runtime de inferencia publicado por oneiron-dev sobre el modelo base sensenova/SenseNova-Loop-9B-DFlash2. No se trata de un modelo entrenado desde cero, sino de un drafter de decodificación especulativa (DFlash2) afinado con el método D-REAL (on-policy expected acceptance con regularización TVP atenuada) y empaquetado junto a un motor de inferencia autocontenido escrito en PyTorch y Triton, con grafos CUDA precompilados para una única RTX 4090.

El objetivo es acelerar la generación del modelo SenseNova-Loop-9B en hardware de consumo. Según la model card, la versión v3 alcanza 318,32 tok/s en la variante Hybrid W4A16 All-Head, lo que supone un factor de 8,7326x frente a los 32,99 tok/s del modo nativo BF16, con un pico de VRAM de 8,08 GiB. La arquitectura del modelo base es de tipo transformer con capas looped (reutilización iterativa de bloques) y componentes de atención lineal Gated DeltaNet, según los tags y la descripción del runtime.

El repositorio tiene un tamaño de 2,0 GB y contiene un único archivo model.safetensors fusionado con 81 claves que replica el layout de serving del DFlash2 original. El número de parámetros reportado en safetensors es de 967.264.768, dato que conviene contrastar con la denominación "9B" del modelo base, ya que probablemente corresponde solo al drafter o a un subconjunto de los pesos empaquetados. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas looped y atención lineal Gated DeltaNet (modelo base); drafter de decodificación especulativa DFlash2 |
| Parametros totales | 967.264.768 (según safetensors del repo); el modelo base se denomina 9B, no disponible el desglose exacto |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, W4A16 (INT4-G128), híbridos W4A16+FP8 y W4A16 All-Head |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors fusionado, 81 claves) |

## Arquitectura y entrenamiento

El modelo base SenseNova-Loop-9B emplea una arquitectura transformer con capas looped, en la que ciertos bloques se reutilizan de forma iterativa, combinada con capas de atención lineal Gated DeltaNet (GDN) y un número limitado de capas de atención completa (8 capas físicas de atención completa según la model card). Sobre esta base, el paquete DFlash2 añade un drafter de decodificación especulativa que propone K tokens candidatos por paso, verificados posteriormente por el modelo objetivo. El drafter se post-entrena con D-REAL, un método de optimización de la aceptación esperada on-policy con regularización TVP atenuada, según describe el autor.

La innovación técnica principal de la versión v3 es el runtime: un grafo CUDA único (FusedSpecStepGraph) que fusiona drafting, verificación del objetivo, proyección de contexto del drafter, aceptación de prefijo en GPU con clamping de EOS y rollback perezoso de Gated DeltaNet y conv1d, con una sola lectura fijada por paso especulativo. Además, incorpora un kernel WY Chunked Parallel Gated DeltaNet (triton_gdn_wy_chunk) que sustituye la verificación secuencial por token por una inversa triangular de duplicación de bloques exacta, kernels W4A16-K32 con tabla de autotuning específica para RTX 4090, y un vocabulario dinámico opcional de 65536 entradas para el drafter (DynamicDraftHeadV4) sin pérdida, mientras la verificación del objetivo siempre puntúa el vocabulario completo. No requiere compilaciones externas de flash-linear-attention ni causal_conv1d.

## Capacidades

- Generación de texto autoregresiva sobre el modelo base SenseNova-Loop-9B, con aceleración por decodificación especulativa.
- Razonamiento y matemáticas: la model card reporta resultados en GSM8K (hasta 0,9688 de precisión en la variante Hybrid W4A16 All-Head) y ARC-Challenge.
- Decodificación especulativa con drafter D-REAL, con valores de K configurables (K=7, K=11, K=15 según la variante).
- Cuantización en FP8, W4A16 e híbrida, con verificación del objetivo siempre en precisión completa del vocabulario.
- Ejecución en un único grafo CUDA con rollback perezoso de estado recurrente (Gated DeltaNet y conv1d).
- Soporte de vocabulario dinámico de draft (65536 entradas) opcional y sin pérdida.
- Tool calling, function calling, capacidades multimodales o de audio: no disponible en la información proporcionada.

## Casos de uso

- Servicio de generación de texto de baja latencia en una sola GPU de consumo: el runtime permite servir el modelo SenseNova-Loop-9B en una RTX 4090 con hasta 318 tok/s, adecuado para chatbots interactivos donde la latencia por token es crítica.
- Razonamiento matemático en producción: con 0,9688 de precisión en GSM8K en la variante Hybrid W4A16 All-Head, el modelo es apto para pipelines de resolución de problemas aritméticos y verificación de cálculos.
- Evaluación e investigación en decodificación especulativa: el paquete incluye los pesos del drafter y el runtime, lo que permite reproducir los experimentos de aceptación (mean tau) y comparar variantes de K y cuantización.
- Despliegue en entornos con VRAM limitada: la variante Hybrid W4A16 All-Head cabe en 8,08 GiB, lo que permite ejecutar el modelo junto a otros procesos en GPUs de 16-24 GB.
- Prototipado de asistentes con contexto de razonamiento: la combinación de capas looped y atención lineal Gated DeltaNet está pensada para eficiencia en secuencias largas, útil en tareas de razonamiento multi-paso.
- Benchmarking de kernels Triton: los kernels W4A16-K32 y la tabla de autotuning para RTX 4090 sirven como referencia para desarrolladores que optimizan inferencia de modelos cuantizados en hardware de consumo.
- Fine-tuning posterior sobre el drafter: al estar los pesos en safetensors y con licencia Apache-2.0, se puede adaptar el drafter a dominios específicos manteniendo el motor de inferencia.

## Benchmarks y rendimiento

Resultados medidos de extremo a extremo (incluyendo prefill) sobre 48 prompts sellados (32 de test GSM8K + 16 de ARC-Challenge), hasta 256 tokens generados por prompt, batch size 1, decodificación greedy, una RTX 4090, run LP-085:

| Tier | Arm | Decode tok/s | vs nativo | Mean tau | Acc global | GSM8K | ARC | VRAM pico |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 Turbo | Native | 32,99 | 1,0000x | - | 0,7500 | 0,8750 | 0,5000 | 19,22 GiB |
| BF16 Turbo | Stock DFlash2 K=7 | 110,46 | 3,3312x | 3,8561 | 0,7292 | 0,8750 | 0,4375 | 19,22 GiB |
| BF16 Turbo | D-REAL K=11 | 117,70 | 3,5423x | 4,2444 | 0,7292 | 0,8750 | 0,4375 | 19,22 GiB |
| BF16 Turbo | D-REAL K=15 | 117,96 | 3,5485x | 4,2722 | 0,7292 | 0,8750 | 0,4375 | 19,22 GiB |
| FP8 Turbo | Native | 58,60 | 1,0000x | - | 0,7500 | 0,9375 | 0,3750 | 11,87 GiB |
| FP8 Turbo | Stock DFlash2 K=7 | 187,65 | 3,1662x | 3,9085 | 0,7292 | 0,9062 | 0,3750 | 11,87 GiB |
| FP8 Turbo | D-REAL K=11 | 204,92 | 3,4611x | 4,2900 | 0,7500 | 0,9375 | 0,3750 | 11,87 GiB |
| FP8 Turbo | D-REAL K=15 | 204,76 | 3,4595x | 4,3403 | 0,7500 | 0,9375 | 0,3750 | 11,87 GiB |
| FP8 Turbo | D-REAL K=11 (V_draft) | 203,59 | 3,4355x | 4,1830 | 0,7292 | 0,9062 | 0,3750 | 11,87 GiB |
| Hybrid W4A16+FP8 Turbo | Native | 91,38 | 1,0000x | - | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |
| Hybrid W4A16+FP8 Turbo | Stock DFlash2 K=7 | 272,90 | 2,9847x | 3,8290 | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |
| Hybrid W4A16+FP8 Turbo | D-REAL K=11 | 291,50 | 3,1888x | 4,1917 | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |
| Hybrid W4A16+FP8 Turbo | D-REAL K=15 | 291,99 | 3,1819x | 4,2117 | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |
| Hybrid W4A16+FP8 Turbo | D-REAL K=11 (V_draft) | 295,26 | 3,2178x | 4,1683 | 0,7917 | 0,9688 | 0,4375 | 8,99 GiB |
| Hybrid W4A16 All-Head | D-REAL K=11 | 318,32 | 8,7326x | no disponible | 0,8125 | 0,9688 | 0,5000 | 8,08 GiB |

La model card también reporta la progresión entre versiones del mismo conjunto sellado: v1 (33,16 tok/s), v2 (103,10 tok/s en BF16 sin pérdida, 220,20 tok/s híbrido, 224,00 tok/s INT4) y v3 (hasta 318,32 tok/s). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,08 GiB (Hybrid W4A16 All-Head), 8,99 GiB (Hybrid W4A16+FP8), 11,87 GiB (FP8) y 19,22 GiB (BF16 sin pérdida).
- GPU objetivo: el runtime y la tabla de autotuning están diseñados específicamente para una RTX 4090; no se garantiza funcionamiento en otras GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en todas las variantes; las variantes híbridas de 8-9 GiB podrían caber en GPU de 12-16 GB, aunque no se confirma compatibilidad.
- Opciones de despliegue: runtime propio basado en PyTorch + Triton con grafos CUDA; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 318,32 tok/s (Hybrid W4A16 All-Head), 295,26 tok/s (Hybrid W4A16+FP8), 204,92 tok/s (FP8) y 117,96 tok/s (BF16), medidos en batch size 1 con decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-DFlash2-DREAL (este) | 967.264.768 en safetensors; base 9B | no disponible | 318,32 tok/s (híbrido W4A16) | Apache-2.0 | Hugging Face |
| SenseNova-Loop-9B-DFlash2 (stock, K=7) | base 9B | no disponible | 272,90 tok/s (híbrido) / 110,46 tok/s (BF16) | no disponible | Hugging Face |
| SenseNova-Loop-9B nativo BF16 | base 9B | no disponible | 32,99 tok/s (BF16) / 91,38 tok/s (híbrido) | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El runtime está optimizado y autotuneado para una única RTX 4090; el rendimiento en otras GPU no está verificado y podría degradarse notablemente.
- El número de parámetros reportado en safetensors (967.264.768) no coincide con la denominación "9B" del modelo base; conviene verificar qué subconjunto de pesos contiene el archivo fusionado antes de asumir capacidades del modelo completo.
- La decodificación especulativa puede introducir degradación de precisión: en BF16, la precisión global baja de 0,7500 (nativo) a 0,7292 con D-REAL, y ARC-Challenge cae de 0,5000 a 0,4375.
- Las variantes cuantizadas muestran distinta precisión en ARC-Challenge (0,3750 en FP8 frente a 0,5000 en BF16 nativo), lo que puede afectar a tareas de razonamiento.
- No se especifican los idiomas soportados ni la longitud de contexto; no se puede garantizar comportamiento multilingüe ni en secuencias largas.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- Aunque la licencia es Apache-2.0, el modelo base y el drafter original pueden tener condiciones adicionales; conviene revisar las licencias de sensenova/SenseNova-Loop-9B y DFlash2 antes de uso comercial.
- El repositorio tiene pocas descargas (64) y ningún like, lo que sugiere validación comunitaria limitada.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval) ni evaluaciones independientes.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/SenseNova-Loop-9B-DFlash2-DREAL
- Modelo base: https://huggingface.co/sensenova/SenseNova-Loop-9B-DFlash2
- Modelo SenseNova-Loop-9B: https://huggingface.co/sensenova/SenseNova-Loop-9B
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
