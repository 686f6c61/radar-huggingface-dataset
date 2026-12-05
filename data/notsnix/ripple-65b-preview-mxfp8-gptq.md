# notSnix/Ripple-65B-Preview-MXFP8-GPTQ

## Resumen

Ripple-65B-Preview-MXFP8-GPTQ es una cuantización de 8 bits del modelo Ripple-65B-Preview desarrollado por ricursiveAI, publicada por el usuario notSnix. Se trata de un transformer decoder-only de aproximadamente 64.800 millones de parámetros, reconvertido al formato MXFP8 (FP8 E4M3 con escalas de potencia de dos por bloque de 32 elementos) mediante GPTQ secuencial, con el objetivo de reducir el peso de 129,6 GB en BF16 a 67,8 GB y permitir la inferencia en una única GPU de 96 GB.

El modelo base se entrenó sobre un conjunto de datos derivado de la familia Nemotron de NVIDIA, que incluye dominios de agentes, programación competitiva, seguimiento de instrucciones, ciencia y multilingüismo. La cuantización aplica GPTQ dentro de la rejilla de escalas fija del formato MXFP8, lo que reduce la divergencia KL respecto a BF16 a 0,00275 y mantiene un 98,76% de acuerdo top-1 en tokens, según los datos publicados por el autor de la cuantización.

Es relevante ahora porque demuestra que un modelo de 65B puede desplegarse en hardware de una sola GPU profesional manteniendo una fidelidad próxima a BF16, gracias a la combinación de MXFP8 y GPTQ con calibración por capas. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (80 capas, según datos de la model card) |
| Parametros totales | 64.782.689.360 (~64,8B) |
| Parametros activos | no disponible (no es MoE según la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (FP8 E4M3 con escala UE8M0 por bloque de 32), GPTQ; pesos BF16 sin cuantizar en embeddings, lm_head, normas y value_res_lambda |
| Idiomas soportados | no disponible (el dataset de entrenamiento incluye dominios multilingues como japones y coreano) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (layout NVIDIA ModelOpt) |

## Arquitectura y entrenamiento

El modelo base Ripple-65B-Preview es un transformer decoder-only de 80 capas con proyecciones de atención (q, k, v, g, o) y de MLP (gate, up, down) en cada capa, además de una conexión de valor residual (value_res_lambda). La cuantización afecta a las 640 proyecciones del decoder, que se almacenan como valores FP8 E4M3 con una escala de exponente sesgado por cada 32 elementos de entrada, en el formato OCP MX. Permanecen en BF16 el embedding de tokens, el lm_head, todas las normas (incluidas q/k norms) y los pesos de la conexión de valor residual. La caché KV no está cuantizada y se mantiene en BF16.

El proceso de cuantización emplea GPTQ secuencial dentro de la rejilla de escalas fija del formato MXFP8: las activaciones de calibración fluyen capa a capa, de modo que cada capa recibe entradas de las capas ya cuantizadas, compensando el error acumulado. Se recogen matrices de Hessian por entrada compartida y GPTQ cuantiza columnas en orden, propagando el error a las columnas aún no cuantizadas (amortiguación del 1%, bloques de 128). La calibración usó 180 secuencias (12 por cada uno de 15 dominios, 2.048 tokens cada una) renderizadas con la plantilla de chat propia de Ripple. El modelo base se entrenó sobre datasets de NVIDIA Nemotron que cubren SFT agéntico, programación competitiva, seguimiento de instrucciones, ciencia y multilingüismo, además de muestras de preentrenamiento.

## Capacidades

- Generación de texto conversacional y seguimiento de instrucciones, con entrenamiento específico sobre el dataset Nemotron-SFT-Instruction-Following-Chat-v3.
- Razonamiento agéntico y tool calling, derivado del entrenamiento sobre Nemotron-SFT-Agentic-v2 (dominios de tool calling, search agent, interactive agent).
- Programación competitiva y generación de código, gracias al dataset Nemotron-SFT-Competitive-Programming-v2.
- Razonamiento científico y matemático, con datos de Nemotron-SFT-Science-v2 y dominios de web math y SFT math en la calibración.
- Capacidades multilingües parciales (japonés y coreano presentes en los datos de calibración y entrenamiento).
- Generación de SQL a partir de texto (text-to-SQL), según los dominios cubiertos en la calibración.
- Respuestas de control de calidad web y búsqueda (web QA, search agent).
- No se dispone de información sobre modo de razonamiento extendido, visión o audio.

## Casos de uso

- Asistencia conversacional multi-turno: el modelo puede gestionar diálogos con instrucciones complejas gracias a su entrenamiento en seguimiento de instrucciones y su ventana de contexto (longitud no especificada), adecuado para chatbots de atención al cliente con requisitos de razonamiento.
- Agentes autónomos con tool calling: su entrenamiento en dominios agénticos (search agent, interactive agent) permite integrarlo en pipelines que requieran invocar funciones externas, APIs o motores de búsqueda de forma iterativa.
- Generación de código en producción: el entrenamiento en programación competitiva y code lo hace adecuado para autocompletado, revisión de código o generación de tests dentro de pipelines de CI/CD.
- Análisis y generación de SQL: puede traducir preguntas en lenguaje natural a consultas SQL, útil en herramientas de business intelligence o asistentes de bases de datos.
- Razonamiento científico y resolución de problemas matemáticos: adecuado para plataformas educativas o asistentes de investigación que requieran explicaciones técnicas y cálculos.
- Despliegue en una sola GPU de 96 GB: al ocupar 67,8 GB, permite servir el modelo en una RTX PRO 6000 o similar sin necesidad de paralelismo de tensor, reduciendo la complejidad de infraestructura.
- Procesamiento multilingüe (japonés, coreano): puede emplearse en tareas de generación y comprensión en estos idiomas, aunque el soporte no está cuantificado formalmente.

## Benchmarks y rendimiento

Los datos publicados por el autor de la cuantización comparan la fidelidad respecto a BF16, no el rendimiento absoluto en benchmarks de tareas. No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

| Metrica (test split, 120 secuencias, 245.640 posiciones) | MXFP8 GPTQ (esta build) | MXFP8 round-to-nearest | BF16 original |
|---|---|---|---|
| KLD media vs BF16 | 0,00275 | 0,00614 | 0 (referencia) |
| IC 95% KLD | [0,00218, 0,00343] | [0,00502, 0,00733] | — |
| KLD mediana | 0,00012 | 0,00032 | — |
| KLD p99 | 0,02910 | 0,07358 | — |
| Acuerdo top-1 | 98,76% | 98,19% | 100% |

En el dev split (60 secuencias), la build GPTQ con 180 secuencias de calibración obtuvo KLD media de 0,00280 y acuerdo top-1 del 98,89%, frente a 0,00589 y 98,29% del redondeo MXFP8 simple. El autor indica que en seis benchmarks comparados contra BF16 ninguna diferencia es significativa, pero solo tres se consideran equivalentes; MMLU-Pro, GPQA Diamond e IFBench son inconcluyentes, e IFBench favorece a BF16 por 2,7 puntos. No se ejecutaron benchmarks de código, agentes, seguridad ni contexto largo.

## Requisitos de hardware

- VRAM estimada para inferencia: 67,8 GB solo para pesos en MXFP8; con caché KV en BF16 y activaciones, se recomienda una GPU de 96 GB para margen suficiente.
- GPU recomendadas: NVIDIA RTX PRO 6000 (96 GB), A100 80 GB (ajustado, puede requerir cuidado con la caché KV), H100 80 GB (ajustado), H200 141 GB (holgado).
- No cabe en GPUs de consumo convencionales (RTX 4090 24 GB, RTX 3090 24 GB) sin técnicas adicionales de offloading o cuantización más agresiva no incluidas en este build.
- Opciones de despliegue: transformers con soporte ModelOpt/MXFP8; se desconoce soporte nativo en vLLM, llama.cpp u Ollama para este formato específico (no disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ripple-65B-Preview-MXFP8-GPTQ | ~64,8B | no disponible | MXFP8 + GPTQ | Apache 2.0 | Hugging Face |
| Ripple-65B-Preview (BF16) | ~64,8B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Llama 3.1 70B | 70,6B | 128K | BF16, GPTQ, AWQ, GGUF | Llama 3.1 Community | Hugging Face |
| Qwen2.5 72B | 72,7B | 128K | BF16, GPTQ, AWQ, GGUF | Apache 2.0 | Hugging Face |

La comparativa con Llama 3.1 70B y Qwen2.5 72B es orientativa por tamaño; no se dispone de benchmarks comparativos directos entre Ripple-65B y estos modelos en la información proporcionada. La principal ventaja de este build es su formato MXFP8 que permite una sola GPU de 96 GB, mientras que las alternativas en BF16 requieren múltiples GPUs o cuantizaciones de 4 bits para caber en hardware menor.

## Limitaciones y advertencias

- La cuantización no es sin pérdida: la KLD media de 0,00275 y el acuerdo top-1 del 98,76% implican que aproximadamente 1,24% de los tokens predichos difieren del modelo BF16.
- IFBench muestra una caída de 2,7 puntos frente a BF16, lo que sugiere posible degradación en seguimiento de instrucciones estrictas.
- No se ejecutaron benchmarks de código, agentes, seguridad ni contexto largo, por lo que el impacto en esas capacidades es desconocido.
- La longitud de contexto no está documentada, lo que impide garantizar un rendimiento adecuado en tareas de contexto largo.
- Los idiomas soportados no están especificados formalmente; el multilingüismo se limita a lo presente en los datos de entrenamiento (japonés, coreano y otros no detallados).
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgo para este build.
- El formato MXFP8 con layout ModelOpt puede requerir versiones específicas de transformers o kernels de NVIDIA Flare, limitando la portabilidad a otros frameworks.
- Aunque la licencia es Apache 2.0, el modelo base podría tener restricciones adicionales no reflejadas en esta ficha; se recomienda verificar la licencia del modelo original.

## Enlaces

- [Hugging Face: notSnix/Ripple-65B-Preview-MXFP8-GPTQ](https://huggingface.co/notSnix/Ripple-65B-Preview-MXFP8-GPTQ)
- [Modelo base: ricursiveAI/Ripple-65B-Preview](https://huggingface.co/ricursiveAI/Ripple-65B-Preview)
- [Metodo KLD de Local Inference Lab](https://github.com/local-inference-lab/rtx6kpro/tree/master/kld)
- Referencia arXiv 2602.06036 (citada en los tags)
- Referencia arXiv 2210.17323 (citada en los tags)
- Referencia arXiv 2110.14168 (citada en los tags)
- Referencia arXiv 2406.01574 (citada en los tags)
- Referencia arXiv 2311.12022 (citada en los tags)
