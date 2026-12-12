# radbrad86/Qwen4-35B-A3B-FITQ-3.50bpw-AlphaCentauri

## Resumen

AlphaCentauri es una cuantización FITQ 1.0 del modelo Qwen4-35B-A3B, publicado por el usuario radbrad86 (BradRothman). Se trata de un checkpoint de 3,50 bits por peso que conserva el torre de visión y el drafter MTP del modelo original, pensado para ejecutarse en una única GPU de 24 GB con contexto muy largo (hasta 512K tokens mediante caché KV INT8 y decodificación especulativa DFlash2). El modelo base es un MoE de la familia Qwen4 desarrollado por el equipo Qwen, bajo licencia Apache-2.0.

La relevancia de esta ficha no reside en el modelo subyacente, sino en la técnica de compresión: FITQ 1.0 es un formato de cuantización por trellis con activaciones rotadas de 8 bits (A8), calibración de 4096 tokens sobre siete dominios y destilación post-cuantización para recuperar divergencia KL. El autor reporta una KL de 0,031568 sobre un benchmark retenido de 84 documentos y 201.036 tokens, con una huella total en GPU de 15,93 GiB (15,10 GiB para el modelo de lenguaje).

El resultado es un punto de calidad por GiB que el autor sitúa por delante de checkpoints comparables de 14 a 17 GiB (EXLR8 3,25 bpw, EXLR8 3,00 bpw, REXL3 3,27 bpw y FITQ 3,20 bpw), con un 94,50 % de acuerdo Top-1 y solo un 0,092 % de "confident flips" respecto al modelo sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) con torre de visión y drafter MTP; pesos en formato FITQ 1.0 (trellis) con activaciones de 8 bits |
| Parametros totales | 35B (modelo base) |
| Parametros activos | 3B (modelo base, MoE) |
| Longitud de contexto | Hasta 512K tokens en GPU de 24 GB con caché KV INT8 + DFlash2; contexto nativo del base no disponible |
| Tipos de cuantizacion | FITQ 1.0 a 3,50 bpw (único peso publicado en este repo); activaciones A8 rotadas |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | FITQ (fichero único `.fitq` autocontenido, con sidecar SHA-256) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 35B parámetros totales y 3B activos por token, lo que permite un coste de cómputo por token propio de un modelo de 3B. Incluye una torre de visión (pipeline image-text-to-text) y un drafter MTP para decodificación especulativa. Sobre ese base, esta release aplica cuantización post-entrenamiento en formato FITQ 1.0, un esquema de trellis con codebooks y matemática de activaciones de 8 bits.

El proceso de cuantización incluyó una fase de calibración con un corpus público de 4096 tokens repartido en siete dominios (curación del autor), un asignador dinámico de sensibilidad por dominio y una etapa de destilación de KL post-cuantización para recuperar calidad. El autor menciona además un guard automático QSA con `S_sparse = 2051`. No se dispone de información sobre el número de tokens de preentrenamiento del modelo base, la composición del dataset original ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventanas de contexto muy largas (hasta 512K en 24 GB).
- Generación de código: el autor reporta la KL más baja en el dominio Code entre los checkpoints comparados (0,01219).
- Uso de herramientas y flujos agénticos: dominio Tool Use evaluado explícitamente, con mejora del 19 % en KL frente a EXLR8 3,25.
- Matemáticas y ciencia: dominio Math & Science evaluado, con mejora del 12 % en KL frente a EXLR8 3,25.
- Capacidades de visión: pipeline image-text-to-text con torre de visión incluida en el checkpoint.
- Decodificación especulativa mediante drafter MTP (DFlash2).
- Soporte multilingüe limitado a inglés, chino y otros idiomas no detallados.
- No se documenta en la información disponible un modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistencia sobre repositorios completos: con hasta 512K tokens de contexto en una RTX 4090 o 5090, el modelo puede ingerir un monorepo mediano y responder preguntas de arquitectura sin recuperación externa.
- Agentes de código en CI/CD: el bajo coste por token (3B activos) y el soporte de tool calling permiten integrarlo en pipelines que ejecutan tests, leen logs y proponen parches en cada push.
- Análisis de documentos largos con imágenes: al conservar la torre de visión, puede procesar informes escaneados, diagramas y capturas junto con texto extenso en una sola pasada.
- Despliegue en estación de trabajo de 24 GB: sustituye a un modelo denso de mayor tamaño para tareas de generación y razonamiento, manteniendo latencia de un modelo de 3B activos.
- Fine-tuning con LoRA sobre el checkpoint cuantizado: el autor destaca el margen de VRAM (15,93 GiB de 24) para añadir sidecars LoRA y adaptar el modelo a dominios verticales.
- Evaluación e investigación en cuantización: sirve como referencia reproducible de FITQ 1.0 con JSONs de evaluación y verificación SHA-256 incluidos, útil para comparar esquemas de compresión.
- Atención al cliente multilingüe (inglés y chino) con historiales largos, aprovechando la ventana extendida y el coste reducido por consulta.

## Benchmarks y rendimiento

Datos reportados por el autor sobre el benchmark retenido de 84 documentos (201.036 tokens):

| Metrica | AlphaCentauri 3,50 bpw | EXLR8 3,25 bpw (17,0 GiB) | EXLR8 3,00 bpw k3 (16,1 GiB) | REXL3 3,27 bpw (16,2 GiB) | FITQ 3,20 bpw (14,8 GiB) |
|---|---|---|---|---|---|
| KL global (84 docs) | 0,031568 | 0,0323 | 0,0370 | 0,0385 | 0,0471 |
| KL Code | 0,01219 | no disponible | no disponible | no disponible | no disponible |
| Acuerdo Top-1 | 94,50 % | 94,6 % | no disponible | no disponible | no disponible |
| Confident flips | 0,092 % (102) | no disponible | no disponible | no disponible | no disponible |
| Delta PPL relativo | -0,508 % | no disponible | no disponible | no disponible | no disponible |
| Huella total en GPU | 15,93 GiB | 17,0 GiB | 16,1 GiB | 16,2 GiB | 14,8 GiB |

El autor reporta además la KL más baja en 6 de los 7 dominios evaluados. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,93 GiB de huella total en GPU (15,10 GiB para el modelo de lenguaje), según el autor.
- GPU objetivo: una única GPU de 24 GB, con RTX 3090, RTX 4090 y RTX 5090 mencionadas explícitamente.
- Cabe en GPU de consumo de 24 GB; no se documenta su comportamiento en GPUs de 16 GB o menos.
- Contexto alcanzable: hasta 512K tokens con caché KV INT8 y DFlash2 en 24 GB; el hermano de 4,20 bpw llega a 256K nativos.
- Despliegue: motor Strata (fork `radbrad86/Strata`, rama `fitq-all-in-one`) con kernels CUDA FITQ y serving `--ple-io direct`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KL 84 docs) | Licencia | Huella GPU |
|---|---|---|---|---|---|
| AlphaCentauri FITQ 3,50 bpw | 35B totales / 3B activos | Hasta 512K (24 GB) | 0,031568 | Apache-2.0 | 15,93 GiB |
| AlphaCentauri FITQ 4,20 bpw (hermano) | 35B totales / 3B activos | Hasta 256K nativo | 0,019416 | Apache-2.0 | 18,68 GiB |
| EXLR8 3,25 bpw | 35B totales / 3B activos | No disponible | 0,0323 | No disponible | 17,0 GiB |
| REXL3 3,27 bpw | 35B totales / 3B activos | No disponible | 0,0385 | No disponible | 16,2 GiB |
| FITQ 3,20 bpw (stock) | 35B totales / 3B activos | No disponible | 0,0471 | Apache-2.0 | 14,8 GiB |

## Limitaciones y advertencias

- Todos los números de calidad proceden del propio autor y del harness de evaluación de FITQ; no hay validación independiente en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validación por parte de la comunidad.
- La cuantización a 3,50 bpw introduce degradación medible: 0,092 % de confident flips y 94,50 % de acuerdo Top-1 frente al modelo sin cuantizar.
- El ecosistema de inferencia es restringido: requiere el motor Strata con kernels FITQ; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- El contexto de 512K depende de caché KV INT8 y decodificación especulativa; el rendimiento real en esa ventana puede degradarse respecto a los 16K evaluados.
- Idiomas documentados limitados a inglés, chino y "multilingüe" sin detalle; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación inherente al modelo base, no cuantificado en la información disponible; la cuantización puede agravarlo en dominios poco representados en la calibración.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B y del formato FITQ por separado.
- El checkpoint depende de un corpus de calibración de solo 4096 tokens en siete dominios; dominios fuera de esa distribución pueden sufrir mayor pérdida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/radbrad86/Qwen4-35B-A3B-FITQ-3.50bpw-AlphaCentauri
- Checkpoint hermano de 4,20 bpw: https://huggingface.co/radbrad86/Qwen4-35B-A3B-FITQ-4.20bpw-AlphaCentauri
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- FITQ (Morrowmake, GitHub): https://github.com/Morrowmake/fitq
- FITQ en Hugging Face: https://huggingface.co/Morrowmake
- Morrowmake en X: https://x.com/Morrowmake
- Motor Strata: https://github.com/Niko1221/Strata
- Fork de Strata con soporte FITQ: https://github.com/radbrad86/Strata/tree/fitq-all-in-one
- GPTware: https://github.com/GPTwareAiTeam
- Corpus de calibración 4K 7 dominios: https://huggingface.co/datasets/radbrad86/fitq-4k-7domain-calib
- BradRothman en X: https://x.com/BradRothman
