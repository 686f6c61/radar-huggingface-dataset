# Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix

## Resumen

MedGemma 2 26B MoE (A4B) es un modelo multimodal de Google, construido sobre la arquitectura Gemma 4 sin modificaciones estructurales, especializado en texto e imagen de ámbito sanitario. Emplea una arquitectura Mixture-of-Experts con 26.000 millones de parámetros totales y aproximadamente 4.000 millones activos por token, con una ventana de contexto de hasta 256.000 tokens. Está orientado a despliegues en servidores hospitalarios locales y nube privada.

Esta ficha corresponde a una exportación comunitaria de Xylolabs del checkpoint `google/medgemma-2-26B-A4B-it` a formato block-floating-point para aceleradores Tenstorrent Tensix (Blackhole), con dos carpetas de precisión (`bfp4-packed` y `bfp8-packed`) y pesos cuantizados del codificador de visión en `bfloat8_b`. Es relevante porque permite ejecutar un modelo médico multimodal de gran tamaño en hardware Tenstorrent de bajo consumo (55-174 W según configuración) en lugar de GPU convencionales, con métricas de calidad de cuantización publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 4), Mixture-of-Experts |
| Parametros totales | 26B |
| Parametros activos | ~4B por token |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | `bfloat4_b` (bfp4-packed), `bfloat8_b` (bfp8-packed), block-floating-point; router, head y normas en `bf16` |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations (HAI-DEF) Terms of Use |
| Formato de pesos | safetensors (repo de 44,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only basado en Gemma 4, configurado como Mixture-of-Experts con 26B parámetros totales y ~4B activos por token. Incluye un codificador de visión para entrada imagen-texto (`pipeline_tag: image-text-to-text`). La exportación de Xylolabs aplica cuantización block-floating-point: en `bfp4-packed` los expertos enrutados, la atención densa y el MLP compartido usan `bfloat4_b`, mientras que el router, la cabeza y las normas permanecen en `bf16`; la visión usa `bfloat8_b`. En `bfp8-packed` todos esos bloques usan `bfloat8_b`. Los pesos del codificador de visión están calibrados con un PCC medio de 0,998762.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

## Capacidades

- Comprensión de imagen y texto (`image-text-to-text`) orientada a contenido médico.
- Razonamiento multimodal y flujos clínicos de varios pasos, según la descripción de MedGemma 2.
- Ventana de contexto de hasta 256K tokens, apta para historiales clínicos extensos.
- Capacidades de instrucción conversacional (variante `-it`).
- No se confirma en la información disponible soporte de tool calling, function calling ni modo de pensamiento explícito.

## Casos de uso

- Asistencia clínica en servidor hospitalario local: desplegar el modelo en infraestructura on-premise con contexto de 256K para resumir historiales largos y responder consultas sobre estudios de imagen.
- Análisis de imagen médica asistido: usar el codificador de visión para describir hallazgos en radiografías o informes con imágenes, siempre con validación profesional.
- Despliegue en hardware Tenstorrent Blackhole de bajo consumo: ejecutar inferencia en TT-QuietBox 2 con 55-174 W según número de chips, útil donde no hay GPU dedicada.
- Investigación en cuantización block-floating-point: comparar `bfp4-packed` (17,9 GB) y `bfp8-packed` (30,2 GB) para evaluar el compromiso calidad/tamaño en tareas médicas.
- Educación médica y formación: generar explicaciones y resúmenes multilingües de material clínico (idiomas no confirmados en la ficha).
- Prototipado de asistentes de triaje: gestionar conversaciones multi-turno con contexto largo en entornos privados.

## Benchmarks y rendimiento

Métricas de calidad de cuantización (WikiText-2 y conjunto held-out):

| Carpeta | Precisión | Tamaño (GB) | WikiText-2 KL | Top-1 | Held-out KL | Top-1 |
|---|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | `bfloat4_b` + visión `bfloat8_b` | 17,926 | 0,25566 | 79,22% | 0,24526 | 81,72% |
| `bfp8-packed/` | `bfloat8_b` | 30,168 | 0,09816 | 88,05% | 0,08545 | 90,23% |

Rendimiento en Tenstorrent Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, decode simple, kernels trazados, `ttnn 0.83.0`; solo prompts de texto, la torre de visión aún no corre en dispositivo):

| Configuración | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| bfp4 | 1 | 2.491 | 83,82 | 76,93 | 55,4 | 0,642 |
| bfp4 | 2 (TP2) | 2.936 | 113,92 | 108,83 | 100,7 | 0,877 |
| bfp8 | 4 (TP4) | 912 | 45,82 | 44,55 | 173,5 | 3,798 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 17,9 GB en `bfp4-packed` y 30,2 GB en `bfp8-packed` (repositorio completo: 44,0 GB).
- Hardware objetivo: Tenstorrent Blackhole p300c (TT-QuietBox 2), con configuraciones de 1, 2 (TP2) y 4 chips (TP4).
- Consumo medido: 55,4 W (1 chip, bfp4), 100,7 W (2 chips, bfp4) y 173,5 W (4 chips, bfp8).
- No se indica compatibilidad con GPU consumer; el formato block-floating-point es específico de Tensix.
- Despliegue mediante `tensix-runner` (repositorio de Xylolabs); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Throughput: hasta 113,92 tok/s en generación (tg128 d0, 2 chips bfp4) y 2.936 tok/s en prefill pp512 (2 chips bfp4).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma 2 26B MoE (A4B) | 26B totales, ~4B activos | 256K | HAI-DEF | Google / Hugging Face |
| MedGemma 2 4B (E4B) | ~4B efectivos | 128K | HAI-DEF | Google / Hugging Face |
| MedGemma 1.5 | No disponible | No disponible | HAI-DEF | Google |

Rendimiento comparativo de benchmarks de tareas: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia HAI-DEF con términos de uso específicos; revisar restricciones de uso comercial y clínico antes de producción.
- La torre de visión no se ejecuta en dispositivo en las pruebas publicadas; solo se han validado prompts de texto.
- La cuantización `bfloat4_b` reduce la calidad (KL 0,256 frente a 0,098 en `bfloat8_b`; Top-1 79,22% frente a 88,05%).
- Riesgo de alucinación inherente a modelos generativos; en contexto médico requiere supervisión profesional.
- Idiomas soportados no confirmados en la información disponible.
- Proyecto comunitario independiente, sin afiliación con Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
