# Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix

## Resumen

Repositorio de pesos cuantizados de `google/medgemma-2-E4B-it`, la variante multimodal instruida de 4B parámetros de la colección MedGemma 2 de Google, adaptados por Xylolabs para aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tiles empaquetados y block floating point (`bfloat4_b` y `bfloat8_b`). No es un modelo nuevo, sino una conversión de formato y precisión pensada para ejecutarse con el stack `tt-metal`/`ttnn` y el runner propio `tensix-runner`, sin pasar por GPUs convencionales.

El modelo base es una variante de Gemma 4 extremadamente orientada a comprensión de texto médico e imagen clínica, con pipeline `any-to-any` (entrada y salida multimodal, incluyendo audio según los benchmarks de reconocimiento de voz publicados). La contribución de este repo es doble: por un lado, ofrece dos carpetas de cuantización con compensaciones distintas de calidad y tamaño (`bfp4-packed/` de 10,303 GB y `bfp8-packed/` de 11,954 GB empaquetados); por otro, publica métricas de rendimiento y energía sobre Blackhole p300c en configuraciones de 1, 2 y 4 chips, lo que lo convierte en una referencia útil para quien evalúe despliegues de IA médica en hardware no-GPU.

Su relevancia ahora es práctica: demuestra que un modelo médico multimodal de 4B puede servirse en NPUs Tensix con decodificación trazada y consumo energético medido (0,822 J/token en BFP4 con un chip), un dato poco habitual en repositorios de cuantización. El repo ocupa 44,3 GB en total y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4, sin modificaciones en la arquitectura base); incluye encoder de visión y módulo de audio |
| Parámetros totales | 4B (variante E4B del modelo base) |
| Parámetros activos | No aplica (no es MoE; la variante MoE de la familia es A4B, no este repo) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Block floating point: `bfloat4_b` (MLP del LM) y `bfloat8_b` (atención, PLE, visión y audio); resto en `bf16`. Dos carpetas: `bfp4-packed/` y `bfp8-packed/` |
| Idiomas soportados | No disponibles |
| Licencia | `health-ai-developer-foundations` (Health AI Developer Foundations Terms of Use, con restricciones de la sección 3.2 y Prohibited Use Policy) |
| Formato de pesos | Safetensors en tiles empaquetados para Tensix (`tt-metal`/`ttnn`), biblioteca `transformers` |
| Tamaño empaquetado | 10,303 GB (`bfp4-packed/`) y 11,954 GB (`bfp8-packed/`); repo completo 44,3 GB |
| Hardware objetivo | Tenstorrent Tensix: Wormhole y Blackhole (TT-QuietBox 2) |
| Modelo base | `google/medgemma-2-E4B-it` |

## Arquitectura y entrenamiento

El modelo subyacente es MedGemma 2 en su variante E4B instruida, construida sobre la arquitectura Gemma 4 sin cambios estructurales según la model card. Se trata de un modelo multimodal con encoder de visión calibrado y capacidad de audio; el pipeline declarado es `any-to-any`. La cuantización aplicada por Xylolabs es de tipo block floating point con dos niveles de precisión: en `bfp4-packed/` se comprime el MLP del modelo de lenguaje a `bfloat4_b` mientras atención, PLE (per-layer embeddings), visión y audio permanecen en `bfloat8_b`, y el resto en `bf16`; en `bfp8-packed/` todo el bloque LM, PLE, visión y audio van en `bfloat8_b` con el resto en `bf16`. El encoder de visión se describe como calibrado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La model card sí documenta una validación de fidelidad numérica frente a `transformers`: coincidencia greedy-32 de 32/32 en configuraciones de 1 y 2 chips, 31+1/32 en BFP8 con 4 chips, equivalencia eager/traced 32/32 en BFP4 con 4 chips y PCC por capa >= 0,999968. El stack utilizado es `tt-metal`/`ttnn` 0.83.0 con `tensix-runner` y `tensix-kernels` en versiones de diciembre de 2026; la entrada de imagen y texto requiere `tensix-runner` v0.2.0 o superior.

## Capacidades

- Generación de texto y respuesta a preguntas de dominio médico, con instrucciones en formato chat (variante `-it`).
- Comprensión de imagen clínica mediante el encoder de visión calibrado (entrada `--image` en el runner).
- Procesamiento de audio: la model card reporta tasas de error de palabra del 8,17 % (BFP8), 8,78 % (BFP4) y 8,17 % (BF16), lo que implica soporte de reconocimiento de voz.
- Razonamiento multimodal combinando texto, imagen y audio en un mismo pipeline `any-to-any`.
- Ejecución en aceleradores Tenstorrent Tensix (Wormhole y Blackhole) mediante tiles empaquetados y kernels propios.
- Decodificación trazada (traced decode) con coincidencia verificada frente a la implementación de referencia en `transformers`.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Triaje de imagen médica en entornos sin GPU: el modelo acepta imagen y texto y puede desplegarse en un TT-QuietBox 2 con 1 o 2 chips Blackhole, útil en hospitales o laboratorios que quieran evitar dependencias de CUDA y operar con hardware de bajo consumo (61,9 W medidos en BFP4 con un chip).
- Transcripción y análisis de notas de voz clínicas: el soporte de audio con WER del 8,17 % en BFP8 permite convertir dictados médicos y encadenar la respuesta textual en el mismo modelo, sin pipeline separado de ASR.
- Asistente de documentación clínica: la variante instruida puede generar resúmenes y borradores de informes a partir de texto e imagen, con la ventaja de que el modelo está entrenado específicamente en dominio sanitario.
- Evaluación de precisión frente a coste en borde: las dos carpetas permiten comparar `bfp4-packed/` (10,303 GB, KL 0,13159 en WikiText-2, Top-1 85,97 %) frente a `bfp8-packed/` (11,954 GB, KL 0,01657, Top-1 96,01 %) y elegir el punto de operación según tolerancia clínica y memoria disponible.
- Investigación en cuantización block floating point: el repo publica KL, Top-1 y PCC por capa, lo que lo convierte en banco de pruebas para estudiar el impacto de `bfloat4_b` en modelos multimédicos.
- Despliegue con restricción energética: los datos de energía por token (0,822 J/token en BFP4 a 1 chip, 1,258 J/token a 2 chips) permiten dimensionar instalaciones con presupuesto térmico o eléctrico limitado.
- Servicio de inferencia por lotes en NPU: el prefill pp512 alcanza 2.884,22 tok/s en BFP4 con un chip y 4.287,56 tok/s con dos, adecuado para procesar volúmenes de informes en modo batch.

## Benchmarks y rendimiento

Calidad de cuantización (WikiText-2 y conjunto held-out):

| Carpeta | Tamaño (GB, empaquetado) | WikiText-2 KL | Top-1 (%) | Held-out KL | Top-1 (%) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 10,303 | 0,13159 | 85,97 | 0,15811 | 84,78 |
| `bfp8-packed/` | 11,954 | 0,01657 | 96,01 | 0,01606 | 95,90 |

Reconocimiento de voz (WER): 8,17 % en BFP8, 8,78 % en BFP4 y 8,17 % en BF16.

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.884,22 | 60,98 | 59,75 | 75,34 | 61,9 | 0,822 |
| `bfp4-packed/` | 2 | 4.287,56 | 77,84 | 75,98 | 88,93 | 111,9 | 1,258 |
| `bfp4-packed/` | 4 | 3.912,37 | 76,20 | 74,17 | 88,77 | 190,2 | 2,143 |
| `bfp8-packed/` | 1 | 3.128,87 | 50,86 | 49,62 | 62,26 | 69,0 | 1,108 |
| `bfp8-packed/` | 2 | 3.075,75 | 67,44 | 63,97 | 76,17 | 111,4 | 1,462 |
| `bfp8-packed/` | 4 | 3.869,84 | 72,91 | 71,62 | 83,11 | 196,8 | 2,368 |

No se han publicado resultados de benchmarks de tareas médicas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica en sentido estricto; el modelo corre en NPUs Tensix con memoria propia. Tamaño empaquetado de 10,303 GB (BFP4) y 11,954 GB (BFP8) como referencia de huella de pesos.
- GPU recomendadas: no disponible; el repo está orientado exclusivamente a Tenstorrent Wormhole y Blackhole. No se documenta ejecución en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no disponible para este formato; los pesos están en tiles Tensix empaquetados, no en un formato estándar de GPU.
- Opciones de despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`, v0.2.0 o superior para imagen y texto), con `tensix-kernels` y `tt-metal`/`ttnn` 0.83.0. La biblioteca declarada es `transformers`, pero la ejecución documentada es mediante el runner de Xylolabs. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill pp512 entre 2.884 y 4.287 tok/s; decode tg128 entre 50,86 y 77,84 tok/s; decode con contexto 4096 entre 49,62 y 75,98 tok/s; sostenido entre 62,26 y 88,93 tok/s, según carpeta y número de chips.
- Consumo: entre 61,9 W (1 chip, BFP4) y 196,8 W (4 chips, BFP8); energía por token entre 0,822 y 2,368 J/token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (MedGemma 2 E4B it, Tensix) | 4B | No disponible | HAI-DEF Terms of Use | Tenstorrent Wormhole/Blackhole | Hugging Face, 0 descargas, 0 likes |
| `google/medgemma-2-E4B-it` (base) | 4B | No disponible | HAI-DEF Terms of Use | GPU/CPU genéricos | Hugging Face (modelo base) |
| MedGemma 2 A4B (MoE) | 26B totales, 4B activos | No disponible | HAI-DEF Terms of Use | GPU/CPU genéricos | Colección MedGemma 2 en Hugging Face |
| MedGemma 1.5 / MedGemma 1 | No disponible | No disponible | HAI-DEF Terms of Use | GPU/CPU genéricos | Model cards de versiones anteriores |

La comparación se limita a variantes de la propia familia MedGemma, ya que la información proporcionada no incluye modelos médicos multimodales de otros fabricantes. El diferencial de este repo frente al base es el formato Tensix y la cuantización block floating point, no la arquitectura ni el entrenamiento.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos están sujetos a los Health AI Developer Foundations Terms of Use, con restricciones de uso de la sección 3.2 y una Prohibited Use Policy aplicable a cualquiera que use o redistribuya los pesos. No es una licencia permisiva tipo Apache o MIT.
- Uso clínico: es un modelo de apoyo a desarrolladores, no un dispositivo médico; no se documenta validación regulatoria en la información disponible.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad clínica ni tasas de alucinación en la información proporcionada.
- Idiomas: no se especifican los idiomas soportados.
- Longitud de contexto: no disponible; los benchmarks de decode llegan a d4096, pero no se declara la ventana máxima.
- Precisión degradada en BFP4: la KL en WikiText-2 pasa de 0,01657 (BFP8) a 0,13159 (BFP4) y el Top-1 cae de 96,01 % a 85,97 %, con caída adicional en held-out (84,78 %). En aplicaciones sensibles conviene validar antes de elegir BFP4.
- Dependencia de hardware y software muy específicos: requiere Tenstorrent Wormhole o Blackhole, `tt-metal`/`ttnn` 0.83.0 y versiones concretas de `tensix-runner` y `tensix-kernels`; la entrada de imagen necesita `tensix-runner` v0.2.0 o superior.
- Escalado no lineal: pasar de 2 a 4 chips reduce el prefill en BFP4 (de 4.287,56 a 3.912,37 tok/s) y duplica la energía por token (de 1,258 a 2,143 J/token), por lo que más chips no implica mejor eficiencia.
- Proyecto comunitario: la model card indica que no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent.
- Repo sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia comunitaria de uso en producción.
- Modificaciones: los pesos fueron modificados por Jiyong Youn (hletrd) y Xylolabs Inc., según el aviso NOTICE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Documentación de Gemma: https://gemma.ai/models/
