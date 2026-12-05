# pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF

## Resumen

Qwen4-35B-A3B-KO-Gate-GGUF es una cuantizacion en formato GGUF del modelo Qwen4-35B-A3B-KO-Gate, un ajuste fino orientado a coreano derivado de la familia Qwen4. El autor del repositorio es pbomaster, que publica tanto los pesos originales en safetensors como esta version cuantizada. El proposito declarado del modelo es reducir la aparicion de idiomas extranjeros no deseados (fenomeno de code-switching) durante la generacion de texto en coreano, sin degradar el rendimiento general en tareas de conocimiento.

El repositorio incluye tres niveles de cuantizacion (Q4_K_M, Q5_K_M y Q8_0) generados a partir de los pesos BF16, junto con verificaciones de integridad (SHA-256), evaluaciones comparativas frente al modelo original y mediciones de divergencia KL. La arquitectura subyacente es la de Qwen4 con modo `qwen4exp`, que requiere una version de llama.cpp que la soporte. El modelo registra 56.376.690.560 parametros totales segun los safetensors del modelo base, aunque la nomenclatura comercial lo etiqueta como 35B-A3B (lo que sugiere un esquema de mezcla de expertos con aproximadamente 3 mil millones de parametros activos, aunque este dato no se confirma en la informacion disponible).

La relevancia de esta ficha radica en que documenta un caso practico de ajuste linguistico fino (gate de idioma) sobre un modelo grande, con una metodologia de evaluacion inusualmente detallada: comparacion por pares de cuantizaciones, intervalos de confianza bootstrap y analisis de divergencia KL por corpus. Es un ejemplo util para quienes necesitan controlar la fidelidad idiomatica en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen4 con modo `qwen4exp` (soporte en llama.cpp) |
| Parametros totales | 56.376.690.560 (segun safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura 35B-A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (36,08 GB), Q5_K_M (41,02 GB), Q8_0 (59,99 GB, dividido en 2 partes) |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (derivado de safetensors BF16) |
| Tamano del repositorio | 137,1 GB |
| Descargas | 746 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo base es un ajuste de Qwen4 etiquetado como 35B-A3B, lo que en la convencion de nomenclatura de Qwen indica una arquitectura de mezcla de expertos (MoE) con aproximadamente 35 mil millones de parametros totales y unos 3 mil millones activos por token. Sin embargo, el recuento real de parametros en safetensors asciende a 56,37 mil millones, una discrepancia que la informacion disponible no resuelve. El autor menciona que el modelo usa "PLE" (probablemente Per-Layer Embeddings u otro mecanismo propietario de Qwen4) y que la arquitectura `qwen4exp` requiere una build especifica de llama.cpp (commit 59b7165).

El ajuste fino de coreano (KO-Gate) actua sobre la capa de salida: en la comparacion por pares, 911 tensores distintos de la capa de salida coinciden byte a byte entre el modelo original y el ajustado, lo que indica que el entrenamiento se concentro en la cabeza de lenguaje. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La evaluacion de divergencia KL muestra un impacto minimo en ingles (KL media 0,002442 nat en WikiText-2) y mayor en coreano (KL media 0,137924 nat en FLORES-200), coherente con un ajuste dirigido al idioma coreano.

## Capacidades

- Generacion de texto en coreano con reduccion del mezclado de idiomas extranjeros (de 57/60 a 25/60 respuestas con idiomas mezclados en textos largos, segun la evaluacion del autor).
- Razonamiento y conocimiento general: mantiene el rendimiento del original en MMLU-Pro, ARC-Challenge y HellaSwag en las tres cuantizaciones evaluadas.
- Comprension lectora en coreano: resultados practicamente identicos en Belebele (802/900) y KMMLU (478/900), y ligera mejora en KorQuAD F1 (66,80 → 68,04).
- Traduccion coreano-japones: el ajuste empeora la aparicion de caracteres hangul en la salida (de 5/120 a 15/120 frases), una regresion documentada por el autor.
- Conversacional: el repositorio esta etiquetado como `conversational` y `endpoints_compatible`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponible.
- Vision o audio: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Generacion de contenido editorial en coreano: el modelo reduce la aparicion de terminos en otros idiomas dentro de parrafos largos, lo que lo hace adecuado para redaccion de articulos, informes o documentacion tecnica donde la pureza idiomatica es un requisito.
- Atencion al cliente en coreano: con la cuantizacion Q4_K_M (36 GB) puede desplegarse en un servidor con GPU suficiente para gestionar conversaciones multi-turno; el ajuste evita que el modelo intercale palabras en ingles o japones en respuestas al usuario.
- Traduccion asistida con control de calidad: util para traducir del coreano a otros idiomas cuando se quiere minimizar la fuga de caracteres hangul en la salida, aunque el autor advierte de una regresion en coreano→japonés que debe monitorizarse.
- Procesamiento de documentos legales o administrativos coreanos: la mejora en KorQuAD F1 (68,04 frente a 66,80) sugiere un rendimiento ligeramente superior en comprension lectora, util para extraccion de respuestas y resumen de contratos o normativas.
- Despliegue en local con llama.cpp: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en estaciones de trabajo con GPU de consumo alta o en servidores con VRAM limitada, usando el flag `-ot per_layer_token_embd=CPU` para descargar la capa de embeddings a CPU.
- Evaluacion comparativa de tecnicas de ajuste linguistico: el repositorio aporta artefactos reproducibles (checksums, JSON de evaluacion, parches) que sirven como referencia metodologica para investigadores que estudien el control de idioma en LLM.
- Integracion en pipelines de generacion por lotes: la version Q8_0 dividida en dos ficheros facilita el despliegue en entornos con cuotas de descarga o almacenamiento fragmentado.

## Benchmarks y rendimiento

Resultados publicados por el autor (comparacion por pares entre modelo original y KO-Gate, mismas cuantizaciones y mismo preset de llama.cpp):

| Benchmark | Cuantizacion | Original | KO-Gate | Diferencia | IC 95% |
|---|---|---|---|---|---|
| MMLU-Pro | Q4_K_M | 22/56 (39,3%) | 22/56 (39,3%) | +0,0 pp | +0,0 a +0,0 |
| MMLU-Pro | Q5_K_M | 27/56 (48,2%) | 27/56 (48,2%) | +0,0 pp | +0,0 a +0,0 |
| MMLU-Pro | Q8_0 | 26/56 (46,4%) | 26/56 (46,4%) | +0,0 pp | +0,0 a +0,0 |
| ARC-Challenge | Q4_K_M | 59/64 (92,2%) | 59/64 (92,2%) | +0,0 pp | +0,0 a +0,0 |
| ARC-Challenge | Q5_K_M | 61/64 (95,3%) | 61/64 (95,3%) | +0,0 pp | +0,0 a +0,0 |
| ARC-Challenge | Q8_0 | 61/64 (95,3%) | 60/64 (93,8%) | -1,6 pp | -4,7 a +0,0 |
| HellaSwag (letras) | Q4_K_M | 50/64 (78,1%) | 50/64 (78,1%) | +0,0 pp | +0,0 a +0,0 |
| HellaSwag (letras) | Q5_K_M | 48/64 (75,0%) | 48/64 (75,0%) | +0,0 pp | +0,0 a +0,0 |
| HellaSwag (letras) | Q8_0 | 51/64 (79,7%) | 51/64 (79,7%) | +0,0 pp | +0,0 a +0,0 |
| HellaSwag (log-verosimilitud) | Q4_K_M | 49/64 (76,6%) | 49/64 (76,6%) | +0,0 pp | +0,0 a +0,0 |
| HellaSwag (log-verosimilitud) | Q5_K_M | 47/64 (73,4%) | 47/64 (73,4%) | +0,0 pp | +0,0 a +0,0 |
| HellaSwag (log-verosimilitud) | Q8_0 | 49/64 (76,6%) | 49/64 (76,6%) | +0,0 pp | +0,0 a +0,0 |

Divergencia KL respecto al BF16 original:

| Corpus | Posiciones | KL media (nat) | Mediana (nat) | Percentil 95 (nat) |
|---|---|---|---|---|
| WikiText-2 raw test (ingles) | 4.080 | 0,002442 | 0,000139 | 0,012900 |
| FLORES-200 devtest (coreano) | 4.080 | 0,137924 | 0,065581 | 0,487247 |

Evaluacion coreana en Q8 (comparacion con el modelo original Q8):

| Metrica | Original Q8 | KO-Gate Q8 |
|---|---|---|
| Belebele coreano | 802/900 | 802/900 |
| KMMLU | 478/900 | 478/900 |
| KorQuAD F1 | 66,80 | 68,04 |
| Respuestas con idiomas mezclados en textos largos | 57/60 | 25/60 |
| Frases con hangul en traduccion ko→ja | 5/120 | 15/120 |

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): Q4_K_M ~36 GB en disco; con `--lazy-mode on` y `-ot per_layer_token_embd=CPU` parte de los pesos se descargan a RAM del sistema. Q5_K_M ~41 GB. Q8_0 ~60 GB (dos ficheros).
- GPU recomendadas: A100 80 GB o H100 para Q8_0 completo en VRAM; A100 40 GB, L40S o RTX 6000 Ada para Q4_K_M y Q5_K_M con offload parcial.
- GPU de consumo: el modelo no cabe completo en una RTX 4090 (24 GB) ni en una RTX 3090; es posible ejecutarlo con offload parcial a CPU, con latencia alta y throughput reducido.
- Opciones de despliegue: llama.cpp (build con soporte `qwen4exp`, commit verificado 59b7165); el repositorio esta etiquetado como `endpoints_compatible`, lo que sugiere compatibilidad con endpoints tipo Hugging Face Inference Endpoints. No se confirma soporte de vLLM, TGI u Ollama en la informacion disponible.
- Latencia y throughput: no disponible. El autor solo advierte que el uso de VRAM depende de las capas en GPU, la longitud de contexto y la configuracion del KV cache.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-KO-Gate-GGUF | 56,37 B (safetensors) | no disponible | Apache 2.0 | Hugging Face | Ajuste coreano con gate de idioma, 3 cuantizaciones GGUF |
| Qwen4-35B-A3B-KO-Gate (original) | 56,37 B | no disponible | Apache 2.0 | Hugging Face | Pesos BF16 en safetensors, base del GGUF |
| Modelos Qwen4 base (35B-A3B) | ~35 B nominales | no disponible | Apache 2.0 | Hugging Face | Sin ajuste especifico de coreano; referencia para comparar el efecto del gate |

No se dispone de datos de benchmarks frente a otros modelos de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita a los artefactos del propio autor.

## Limitaciones y advertencias

- El ajuste empeora la traduccion coreano→japones: aparecen caracteres hangul en 15/120 frases frente a 5/120 del original, lo que desaconseja su uso directo en pipelines de traduccion ko→ja sin postprocesado.
- El modelo esta ajustado exclusivamente para coreano; no se garantiza un comportamiento adecuado en otros idiomas, y la evaluacion de divergencia KL en ingles muestra un impacto pequeno pero no nulo.
- La evaluacion de rendimiento se basa en muestras pequenas (56 items de MMLU-Pro, 64 de ARC-Challenge y HellaSwag por cuantizacion), por lo que los intervalos de confianza son amplios y las diferencias de 0,0 pp no deben interpretarse como equivalencia exacta.
- El autor advierte que la evaluacion con letras de opcion multiple no mide directamente la calidad de la generacion libre; los resultados de HellaSwag por log-verosimilitud se obtuvieron con contextos independientes por candidato, lo que puede introducir sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; debe asumirse el riesgo habitual de los LLM de esta escala.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener terminos adicionales que el autor no detalla; conviene verificar la licencia del modelo original antes de desplegar en produccion.
- Requiere una build especifica de llama.cpp con soporte `qwen4exp`; versiones estandar pueden no cargar el modelo.
- El flag `--lazy-mode on` y el offload de `per_layer_token_embd` a CPU son necesarios para el ejemplo de ejecucion proporcionado; no se documentan configuraciones alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-GGUF
- Modelo base (safetensors): https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate
- Version Q8_0 con evaluacion coreana previa: https://huggingface.co/pbomaster/Qwen4-35B-A3B-KO-Gate-Q8_0
- Build de llama.cpp verificada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Documentacion de llama-perplexity: https://github.com/ggml-org/llama.cpp/blob/59b716523f1ba73be12a9f0f51eb4c072b7fa523/tools/perplexity/README.md
- Dataset MMLU-Pro: https://huggingface.co/datasets/TIGER-Lab/MMLU-Pro
- Dataset ARC-Challenge: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Dataset WikiText-2 (copia ggml-org): https://huggingface.co/datasets/ggml-org/ci/blob/927b3642933080f1b0e811e2f916e14c292992f9/wikitext-2-raw-v1.zip
- Dataset FLORES-200: https://github.com/facebookresearch/flores/tree/main/flores200
- Artefactos de evaluacion (conversion.json, checksums.json, matched-evaluation.json, matched-items.jsonl, llama-perplexity.json, hellaswag-acc-norm.json, hellaswag-single-sequence.patch): disponibles en el propio repositorio de Hugging Face.
