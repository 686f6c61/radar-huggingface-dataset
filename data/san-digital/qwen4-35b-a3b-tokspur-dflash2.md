# san-digital/Qwen4-35B-A3B-tokspur-DFlash2

## Resumen

Qwen4-35B-A3B-tokspur-DFlash2 es un modelo "drafter" (borrador) de decodificación especulativa para el modelo objetivo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts con 35.000 millones de parámetros totales y 3.000 millones activos. Lo publica el usuario san-digital dentro del ecosistema tokspur, y deriva de los checkpoints de RadixArk y Chris0105 (Qwen4-35B-A3B-Loop-DFlash2). No es un modelo generativo autónomo: su función es proponer hasta siete tokens por paso que el modelo objetivo verifica antes de emitir la respuesta, acelerando la inferencia sin alterar la salida greedy.

El interés práctico es el rendimiento en hardware de consumo y Apple Silicon: con el vocabulario de borrador completo alcanza 392,42 tokens/s en un MacBook Pro de 128 GB con M5 Max de 40 núcleos, frente a 43,30 tokens/s en modo directo sobre el mismo temporizador nativo. Con el vocabulario de borrador reducido a 98K llega a 405,21 tokens/s. El repositorio ocupa 2,9 GB e incluye pesos BF16 (790 MB junto con config.json) y una cuantización Q8_0 GGUF de 431 MB.

La relevancia actual está en que demuestra una vía de aceleración de inferencia específica para Qwen4-35B-A3B sobre Metal (macOS 26 o superior, y macOS 27 o superior para Metal 4 NAX en M5), integrable tanto en tokspur 0.8.0 como en llama.cpp con soporte DFlash2. La licencia es Apache 2.0 y el modelo solo declara inglés como idioma, aunque existe una variante japonesa en la rama `japanese`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter de decodificación especulativa (DFlash2) sobre modelo objetivo Qwen4-35B-A3B (MoE) |
| Parametros totales | 395.158.784 (pesos safetensors del drafter); el objetivo Qwen4-35B-A3B tiene 35B totales |
| Parametros activos | 3B en el modelo objetivo (A3B); no aplica al drafter |
| Longitud de contexto | 65.536 tokens en el ejemplo de llama-server (`-c 65536`); no se especifica máximo del objetivo |
| Tipos de cuantizacion | BF16 (safetensors) y Q8_0 (GGUF); el objetivo se usa en Q4_K |
| Idiomas soportados | en (inglés); variante japonesa en rama `japanese` |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) y GGUF (Q8_0) |

## Arquitectura y entrenamiento

El drafter propone hasta siete tokens por paso (`--spec-draft-n-max 7`) que el modelo objetivo verifica antes de devolver la respuesta, técnica de decodificación especulativa con vocabulario de borrador completo de 248.320 tokens. Se distribuye en dos formatos: BF16 para tokspur y Q8_0 GGUF para llama.cpp, ambos pensados para combinarse con los shards Q4_K públicos de ggml-org/Qwen4-35B-A3B-GGUF.

El entrenamiento partió del checkpoint de RadixArk, adaptado por Chris0105 para Surgical Loop. san-digital realizó un piloto de 256 pasos y después 1.536 pasos adicionales usando el objetivo Q4_K de tokspur como profesor. La segunda etapa añadió 576 conversaciones de código, matemáticas, tool calls, datos estructurados e instrucciones multilingües, con preguntas adaptadas de MBPP (CC BY 4.0) y GSM8K (MIT). Se reservaron los 11 prompts de evaluación y la petición Rust en caché. La variante japonesa se entrenó adicionalmente sobre japonés y rinde un 6-8 % más rápido que este checkpoint en japonés, con un 2,4 % más lento en replay de inglés.

## Capacidades

- Aceleración de decodificación especulativa de Qwen4-35B-A3B mediante propuesta de hasta siete tokens por paso.
- Verificación por el modelo objetivo: la salida greedy coincide con la del objetivo (484 tokens de referencia en las 11 trazas).
- Integración con tokspur 0.8.0 o superior en macOS 26 o superior (macOS 27 o superior para Metal 4 NAX en M5).
- Integración con llama.cpp con soporte Qwen4 DFlash2 (probado en revisión 8e86d543), servidor Metal.
- Caché de prefijo compartida (`--shared-prefix-cache`) y preset de velocidad (`--speed-preset`).
- Vocabulario de borrador completo (248.320 tokens) o reducido a 98K (`--dflash2-vocab-gather qwen4-98k`).
- Variante japonesa en rama `japanese` para generación en japonés.
- No es un modelo de chat ni de razonamiento autónomo: no soporta tool calling ni agentes por sí mismo; esas capacidades dependen del objetivo Qwen4.

## Casos de uso

- Servidor local de inferencia en Apple Silicon: desplegar Qwen4-35B-A3B con tokspur en un MacBook Pro de 128 GB y M5 Max para obtener ~392-405 tokens/s en lugar de ~43 tokens/s en modo directo, adecuado para asistentes interactivos de baja latencia.
- Generación de código en pipelines de CI/CD: con el preset de velocidad, una petición Rust de 2.059 tokens en caché devuelve 256 tokens en 0,74 s (344 tokens/s extremo a extremo), útil para revisiones automáticas o generación de parches.
- Autocompletado en editores: el primer payload llega en 74 ms con prompt en caché y 2,30 s con prompt nuevo, lo que permite completado en tiempo real en entornos de desarrollo.
- Atención al cliente automatizada: el objetivo admite contexto de 65.536 tokens, suficiente para conversaciones multi-turno largas con historial extenso.
- Procesamiento de datos estructurados y tool calls: el entrenamiento incluyó conversaciones de tool calls y datos estructurados, lo que mejora la aceptación del drafter en esos flujos.
- Evaluación de rendimiento de decodificación especulativa: usar los 11 prompts de referencia y las trazas para medir aceptación y velocidad en distintos ajustes de muestreo.
- Despliegue en llama.cpp sobre Metal: servidor local con `llama-server` y los tres shards Q4_K más el drafter Q8_0 (33,33 GB en total) para entornos sin tokspur.

## Benchmarks y rendimiento

| Escenario | Configuración | Resultado |
|---|---|---|
| MacBook Pro 128 GB, M5 Max 40 núcleos, seis prompts, vocabulario 98K | tokspur, dos pasadas | 405,21 y 404,73 tokens/s; coincidencia con los 484 tokens de referencia en 11 trazas |
| Misma prueba, 11 trazas completas | tokspur, vocabulario 98K | 343,93 tokens/s |
| Seis prompts, vocabulario completo | tokspur | 392,42 tokens/s |
| Misma prueba, modo directo | tokspur | 43,30 tokens/s |
| HTTP, preset de velocidad, prompt Rust de 2.059 tokens en caché | tokspur 0.8.0 | 256 tokens en 0,74 s (344,0 tokens/s extremo a extremo) |
| Primer payload con prompt en caché | tokspur 0.8.0 | 74 ms |
| Primer payload con prompt nuevo | tokspur 0.8.0 | 2,30 s |
| Variante japonesa en japonés | tokspur | 6-8 % más rápida que este checkpoint |
| Variante japonesa en replay de inglés | tokspur | 2,4 % más lenta |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible; las pruebas miden velocidad y coincidencia de salida greedy con el objetivo.

## Requisitos de hardware

- Drafter BF16: 790 MB junto con config.json; drafter Q8_0 GGUF: 431 MB.
- Conjunto completo en llama.cpp: tres shards Q4_K del objetivo más drafter Q8_0 = 33,33 GB.
- Probado en MacBook Pro de 128 GB con M5 Max de 40 núcleos; requiere macOS 26 o superior (macOS 27 o superior para Metal 4 NAX en M5).
- No se documenta compatibilidad con GPU NVIDIA ni CUDA en la información disponible.
- Despliegue mediante tokspur 0.8.0 o superior (`tokspur --model qwen4 serve --drafter dflash2 --shared-prefix-cache`) o llama.cpp con soporte DFlash2 (`llama-server` con `--spec-type draft-dflash2`).
- Throughput medido: 392-405 tokens/s en el hardware de referencia; latencia de primer token de 74 ms con caché y 2,30 s sin caché.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-tokspur-DFlash2 (este) | 395M (drafter); objetivo 35B/3B activos | 65.536 en ejemplo | 392-405 tokens/s en M5 Max 40 núcleos | Apache 2.0 | Hugging Face, 1.003 descargas |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint original) |
| Chris0105/Qwen4-35B-A3B-Loop-DFlash2 | no disponible | no disponible | no disponible | no disponible | Hugging Face (checkpoint adaptado) |
| Qwen4-35B-A3B (objetivo, sin drafter) | 35B totales / 3B activos | no disponible | 43,30 tokens/s en modo directo | no disponible | ggml-org/Qwen4-35B-A3B-GGUF (Q4_K) |

## Limitaciones y advertencias

- No es un modelo de propósito general: solo acelera Qwen4-35B-A3B; no genera respuestas por sí mismo ni soporta tool calling o agentes de forma autónoma.
- La aceptación del drafter varía según el prompt y los ajustes de muestreo; el rendimiento medido no es garantía para otras cargas.
- La precisión y los sesgos dependen del modelo objetivo, no de este drafter.
- Solo declara inglés; el rendimiento en otros idiomas no está garantizado salvo la variante japonesa de la rama `japanese`.
- Requiere versiones específicas de software: tokspur 0.8.0 o superior y macOS 26 o superior; en llama.cpp, una build con soporte DFlash2 (probada en revisión 8e86d543).
- No se documenta soporte para GPU NVIDIA/CUDA; las pruebas son exclusivamente en Apple Silicon con Metal.
- El repositorio ocupa 2,9 GB, aunque los pesos del drafter son pequeños; el objetivo Q4_K debe descargarse aparte.
- Los datos de entrenamiento incluyen MBPP (CC BY 4.0) y GSM8K (MIT), con atribución en el fichero NOTICE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Rama japonesa: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/tree/japanese
- Checksums: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/SHA256SUMS
- Atribución de datasets: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/NOTICE
- Licencia: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2/blob/main/LICENSE
- Checkpoint de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/162f0a55c9d0649a91eaf7d4514df15f6c5c95c8
- Checkpoint de Chris0105: https://huggingface.co/Chris0105/Qwen4-35B-A3B-Loop-DFlash2/tree/523cc924254c86bb46b2121e6866880edf221029
- Objetivo Q4_K: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- tokspur en GitHub: https://github.com/san-digital/tokspur
- Release 0.8.0: https://github.com/san-digital/tokspur/releases/tag/v0.8.0
- Instalación de tokspur: https://tokspur.com/get-started/
- Resultados de benchmarks: https://tokspur.com/results/
- Commit de llama.cpp probado: https://github.com/ggml-org/llama.cpp/commit/8e86d543c8aa4eec47596480d769102894ec3e05
- Colección Qwen4 de tokspur: https://huggingface.co/collections/san-digital/tokspur-qwen4-35b-a3b-6b16e9b4b67398ef17c9bb3f
- Flash-Next model: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Flash-Next drafter: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp/tree/4bb6404fdc6cacfda99d4ac4205087b89d32030c
- GSM8K: https://huggingface.co/datasets/openai/gsm8k/tree/740312add88f781978c0658806c59bc2815b9866
