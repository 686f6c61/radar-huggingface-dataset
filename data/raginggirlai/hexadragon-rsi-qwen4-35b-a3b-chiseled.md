# RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled

## Resumen

HexaDragon RSI C01 es una cuantización GGUF del modelo Qwen4-35B-A3B Chiseled, publicada por RagingGirlAI dentro de la serie HexaDragon. Se trata de una variante optimizada para inferencia en dispositivo (on-device) sobre hardware ARM64 con NPU Snapdragon, con un esquema de cuantización mixto que combina matrices Q8_0 por defecto, expertos gate/up en Q4_K, expertos down en Q4_K, un n-gram IQ4_NL externo, un sidecar MTP externo y un proyector de visión en Q8_0. El modelo base es un MoE de 35B de parámetros totales y 3B activos, con capacidad image-text-to-text.

La relevancia de esta ficha radica en que documenta una release de cuantización con mediciones reproducibles de rendimiento (prefill y generación) en contextos de 1K a 32K tokens sobre un Lenovo IdeaCentre Mini 01Q8X10 con 32 GB de RAM, además de una comparativa directa frente a los campeones anteriores de la misma serie. El autor declara explícitamente que la confirmación pareada posterior fue inconclusa por un OOM global y que la release se autorizó como excepción manual, sin afirmar un pase de confirmación pareada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, con MTP (multi-token prediction) externo |
| Parametros totales | 35B (20.480.458.752 parámetros de pesos según metadatos del Hub) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | Hasta 32K tokens medidos en la evidencia publicada |
| Tipos de cuantizacion | Q8_0 (matrices por defecto y proyector de visión), Q4_K (expertos gate/up y down), IQ4_NL (n-gram externo), MTP externo |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | WarCollarIndustries/Qwen4-35B-A3B-Chiseled |
| Pipeline | image-text-to-text |
| Tamano del repo | 36.4 GB |
| SHA-256 principal | 932f7e3ef9650c2d50a3afb36daaf91070ebc6d235a78a0b677fc61857a76c67 |

## Arquitectura y entrenamiento

El modelo es un MoE de 35B parámetros totales con 3B activos por token, derivado de Qwen4-35B-A3B Chiseled. La cuantización C01 aplica un esquema mixto: matrices Q8_0 por defecto, 80 tensores de expertos gate/up en Q4_K y 40 tensores de expertos down en Q4_K, además de un n-gram IQ4_NL externo, un sidecar MTP externo y un proyector de visión separado en Q8_0. Esta configuración busca reducir el uso de memoria y el ancho de banda de pesos manteniendo la calidad de las matrices más sensibles en Q8_0.

El autor indica que el modelo fue construido en un host Apex RTX 5090 y medido en un Lenovo IdeaCentre Mini 01Q8X10 de 32 GB con un motor Rust Oryon/NPU fijado. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La innovación técnica destacable es el uso de MTP externo (multi-token prediction) y n-gram IQ4_NL para acelerar la decodificación en hardware ARM64 con NPU Snapdragon.

## Capacidades

- Generación de texto y razonamiento en inglés y chino.
- Capacidad image-text-to-text mediante proyector de visión Q8_0 separado.
- Generación de código: la evidencia incluye la generación de una escena medieval en Three.js con geometría voxel, ejecutada con Pi 1.10.0 y modo de pensamiento `xhigh`.
- Soporte de decodificación especulativa mediante MTP externo.
- Inferencia on-device en ARM64 con NPU Snapdragon.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes multi-paso más allá del uso de Pi con sesión aislada.
- No se documenta modo de pensamiento formalizado con etiquetas think; la evidencia menciona `xhigh` thinking en Pi, pero no se describe el mecanismo.

## Casos de uso

- Generación de código front-end en dispositivos locales: el modelo puede producir escenas Three.js completas y renderizables, como demuestra la generación del castillo voxel con 76.779 tokens de salida y una puntuación visual de 8/10, lo que lo hace adecuado para prototipado interactivo sin conexión.
- Asistentes on-device en hardware ARM64: con 24-26 GB de RAM compuesta y 0 MiB de swap en contextos sintéticos de hasta 32K, puede ejecutarse en mini-PC con 32 GB y NPU Snapdragon para asistentes locales con contexto largo.
- Procesamiento de documentos largos con visión: al soportar image-text-to-text y contextos de hasta 32K, puede usarse para extracción de información de documentos escaneados y resúmenes multi-página en inglés y chino.
- Generación de código en pipelines de CI/CD locales: su rendimiento de prefill de 744 tok/s a 1K y 409 tok/s a 32K permite integrarlo en flujos de revisión de código o generación de tests en máquinas de desarrollo sin GPU dedicada.
- Chat multi-turno con contexto extenso: la ventana de 32K y la estabilidad de generación (36,4-37,8 tok/s entre 1K y 32K) lo hacen apto para conversaciones largas con historial extenso.
- Inferencia privada en entornos sin nube: al ejecutarse con un motor Rust local y NPU, es adecuado para escenarios con requisitos de privacidad donde no se permite enviar datos a servicios externos.
- Evaluación de cuantizaciones en investigación: la ficha y la evidencia publicada (JSON de resultados sintéticos, castle-results.json, promotion-boundary.json) permiten reproducir comparativas entre esquemas Q4_K/Q8_0 y Q4_K/Q4_K.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La evidencia publicada incluye mediciones de rendimiento y calidad de cuantización:

| Modelo | Prompt tokens | Runs | Prefill tok/s | Generation tok/s | RAM compuesta (GiB) | Swap (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Original HexaDragon Q4_K/Q8_0 | 1.024 | 8 | 758 | 37,0 | 24,10 | — |
| C01 Q4_K/Q4_K | 1.024 | 8 | 744,0 | 37,8 | 24,02 | 0 |
| Original HexaDragon Q4_K/Q8_0 | 4.096 | 7 | 754 | 35,0 | 24,20 | — |
| C01 Q4_K/Q4_K | 4.096 | 7 | 753,9 | 37,0 | 24,11 | 0 |
| Original HexaDragon Q4_K/Q8_0 | 8.192 | 4 | 676 | 34,9 | 25,40 | — |
| C01 Q4_K/Q4_K | 8.192 | 4 | 668,4 | 36,5 | 25,28 | 0 |
| Original HexaDragon Q4_K/Q8_0 | 16.384 | 4 | 604 | 33,6 | 25,50 | — |
| C01 Q4_K/Q4_K | 16.384 | 4 | 602,8 | 36,4 | 25,42 | 0 |
| Original HexaDragon Q4_K/Q8_0 | 32.768 | 1 PP / 3 TG | 411 | 33,6 | 26,20 | — |
| C01 Q4_K/Q4_K | 32.768 | 3 | 409,1 | 36,7 | 26,08 | 0 |

| Modelo | PPL | Mean NLL | PPL delta | Mean-NLL delta |
|---|---:|---:|---:|---:|
| C00 (campeón RSI anterior) | 1,3639117872 | 0,3103568852 | baseline | baseline |
| C01 Q4_K/Q4_K | no disponible en el extracto | no disponible en el extracto | no disponible | no disponible |

En la tarea de generación del castillo voxel, C01 obtuvo 35,69 tok/s efectivos frente a 27,16 tok/s del campeón original (+31,39 %), con 40 respuestas, 76.779 tokens de salida, 101.881 tokens de contexto final, 26,54 GiB de RAM compuesta pico y 411 MiB de swap muestreado.

## Requisitos de hardware

- VRAM/RAM estimada: 24,02-26,08 GiB de RAM compuesta en contextos de 1K a 32K según las mediciones del autor; el repo GGUF ocupa 36,4 GB.
- Hardware medido: Lenovo IdeaCentre Mini 01Q8X10 con 32 GB de RAM y NPU Snapdragon, motor Rust Oryon/NPU fijado.
- Host de construcción: Apex RTX 5090.
- No se documenta si cabe en GPU de consumo individuales; la evidencia se centra en inferencia on-device ARM64 con NPU.
- Opciones de despliegue: motor Rust Oryon/NPU con MTP externo y n-gram IQ4_NL externo; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Throughput medido: prefill de 409,1-753,9 tok/s y generación de 36,4-37,8 tok/s entre 1K y 32K tokens.
- Latencia: no disponible de forma explícita; el tiempo de pared de la tarea del castillo fue de 37 min 43 s para 76.779 tokens de salida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Generación tok/s (1K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon RSI C01 (este) | 35B totales / 3B activos | 32K medidos | 37,8 | Apache 2.0 | GGUF en Hugging Face |
| HexaDragon original Q4_K/Q8_0 | 35B totales / 3B activos | 32K medidos | 37,0 | Apache 2.0 | GGUF en Hugging Face |
| HexaDragon RSI C00 | 35B totales / 3B activos | 16K medidos | 35,6 | Apache 2.0 | GGUF en Hugging Face |
| Qwen4-35B-A3B Chiseled (base) | 35B totales / 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes de la misma familia HexaDragon y al modelo base; no se dispone de datos de modelos externos comparables en la información proporcionada.

## Limitaciones y advertencias

- La confirmación pareada posterior a la puerta de calidad congelada fue inconclusa por un OOM global antes de obtener métricas; la release se autorizó como excepción manual y no se afirma un pase de confirmación pareada.
- El monitor del castillo observó 411 MiB de swap de proceso en muestras de dos segundos, aunque el swap final fue de 0 MiB en todos los contextos sintéticos.
- La comparativa frente al campeón original y frente a C00 utiliza cifras publicadas previamente, no reruns pareados nuevos.
- Idiomas limitados a inglés y chino; no se documenta soporte de español.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso formalizados.
- No se dispone de benchmarks estándar de razonamiento, código o matemáticas.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de cuantización deben verificarse por separado.
- El pipeline declarado es image-text-to-text, pero no se detallan capacidades de visión más allá del proyector Q8_0.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/RagingGirlAI/hexadragon-rsi-qwen4-35b-a3b-chiseled
- Modelo base: https://huggingface.co/WarCollarIndustries/Qwen4-35B-A3B-Chiseled
- Campeón original HexaDragon: https://huggingface.co/RagingGirlAI/hexadragon-qwen4-35b-a3b-chiseled
- Render del castillo original: https://huggingface.co/RagingGirlAI/hexadragon-qwen4-35b-a3b-chiseled/resolve/main/assets/voxel-castle-render-small.gif
- Evidencia de frontera de promoción: evidence/promotion-boundary.json (en el repo)
- Evidencia de rendimiento del castillo: evidence/castle-results.json (en el repo)
- Revisión visual: evidence/castle-review.json (en el repo)
- Resultados sintéticos: evidence/synthetic-results.json (en el repo)
- Código del castillo generado: castle/README.md (en el repo)
