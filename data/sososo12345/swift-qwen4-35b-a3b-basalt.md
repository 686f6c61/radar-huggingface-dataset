# sososo12345/Swift-Qwen4-35B-A3B-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Basalt es un paquete cuantizado en formato Basalt del modelo Swift-Qwen4-35B-A3B, un derivado de Qwen4-35B-A3B desarrollado por UkisAI y publicado por el usuario sososo12345. El modelo original es un MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos (la nomenclatura A3B indica esa cifra) orientado a razonamiento eficiente en tokens, con capacidad de visión y un pipeline image-text-to-text. La variante Basalt empaqueta los pesos en cuantizaciones NVFP4 y MXFP8 para GPU NVIDIA Blackwell (sm_120) junto con el tokenizador, el protocolo de chat, la torre de visión y drafters de decodificación especulativa.

El objetivo declarado es reducir el número de tokens de razonamiento (un 54,2 % menos en mediana y un 48,2 % menos de media en Terminal-Bench 2.1) sin perder calidad, e incluso mejorando ligeramente el rendimiento del modelo base en código, matemáticas, seguimiento de instrucciones y tareas agénticas. El repositorio ocupa 96,3 GB y contiene dos ficheros `.basalt` autocontenidos: uno NVFP4 de 34,4 GB y otro MXFP8 de 61,9 GB. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida (transformer híbrido, según la model card) |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | ~3B (según nomenclatura A3B; no detallado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos calibrados con GPTQ error feedback, filas densas int8, tabla n-gram IQ4_NL), MXFP8 (expertos MXFP8, densas Q8_0, tabla n-gram Q8_0), BF16 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), con BF16 y GGUF disponibles en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un MoE de Qwen4 con atención híbrida y aproximadamente 35.000 millones de parámetros totales, de los cuales unos 3.000 millones se activan por token. UkisAI aplica un post-entrenamiento de destilación on-policy contextual combinada con "adaptive entropy-sparing" (referencias arXiv:2608.07935 y arXiv:2611.11901), que penaliza tokens de alta entropía asociados a sobrepensamiento sin recompensar directamente respuestas más cortas. Además, introduce destilación on-policy con módulos desacoplados: en los bloques MoE/MLP enrutados empuja hacia reducción agresiva de tokens y mejoras en matemáticas y código, mientras que en las capas de atención ancla con KL al modelo base para preservar la precisión agéntica de largo horizonte.

Los paquetes Basalt añaden decodificación especulativa con un drafter MTP propio del modelo y un block drafter DFlash 2 de RadixArk, además de una torre de visión en BF16. La cuantización NVFP4 se calibró sobre 2.600 conversaciones (1,74 millones de tokens) procedentes de `HuggingFaceTB/smoltalk`, `CohereForAI/aya_dataset` y `bigcode/self-oss-instruct-sc2-exec-filter-50k`, con escalas UE4M3 ponderadas, feedback de error GPTQ, hyper-connections en FP8 y tabla n-gram IQ4_NL para el módulo PLE.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Razonamiento matemático y resolución de problemas (evaluado en AIME 2026).
- Generación y edición de código, con evaluación en LiveCodeBench y DeepSWE v1.1.
- Capacidades agénticas y de terminal, evaluadas en Terminal-Bench 2.1.
- Seguimiento de instrucciones.
- Procesamiento de imagen y texto (pipeline image-text-to-text, torre de visión incluida en el paquete).
- Decodificación especulativa integrada mediante drafter MTP y DFlash 2.
- Soporte de tool calling y function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible (el calibrado incluyó datos no ingleses de aya_dataset, pero no se detallan idiomas soportados).

## Casos de uso

- Agentes de terminal y automatización de tareas de sistema: el modelo está evaluado específicamente en Terminal-Bench 2.1 y su entrenamiento preserva la precisión agéntica de largo horizonte mediante el anclaje KL en capas de atención, lo que lo hace adecuado para bucles multi-paso con ejecución de comandos.
- Asistencia de programación en producción: con mejoras declaradas de +7,1 pp en LiveCodeBench y +1,2 pp en DeepSWE v1.1 frente al base, puede integrarse en pipelines de revisión de código y generación de parches.
- Razonamiento matemático con coste reducido: el modo de pensamiento eficiente recorta un 54,2 % de tokens en mediana, útil en entornos donde el coste por token de razonamiento es crítico (por ejemplo, evaluación masiva de problemas de AIME 2026).
- Despliegue en GPU Blackwell de 32 GB: el paquete NVFP4 (34,4 GB) cabe con todos los expertos en una tarjeta de 32 GB, permitiendo servir el modelo en estaciones de trabajo RTX PRO 6000 con KV en int8 y PLE en RAM.
- Servicio de visión y texto: al incluir la torre de visión en BF16, puede usarse para tareas image-text-to-text como descripción de capturas o extracción de información de imágenes en flujos de atención al cliente.
- Evaluación y benchmarking de cuantización: el paquete incluye métricas KLD frente al BF16 (KLD media 0,06564, acuerdo top-1 del 93,71 %, ratio de perplejidad 1,0457), lo que lo hace útil como referencia para validar pipelines de cuantización NVFP4.
- Despliegue en tarjetas de 96 GB: el paquete MXFP8 (61,9 GB) permite mantener todos los expertos en memoria en una GPU de 96 GB para cargas de mayor precisión.

## Benchmarks y rendimiento

Comparativa declarada entre Qwen4-35B-A3B base y Swift-Qwen4-35B-A3B (medias de cinco semillas, protocolos de evaluación guardados en el repositorio de UkisAI):

| Benchmark | Diferencia de Swift frente al base |
|---|---|
| Terminal-Bench 2.1 | +7,0 pp (y 54,2 % menos tokens de pensamiento en mediana; 48,2 % menos de media) |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |

Calidad de la cuantización NVFP4 frente a Swift BF16 (Basalt Quality Suite, RTX PRO 6000 Blackwell, `--kv int8 --spec 0 --ple-io ram --max-context 5120`, 2.000 remuestreos bootstrap, 410 conversaciones de `jesdga/basalt-quality-v2`):

| Métrica | NVFP4 |
|---|---|
| KLD media | 0,06564 ± 0,00346 |
| KLD mediana / p99 | 0,000526 / 1,067 |
| Acuerdo top-1 | 93,71 ± 0,26 % |
| Ratio de perplejidad | 1,0457 ± 0,0025 |

No se han publicado resultados absolutos por benchmark (solo diferencias frente al base) en la información disponible.

## Requisitos de hardware

- NVFP4: 34,4 GB (32,02 GiB) de fichero; cabe con todos los expertos en una GPU Blackwell de 32 GB. En tarjetas de 16 GB los expertos restantes quedan en RAM.
- MXFP8: 61,9 GB (57,62 GiB); requiere una GPU de 96 GB para mantener todos los expertos en memoria.
- GPU objetivo: NVIDIA Blackwell (sm_120), incluida RTX PRO 6000 Blackwell.
- Opciones de despliegue: servidor Basalt (`bin/basalt serve`) con `--kv int8 --ple-io ram`; el modelo base dispone de versiones BF16 y GGUF para otros runtimes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt (NVFP4/MXFP8) | 35B totales, ~3B activos | no disponible | Apache 2.0 | Basalt | Cuantizado para Blackwell, con drafters MTP y DFlash 2 |
| Swift-Qwen4-35B-A3B (BF16) | 35B totales, ~3B activos | no disponible | Apache 2.0 | safetensors | Modelo base de esta cuantización |
| Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | no disponible en la información | no disponible | Modelo original de Qwen; Swift mejora +7,0 pp en Terminal-Bench 2.1 |
| Qwen4-35B-A3B-Dflash2 (RadixArk) | 35B totales, ~3B activos | no disponible | no disponible en la información | no disponible | Aporta el block drafter DFlash 2 incluido en el paquete |

## Limitaciones y advertencias

- Los paquetes Basalt están construidos específicamente para GPU NVIDIA Blackwell (`sm_120`); no son portables a arquitecturas anteriores sin conversión.
- El repositorio pertenece a un usuario tercero (sososo12345) que republica el trabajo de UkisAI; conviene verificar la integridad mediante los SHA-256 publicados.
- La cuantización NVFP4 introduce una divergencia medible frente al BF16 (KLD media 0,06564, acuerdo top-1 del 93,71 %), aceptable para muchas tareas pero no despreciable en aplicaciones sensibles.
- En tarjetas de 16 GB parte de los expertos reside en RAM, lo que degrada la latencia; no se han publicado cifras de throughput.
- No se detallan idiomas soportados ni longitud de contexto, lo que impide garantizar comportamiento multilingüe o ventanas largas sin validación propia.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sososo12345/Swift-Qwen4-35B-A3B-Basalt
- Modelo base BF16: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Versión GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Web de UkisAI: https://ukisai.com
- Página del producto Swift: https://ukisai.com/products/swift
- Formato Basalt: https://basalt.jgulfo.com/
- Configuraciones de evaluación: https://github.com/UkisAI/Benchmark_configs
- Paper de destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper de adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
