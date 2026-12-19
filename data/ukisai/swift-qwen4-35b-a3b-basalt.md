# ukisai/Swift-Qwen4-35B-A3B-Basalt

## Resumen

Swift-Qwen4-35B-A3B-Basalt es un paquete de pesos cuantizados en formato Basalt del modelo Swift-Qwen4-35B-A3B, un derivado de Qwen4-35B-A3B desarrollado por UkisAI. El modelo base es un transformer híbrido de atención con arquitectura Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a razonamiento eficiente en tokens y a tareas agénticas.

La contribución principal de Swift es reducir el consumo de tokens de razonamiento un 54,2% en mediana (48,2% en media) en Terminal-Bench 2.1 respecto al modelo base, manteniendo o mejorando el rendimiento en código, matemáticas, seguimiento de instrucciones y tareas agénticas (aproximadamente +7,0 pp en Terminal-Bench 2.1 y +7,1 pp en LiveCodeBench). Esta variante Basalt empaqueta los pesos en formatos NVFP4 y MXFP8 optimizados para GPU NVIDIA Blackwell (sm_120), e incluye el tokenizador, el protocolo de chat, la torre de visión, el drafter MTP y el drafter DFlash 2 de RadixArk.

La relevancia actual reside en que combina tres tendencias: modelos MoE de activación dispersa, post-entrenamiento para eficiencia de tokens de razonamiento y cuantización de precisión reducida (FP4/FP8) para despliegue en hardware Blackwell de 32 GB o 96 GB. El pipeline declarado es image-text-to-text, por lo que el modelo soporta entrada multimodal de imagen y texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención con Mixture-of-Experts (MoE) |
| Parámetros totales | 35B (según nombre del modelo) |
| Parámetros activos | 3B (según nombre del modelo, A3B) |
| Longitud de contexto | No disponible (los benchmarks se midieron con max-context 5120) |
| Tipos de cuantización | NVFP4 (expertos calibrados con GPTQ error feedback, filas densas int8, tabla n-gram IQ4_NL) y MXFP8 (expertos MXFP8, densas Q8_0, tabla n-gram Q8_0) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Basalt (`.basalt`), con versiones BF16 y GGUF disponibles en repos separados |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con atención híbrida. Swift se obtiene mediante post-entrenamiento que combina destilación on-policy contextual (arXiv:2608.07935) con "adaptive entropy-sparing" (arXiv:2611.11901), una técnica que identifica tokens de alta entropía asociados a sobre-razonamiento patológico y los penaliza sin recompensar directamente longitudes de razonamiento más cortas. Además, se introduce destilación on-policy con módulos desacoplados: en los bloques MoE/MLP enrutados se fuerza una reducción agresiva de tokens y se mejoran matemáticas y código, mientras que las capas de atención se anclan con KL al modelo base para preservar la precisión agéntica de largo horizonte.

La variante NVFP4 se calibró sobre 2.600 conversaciones y 1,74 millones de tokens procedentes de HuggingFaceTB/smoltalk, CohereForAI/aya_dataset (no inglés) y bigcode/self-oss-instruct-sc2-exec-filter-50k, con escalas UE4M3 ponderadas y GPTQ error feedback. El paquete incluye además conexiones hiper FP8, tabla n-gram IQ4_NL, drafters MTP y DFlash 2, y torre de visión en BF16.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento eficiente en tokens (etiquetas think).
- Generación y edición de código, con mejoras medidas de +7,1 pp en LiveCodeBench respecto al base.
- Razonamiento matemático (mejora de +1,3 pp en AIME 2026).
- Capacidades agénticas y de terminal (mejora de +7,0 pp en Terminal-Bench 2.1).
- Entrada multimodal image-text-to-text (torre de visión incluida).
- Seguimiento de instrucciones y tareas de largo horizonte.
- Decodificación especulativa integrada mediante drafter MTP propio y drafter DFlash 2 de RadixArk.
- Soporte multilingüe: no disponible de forma explícita, aunque la calibración incluyó datos no ingleses.

## Casos de uso

- Agentes de terminal y automatización de sistemas: el modelo está optimizado para Terminal-Bench 2.1 y reduce tokens de razonamiento, lo que abarata ejecuciones agénticas multi-paso en entornos de línea de comandos.
- Generación de código en producción: la mejora en LiveCodeBench y el soporte de decodificación especulativa permiten integrarlo en pipelines de CI/CD con menor latencia por token generado.
- Razonamiento matemático asistido: útil en herramientas de resolución de problemas y verificación simbólica, con menor verbosidad en la cadena de pensamiento.
- Atención al cliente multimodal: la entrada image-text-to-text permite procesar capturas, documentos escaneados y texto en una misma conversación.
- Despliegue en estaciones de trabajo Blackwell: el paquete NVFP4 de 34,4 GB cabe en tarjetas de 32 GB (con expertos restantes en RAM en tarjetas de 16 GB), lo que habilita inferencia local de un MoE de 35B.
- Evaluación de cuantización y reproducibilidad: el paquete incluye hashes SHA-256 y métricas KLD frente al BF16, útil para validar despliegues cuantizados en producción.
- Investigación en eficiencia de razonamiento: sirve como referencia para estudiar penalización de tokens de alta entropía y destilación on-policy desacoplada por módulos.

## Benchmarks y rendimiento

Comparativa Swift Qwen4-35B-A3B frente a Qwen4-35B-A3B base (medias sobre cinco semillas, protocolos de evaluación guardados en el repositorio de UkisAI):

| Benchmark | Diferencia (Swift vs base) |
|---|---|
| Terminal-Bench 2.1 | +7,0 pp |
| LiveCodeBench | +7,1 pp |
| AIME 2026 | +1,3 pp |
| DeepSWE v1.1 | +1,2 pp |
| Tokens de razonamiento (Terminal-Bench 2.1) | -54,2% mediana, -48,2% media |

Calidad de la cuantización NVFP4 frente a Swift BF16 (Basalt Quality Suite, 410 conversaciones, 201.448 tokens de asistente, RTX PRO 6000 Blackwell, kv int8, spec 0, ple-io ram, max-context 5120):

| Métrica | Valor |
|---|---|
| KLD mean | 0,06564 ± 0,00346 |
| KLD mediana / p99 | 0,000526 / 1,067 |
| Top-1 agreement | 93,71 ± 0,26% |
| PPL ratio | 1,0457 ± 0,0025 |

No se han publicado en la información disponible los valores absolutos de los benchmarks del modelo base ni de Swift, solo las diferencias.

## Requisitos de hardware

- VRAM para NVFP4: 34,4 GB (32,02 GiB) de pesos; cabe en tarjetas Blackwell de 32 GB con todos los expertos; en tarjetas de 16 GB los expertos restantes se mantienen en RAM.
- VRAM para MXFP8: 61,9 GB (57,62 GiB) de pesos; una tarjeta de 96 GB aloja todos los expertos.
- GPU recomendadas: NVIDIA Blackwell (sm_120), como RTX PRO 6000 Blackwell; el formato Basalt está construido específicamente para esta arquitectura.
- GPU de consumo: no disponible de forma explícita; el paquete NVFP4 está pensado para tarjetas Blackwell de 32 GB o 16 GB con offload a RAM.
- Despliegue: servidor `basalt serve` (Basalt 0.7.0+ para NVFP4, 0.7.2+ para MXFP8); también existen versiones BF16 (vLLM) y GGUF en repositorios separados.
- Latencia y throughput: no disponibles; se menciona decodificación especulativa con MTP y DFlash 2, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Basalt | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face (Basalt, BF16, GGUF) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | No disponible | No disponible en la información | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Swift-Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | No disponible | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- El formato Basalt está restringido a GPU NVIDIA Blackwell (sm_120); no es portable a arquitecturas anteriores sin recurrir a las versiones BF16 o GGUF.
- La cuantización NVFP4 introduce una divergencia medible frente al BF16 (KLD mean 0,06564, PPL ratio 1,0457); en aplicaciones sensibles a la fidelidad conviene validar con el conjunto de calidad.
- Los benchmarks publicados son diferencias relativas al base, no puntuaciones absolutas; no permiten comparar directamente con otros modelos de la misma categoría.
- No se especifican los idiomas soportados ni el sesgo lingüístico; la calibración incluyó datos no ingleses pero no hay evaluación multilingüe publicada.
- No se indica la longitud de contexto oficial; las mediciones de calidad se hicieron con max-context 5120, por lo que el comportamiento en contextos largos no está documentado.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B tiene su propia licencia que debe verificarse antes de producción.
- El paquete depende de la versión de Basalt (0.7.0+ para NVFP4, 0.7.2+ para MXFP8) y de los drafters MTP y DFlash 2 incluidos; versiones anteriores del runtime pueden no cargarlo.

## Enlaces

- Hugging Face (Basalt): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-Basalt
- Hugging Face (BF16): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Hugging Face (GGUF): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Web de UkisAI: https://ukisai.com
- Página de producto Swift: https://ukisai.com/products/swift
- Runtime Basalt: https://basalt.jgulfo.com/
- Licencia: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/blob/main/LICENSE
- Protocolos de evaluación: https://github.com/UkisAI/Benchmark_configs
- Paper destilación on-policy contextual: https://arxiv.org/pdf/2608.07935
- Paper adaptive entropy-sparing: https://arxiv.org/pdf/2611.11901v1
