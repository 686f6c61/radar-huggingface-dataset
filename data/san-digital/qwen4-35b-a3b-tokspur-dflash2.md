# san-digital/Qwen4-35B-A3B-tokspur-DFlash2

## Resumen

DFlash2 para Qwen4-35B-A3B es un modelo borrador (*drafter*) de decodificacion especulativa publicado por san-digital, disenado para acelerar la inferencia del modelo base Qwen4-35B-A3B (arquitectura MoE de ~35B parametros totales y ~3B activos, segun la nomenclatura del identificador). El repositorio distribuye dos artefactos: un checkpoint BF16 (`model.safetensors` + `config.json`, 790 MB) para el runtime tokspur y una version cuantizada Q8_0 en GGUF (431 MB) para llama.cpp.

El modelo propone hasta 7 tokens que el modelo objetivo verifica de forma conjunta en GPU, logrando en pruebas del autor 194,26 tokens/s (media de 195,42 tokens/s en 5 ejecuciones) sobre un Mac M5 Max de 128 GB con tokspur 0.11.0, y una aceleracion de 8,1x frente a la generacion sin DFlash2 (343,93 frente a 42,59 tokens/s). Su relevancia radica en que permite ejecutar localmente flujos de codigo y agentes (Claude Code, Codex, autocompletado en editores) en Apple Silicon sin coste por token.

Es un componente auxiliar, no un modelo de proposito general: requiere emparejarse con los pesos Q4_K de Qwen4-35B-A3B (Apache 2.0) y con runtimes que soporten el tipo de borrador `draft-dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificacion especulativa (DFlash2) sobre un transformer MoE objetivo Qwen4-35B-A3B |
| Parametros totales | 395.158.784 (metadatos del Hub, ~395M) |
| Parametros activos | No disponible (el drafter no es MoE; el modelo objetivo Qwen4-35B-A3B opera con ~3B activos segun su nomenclatura) |
| Longitud de contexto | 65.536 tokens en la configuracion de ejemplo de llama.cpp; tokspur cita contexto de proyecto cacheado de hasta 1M tokens |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF); el modelo objetivo se usa en Q4_K |
| Idiomas soportados | Ingles (etiqueta `language: en`); variante `japanese` adicional en una rama del repositorio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

DFlash2 es un borrador especulativo que propone hasta 7 tokens por paso, verificados simultaneamente por el modelo objetivo Qwen4-35B-A3B en GPU. El repositorio incluye un vocabulario de borrador de 98K tokens para el preset de velocidad y cobertura completa de 248.320 tokens para todos los idiomas. Se soporta mediante el tipo de borrador `draft-dflash2` en llama.cpp (revision 8e86d543) y en tokspur 0.11.0 o superior.

El entrenamiento parte del checkpoint original de RadixArk, adaptado por Chris0105 para *Surgical Loop*. Sobre ese checkpoint, el autor ejecuto un piloto de 256 pasos seguido de 1.536 pasos de entrenamiento usando los pesos Q4_K de tokspur como profesor (*teacher*). Se anadieron 576 conversaciones que cubren codigo, matematicas, llamadas a herramientas, datos estructurados e instrucciones multilingues, manteniendo fuera del entrenamiento los 11 prompts de evaluacion y la peticion Rust cacheada. Los prompts incluyen preguntas adaptadas de MBPP (Austin et al., CC BY 4.0) y GSM8K (Cobbe et al.).

## Capacidades

- Aceleracion de decodificacion especulativa: propone hasta 7 tokens por paso verificados por el modelo objetivo.
- Compatibilidad con llama.cpp mediante el tipo de borrador `draft-dflash2` y con tokspur 0.11.0+.
- Soporte de vocabulario de borrador reducido (98K) para maximizar velocidad en codigo e ingles, y vocabulario completo (248.320 tokens) para cobertura multilingue.
- Variante japonesa en rama separada (`japanese`), con un 6,4% a 8,0% mas de tokens por segundo en pruebas contrabalanceadas del autor.
- Integracion con flujos de agentes: tokspur expone `/v1/chat/completions`, `/v1/responses` y `/v1/messages` (Anthropic) y soporta `--agents 8` con contexto de proyecto compartido en cache.
- Soporte de revision de contratos con `tokspur review --evidence-ledger --verify-claims` (citas textuales de clausulas y prioridades ordenadas).
- No es un modelo de generacion autonoma: no genera texto por si solo sin el modelo objetivo.

## Casos de uso

- Autocompletado de codigo en editor: el borrador acelera la generacion de completados cortos; el autor reporta ediciones repetidas de 21 tokens completadas en 38,5 ms con prompt cacheado en GPU.
- Agentes de codigo locales (Claude Code, Codex): tokspur sirve APIs compatibles con OpenAI y Anthropic y permite 8 agentes en paralelo compartiendo contexto cacheado de hasta 1M tokens.
- Revision de contratos confidenciales: ejecucion local sin coste por token, con verificacion de afirmaciones y citas textuales de clausulas mediante `tokspur review`.
- Generacion de codigo Rust de alta velocidad: con un prompt Rust de 2.059 tokens cacheado, el primer payload llega en 38 ms y 256 tokens se generan en 0,71 s (362,7 tokens/s de throughput HTTP completo).
- Evaluacion de tareas de razonamiento y matematicas: el entrenamiento incluye GSM8K y MBPP, por lo que el borrador mantiene la fidelidad en prompts de codigo y matematicas (coincidencia de los 484 tokens de referencia en todas las configuraciones probadas).
- Despliegue en Apple Silicon sin GPU dedicada: funciona en Macs con al menos 32 GB de memoria unificada (M1 a M4 con Metal 3.2; M5 con Metal 4 NAX en macOS 27+).
- Flujos multilingues con la variante japonesa: revisiones legales y respuestas en japones con mayor throughput que la rama `main`.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput Anubis (mejor ejecucion) | 194,26 tokens/s | M5 Max 128 GB, tokspur 0.11.0, vocabulario 98K, 14 dic 2026 |
| Throughput Anubis (media 5 ejecuciones) | 195,42 tokens/s | Incluye tokens de razonamiento |
| Aceleracion frente a sin DFlash2 | 8,1x (343,93 vs 42,59 tokens/s) | 11 trazas de referencia, M5 Max de 40 nucleos |
| Throughput en 6 prompts puntuados | 405 tokens/s | Vocabulario 98K |
| Throughput con vocabulario completo | 392,42 tokens/s | Vocabulario de 248.320 tokens |
| Primer payload con prompt Rust cacheado | 38 ms | Prompt de 2.059 tokens en GPU |
| 256 tokens Rust con prompt cacheado | 0,71 s (362,7 tokens/s HTTP) | M5 Max 128 GB |
| Primer payload con prompt Rust nuevo | 2,10 s | M5 Max 128 GB |
| Fidelidad | 484/484 tokens de referencia coincidentes | Todas las configuraciones probadas, incluido M1 Max 64 GB |
| Variante japonesa | +6,4% a +8,0% tokens/s | Pruebas contrabalanceadas frente a `main` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para el borrador en la informacion disponible; las metricas anteriores miden velocidad y fidelidad de decodificacion especulativa.

## Requisitos de hardware

- Drafter BF16: 790 MB (safetensors + config); drafter Q8_0: 431 MB (GGUF).
- Modelo objetivo Qwen4-35B-A3B en Q4_K: 3 shards; llama.cpp requiere 33,33 GB en total para modelo y drafter Q8_0.
- Memoria unificada minima para tokspur: 32 GB en Apple Silicon con macOS 26 o superior.
- GPUs recomendadas: Apple M1 a M4 con Metal 3.2; M5 con Metal 4 NAX en macOS 27+; M5 Max de 128 GB para maximos de throughput.
- No cabe en GPU de consumo con menos de ~33 GB de VRAM para el par completo modelo + drafter; el drafter por si solo (431 MB) es trivial en cualquier GPU.
- Opciones de despliegue: tokspur 0.11.0+ (servidor Rust con APIs OpenAI y Anthropic), llama.cpp (revision 8e86d543 o posterior con soporte `draft-dflash2`).
- Latencia y throughput: ver tabla de benchmarks (hasta 405 tokens/s en M5 Max; 194,26 tokens/s en la tarea Anubis).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DFlash2 (este) | Borrador especulativo | ~395M | 65.536 (config. ejemplo) | Apache 2.0 | Hugging Face, tokspur, llama.cpp |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador especulativo | No disponible | No disponible | No disponible | Hugging Face |
| Chris0105/Qwen4-35B-A3B-Loop-DFlash2 | Borrador especulativo (Surgical Loop) | No disponible | No disponible | No disponible | Hugging Face |
| Qwen4-35B-A3B (ggml-org) | Modelo objetivo MoE | ~35B totales / ~3B activos | Hasta 1M en tokspur (cache compartida) | Apache 2.0 | Hugging Face (GGUF Q4_K) |

No se dispone de datos de rendimiento de los borradores RadixArk y Chris0105 en la informacion proporcionada; este DFlash2 se entrena sobre ellos y reporta mejoras medibles en tokspur.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Qwen4-35B-A3B y un runtime con soporte `draft-dflash2`, no genera texto.
- Requiere versiones concretas de software: tokspur 0.11.0+ o llama.cpp con la revision 8e86d543 o posterior; versiones anteriores no reconocen el tipo de borrador.
- Idiomas: la etiqueta oficial es solo ingles; el japones requiere la rama `japanese` y el resto de idiomas depende del vocabulario completo de 248.320 tokens.
- El preset de velocidad (98K) reduce cobertura linguistica a cambio de rendimiento; para cobertura completa hay que usar `--drafter dflash2` sin `--speed-preset`.
- Las cifras de rendimiento provienen del autor y de pruebas en Apple Silicon; el throughput en otras plataformas (CUDA, ROCm) no esta documentado.
- La fidelidad se verifico en 484 tokens de referencia; no hay garantia de comportamiento identico en dominios fuera de los prompts de entrenamiento (codigo, matematicas, tool calls, datos estructurados, multilingue).
- Riesgo de alucinacion: el borrador no introduce contenido propio, pero la calidad final depende del modelo objetivo; los errores de verificacion especulativa pueden degradar la salida si el runtime no valida correctamente.
- Licencia Apache 2.0 permisiva para uso comercial, pero el modelo base y los pesos objetivo tienen sus propias condiciones que deben respetarse.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Rama japonesa: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/tree/japanese
- Checksums: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/SHA256SUMS
- Modelo base (Chris0105): https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2/tree/523cc924254c86bb46b2121e6866880edf221029
- Checkpoint original (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Pesos objetivo Qwen4-35B-A3B GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- tokspur (instalacion): https://tokspur.com/get-started/
- Resultados de benchmarks: https://tokspur.com/results/
- Resultados Anubis: https://tokspur.com/results/#anubis
- Leaderboard Anubis: https://devpadapp.com/leaderboard.html#q=qwen4-35b-a3b
- Commit de llama.cpp con soporte: https://github.com/ggml-org/llama.cpp/commit/8e86d543c8aa4eec47596480d769102894ec3e05
