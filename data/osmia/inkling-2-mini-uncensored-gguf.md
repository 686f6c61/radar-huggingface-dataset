# OSMIA/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una redistribución en formato GGUF del modelo Inkling-2-Mini en su variante sin censura, publicada por OSMIA a partir del trabajo original de AtomicChat sobre el modelo base thinkingmachines/Inkling-2-Mini. Se trata de un modelo multimodal (entrada de texto e imagen) con arquitectura MoE de 26.4B parámetros totales y 3.4B activos, con un núcleo con bucles ("looped core") que permite procesar contextos muy largos, hasta 185.000 tokens según las pruebas publicadas.

El modelo incorpora un adaptador LoRA que elimina los filtros de rechazo del modelo original, disponible tanto como LoRA independiente (0.04 GB) como fusionado en distintos cuantizados GGUF (AD-Q4_K de 16.53 GB, AD-IQ3_S de 13.34 GB, AD-IQ2_M de 8.67 GB). Su relevancia radica en que permite ejecución local en hardware de consumo con llama.cpp, manteniendo una fidelidad alta respecto al BF16 original (95.6% de coincidencia en top-1 token con AD-Q4_K) y ofreciendo una alternativa sin restricciones de contenido para investigación y aplicaciones donde los filtros resultan limitantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con núcleo con bucles (looped core), multimodal texto-imagen |
| Parametros totales | 26.4B |
| Parametros activos | 3.4B |
| Longitud de contexto | Hasta 185.000 tokens (probado); configuración recomendada 32.768 |
| Tipos de cuantizacion | AD-Q4_K, AD-IQ3_S, AD-IQ2_M, AD-IQ4_XS (mencionado), LoRA en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), LoRA GGUF, mmproj F16/BF16 |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Mixture of Experts (MoE) con 26.4B parámetros totales y 3.4B activos por token, lo que reduce el coste computacional de inferencia respecto a un denso equivalente. El núcleo utiliza una arquitectura con bucles ("looped core") introducida en llama.cpp PR #32694, que permite extender la ventana de contexto de forma eficiente hasta 185.000 tokens. El modelo procesa tanto texto como imágenes mediante un proyector de visión (mmproj) que se distribuye en F16 o BF16 (0.64 GB).

El adaptador LoRA "uncensored" se aplica sobre el modelo base para eliminar las negativas de contenido, y puede cargarse de forma independiente sobre cualquier cuantización GGUF del modelo original (desde BF16 hasta 1-bit) o bien utilizarse ya fusionado en los GGUF publicados. La evaluación de fidelidad respecto al BF16 original se realizó sobre un corpus neutro de 87 fragmentos de 4096 tokens, midiendo KLD y coincidencia top-1. No se dispone de información sobre el dataset de entrenamiento original, número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) mediante proyector de visión.
- Soporte de contextos muy largos (hasta 185.000 tokens en pruebas publicadas).
- Ejecución local con llama.cpp (build b12600 o superior).
- Compatibilidad con decodificación especulativa mediante el drafter DSpark Q8_0 (481 MiB), que requiere llama.cpp PR #32218.
- Modo "uncensored": el adaptador LoRA reduce los rechazos del modelo original.
- Compatibilidad con endpoints (tag endpoints_compatible).
- No se especifican capacidades de tool calling, agentes o multilingüismo en la información disponible.

## Casos de uso

- Investigación de seguridad en IA: evaluar el comportamiento de un modelo sin filtros de rechazo para estudiar sesgos y riesgos, comparando sus respuestas con las del modelo base con censura.
- Análisis de documentos extensos con imágenes: aprovechar la ventana de hasta 185.000 tokens para procesar informes largos con figuras o capturas, manteniendo el contexto completo en una sola pasada.
- Asistentes conversacionales locales sin restricciones de contenido: desplegar en hardware propio con llama.cpp para prototipos donde los filtros del modelo base bloquean respuestas legítimas (ficción, escritura creativa, análisis de contenido sensible).
- Procesamiento de imágenes en local: usar el proyector de visión para tareas de descripción de imágenes, OCR ligero o extracción de información visual sin depender de APIs externas.
- Experimentación con decodificación especulativa: integrar el drafter DSpark Q8_0 en pipelines de llama.cpp para acelerar la generación en entornos con GPU limitada.
- Despliegue en entornos con VRAM restringida: usar AD-IQ2_M (8.67 GB) o AD-IQ3_S (13.34 GB) en GPUs de consumo como RTX 3060 o A10, con la opción de descargar expertos FFN a CPU para reducir pico de VRAM (de 16.70 a 13.62 GiB en A10 con AD-IQ4_XS).
- Generación de código y texto técnico sin restricciones: para pipelines internos de CI/CD o generación de documentación donde se requiere respuesta directa sin rechazos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| KLD vs BF16 original (AD-Q4_K) | 0.0115 |
| Top-1 vs BF16 original (AD-Q4_K) | 95.6% |
| KLD vs BF16 original (AD-IQ3_S) | 0.0235 |
| Top-1 vs BF16 original (AD-IQ3_S) | 93.8% |
| KLD vs BF16 original (AD-IQ2_M) | 0.132 |
| Top-1 vs BF16 original (AD-IQ2_M) | 85.7% |
| Decode en A10 con AD-IQ4_XS (todos GPU) | 44.1 tok/s (c=32000) / 43.6 tok/s (c=185000) |
| Decode en A10 con AD-IQ4_XS (split CPU) | 39.3 tok/s (c=32000) / 35.3 tok/s (c=185000) |
| Prompt processing en A10 (185K tokens) | 104.4 tok/s |
| Generación en A10 (185K tokens) | 19.2 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: AD-Q4_K ~16.53 GB en disco; AD-IQ3_S ~13.34 GB; AD-IQ2_M ~8.67 GB; AD-IQ4_XS con split de expertos en CPU reduce el pico a 13.62 GiB (contexto 32K) o 15.40 GiB (contexto 185K) en A10.
- GPU recomendadas: NVIDIA A10 (probada), RTX 3060 (configuración compartida por usuario), GPUs con 16 GB o más para cuantizaciones Q4; GPUs con 12 GB o menos para IQ2_M o split de expertos.
- Cabe en GPU de consumo: sí, con AD-IQ2_M (8.67 GB) o AD-IQ3_S (13.34 GB) en RTX 3060/4090, o con split de expertos FFN a CPU.
- Opciones de despliegue: llama.cpp (build b12600+), llama-server; requiere soporte de arquitectura Inkling 2 loop (PR #32694). Drafter DSpark requiere PR #32218.
- Latencia y throughput estimados: en A10 con AD-IQ4_XS, 44.1 tok/s en decode con contexto 32K; 19.2 tok/s con 185K tokens de entrada; prompt processing de 104.4 tok/s a 180K tokens.
- Flags recomendados: `--no-mmproj-offload -ngl 99 --no-op-offload -b 2048 -fa on -ctk q8_0 -ctv q8_0 -np 1 --fit off --cache-ram 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored (este) | 26.4B MoE (3.4B activos) | Hasta 185K | Apache-2.0 | GGUF, LoRA | Sin censura, multimodal |
| thinkingmachines/Inkling-2-Mini (base) | 26.4B MoE (3.4B activos) | Hasta 185K | Apache-2.0 | Safetensors, GGUF | Con filtros de contenido |
| AtomicChat/Inkling-2-Mini-GGUF | 26.4B MoE (3.4B activos) | Hasta 185K | Apache-2.0 | GGUF | Cuantizaciones del base sin adaptador uncensored |
| AtomicChat/Inkling-2-Mini-Base-GGUF | 26.4B MoE (3.4B activos) | no disponible | Apache-2.0 | GGUF | Completado crudo (raw completion) |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El adaptador "uncensored" elimina los filtros de rechazo, lo que puede producir contenido inapropiado, sesgado o dañino; no se recomienda su uso en producción orientada al público sin supervisión.
- La model card indica que el modelo falla dos "gates" de evaluación (no se detallan cuáles en la información disponible); revisar la sección de limitaciones del repositorio original.
- Riesgo de alucinación inherente a modelos de lenguaje; no hay datos específicos de mitigación.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Requiere llama.cpp b12600 o superior con soporte de arquitectura Inkling 2 loop; versiones anteriores no son compatibles.
- El drafter DSpark requiere una build específica de llama.cpp (PR #32218, commit e4b1cb5), lo que añade complejidad de despliegue.
- El repositorio ocupa 222.2 GB, lo que implica descargas muy grandes si se quieren todas las cuantizaciones.
- Licencia Apache-2.0 permite uso comercial, pero el contenido generado sin censura puede incumplir políticas de plataformas o normativas locales.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas específicas no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/OSMIA/Inkling-2-Mini-Uncensored-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio original (AtomicChat): https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF
- Inkling 2 Mini GGUF (original con censura): https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF
- Inkling 2 Mini Base GGUF: https://huggingface.co/AtomicChat/Inkling-2-Mini-Base-GGUF
- Guía de ejecución local: https://atomic.chat/blog/guides/how-to-run-inkling-2-mini-uncensored-locally
- API: https://aimlapi.com/inkling-2-mini-uncensored
- Discord: https://discord.gg/hKrYsatX9X
- llama.cpp PR #32694 (arquitectura Inkling 2 loop): https://github.com/ggml-org/llama.cpp/pull/32694
- llama.cpp PR #32695 (implementación antigua): https://github.com/ggml-org/llama.cpp/pull/32695
- llama.cpp PR #32218 (drafter DSpark): https://github.com/ggml-org/llama.cpp/pull/32218
- Commit de referencia DSpark: https://github.com/ggml-org/llama.cpp/commit/e4b1cb5318f1ac55d148be228c6347c6a94cc4c6
- Discusión con configuración RTX 3060: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/discussions/6#6b0b252a9e5243b50dd90142
- Drafter DSpark Q8_0: https://huggingface.co/AtomicChat/Inkling-2-Mini-Uncensored-GGUF/resolve/main/dspark-Inkling-2-Mini-Q8_0.gguf
