# WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-v3

## Resumen

Qwen3.8-27B-DSpine-b16-NInfer-v3 es un artefacto de decodificación especulativa (draft model) publicado por WaveCut, derivado del DSpine drafter de Tencent para el modelo Qwen3.8-27B. No es un modelo independiente: es un borrador que propone hasta 15 tokens por ronda y que el modelo principal Qwen3.8-27B verifica después, de modo que la respuesta final sigue siendo la del modelo grande. Su función es acelerar la inferencia del modelo de 27B reduciendo el número de pasos de decodificación necesarios.

El artefacto está empaquetado en el formato propietario `.ninfer` (v3) de NInfer y solo funciona con NInfer-all, el fork mantenido por el propio autor (iamwavecut/ninfer-all), que añadió soporte para drafters DSpine en el pull request #341. El NInfer original no puede leerlo. El archivo ocupa 2,434,027,008 bytes (2,27 GiB) y contiene un drafter de 2.025.912.064 parámetros que reutiliza el embedding de tokens y la cabeza de salida del modelo base.

La relevancia actual es práctica: permite acelerar la decodificación de un modelo de 27B en hardware de consumo (el autor reporta pruebas en una RTX 5090) sin alterar la distribución de salida del modelo verificado, a costa de depender de un ecosistema de inferencia concreto y no estándar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DSpine drafter: 5 capas Qwen3 con ventana deslizante de 8.192 tokens, causal dentro del bloque, con code bridge entre capas |
| Parámetros totales | 2.025.912.064 (drafter); comparte embedding y cabeza de salida con Qwen3.8-27B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 8.192 tokens en el drafter; el contexto efectivo lo determina el modelo verificado |
| Tipos de cuantización | Q8: proyecciones de capa y features en grupos de 32 con escalas FP16; code bridge y tablas en BF16. Existe receta `dspine_bf16` (todo BF16, 4.056.043.008 bytes) no publicada en este repo |
| Idiomas soportados | no disponible (heredados del modelo base Qwen3.8-27B) |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (NInfer v3), 2,27 GiB; incluye `SHA256SUMS` con el digest del archivo y del registro de conversión |

## Arquitectura y entrenamiento

DSpine (Zhang et al., "Draft in Parallel, Condition Through Depth: Adjacent Causal Injection for Speculative Decoding", arXiv 2609.36173) redacta un bloque de 16 posiciones en una sola pasada. Cinco capas Qwen3 con ventana deslizante de 8.192 tokens leen los estados ocultos del modelo verificado en las capas 1, 16, 31, 46 y 61. Tras cada capa, un code bridge (códigos de 1.024 dimensiones, rango 512) escribe en cada posición un mensaje procedente de la posición anterior, y un refinamiento serial sobre los 16 mejores candidatos de la cabeza encadena los borradores. El drafter no tiene embedding ni cabeza propios: toma prestados los del modelo base.

El artefacto es una conversión del checkpoint de Tencent `tencent/Qwen3.8-27B-DSpine-b16` en la revisión `5f54174d301dbca65d9aa4448dc47e56732d9a12`, mediante la receta `dspine_q8` del conversor de NInfer-all. El autor indica que la receta BF16 mantenía el mismo número de tokens aceptados por ronda pero decodificaba un 9,1 % y un 7,8 % más lento en respuestas de código y prosa (254,1 y 155,3 tok/s frente a 279,5 y 168,5 tok/s en la misma sesión en una RTX 5090), por lo que solo se publica la versión Q8. No se documentan datos de entrenamiento del drafter en la información disponible.

## Capacidades

- Decodificación especulativa: propone hasta 15 tokens por ronda que el modelo Qwen3.8-27B verifica, manteniendo la respuesta del modelo verificado.
- Borrador de bloques en paralelo: redacta 16 posiciones en una pasada con inyección causal entre posiciones adyacentes.
- Compatibilidad con artefactos NInfer de Qwen3.8-27B: `neroued/Qwen3.8-27B-NInfer` (groupwise-int oficial), `WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all` y fine-tunes del mismo tamaño y vocabulario (abliterated, HauhauCS, MXFP8-CRACK).
- No genera texto de forma autónoma: no es un modelo de chat, razonamiento, código ni visión por sí mismo.
- No soporta tool calling, agentes ni capacidades multilingües propias; todas ellas dependen del modelo verificado.

## Casos de uso

- Aceleración de inferencia de Qwen3.8-27B en producción: cargar el drafter junto al modelo con `--spec dspine --draft-model` en NInfer-all para reducir el número de pasos de decodificación manteniendo las respuestas del modelo grande.
- Servicio de chat de baja latencia en GPU de consumo: con una RTX 5090 el autor reporta 279,5 tok/s en respuestas de código y 168,5 tok/s en prosa, cifras adecuadas para interfaces conversacionales interactivas.
- Generación de código en pipelines internos: la ganancia de throughput en respuestas de código (279,5 tok/s) lo hace útil en tareas de autocompletado y generación de parches donde la latencia importa.
- Evaluación de decodificación especulativa: sirve como banco de pruebas para medir tasas de aceptación de DSpine frente a otros esquemas de borrado.
- Despliegue de fine-tunes de Qwen3.8-27B: puede cargarse junto a variantes del mismo tamaño y vocabulario, aunque la tasa de aceptación en fine-tunes no está medida por el autor.
- Investigación sobre drafters con inyección causal adyacente: reproduce el método de arXiv 2609.36173 en un entorno de inferencia real.
- Reducción de coste de GPU en servidores propios: al aumentar el throughput por GPU, disminuye el coste por token generado en despliegues self-hosted.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta mediciones de velocidad en una RTX 5090 con siete borradores: 279,5 tok/s en respuestas de código y 168,5 tok/s en prosa con la receta Q8, frente a 254,1 y 155,3 tok/s con BF16.

## Requisitos de hardware

- VRAM estimada para el drafter: 2,27 GiB en Q8 (4.056.043.008 bytes, unos 3,78 GiB, en BF16). Debe sumarse a la VRAM del modelo Qwen3.8-27B verificado.
- GPU recomendadas: el autor reporta pruebas en RTX 5090; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, el drafter por sí solo ocupa 2,27 GiB, pero el modelo verificado de 27B determina el requisito total.
- Opciones de despliegue: exclusivamente NInfer-all (fork `iamwavecut/ninfer-all`, build compatible 2026-12-17.4, imagen Docker `ghcr.io/iamwavecut/ninfer-all`). El NInfer original no lo soporta; no hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 279,5 tok/s en código y 168,5 tok/s en prosa en RTX 5090 con siete borradores (medición del autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-v3 | 2,03 B (drafter) | ventana de 8.192 tokens | 279,5 tok/s código / 168,5 tok/s prosa en RTX 5090 | apache-2.0 | solo NInfer-all |
| tencent/Qwen3.8-27B-DSpine-b16 | 2,03 B (drafter) | ventana de 8.192 tokens | no disponible | no disponible | checkpoint original de Tencent |
| neroued/Qwen3.8-27B-NInfer | modelo verificado de 27B | no disponible | no disponible | no disponible | NInfer |
| WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all | modelo verificado de 27B cuantizado IQ3_S | no disponible | no disponible | no disponible | NInfer-all |

No se dispone de datos de otros drafters comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo Qwen3.8-27B verificado y no produce respuestas por sí solo.
- Dependencia de NInfer-all: el NInfer original no lee drafters DSpine; sin el fork y su build compatible (2026-12-17.4) el artefacto es inutilizable.
- Restricción de compatibilidad: NInfer rechaza el drafter junto a modelos de distinta anchura oculta, vocabulario o número de capas.
- Tasa de aceptación no medida en fine-tunes: Tencent construyó el drafter para el modelo base; su comportamiento con variantes abliterated, HauhauCS o MXFP8-CRACK no está medido.
- Licencia: apache-2.0 para el artefacto, pero el uso comercial queda sujeto también a la licencia del modelo base y del checkpoint original de Tencent, no detallada aquí.
- Sesgos y alucinaciones: no documentados para el drafter; hereda los del modelo verificado, que no se describen en la información disponible.
- Idiomas: no disponibles en la ficha; dependen del modelo base.
- Mantenimiento: el autor solicita patrocinio para costear las GPU de NInfer-all, lo que introduce riesgo de continuidad del proyecto.
- Sin benchmarks publicados: no hay datos de calidad ni de tasa de aceptación más allá de las dos mediciones de velocidad del autor.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-27B-DSpine-b16-NInfer-v3
- Modelo base: https://huggingface.co/tencent/Qwen3.8-27B-DSpine-b16
- Artefacto verificado oficial: https://huggingface.co/neroued/Qwen3.8-27B-NInfer
- Artefacto verificado cuantizado: https://huggingface.co/WaveCut/Qwen3.8-27B-GSQ-RCO-IQ3_S-NInfer-all
- NInfer original: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Pull request de soporte DSpine: https://github.com/iamwavecut/ninfer-all/pull/341
- Paper DSpine: https://arxiv.org/abs/2609.36173
- Contacto del autor: https://selit.ski/#contact
