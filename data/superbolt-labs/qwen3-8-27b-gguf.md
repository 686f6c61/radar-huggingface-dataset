# superbolt-labs/Qwen3.8-27B-GGUF

## Resumen

SuperBolt Qwen3.8-27B GGUF es una colección de cuantizaciones GGUF no uniformes del modelo denso Qwen/Qwen3.8-27B, publicada por superbolt-labs bajo licencia Apache 2.0. A diferencia de las cuantizaciones convencionales, que aplican la misma precisión a todos los tensores, estos builds asignan bits por tensor según un perfilado de sensibilidad estático y por hooks de forward (Model X-Ray), combinado con una matriz de importancia autocalibrada sobre 120 fragmentos procesados en GPU.

El modelo base es un transformer denso de 64 capas con 27.320.697.856 parámetros, del que la model card destaca 16 capas de atención completa con GQA y 48 capas recurrentes lineales/SSM de estado fijo. El repositorio ofrece diez variantes GGUF verificadas (cuatro Platinum, dos Gold, una Silver y tres Extreme) que van desde 28,16 GiB en SB-Q8_0 hasta 11,18 GiB en SB-IQ1_M, más una rama compañera en ExLlamaV3.

Su relevancia práctica es inmediata para despliegues locales: la variante por defecto (SB-Q4_K_XL, 18,95 GiB) conserva un 96,98% de acuerdo Top-1 frente a los logits BF16 de referencia con una KLD media de 0,02326 nats, lo que permite ejecutar un modelo de 27B en GPUs de consumo de 24 GB con ventanas de contexto efectivas de 97K tokens en caché KV Q8_0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 64 capas, con 16 capas de atención completa (GQA) y 48 capas lineales/SSM de estado recurrente fijo; bloques MTP/NextN especulativos en la capa 64 |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 256K nativo por petición; la capacidad de KV agrupada permite totales mayores con streams concurrentes (de 61K a 572K según variante y VRAM) |
| Tipos de cuantizacion | SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL (por defecto), SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL, SB-IQ2_XXS, SB-IQ1_M; rama complementaria ExLlamaV3 EXL3-SC a 4,00 y 3,50 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, ik_llama.cpp, Ollama, LM Studio, Basalt, vLLM, SGLang); rama complementaria ExLlamaV3 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 64 capas según la model card. La capa 64 corresponde a bloques especulativos MTP/NextN, que la cuantización mantiene bloqueados en precisión igual o superior a Q4_K. La estructura de atención es mixta: 16 capas de atención completa con GQA y 48 capas con estado recurrente fijo (lineales/SSM), lo que reduce el coste de la caché KV a 34,00 KiB/token en Q8_0 (64,00 KiB/token en BF16 y 18,00 KiB/token en Q4_0) y limita el crecimiento de memoria a las 16 capas de atención completa.

El proceso de cuantización tiene tres etapas. Model X-Ray escanea 665 tensores de pesos 2D, identifica 32 tensores atípicos por curtosis alta y promueve un nivel de precisión los bloques sensibles [0, 1, 3, 21, 50, 51, 54, 58, 59, 63], manteniendo token_embd y las tablas Engram en BF16. La autocalibración on-policy combina rollouts auténticos del modelo con un corpus multidominio disjunto verificado por SHA-256 para construir la matriz de importancia de 120 fragmentos en GPU, evitando deriva de calibración. Por último, la verificación KLD en cinco dominios (coding, chat, long_context, math, tool_use) mide la divergencia KL forward y el acuerdo Top-1 frente a los logits BF16 de referencia sobre 8 fragmentos por dominio.

No hay información disponible sobre el número de tokens de entrenamiento del modelo base, la composición de su dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation, tag conversational).
- Razonamiento y matemáticas: la verificación KLD incluye dominios específicos de math y coding, aunque no se publican puntuaciones de benchmark de tareas.
- Generación de código, con un dominio de verificación KLD dedicado a coding.
- Soporte de tool calling y uso de herramientas: dominio tool_use evaluado explícitamente en la matriz KLD.
- Contexto largo: ventana nativa de 256K tokens y dominio long_context verificado, con 16 capas de atención completa y 48 recurrentes.
- Decodificación especulativa mediante bloques MTP/NextN en la capa 64, protegidos a partir de Q4_K.
- Ejecución en ecosistema llama.cpp: compatible con llama.cpp, ik_llama.cpp, Ollama, LM Studio, Basalt, vLLM y SGLang.
- Capacidades multimodales, de audio o visión: no disponible en la información proporcionada.

## Casos de uso

- Despliegue local en estación de trabajo con GPU de 24 GB: la variante SB-Q4_K_XL ocupa 18,95 GiB y deja 3,3 GiB para caché KV en Q8_0, equivalentes a unos 97K tokens de contexto. Es la combinación por defecto para un asistente de código o de escritura ejecutado íntegramente en local.
- Asistente conversacional de contexto largo: con SB-Q5_K_XL en 32 GB de VRAM quedan 9,4 GiB de KV (282K tokens) y con SB-Q4_K_XL 11,2 GiB (338K tokens), lo que permite resumir documentos extensos o mantener sesiones multi-turno muy largas sin truncar.
- Generación de código asistida en IDE: el modelo cubre el dominio coding con KLD de 0,0263 en SB-Q4_K_XL y 0,0068 en SB-Q8_0, y el formato GGUF se integra con clientes tipo LM Studio u Ollama para autocompletado y refactorización local sin enviar código a la nube.
- Agentes con tool calling: el dominio tool_use está verificado (KLD 0,0063 en SB-Q4_K_XL) y la compatibilidad con vLLM y SGLang permite servirlo tras una API OpenAI-compatible para pipelines de agentes multi-paso.
- Razonamiento matemático en cuadernos o scripts: el dominio math es el de mayor KLD de la matriz (0,0543 en SB-Q4_K_XL, 0,0144 en SB-Q8_0), por lo que para cargas matemáticas sensibles conviene subir a SB-Q6_K_XL o SB-Q8_0.
- Servidor de inferencia multi-cliente: con SB-Q3_K_XL en 32 GB quedan 14,1 GiB de KV (424K tokens) y con SB-IQ2_XXS 18,4 GiB (555K tokens); la caché KV agrupada permite atender varios streams concurrentes sobre las mismas 16 capas de atención completa.
- Evaluación de cuantizaciones en investigación: la matriz KLD por dominio y la rama ExLlamaV3 EXL3-SC (KLD medio de 0,00596 nats a 4,00 bpw con 12,27 GiB) sirven como referencia reproducible para estudiar el impacto de la precisión no uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card únicamente publica métricas de fidelidad de la cuantización frente a los logits BF16 de referencia.

| Variante | Tamano | KLD coding | KLD chat | KLD long ctx | KLD math | KLD tool | KLD media | Top-1 | KV disponible (24G / 32G, Q8_0) | Nivel |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| SB-Q8_0 | 28,16 GiB | 0,0068 | 0,0009 | 0,0006 | 0,0144 | 0,0022 | 0,00496 | 99,03% | — / 2,0G (61K) | Platinum |
| SB-Q6_K_XL | 24,87 GiB | 0,0074 | 0,0016 | 0,0011 | 0,0214 | 0,0014 | 0,00657 | 98,64% | — / 5,3G (160K) | Platinum |
| SB-Q5_K_XL | 20,82 GiB | 0,0082 | 0,0036 | 0,0031 | 0,0426 | 0,0054 | 0,01257 | 97,98% | 1,4G (41K) / 9,4G (282K) | Platinum |
| SB-Q4_K_XL (por defecto) | 18,95 GiB | 0,0263 | 0,0205 | 0,0089 | 0,0543 | 0,0063 | 0,02326 | 96,98% | 3,3G (97K) / 11,2G (338K) | Platinum |
| SB-IQ4_XS | 17,73 GiB | 0,0325 | 0,0380 | 0,0131 | 0,0676 | 0,0158 | 0,03339 | 96,28% | 4,5G (134K) / 12,5G (375K) | Gold |
| SB-Q3_K_XL | 16,11 GiB | 0,0614 | 0,0363 | 0,0316 | 0,0947 | 0,0251 | 0,04982 | 94,53% | 6,1G (183K) / 14,1G (424K) | Gold |
| SB-IQ3_XXS | 14,84 GiB | 0,1082 | 0,0710 | 0,0601 | 0,1286 | 0,0374 | 0,08105 | 93,45% | 7,4G (221K) / 15,4G (462K) | Silver |
| SB-Q2_K_XL | 13,39 GiB | 0,1411 | 0,1176 | 0,1051 | 0,2177 | 0,0621 | 0,12871 | 90,66% | 8,8G (265K) / 16,8G (506K) | Extreme |
| SB-IQ2_XXS | 11,76 GiB | 0,2702 | 0,2494 | 0,2277 | 0,2959 | 0,1199 | 0,23263 | 86,36% | 10,4G (314K) / 18,4G (555K) | Extreme |
| SB-IQ1_M | 11,18 GiB | 0,4120 | 0,3740 | 0,3590 | 0,4612 | 0,2017 | 0,36159 | 82,72% | 11,0G (331K) / 19,0G (572K) | Extreme |

Rama complementaria ExLlamaV3 (EXL3-SC), medida con exllamav3/eval/qbench.py frente a una referencia BF16 con PPL 1,6867 y suelo de ruido de 0,000086 nats:

| Rama EXL3-SC | Peso | KLD medio (nats) | KLD mediana | KLD P90 | PPL (BF16 → cuantizado) | Nivel |
|---|---:|---:|---:|---:|---:|---|
| 4,00bpw_sc | 12,27 GiB | 0,00596 | 0,00167 | 0,01549 | 1,687 → 1,698 | Platinum |
| 3,50bpw_sc | 10,86 GiB | 0,01 (valor truncado en la información disponible) | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM para inferencia: el tamaño de pesos va de 28,16 GiB (SB-Q8_0) a 11,18 GiB (SB-IQ1_M). Hay que sumar la caché KV: 34,00 KiB/token en Q8_0, 18,00 KiB/token en Q4_0 y 64,00 KiB/token en BF16, más el overhead de runtime.
- GPU recomendadas: para SB-Q8_0 y SB-Q6_K_XL se necesita una GPU de 40-48 GB (A100 40GB, A6000/L40S 48GB) o superior; con 32 GB (A100 80GB particionada, RTX 5090, RTX A6000) entran SB-Q6_K_XL y SB-Q5_K_XL con margen de KV.
- GPU de consumo: SB-Q4_K_XL (18,95 GiB) cabe en una RTX 4090 o RTX 3090 de 24 GB dejando 3,3 GiB de KV (97K tokens); SB-IQ4_XS (17,73 GiB) deja 4,5 GiB (134K tokens) en la misma GPU. En 16 GB entran SB-Q3_K_XL (16,11 GiB con margen mínimo) y, con holgura, SB-IQ3_XXS (14,84 GiB) y SB-Q2_K_XL (13,39 GiB).
- Umbral de degradación: por debajo de 14 GiB (SB-IQ2_XXS, SB-IQ1_M) el KLD medio sube a 0,23 y 0,36 nats y el Top-1 baja al 86,36% y 82,72%, por lo que no se recomiendan para cargas de precisión.
- Opciones de despliegue: llama.cpp, ik_llama.cpp, Ollama, LM Studio y Basalt para los GGUF; vLLM y SGLang para servir vía API; ExLlamaV3 para las ramas EXL3-SC.
- Latencia y throughput: no disponible; la model card no publica mediciones de tokens por segundo ni latencia. La decodificación especulativa vía bloques MTP/NextN puede explotarse en runtimes compatibles, pero no se documentan aceleraciones cuantificadas.
- Almacenamiento: el repositorio completo ocupa 191,9 GB, aunque en disco solo es necesario descargar la variante que se vaya a usar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Rendimiento relativo |
|---|---|---|---|---|---|
| superbolt-labs/Qwen3.8-27B-GGUF (SB-Q4_K_XL) | 27,3B densos | 256K nativos | GGUF no uniforme, 18,95 GiB | Apache 2.0 | KLD media 0,02326, Top-1 96,98% frente a BF16 |
| Qwen/Qwen3.8-27B (BF16) | 27,3B densos | 256K | BF16, ~54,6 GB | Apache 2.0 | Referencia; PPL 1,6867 en el conjunto de evaluación del cuantizador |
| superbolt-labs/Qwen3.8-27B-GGUF (SB-Q8_0) | 27,3B densos | 256K | GGUF, 28,16 GiB | Apache 2.0 | KLD media 0,00496, Top-1 99,03% |
| Rama EXL3-SC 4,00bpw_sc | 27,3B densos | 256K | ExLlamaV3, 12,27 GiB | Apache 2.0 | KLD media 0,00596 nats, PPL 1,698 |

No se dispone de datos de otros modelos de la misma categoría (27B densos cuantizados) en la información proporcionada, por lo que no se puede comparar el rendimiento frente a alternativas como cuantizaciones GGUF estándar de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; ni la model card del cuantizado ni la información proporcionada documentan sesgos del modelo base.
- Riesgo de alucinación: no se publican evaluaciones de fidelidad factual ni de tasas de alucinación; las métricas KLD miden únicamente la fidelidad respecto a los logits BF16, no la calidad intrínseca de las respuestas.
- Idiomas: no disponibles. El tag language de Hugging Face no está informado, por lo que no se puede garantizar el rendimiento multilingüe sin evaluarlo.
- Consistencia de la model card: el documento describe el modelo como denso de 64 capas, pero menciona «expert projections» al hablar de compresión, lo que no encaja con una arquitectura densa; conviene verificar la estructura real del modelo base antes de asumir sparsity.
- Variante por defecto: SB-Q4_K_XL pierde un 3,02% de acuerdo Top-1 respecto a BF16 y la KLD en math es de 0,0543 nats, el valor más alto entre los dominios evaluados; para tareas matemáticas sensibles conviene usar SB-Q6_K_XL o SB-Q8_0.
- Cuantizaciones extremas: SB-Q2_K_XL, SB-IQ2_XXS y SB-IQ1_M presentan KLD media de 0,13 a 0,36 nats y Top-1 de entre el 90,66% y el 82,72%, con degradación severa en coding y math; no son aptas para producción.
- Datos incompletos de la rama ExLlamaV3: la fila de 3,50bpw_sc aparece truncada en la información disponible (KLD medio parcial de 0,01 nats, sin mediana, P90 ni PPL), por lo que no debe usarse como referencia cerrada.
- Licencia: Apache 2.0 permite uso comercial con obligaciones de atribución y aviso de cambios; al tratarse de un derivado cuantizado de Qwen/Qwen3.8-27B hay que conservar también la licencia y los avisos del modelo base.
- Reproducibilidad: la matriz de calibración depende de un corpus disjunto verificado por SHA-256 y de 120 fragmentos calibrados en GPU, pero no se documenta la composición exacta del corpus ni la semilla; la reproducibilidad bit a bit de las variantes no está garantizada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Banner del repositorio: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF/resolve/main/assets/banner.png
- Gráfica de benchmarks base frente a cuantizado: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF/resolve/main/assets/plots/Qwen3.8-27B-benchmarks_bars.png
- Perfil de sensibilidad por capas (Model X-Ray): https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF/resolve/main/assets/plots/Qwen3.8-27B-xray_fingerprint.png
