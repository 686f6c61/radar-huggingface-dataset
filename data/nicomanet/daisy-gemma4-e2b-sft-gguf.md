# nicomanet/daisy-gemma4-e2b-sft-gguf

## Resumen

Daisy Gemma 4 E2B SFT GGUF es un ajuste fino por supervisión (SFT) del modelo base google/gemma-4-E2B-it, publicado por el usuario nicomanet y distribuido en formato GGUF para inferencia local con llama.cpp y Ollama. El repositorio contiene los mismos ficheros que mxwashington/daisy-gemma4-e2b-sft-gguf y se presenta explícitamente como un artefacto de investigación (research-artifact), no como una recomendación de despliegue.

La model card es inusualmente honesta: el propio autor documenta que el modelo base sin ajustar (Stock) superó a este fine-tune en los casos emparejados observados, con una media Sol de 57,74 para Stock frente a 53,29 para el modelo ajustado, una diferencia de −3,83 puntos en 23 pares emparejados, cuatro flags de continuidad adicionales y más bucles (loops) en el brazo ajustado. El propósito declarado del artefacto es estudiar regresiones de SFT, no servir como baseline de producción.

El modelo tiene 4.628.569.635 parámetros en los metadatos del Hub, un tamaño de repositorio de 8,4 GB, licencia Apache 2.0 y está etiquetado para roleplay, conversación y generación de texto. Los GGUF exportados son solo de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base google/gemma-4-E2B-it; arquitectura no detallada en la información proporcionada) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens (verificado en los smoke tests con contexto de 8.192) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (GGUF); BF16 como referencia de evaluación |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors no incluidos en el repo) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna del modelo base google/gemma-4-E2B-it ni la composición del dataset de entrenamiento. El modelo es un ajuste fino supervisado (SFT) del checkpoint base, con pesos convertidos a GGUF mediante ggml-org/llama.cpp en el commit 88405c1afe4557e6e90e078650d94d61a3a568aa (runtime oficial b13171 y conversor correspondiente). El checkpoint aprobado tiene SHA-256 5dec56c705f8d5cdde54a8ad22f260085e75914de4516f7c239e62997c259b58.

Los ficheros GGUF incluidos son solo de texto. Cada GGUF fue probado en una GPU L4 con contexto de 8.192 y un límite de 1.024 tokens generados; los ocho turnos de respuesta comprobados por GGUF fueron dos diálogos cortos de dos turnos bajo cada sampler, terminando con el ID EOT nativo 106 sin detección de fugas de pensamiento, protocolo o `unused49`. Las matrices de importancia (imatrix) se ajustaron solo con texto de entrenamiento y no usaron el pack de desarrollo bloqueado. No se incluye dataset, traza ni matriz en el repositorio.

## Capacidades

- Generación de texto conversacional orientada a roleplay, según las etiquetas del repositorio.
- Soporte de modo thinking desactivable mediante `--reasoning off` y `--chat-template-kwargs '{"enable_thinking":false}'` en llama.cpp; la model card menciona etiquetas think y su ausencia en los smoke tests.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidad multilingüe: no disponible (idiomas no declarados).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible; la model card advierte que no se establece comportamiento fiable de largo horizonte.
- Visión y audio: no disponibles; los GGUF exportados son solo de texto.

## Casos de uso

- Estudio de regresiones de SFT: el caso de uso principal declarado por el autor es analizar por qué el fine-tune rinde peor que el modelo base en los casos emparejados (media Sol 53,29 frente a 57,74), incluyendo el aumento de bucles y flags de continuidad. Adecuado porque el repositorio incluye el scoreboard completo de seis brazos con métricas mecánicas y de calidad.
- Evaluación comparativa de cuantizaciones: los ficheros Q4_K_M (3.416.114.432 bytes) y Q8_0 (4.947.408.960 bytes) permiten medir el impacto de la cuantización en perplejidad (Q4_K_M: BF16 PPL 41,3527 frente a Quant PPL 40,3995, −2,31 % relativo) sobre una porción de validación privada.
- Inferencia local en CPU o GPU de gama media: al ser GGUF con Q4_K_M de ~3,4 GB, puede ejecutarse con llama.cpp b13171 o Ollama 0.40.22 en entornos sin CUDA usando `-ngl 99` opcional; los smoke tests se validaron en una L4 con 8.192 de contexto.
- Investigación de plantillas de chat y modo thinking: el repositorio documenta parámetros de muestreo de paridad de evaluación (temperatura 0,7, top-p 0,9, min-p 0,05, top-k desactivado) y alternativos (temperatura 1,0, top-p 0,95, top-k 64, min-p 0,0), útiles para reproducir experimentos.
- Análisis de fugas de protocolo: los smoke tests verifican terminación con EOT nativo 106 y ausencia de fugas de pensamiento o protocolo, lo que sirve como caso de prueba para validar conversores GGUF.
- Reproducción de artefactos: el repositorio incluye SHA256SUMS con pesos exactos y hashes, adecuado para auditorías de reproducibilidad en investigación.

## Benchmarks y rendimiento

La model card incluye un scoreboard de evaluación de seis brazos (eval_v2, pesos BF16 upstream, no GGUF). Cada par mecánico es Adaptive / Fixed; los recuentos son sobre 24 intercambios por modo.

| Brazo | Bytes BF16 | Hard complete A/F | Bucles 4-gram A/F | Agencia mecánica A/F | Palabras medianas A/F | Sol medio (válidos) | Δ calidad emparejada | Sol agencia | Sol continuidad |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 270M Stock | 536.223.056 | 20/24 / 22/24 | 5 / 6 | 1 / 1 | 12,5 / 10,5 | 31,10 | referencia | 1/20 (5,0 %) | 12/20 (60,0 %) |
| 270M Daisy E3 | 536.223.056 | 23/24 / 24/24 | 3 / 3 | 9 / 13 | 36 / 39,0 | 41,18 | +9,58 (19 pares) | 9/22 (40,9 %) | 19/22 (86,4 %) |
| E2B Stock | 10.246.621.918 | 24/24 / 24/24 | 0 / 0 | 3 / 3 | 27,0 / 28,0 | 57,74 | referencia | 2/23 (8,7 %) | 13/23 (56,5 %) |
| Daisy-E2B | 10.208.852.910 | 24/24 / 24/24 | 2 / 2 | 5 / 6 | 26,5 / 26,0 | 53,29 | −3,83 (23 pares) | 2/24 (8,3 %) | 18/24 (75,0 %) |
| E4B Stock | 15.992.595.884 | 24/24 / 24/24 | 0 / 0 | 6 / 13 | 42,0 / 43,0 | 67,22 | referencia | 3/23 (13,0 %) | 11/23 (47,8 %) |
| Daisy-E4B | 15.882.477.500 | 24/24 / 24/24 | 6 / 3 | 10 / 8 | 35,0 / 35,5 | 58,21 | −8,70 (23 pares) | 3/24 (12,5 %) | 19/24 (79,2 %) |

Métricas de cuantización (perplejidad relativa al BF16 GGUF de cada tier en la misma porción de validación privada, cuatro fragmentos de 256 tokens):

| GGUF | Bytes exactos | BF16 PPL | Quant PPL | Δ PPL / relativo | Smoke verificado |
|---|---:|---:|---:|---:|---|
| daisy-gemma4-e2b-sft-Q4_K_M.gguf | 3.416.114.432 | 41,3527 | 40,3995 | −0,9532 / −2,31 % | 8/8 EOT nativo |
| daisy-gemma4-e2b-sft-Q8_0.gguf | 4.947.408.960 | no medido por separado | no medido por separado | no medido por separado | 2/2 llama-cli limpio |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ocupa 3.416.114.432 bytes (~3,4 GB) en disco; Q8_0 ocupa 4.947.408.960 bytes (~4,9 GB). La memoria real de ejecución no está caracterizada en la model card.
- GPU recomendadas: los smoke tests se ejecutaron en una NVIDIA L4 con contexto de 8.192 y límite de 1.024 tokens generados. No se documentan otras GPU.
- Cabe en GPU de consumo: sí, por tamaño de fichero Q4_K_M (~3,4 GB) es compatible con GPU de consumo de 8 GB o más, aunque el autor no lo verifica ni caracteriza memoria ni velocidad.
- Opciones de despliegue: llama.cpp b13171 o posterior compatible (`llama-server`, `llama-cli`), Ollama 0.40.22 (`ollama create` con Modelfile, `ollama run`). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card indica explícitamente que memoria y throughput no están caracterizados, y que no se establece velocidad ni uso de memoria en dispositivos móviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Sol medio (válidos) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Daisy-E2B (este modelo) | 4.628.569.635 (metadatos Hub) | 8.192 | 53,29 | apache-2.0 | GGUF en HF |
| google/gemma-4-E2B-it (Stock) | 10.246.621.918 bytes BF16 | 8.192 (evaluado) | 57,74 | no disponible en la información | modelo base en HF |
| Daisy-E4B | 15.882.477.500 bytes BF16 | no disponible | 58,21 | no disponible en la información | artefacto relacionado |
| 270M Daisy E3 | 536.223.056 bytes BF16 | no disponible | 41,18 | no disponible en la información | artefacto relacionado |

El modelo base Stock supera a este fine-tune en calidad Sol media (57,74 frente a 53,29) y en agencia Sol (8,7 % frente a 8,3 %), aunque el fine-tune muestra mejor continuidad Sol (75,0 % frente a 56,5 %). El autor recomienda Stock como baseline real para teléfono/edge.

## Limitaciones y advertencias

- Regresión documentada: el modelo base sin ajustar supera a este fine-tune en los casos emparejados (−3,83 puntos Sol, cuatro flags de continuidad más y más bucles en el brazo ajustado). No es una recomendación de despliegue.
- El par faltante implica que la dirección del pack completo conjunto no está garantizada.
- Riesgo de bucles: el brazo ajustado mostró más bucles 4-gram (2/2 en Adaptive/Fixed frente a 0/0 en Stock E2B).
- Alucinación: no se han publicado métricas específicas de alucinación; la model card advierte que los smoke tests no son garantías sobre prompts arbitrarios.
- Contexto e idioma: contexto verificado de 8.192 tokens; idiomas soportados no disponibles.
- Licencia: Apache 2.0, sin restricciones comerciales declaradas en la información proporcionada, pero el artefacto se declara de investigación.
- Los resultados de texto reportados se midieron sobre los pesos BF16 originales; los GGUF cuantizados no se han reevaluado por separado.
- No se establece comportamiento fiable de largo horizonte ni velocidad o memoria en dispositivos móviles.
- La perplejidad reportada es un diagnóstico direccional pequeño (cuatro fragmentos de 256 tokens), no una puntuación de RP retenida.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/daisy-gemma4-e2b-sft-gguf
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio de ficheros idénticos: mxwashington/daisy-gemma4-e2b-sft-gguf (referenciado en la model card, sin URL completa en la información proporcionada)
- Conversor y runtime: ggml-org/llama.cpp, commit 88405c1afe4557e6e90e078650d94d61a3a568aa (b13171)
