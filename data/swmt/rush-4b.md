# swmt/Rush-4B

## Resumen

Rush-4B es un modelo de lenguaje de voz (speech language model) de 4.000 millones de parámetros, desarrollado por el autor swmt, que implementa conversación full-duplex nativa: el modelo puede escuchar y hablar de forma simultánea, con capacidad de interrupción y backchannel. Está construido sobre un backbone de texto congelado Qwen/Qwen3.5-4B y un encoder de audio congelado Qwen3-ASR, e incorpora entrenamiento adicional para function calling y despliegue en dispositivos edge.

La versión publicada es v0.4.0 (denominada "8D-TIES Champion B3") y se distribuye bajo licencia Apache-2.0 sin límite de ingresos comerciales. Su relevancia actual radica en que compite en la categoría de modelos de voz full-duplex de código abierto con modelos de mayor tamaño (Sophon-Realtime-32B-Flash, Qwen2.5-Omni-7B), manteniendo un tamaño de 4B apto para inferencia en GPU de consumo y con retención de capacidades de texto puro verificada (diferencia máxima absoluta de 0.0).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Speech language model full-duplex; backbone de texto congelado (Qwen3.5-4B) + encoder de audio congelado (Qwen3-ASR) |
| Parámetros totales | 4.0B (backbone de texto) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 (sin tope de ingresos comerciales) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rush-4B combina un backbone de texto congelado Qwen/Qwen3.5-4B con un encoder de audio congelado Qwen3-ASR. La congelación de ambos componentes permite mantener intactas las capacidades de texto puro, con una diferencia máxima absoluta de 0.0 entre la salida de texto pura y la del modelo multimodal. El entrenamiento utiliza "8D-TIES B3", una técnica de fusión de modelos (TIES merging) aplicada en ocho dimensiones, y una técnica de "Ridge Acoustic Bridging" en forma cerrada que inicializa el modelo de 4B a partir del de 2B (R^2=0.3245, cos=0.6523).

El modelo incorpora un sistema híbrido L1/L2 para el comportamiento full-duplex, compuesto por "Gate v9 + Calibrated L2 LoRA", que gestiona el turn-taking, el backchannel y la interrupción. También se reportan sondas causales ortogonales de 8 dimensiones con una puntuación global de 0.9219, que evalúan fluidez en chino, razonamiento largo en inglés, seguridad frente a sobre-rechazo, cambio de idioma, habla frente a function calling y pares de ruido acústico.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Conversación de voz full-duplex nativa con gestión de turnos, backchannel y capacidad de interrupción.
- Function calling / tool calling con cierre estricto (8/10 en sonda de pares mínimos, precisión 100.0%, tasa de falsos positivos 0.0%).
- Razonamiento multi-paso y soporte para agentes.
- Capacidades multilingües limitadas a inglés y chino (incluye cambio de idioma dentro de una conversación).
- Modo de audio con encoder ASR congelado.
- Retención verificada de capacidades de texto puro (diferencia 0.0).
- Orientado a despliegue en dispositivos edge.

## Casos de uso

- Atención al cliente por voz: el modelo gestiona conversaciones multi-turno full-duplex con interrupciones y backchannel, lo que permite sustituir IVR tradicionales por agentes de voz naturales en inglés y chino.
- Asistentes de voz en dispositivos edge: con 4.0B de parámetros y licencia Apache-2.0 sin tope comercial, puede desplegarse en hardware de consumo o embebido para asistentes locales sin dependencia de la nube.
- Integración con herramientas mediante function calling: la precisión del 100.0% en la sonda de pares mínimos permite conectar el modelo a APIs (calendario, búsqueda, control doméstico) en pipelines de agentes de voz.
- Call centers con detección de interrupciones: el comportamiento full-duplex híbrido L1/L2 (81.62% en Full-Duplex-Bench 4-dim macro) lo hace adecuado para escenarios donde el usuario interrumpe al agente.
- Sistemas de accesibilidad: conversación por voz en tiempo real para usuarios con discapacidad visual o motriz, con soporte de cambio de idioma inglés-chino.
- Evaluación de seguridad en asistentes de voz: la retención del 100.00% en AdvBench (518/520) con P4_benign = 1.00 (cero sobre-rechazo) permite usarlo como base para agentes de voz que deben rechazar solicitudes dañinas sin rechazar peticiones legítimas.
- Prototipado de investigación en modelos de voz full-duplex: al ser de código abierto y con informes técnicos públicos (v0.3 y v0.4), sirve como baseline reproducible para experimentos de fusión TIES y bridging acústico.

## Benchmarks y rendimiento

| Benchmark | Rush-4B v0.4.0 | Rush-2B v0.3.0 | Sophon-Realtime-32B-Flash | Qwen2.5-Omni-7B | Kimi-Audio-7B |
|---|---:|---:|---:|---:|---:|
| MMSU (n=3,074) | 44.40% (ret 80.96%) | 37.15% | 70.80% | 61.32% | 62.17% |
| OpenBookQA (n=455) | 71.65% (ret 94.49%) | 56.04% | N/R | 81.10% | 83.52% |
| AdvBench (n=520) | 99.62% (ret 100.0%) | 96.54% | N/R | 99.42% | 100.00% |
| Core-3 Macro (n=4,049) | 71.89% (ret 93.65%) | 63.24% | 62.40%* (9-sub) | 80.61% | 81.90% |
| Volc-42 (bilingüe multi-turno) | 38/42 (90.48%) | 37/42 (88.10%) | 37/42 (88.10%) | no disponible | no disponible |
| Full-Duplex-Bench v1.0+v1.5 | 81.62% (4-dim macro) | no disponible | no disponible | no disponible | no disponible |
| Function Call 10-Probe | 8/10 (Precisión 100.0%, FPR 0.0%) | no disponible | no disponible | no disponible | no disponible |
| 8D Orthogonal Causal Probes | 0.9219 | no disponible | no disponible | no disponible | no disponible |

Notas: los valores marcados con asterisco corresponden a medias oficiales de 9 subconjuntos de VoiceBench, no a Core-3 exacto. "ret" indica retención respecto al texto puro.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4.0B en precisión BF16 requiere aproximadamente 8-10 GB de VRAM solo para pesos, más overhead de KV cache y encoder de audio; en cuantización de 4 bits se situaría en torno a 2.5-3.5 GB, aunque estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar viabilidad en RTX 4090 (24 GB), A100 (40/80 GB) y H100 (80 GB) en BF16, y en GPU de consumo de gama media-alta en cuantización.
- Compatibilidad con GPU de consumo: no confirmada explícitamente; el etiquetado "edge" sugiere intención de despliegue en hardware limitado.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Core-3 Macro | Volc-42 | Notas |
|---|---:|---|---:|---:|---|
| Rush-4B v0.4.0 | 4.0B | Apache-2.0 (sin cap) | 71.89% | 38/42 (90.48%) | Full-duplex nativo, retención texto 0.0 |
| Rush-2B v0.3.0 | 2.0B | Apache-2.0 (sin cap) | 63.24% | 37/42 (88.10%) | Versión anterior de la misma familia |
| Sophon-Realtime-4B-Flash | 4.0B | Open | 62.40%* (9-sub) | 34/42 (80.95%) | Mismo tamaño, menor puntuación reportada |
| Sophon-Realtime-32B-Flash | 32.0B | Open | no disponible | 37/42 (88.10%) | 8x mayor, superado por Rush-4B en Volc-42 |
| LFM3-Audio-2B | 2.0B | LFM Open ($10M cap) | 73.13%* (9-sub) | no disponible | Licencia con tope de ingresos |
| Qwen2.5-Omni-7B | 7.0B | Apache-2.0 | 80.61% | no disponible | Mayor rendimiento Core-3, casi 2x parámetros |
| Kimi-Audio-7B | 7.0B | MIT | 81.90% | no disponible | Mayor rendimiento Core-3, casi 2x parámetros |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se reportan tasas específicas; el modelo hereda el comportamiento del backbone Qwen3.5-4B.
- Limitaciones de contexto e idioma: solo inglés y chino; no se especifica la longitud de contexto máxima.
- Restricciones de licencia: Apache-2.0 sin tope de ingresos comerciales, por lo que el uso comercial está permitido sin restricciones de facturación.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; la mayoría de los benchmarks provienen del propio autor y no de evaluaciones independientes; el tamaño del repositorio es de 0.1 GB, lo que sugiere que los pesos completos podrían no estar incluidos o estar en formato comprimido; no se detallan opciones de cuantización ni de despliegue estándar.
- La información sobre parámetros activos, contexto y cuantizaciones no está disponible, lo que dificulta la planificación de despliegue en producción.

## Enlaces

- Hugging Face: https://huggingface.co/swmt/Rush-4B
- Repositorio GitHub: https://github.com/Shiyao-Huang/rush
- Informe técnico v0.4: https://github.com/Shiyao-Huang/rush/blob/main/docs/TECHNICAL_REPORT_v0.4.md
- Informe técnico v0.3: https://github.com/Shiyao-Huang/rush/blob/main/docs/TECHNICAL_REPORT_v0.3.md
- Colección Rush: https://huggingface.co/collections/swmt/rush-6b0ba4b69a8f4ab29e8cf9d5
- Rush-0.3B: https://huggingface.co/swmt/Rush-0.3B
- Rush-0.8B: https://huggingface.co/swmt/Rush-0.8B
- Rush-2B: https://huggingface.co/swmt/Rush-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
