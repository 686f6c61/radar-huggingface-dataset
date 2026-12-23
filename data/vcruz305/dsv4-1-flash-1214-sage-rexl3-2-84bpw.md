# vcruz305/DSV4.1-Flash-1214-SAGE-REXL3-2.84bpw

## Resumen

DSV4.1-Flash-1214-SAGE-REXL3-2.84bpw es un pack cuantizado en formato EXL3/REXL3 (trellis) del modelo DeepSeek-V4.1-Flash-1214, publicado por el usuario vcruz305. Se trata de una cuantización de precisión mixta denominada SAGE, desarrollada por el propio autor, que asigna distintos valores de K de EXL3 a cada tensor y que las kernels de ExLlamaV3 leen en tiempo de carga. El pack está pensado para ejecutarse en dos dispositivos de memoria unificada de clase 128 GB (2× DGX Spark, 243,36 GiB combinados, TP=2).

El modelo base es un transformer MoE multimodal (pipeline image-text-to-text) de DeepSeek con 302.149.810.642 parámetros totales según los metadatos del Hub. La cuantización reduce el peso residente en dispositivo a 194,21 GiB (208.528.942.188 bytes), con un sidecar n-gram "Engram" en BF16 de 188,83 GiB que se transmite desde almacenamiento sin ocupar VRAM. El pack declara 2,8402 bits por peso medidos y conserva una concordancia Top-1 del 96,56% y un KLD medio de 0,0134 frente a la versión oficial mixta FP8/FP4 de DeepSeek.

Su relevancia radica en hacer viable un modelo MoE de más de 300.000 millones de parámetros en hardware de memoria unificada relativamente asequible, con contexto de hasta 1.048.576 tokens usando caché KV en q4, algo que la versión oficial en FP8/FP4 no permite en ese tipo de equipos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (deepseek_v41), con 40 capas de tronco y 3 capas draft; atención MLA con latente de 512 |
| Parametros totales | 302.149.810.642 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (posición máxima entrenada); 262.144 en q4 con 2× DGX Spark y margen amplio |
| Tipos de cuantizacion | EXL3/REXL3 trellis con precisión mixta SAGE (distintos K por tensor); 2,8402 bpw medidos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | EXL3/REXL3 (safetensors), librería exllamav3 |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es un transformer de mezcla de expertos (MoE) con capacidades de visión (pipeline image-text-to-text). El pack documenta 40 capas de tronco más 3 capas draft, lo que indica soporte de decodificación especulativa nativa. La atención utiliza MLA (Multi-head Latent Attention) con un latente de 512 dimensiones, que se empaqueta en 272 bytes por capa y token en caché q4, además de entradas comprimidas "pooled" a ratio 2 (184 bytes por token) y claves de indexador de 80 bytes. El modelo incorpora un componente "Engram" de tablas n-gram en BF16 que en este pack se transmite desde disco bajo demanda.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación destacable de este pack es el método SAGE de cuantización de precisión mixta: cada tensor trellis puede usar un valor de K distinto, y las kernels de ExLlamaV3 leen ese K al cargar, lo que permite asignar más bits a los tensores sensibles y menos a los redundantes sin recompilar kernels. El autor reporta que la cuantización a 2,84 bpw preserva alta concordancia con la versión oficial FP8/FP4 en una suite de 11 dominios.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de pensamiento (etiquetas think) documentado en el modelo base.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text).
- Generación de código y parches de software (categoría SWE Patch evaluada en el pack).
- Matemáticas y razonamiento STEM (categorías Math y GPQA/STEM evaluadas).
- Cumplimiento de instrucciones (categoría IFEval evaluada).
- Capacidades multilingües (categoría Multilingual evaluada, con la menor concordancia del pack: 94,16% Top-1).
- Decodificación especulativa mediante 3 capas draft incluidas en el pack.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente, aunque las categorías SWE Patch y Reasoning sugieren aptitud para tareas agénticas.

## Casos de uso

- Asistencia de programación en producción: el pack conserva un 98,06% de concordancia Top-1 en la categoría Code y un 97,44% en SWE Patch, por lo que puede integrarse en pipelines de revisión y generación de parches con pérdida de calidad mínima frente al modelo oficial.
- Razonamiento matemático y STEM: la categoría GPQA/STEM alcanza 98,97% de concordancia Top-1 y Math un 97,35%, adecuado para tutores automáticos o verificación de soluciones en entornos educativos.
- Procesamiento de documentos largos con visión: el pipeline image-text-to-text y el contexto de hasta 1.048.576 tokens en q4 permiten analizar contratos, informes o expedientes completos con imágenes incrustadas en una sola pasada.
- Atención al cliente multilingüe: la categoría Multilingual mantiene un 94,16% de concordancia Top-1, suficiente para conversaciones multi-turno en varios idiomas con contexto extenso.
- Generación de prosa y contenido editorial: la categoría Prose/Narrative obtiene 93,66% de concordancia, útil para redacción asistida donde la fidelidad exacta al modelo oficial es menos crítica.
- Análisis de seguridad y ciberseguridad: la categoría Cyber alcanza 92,86% de concordancia, aplicable a triaje de alertas y resúmenes de informes técnicos.
- Despliegue en infraestructura de memoria unificada: al caber en 2× DGX Spark con 97,11 GiB de pesos por dispositivo, permite servir un MoE de 302.000 millones de parámetros en hardware de borde o laboratorio sin clústeres de GPUs de datacenter.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización (KLD y concordancia Top-1) frente a la versión oficial mixta FP8/FP4 de DeepSeek, no benchmarks de tareas estándar como MMLU o HumanEval.

| Categoría | KL medio | KL p50 | Top-1 | Answer-Only Top-1 | Top-5 Overlap | Tokens (asistente/respuesta) |
|---|---|---|---|---|---|---|
| GPQA / STEM | 0,0041 | 0,000009 | 98,97% | 98,97% | 88,97% | 194 / 194 |
| MMLU-Pro | 0,0111 | 0,000069 | 98,28% | 98,28% | 89,79% | 233 / 233 |
| Code | 0,0065 | 0,000304 | 98,06% | 98,06% | 92,98% | 3.460 / 3.460 |
| Reasoning | 0,0037 | 0,001024 | 97,62% | 97,90% | 95,28% | 11.745 / 2.285 |
| SWE Patch | 0,0186 | 0,000043 | 97,44% | 97,44% | 87,95% | 7.532 / 7.532 |
| Math | 0,0079 | 0,000236 | 97,35% | 97,35% | 91,63% | 1.436 / 1.436 |
| General | 0,0129 | 0,001738 | 96,15% | 95,95% | 92,20% | 4.707 / 4.366 |
| IFEval | 0,0170 | 0,001171 | 96,10% | 96,10% | 92,00% | 7.356 / 7.356 |
| Multilingual | 0,0289 | 0,005005 | 94,16% | 94,16% | 88,79% | 3.494 / 3.494 |
| Prose / Narrative | 0,0212 | 0,012570 | 93,66% | 93,66% | 91,79% | 3.247 / 3.247 |
| Cyber | 0,0192 | 0,009147 | 92,86% | 92,86% | 92,86% | 826 / 826 |
| Global (media) | 0,0134 | 0,00105 | 96,56% | 96,27% | 91,99% | 44.230 / 34.429 |

La evaluación es teacher-forced, con KL en float64 sobre vocabulario completo, en secuencias reservadas de una suite de 11 dominios. Las máscaras se aplican en la posición que predice, no en el token predicho, y las posiciones de padding se excluyen de todos los cortes.

## Requisitos de hardware

- VRAM/peso residente: 194,21 GiB (208.528.942.188 bytes) repartidos entre dispositivos; 97,11 GiB por dispositivo en configuración TP=2.
- Sidecar Engram: 188,83 GiB (202.758.032.400 bytes) en BF16, transmitido desde almacenamiento bajo demanda, 0 bytes de GPU.
- Reserva de activaciones: 5 GiB adicionales sobre pesos y caché.
- Configuración mínima: 2× DGX Spark (243,36 GiB combinados, TP=2). Una sola DGX Spark (121,68 GiB) no puede alojar los pesos.
- Configuración recomendada para contexto máximo con q8 o bf16: 4× DGX Spark (486,72 GiB, TP=4).
- Caché KV por token: 22.688 B en q4, 44.624 B en q8, 74.752 B en bf16 (incluye tronco y 3 capas draft).
- Consumo de caché KV en q4: 2,77 GiB a 131.072 tokens, 5,54 GiB a 262.144, 11,08 GiB a 524.288 y 22,16 GiB a 1.048.576.
- Consumo de caché KV en bf16: 9,12 GiB a 131.072 tokens, 18,25 GiB a 262.144, 36,50 GiB a 524.288 y 73,00 GiB a 1.048.576.
- Contexto máximo por tier: con 2× DGX Spark y q4 se alcanzan 1.048.576 tokens con 21,99 GiB de margen; con q8 el techo realista es 524.288 tokens; con bf16 se llega a 524.288.
- GPU consumer: no cabe en GPUs consumer (RTX 4090, etc.) por el tamaño de pesos; requiere hardware de memoria unificada o múltiples aceleradores de datacenter.
- Motor de inferencia: ExLlamaV3 (librería exllamav3), con soporte de TP=2 y TP=4. Otras opciones como vLLM, llama.cpp o TGI no están documentadas para este formato EXL3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / precisión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSV4.1-Flash-1214-SAGE-REXL3-2.84bpw (este pack) | 302.149.810.642 | Hasta 1.048.576 (q4, 2× DGX Spark) | EXL3/REXL3 2,84 bpw, 194,21 GiB residentes | MIT | Hugging Face (77 descargas) |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (oficial) | 302.149.810.642 | No disponible | Mixto FP8/FP4 nativo | No disponible | Hugging Face |
| Otras cuantizaciones del mismo modelo base | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación documentada es frente a la versión oficial mixta FP8/FP4 del mismo modelo base, con la que el pack mantiene 96,56% de concordancia Top-1 y KLD medio de 0,0134. No se dispone de datos de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base es de DeepSeek y no se documentan sesgos específicos.
- Riesgo de alucinación: inherente a los modelos de lenguaje; la cuantización introduce una divergencia adicional medible (KLD medio 0,0134, con picos de 0,0289 en Multilingual y 0,0212 en Prose/Narrative).
- La categoría Cyber es la de menor concordancia Top-1 (92,86%) y la de menor volumen de evaluación (826 tokens), por lo que la fiabilidad en ese dominio es menos contrastada.
- La categoría Multilingual presenta el KLD medio más alto (0,0289) y el p50 más alto (0,005005), lo que indica mayor deriva en idiomas distintos del inglés.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones documentadas; sin embargo, la licencia del modelo base DeepSeek-V4.1-Flash-1214 no se detalla en la información disponible y conviene verificarla antes de producción.
- El pack requiere hardware específico (2× DGX Spark mínimo) y el motor ExLlamaV3; no es portable a otros motores sin reconversión.
- El sidecar Engram de 188,83 GiB debe estar accesible en almacenamiento con ancho de banda suficiente; el rendimiento depende del almacenamiento.
- Con caché q8 y contexto de 1.048.576 tokens se queda a 0,57 GiB de la reserva de activaciones, por lo que el techo práctico es 524.288 tokens.
- El pack tiene 77 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- La fecha de creación (2026-12-17) y actualización (2026-12-19) son recientes; no hay historial de estabilidad prolongada.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-SAGE-REXL3-2.84bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Perfil del autor: https://huggingface.co/vcruz305
- Repositorio ExLlamaV3: https://github.com/turboderp-org/exllamav3
