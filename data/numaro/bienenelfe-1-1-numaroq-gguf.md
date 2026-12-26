# Numaro/Bienenelfe-1.1-NumaroQ-GGUF

## Resumen
Bienenelfe-1.1-NumaroQ-GGUF es un conjunto de cuantizaciones GGUF de precisión reducida (de 4 a 1 bit) del modelo Aleph-Alpha/Bienenelfe-1.1, publicado por Numaro. El modelo base es una arquitectura MoE (*mixture of experts*) de 75.112.665.344 parámetros totales, de los que solo 3.4B están activos por token, lo que lo hace viable en inferencia pese a su tamaño. NumaroQ proporciona ficheros GGUF estándar de un solo archivo, compatibles directamente con llama.cpp sin kernels ni forks personalizados.

La propuesta concreta es reducir la divergencia KL respecto al modelo oficial de Aleph-Alpha a igualdad de tamaño de fichero: según la model card, las cuantizaciones NumaroQ consiguen entre un 22 % y un 46 % menos de divergencia KL que las versiones oficiales en inglés (WikiText-2), alemán y código fuente, con tiers de 2 bits que caben en una única GPU de 24 GB. El repo ocupa 178.4 GB en total y se publica bajo licencia apache-2.0, lo que permite uso comercial.

Es relevante para desarrolladores que quieran ejecutar un MoE de 75B en hardware de consumo o en un solo servidor pequeño: la combinación de modelo base abierto, cuantizaciones agresivas (hasta 1 bit) y compatibilidad directa con llama.cpp, LM Studio y Ollama reduce el coste de entrada para probar modelos de este tamaño en local.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), base Aleph-Alpha/Bienenelfe-1.1; cuantización GGUF con soporte kolibri1 |
| Parametros totales | 75.112.665.344 (75.1B) |
| Parametros activos | 3.4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q4_K_M, IQ4_XS, y otras de 4, 3, 2 y 1 bit con imatrix |
| Idiomas soportados | inglés y alemán (bilingüe); otros idiomas no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (single-file, estándar de llama.cpp) |

## Arquitectura y entrenamiento
El modelo base Aleph-Alpha/Bienenelfe-1.1 es un transformer con arquitectura MoE: 75.1B de parámetros totales y 3.4B activos por token. Los expertos permiten escalar la capacidad del modelo sin incrementar proporcionalmente el coste de inferencia, que es lo que hace posible ejecutar variantes cuantizadas de 2 bits en una GPU de 24 GB según la model card.

NumaroQ no reentrena el modelo; su aporte es el proceso de cuantización. Las cuantizaciones se generan con imatrix (importance matrix) y con el soporte de kolibri1 introducido en la PR #32891 de llama.cpp. La model card cita como metodología de evaluación `llama-perplexity --kl-divergence` sin modificar, usando `Bienenelfe-1.1-Q8_0.gguf` como referencia, sobre WikiText-2 en inglés, prosa alemana hold-out y código fuente real multimodal hold-out. No se detallan en la información disponible el número de tokens de entrenamiento ni el pipeline no supervisado del modelo base (RLHF/DPO, etc.).

## Capacidades
- Generación de texto conversacional en inglés y alemán (modelo bilingüe según los tags).
- Generación de código (tag `coding`), evaluado en la propia model card sobre código fuente real hold-out.
- Uso como modelo base de chat y completado en llama.cpp, LM Studio y Ollama.
- Compatibilidad con la arquitectura MoE completa: 75.1B parámetros totales con 3.4B activos.
- Soporte de tool calling y agentes: no confirmado en la información disponible.
- Capacidades multimodales (visión, audio): no confirmadas.
- Modo razonamiento explícito: no disponible.

## Casos de uso
- Asistente conversacional bilingüe alemán-inglés en local: el modelo está entrenado para el par alemán-inglés y las cuantizaciones de 4 bits mantienen baja divergencia KL (0.03885 en inglés y 0.02623 en alemán para Q4_K_M), lo que permite desplegarlo en un servidor propio sin exponer datos a APIs externas.
- Generación de código en estación de trabajo: la variante Q4_K_M consigue un 27.97 % menos de divergencia KL en código que la oficial, y el tamaño de 45.475 GB permite ejecutarse en un nodo con dos GPU de 24 GB o una A100 de 80 GB.
- Prototipado y evaluación de modelos MoE a 2 bits: los tiers de 2 bits caben en una única GPU de 24 GB según la model card, lo que permite pruebas sobre un MoE de 75B en un solo equipo sin herramientas de despliegue distribuidas.
- Inferencia en infraestructura ligera con llama.cpp: al ser GGUF single-file, se integra en un contenedor con llama.cpp y solo añade la dependencia de soporte kolibri1.
- Uso en LM Studio u Ollama en portátil con GPU: para cuantizaciones de 2 bits y con un MoE de 3.4B activos, el coste de cómputo es plausible para uso interactivo, aunque no se publican cifras de latencia.
- Aplicaciones internas con requisito de licencia permisiva: el modelo se distribuye bajo apache-2.0, lo que permite uso comercial sin declaraciones adicionales.
- Evaluación comparativa de cuantización: resulta un caso de estudio concreto de cómo una cuantización NumaroQ reduce la divergencia KL frente a la oficial de Aleph-Alpha a igualdad de tamaño de fichero, útil en un equipo que diseñe pipelines de cuantización propios.

## Benchmarks y rendimiento
Resultados de divergencia KL (menor es mejor) y coincidencia de top-1 frente a `Bienenelfe-1.1-Q8_0.gguf`, según la model card:

| Tier | Release | Fichero | EN KLD | DE KLD | Code KLD | Top-1 (EN / DE / Code) |
|---|---|---|---|---|---|---|
| Q4_K_M | Oficial Aleph-Alpha | 45.509 GB | 0.06101 | 0.04005 | 0.05565 | 90.25 % / 91.47 % / 93.38 % |
| Q4_K_M | NumaroQ-Q4_K_M | 45.475 GB | 0.03885 (−36.34 %) | 0.02623 (−34.51 %) | 0.04008 (−27.97 %) | 92.40 % / 93.47 % / 94.92 % |
| IQ4_XS | Oficial Aleph-Alpha | 40.178 GB | 0.06776 | 0.04538 | 0.06111 | 89.57 % / 90.66 % / 93.56 % |
| IQ4_XS | NumaroQ-IQ4_XS | 40.150 GB | 0.04529 (−33.16 %) | 0.02982 (−34.28 %) | 0.04576 (−25.13 %) | 91.89 % / 92.71 % / 94.38 % |

La información disponible se interrumpe en el tier IQ4_XS y no incluye las métricas de las variantes de 3, 2 y 1 bit, ni benchmarks estándar (MMLU, HumanEval, GSM8K).

## Requisitos de hardware
- Tamaño de fichero de referencia para Q4_K_M: 45.475 GB; IQ4_XS: 40.150 GB. Los tiers de 3, 2 y 1 bit son más pequeños pero no se publican tamaños exactos.
- VRAM estimada: el tamaño del fichero más el overhead de contexto (KV cache), no disponible en la información.
- GPU recomendadas para uso cómodo de los tiers grandes: A100 80 GB o H100; Q4_K_M e IQ4_XS también caben en configuraciones de dos GPU de 24 GB (48 GB de VRAM), sin cuantificación adicional.
- GPU de consumo: los tiers de 2 bits, según la model card, caben en una única GPU de 24 GB (RTX 3090, RTX 4090); la compatibilidad de tiers superiores en GPU de 16 GB no está confirmada.
- Opciones de despliegue: llama.cpp (requiere soporte kolibri1, PR #32891), LM Studio, Ollama, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Aspecto | Bienenelfe-1.1 NumaroQ GGUF | Aleph-Alpha/Bienenelfe-1.1 GGUF (oficial) | Modelo de 70B denso cuantizado |
|---|---|---|---|
| Parámetros totales | 75.1B (MoE) | 75.1B (MoE) | 70B (no disponible a partir de la información) |
| Parámetros activos | 3.4B | 3.4B | 70B |
| Divergencia KL (inglés, Q4_K_M) | 0.03885 | 0.06101 | no disponible |
| Longitud de contexto | no disponible | no disponible | no disponible |
| Licencia | apache-2.0 | apache-2.0 | no disponible |
| Disponibilidad | GGUF single-file para llama.cpp | GGUF oficial | GGUF estándar |

En la información disponible solo se puede comparar de forma directa con las versiones oficiales de Aleph-Alpha, frente a las que la model card reporta una reducción del 22 % al 46 % de la divergencia KL. No hay datos de otros modelos comparables.

## Limitaciones y advertencias
- La model card solo documenta la cuantización: no incluye datos propios del modelo base sobre sesgos, alineación ni riesgo de alucinación.
- Las cuantizaciones de 2 y 1 bit, pese a la mejora en divergencia KL, degradan la calidad respecto a tieres de 4 bits; la información disponible no cuantifica la degradación funcional en tareas reales.
- Idiomas: solo inglés y alemán confirmados; el comportamiento en castellano u otras lenguas no está documentado en esta información.
- Requiere una versión de llama.cpp con soporte kolibri1 (PR #32891); los backends más antiguos y algunos forks pueden fallar al cargar estos GGUF.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) para esta versión; solo KL y coincidencia de top-1, que miden fidelidad al modelo de referencia, no la capacidad del modelo.
- Licencia apache-2.0: no impone restricciones comerciales, pero el uso en producción sigue sujeto a los sesgos y riesgos propios del modelo base no auditados aquí.
- Ventana de contexto no documentada: no se puede asumir su uso en tareas de contexto largo.

## Enlaces
- Hugging Face: https://huggingface.co/Numaro/Bienenelfe-1.1-NumaroQ-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Sitio del autor: https://numaro.tech
- PR de llama.cpp con soporte kolibri1: https://github.com/ggml-org/llama.cpp/pull/32891
