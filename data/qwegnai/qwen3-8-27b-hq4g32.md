# qwegnai/Qwen3.8-27B-hq4g32

## Resumen

Qwen3.8-27B-hq4g32 es un pack de pesos cuantizados del modelo Qwen/Qwen3.8-27B, publicado por el usuario qwegnai para su uso exclusivo con el motor de inferencia Qwegn, un runtime escrito en Swift y Metal 4 orientado a Apple Silicon. No se trata de un modelo nuevo ni de un fine-tune: es una conversión del modelo denso de 27.780 millones de parámetros de Qwen a un contenedor propietario QWP1 con cuantización HQ4_G32_M5 de 5,69 bits por parámetro, lo que reduce el tamaño del repo a 18,40 GiB.

El modelo base es un transformer denso híbrido de 64 capas que combina 48 capas Gated-DeltaNet (atención de estado lineal) con 16 capas de atención completa, 5.120 dimensiones ocultas, GQA con 24 cabezas de consulta y 4 de clave/valor, cabeza MTP y torre de visión. Su contexto nativo es de 262.144 tokens, ampliable en inferencia hasta cerca de 1M mediante YaRN y Latent Sparse Attention (LSA).

La relevancia de este pack es práctica: demuestra la viabilidad de ejecutar un modelo de casi 28B con contexto de hasta 1M tokens en un Apple M5 Max con 128 GB de memoria unificada, alcanzando 1.043 tok/s de prefill a 4K y 148 tok/s de decodificación especulativa con el drafter DSpine-b16. Es, por tanto, un artefacto de interés para quienes trabajan con inferencia local en hardware Apple, no para despliegues en GPU NVIDIA ni para pipelines estándar de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido: 64 capas (48 Gated-DeltaNet + 16 full-attention), 5.120 hidden, GQA 24Q/4KV, cabeza MTP, torre de visión |
| Parámetros totales | 27,78 B |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos; extensión en inferencia probada cerca de 1M con YaRN + LSA |
| Tipos de cuantización | HQ4_G32_M5 (5,69 bits/parámetro) + BF16; KV cache en q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario QWP1 (no es safetensors, GGUF ni MLX); sidecar LSA `model.qlsa` |
| Modelo base | Qwen/Qwen3.8-27B @ commit 1d4bf0f2ff6012fd82039f2fa52739d0dd7c60c0 |
| Tamaño del repo | 19,8 GB (pack: 18,40 GiB) |
| Librería | qwegn |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida de 64 capas en la que 48 capas usan Gated-DeltaNet, un mecanismo de atención de estado lineal que evita la matriz de atención cuadrática, y 16 capas mantienen atención completa tradicional. Esta combinación reduce el coste computacional en contextos largos sin renunciar a la capacidad de recuperación exacta que proporciona la atención completa. La dimensión oculta es de 5.120 y la atención usa GQA con 24 cabezas de consulta y 4 de clave/valor, lo que reduce el tamaño de la caché KV. Incluye además una cabeza MTP (multi-token prediction) que se aprovecha en este pack para decodificación especulativa, y una torre de visión que añade capacidades multimodales.

Sobre el entrenamiento del modelo original no se proporciona información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí documenta el pack es el proceso de cuantización: las capas lineales se cuantizan con HQ4_G32_M5, donde cada grupo de 32 pesos se rota mediante una matriz ortonormal antes de la cuantización de 4 bits, y se combinan con tensores en BF16, resultando en 5,69 bits por parámetro. El sidecar LSA se genera mediante una SVD offline de la porción de cabeza de `wq`/`wk` libre de RoPE (dimensiones 64–255) sobre los pesos ya cuantizados, con dimensión de índice 64 y agrupación en 512 superbloques de 64 buckets Ward.

La innovación técnica central del pack es Latent Sparse Attention: cada consulta de las capas de atención completa se restringe a los tokens sumidero, los 2.048 tokens más similares agrupados en bloques de 4 y una ventana local de 512 tokens. Los prompts por debajo de 2.564 tokens ejecutan atención densa bit-exacta, por lo que el comportamiento en contexto corto no se ve alterado.

## Capacidades

- Generación de texto y conversación multi-turno con contexto nativo de 262.144 tokens.
- Razonamiento de varios pasos y modo de pensamiento (etiquetas think), desactivable para tareas de código.
- Generación y evaluación de código: la model card reporta 73/100 en una evaluación de 50 HumanEval + 50 MBPP con razonamiento desactivado.
- Recuperación en contexto largo: 3/3 en needle recall desde 64K hasta 1M tokens en la prueba de tres agujas.
- Capacidades multimodales gracias a la torre de visión del modelo base (procesamiento de imagen, aunque el pack no documenta detalles adicionales).
- Decodificación especulativa mediante cabeza MTP nativa o drafters externos (DSpine-b16, DFlash 2).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente en la model card.
- Multilingüismo: no disponible.

## Casos de uso

- Análisis de repositorios completos en local: con 262K tokens nativos y extensión probada a 1M, el modelo puede ingerir un árbol de código entero y responder preguntas sobre él en un Mac Studio o MacBook con M5 Max, sin enviar código a la nube.
- Asistentes de documentación técnica sobre corpus extensos: indexación de manuales, normativas o papers de cientos de miles de tokens y consulta conversacional con recuperación fiable (3/3 en needle recall a 1M).
- Desarrollo asistido por código en estación de trabajo Apple: el modelo genera y evalúa código (73/100 en el benchmark combinado HumanEval+MBPP) y puede integrarse en flujos locales de edición y revisión sin depender de APIs externas.
- Procesamiento de contratos y expedientes legales: la ventana de contexto permite cargar un contrato completo más anexos y hacer preguntas de detalle, manteniendo los datos en el dispositivo.
- Investigación académica con datos sensibles: al ejecutarse íntegramente en hardware local con licencia Apache 2.0, es apto para experimentos con corpus que no pueden salir de la institución.
- Prototipado de agentes con decodificación rápida: usando el drafter DSpine-b16 (148 tok/s pico) o DFlash 2 (154,2 tok/s en serve), se pueden construir bucles de razonamiento y tool use con latencia interactiva en un solo equipo.
- Evaluación comparativa de técnicas de atención dispersa: el sidecar LSA y los modos `Ward-512` y `e-means-4096` permiten reproducir experimentos de eficiencia en contexto largo sobre hardware Apple.

## Benchmarks y rendimiento

Resultados medidos en Apple M5 Max (Mac17,6, 128 GB de memoria unificada, GPU de 40 núcleos, 585 GB/s), macOS 26+, `llmprobe v0.6.16–v0.6.17`, `--kv-mode q4 --temperature 0`:

| Métrica | Resultado |
|---|---|
| Prefill a 4K | 1.043 tok/s (mediana 993) |
| Prefill a 64K (e-means) | 914 tok/s |
| Prefill a 10K | 850 tok/s |
| TTFT en frío | 94–113 ms |
| TTFT con caché caliente | 6–29 ms (2,23M–2,33M tok/s a 65,5K) |
| Decodificación estándar (serial) | 31,2–32,9 tok/s |
| Decodificación especulativa (DSpine-b16) | 148,0 tok/s pico; 144,1 tok/s en serve (4,19×) |
| Decodificación especulativa (DFlash 2) | 154,2 tok/s en serve |
| Prefill / decode a 1M (e-means-4096) | 831 / 35,6 tok/s |
| Prefill / decode a 1M (Ward-512) | 805 / 36,5 tok/s |
| Needle recall 64K → 1M | 3/3 en todas las longitudes |
| Razonamiento (10Q) | 8/10 (80%) |
| Código (100Q: 50 HumanEval + 50 MBPP) | 73/100 |

Comparativa de prefill/decode con atención densa frente a LSA:

| Contexto | Denso (prefill/decode) | LSA Ward-512 (prefill/decode) | LSA e-means-4096 (prefill/decode) | Ganancia e-means |
|---|---|---|---|---|
| 64K | 672 / 42,1 | 884,8 / 54,0 | 914,3 / 56,2 | +3,3% prefill, +4,1% decode (1,36× vs denso) |
| 160K | 467,4 / 25,9 | 831,9 / 47,1 | 907,0 / 40,7 | +9,0% prefill (1,94× vs denso) |
| 262K | 351,0 / 25,3 | 830,2 / 43,1 | 896,5 / 42,1 | +8,0% prefill (2,55× vs denso) |
| 524K | — | 831,2 / 41,1 | 891,0 / 36,1 | +7,2% prefill (−41,8 s TTFT) |
| 1M | — | 804,6 / 36,5 | 830,6 / 35,6 | +3,2% prefill (−40,5 s TTFT, −270 MiB RSS) |

Las longitudes reales tokenizadas son 64.060, 120.673, 245.423, 544.656 y aproximadamente 1.037.119 tokens. No todos los modelos se midieron en todos los niveles. Los resultados de contexto corto provienen de cargas de trabajo distintas y no constituyen una comparación controlada de la misma prompt.

## Requisitos de hardware

- Memoria: el pack ocupa 18,40 GiB en disco; con KV cache en q4 y contexto de 262K se necesita un equipo con memoria unificada amplia. Los 128 GB del M5 Max de referencia son el entorno validado; no se documenta el mínimo viable.
- Hardware objetivo: exclusivamente Apple Silicon con Metal 4 (macOS 26 o superior). El contenedor QWP1 solo carga en el motor Qwegn.
- GPU recomendadas: Apple M5 Max (40 núcleos GPU, 585 GB/s) es el único hardware con mediciones publicadas. No hay datos para M4, M3 ni para GPU NVIDIA, AMD o Intel.
- GPU de consumo: no aplica en el sentido habitual; el modelo no se ejecuta en RTX 4090 ni similares porque el formato no es compatible con CUDA.
- Opciones de despliegue: únicamente el motor Qwegn (Swift + Metal 4). No es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: TTFT en frío de 94–113 ms y en caliente de 6–29 ms; decodificación serial de 31,2–32,9 tok/s y especulativa de hasta 154,2 tok/s con DFlash 2; prefill de 1.043 tok/s a 4K y 831 tok/s a 1M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3.8-27B-hq4g32 (este pack) | 27,78 B | 262K nativo, ~1M extendido | QWP1 (solo Qwegn) | Apache 2.0 | Apple Silicon (Metal 4) |
| Qwen/Qwen3.8-27B (original) | 27,78 B | 262.144 | safetensors | Apache 2.0 | GPU NVIDIA/AMD, Apple vía MLX |
| Qwen3.8-27B-DSpine-b16-QWP_4 | 27,78 B (drafter b16) | 262K | QWP1 | Apache 2.0 | Apple Silicon (Metal 4) |
| Qwen3.8-27B-DFlash2-QWP_4 | 27,78 B (drafter DFlash 2) | 262K | QWP1 | Apache 2.0 | Apple Silicon (Metal 4) |

Los dos últimos son drafters del mismo autor pensados para decodificación especulativa junto a este pack, no alternativas independientes. No se dispone de datos de benchmarks comparables con otros modelos de 27B en la información proporcionada.

## Limitaciones y advertencias

- Formato propietario: el contenedor QWP1 solo carga en el motor Qwegn. No es un checkpoint safetensors, GGUF ni MLX, por lo que no sirve para pipelines estándar de Hugging Face, vLLM, llama.cpp u Ollama.
- Dependencia de hardware: requiere Apple Silicon con Metal 4 y macOS 26 o superior. No hay soporte para GPU NVIDIA, AMD ni para Apple Silicon con versiones anteriores del sistema.
- Extensión de contexto: superar los 262.144 tokens es una extensión en tiempo de inferencia con YaRN, no entrenamiento adicional. La fidelidad más allá de esa longitud no está garantizada.
- Evaluación limitada: el resultado 3/3 de needle recall corresponde a un único ejercicio de tres agujas, no a una garantía de precisión general. Los benchmarks de razonamiento (10 preguntas) y código (100 tareas) son de escala reducida.
- Decodificación especulativa: la aceptación variacional puede alterar la salida respecto a una decodificación greedy exacta, lo que afecta a la reproducibilidad.
- Sesgos y alucinaciones: no se documentan análisis de sesgo ni tasas de alucinación en la información disponible; deben asumirse los riesgos habituales de un modelo de 27B sin evaluación específica.
- Idiomas: no se especifican los idiomas soportados, lo que impide garantizar calidad multilingüe sin pruebas propias.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del motor Qwegn por separado.
- Madurez: el repo tiene 31 descargas y 0 likes, creado en noviembre de 2026 y actualizado en diciembre de 2026; es un artefacto reciente y con poca validación comunitaria.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/Qwen3.8-27B-hq4g32
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor de inferencia Qwegn: https://github.com/qwegnai/qwegn
- Drafter DSpine-b16: https://huggingface.co/qwegnai/Qwen3.8-27B-DSpine-b16-QWP_4
- Drafter DFlash 2: https://huggingface.co/qwegnai/Qwen3.8-27B-DFlash2-QWP_4
