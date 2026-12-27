# Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix

## Resumen
Medgemma-2-E4B-it-Tenstorrent-Tensix es una cuantización de `google/medgemma-2-E4B-it`, un modelo multimodal entrenado para texto médico e imágenes, publicada por Xylolabs para NPUs Tenstorrent de arquitectura Tensix (Wormhole y Blackhole). El modelo base es la variante E4B de MedGemma 2, construida sobre la arquitectura Gemma 4 sin modificaciones y ajustada por instrucciones para aplicaciones de salud; esta version redistribuye los pesos en tiles empaquetados con cuantización de bloque en coma flotante (`bfloat4_b` y `bfloat8_b`) más un codificador visual calibrado en `bfloat8_b`.

La relevancia del release es que lleva un modelo médico de 4B parámetros a hardware Tenstorrent, un acelerador alternativo a GPU que se está abriendo paso en inferencia de bajo consumo. La tarjeta publica rendimiento medido en TT-QuietBox 2 con chips Blackhole p300c: hasta 88,93 tok/s sostenidos en decodificación (BFP4, 2 chips) con 111,9 W de consumo, y hasta 4.287,56 tok/s de prefill. Es el único formato disponible para este modelo base en Tensix, con soporte de transformers y pipeline `any-to-any`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, sin modificaciones respecto al base) |
| Parametros totales | No disponible (variante E4B, 4B efectivos según el nombre) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (MLP del LM), `bfloat8_b` (atención, PLE, visión, audio), `bf16` (resto) en `bfp4-packed`; `bfloat8_b` + `bf16` en `bfp8-packed`; punto flotante en bloque (BFP) |
| Idiomas soportados | No disponible |
| Licencia | Health AI Developer Foundations Terms of Use (licencia `other`, `health-ai-developer-foundations`) |
| Formato de pesos | safetensors empaquetados en tiles (`bfp4-packed/`, `bfp8-packed/`) |
| Tamano del repo | 22,2 GB |
| Modelo base | `google/medgemma-2-E4B-it` |
| Tarea (pipeline) | `any-to-any` (multimodal) |
| Libreria | transformers |

## Arquitectura y entrenamiento
El modelo base es MedGemma 2 en su variante E4B: un modelo multimodal de Gemma 4 entrenado para comprensión de texto médico e imágenes y ajustado por instrucciones. Según la model card, MedGemma 2 no modifica la arquitectura base de Gemma 4 y busca pasar de la respuesta multimodal pasiva a modelos con capacidad de razonamiento, según el feedback de desarrolladores e investigación clínica. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La modificación de este repositorio es exclusivamente de cuantización: Xylolabs y hletrd empaquetan los pesos en tiles con formato de punto flotante en bloque (`bfloat4_b`, `bfloat8_b`) calibrados para las unidades Tensix, dejando el resto en `bf16`. La carpeta `bfp4-packed` usa BFP4 en las capas MLP del LM y BFP8 en atención, PLE, visión y audio; la carpeta `bfp8-packed` usa BFP8 en todas esas partes. La tarjeta reporta error de palabra de 8,17% (BFP8), 8,78% (BFP4) y 8,17% (BF16) en una evaluación de voz.

## Capacidades
- Generación de texto y comprensión de imágenes en un mismo pipeline `any-to-any`, orientado a contenido médico.
- Razonamiento clínico de tipo multi-paso, según la orientación de MedGemma 2 a modelos "capability of reasoning".
- Procesamiento de audio y voz: la tarjeta reporta una medición de WER del 8,17-8,78% en tarea de reconocimiento de habla.
- Codificador visual calibrado en `bfloat8_b`, por lo que el modelo conserva entrada de imagen.
- Ejecución native en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante `tensix-runner`; también es compatible con `transformers`.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Idiomas: no disponible.

## Casos de uso
- Clasificación y resumen de informes médicos en local en un nodo Tenstorrent: el modelo consume texto clínico y produce resúmenes o extracciones; el despliegue en NPU evita depender de GPU y reduce el consumo (medido a 61,9 W en 1 chip Blackhole).
- Preguntas y respuestas sobre imágenes médicas en entornos hospitalarios con privacidad de datos: al ejecutarse en hardware propio, las imágenes de pacientes no salen de la red local.
- Transcripción y razonamiento sobre voz en una única pasada: el WER medido de 8,17% con BFP8 hace viable la cadena audio → texto → análisis clínico en un solo modelo.
- Evaluación de modelos médicos en investigación: el modelo permite reproducir experimentos de MedGemma 2 en hardware Tensix y comparar la degradación de calidad entre BFP4 y BFP8 (KL de 0,13159 frente a 0,01657 en WikiText-2).
- Despliegue en hardware de bajo consumo como TT-QuietBox 2: los datos de 61,9 W y 0,822 J/token en BFP4 con 1 chip permiten estimar el coste energético por inferencia en entornos con restricciones de potencia.
- Generación de código o asistencia de desarrollo sobre el stack Tensix: la propia tarjeta propone un flujo con agente de programación para descargar el modelo y ejecutarlo en `tensix-runner`, lo que sirve como caso de automatización de despliegue.
- Pruebas de integración en pipelines `transformers`: aunque los pesos están empaquetados como tiles, la tag de librería `transformers` permite integrar el modelo en aplicaciones existentes.

## Benchmarks y rendimiento
La tarjeta publica métricas de fidelidad de cuantización (KL y top-1 en WikiText-2 y en un conjunto held-out) y de throughput en Tenstorrent Blackhole.

| Carpeta | Tamaño empaquetado (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) |
|---|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 10,303 | 0,13159 | 85,97 | 0,15811 | 84,78 |
| `bfp8-packed/` | 11,954 | 0,01657 | 96,01 | 0,01606 | 95,90 |

Rendimiento en TT-QuietBox 2 (Blackhole p300c):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.884,22 | 60,98 | 59,75 | 75,34 | 61,9 | 0,822 |
| `bfp4-packed/` | 2 | 4.287,56 | 77,84 | 75,98 | 88,93 | 111,9 | 1,258 |
| `bfp4-packed/` | 4 | 3.912,37 | 76,20 | 74,17 | 88,77 | 190,2 | 2,143 |
| `bfp8-packed/` | 1 | 3.128,87 | 50,86 | 49,62 | 62,26 | 69,0 | 1,108 |
| `bfp8-packed/` | 2 | 3.075,75 | 67,44 | 63,97 | 76,17 | 111,4 | 1,462 |
| `bfp8-packed/` | 4 | 3.869,84 | 72,91 | 71,62 | 83,11 | 196,8 | 2,368 |

WER en voz: 8,17% (BFP8), 8,78% (BFP4), 8,17% (BF16). No se proporcionan resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- VRAM equivalente: no aplica; el modelo está diseñado para NPUs Tenstorrent Tensix (Wormhole y Blackhole), no para GPU NVIDIA/AMD.
- Tamaño de pesos empaquetados: 10,303 GB en `bfp4-packed` y 11,954 GB en `bfp8-packed`; el repositorio completo ocupa 22,2 GB.
- Hardware de referencia: Tenstorrent Blackhole p300c en configuración TT-QuietBox 2 con 1, 2 y 4 chips.
- Potencia medida: 61,9 W (BFP4, 1 chip) a 196,8 W (BFP8, 4 chips).
- GPU de consumo: sin soporte documentado en la tarjeta; el formato de tiles BFP es específico de Tenstorrent.
- Opciones de despliegue: `tensix-runner` (repositorio XylolabsInc/tensix-runner) con kernels `tensix-kernels`; la tag `transformers` indica compatibilidad con la librería estándar.
- Throughput: prefill pp512 de 2.884 a 4.287 tok/s; decode tg128 de 50,86 a 77,84 tok/s; decodificación sostenida de 62,26 a 88,93 tok/s.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it Tenstorrent Tensix | E4B (no disponible en detalle) | No disponible | Tiles BFP4/BFP8, safetensors | HAI-DEF Terms of Use | NPU Tensix (Wormhole, Blackhole) |
| google/medgemma-2-E4B-it | E4B (no disponible en detalle) | No disponible | Pesos originales | HAI-DEF Terms of Use | GPU/NPU genérica |
| MedGemma 2 A4B (26B MoE) | 26B, A4B activos | No disponible | No disponible | HAI-DEF Terms of Use | No disponible |

La comparativa se limita al mismo modelo base y a la variante hermanada A4B porque la información disponible no incluye resultados de benchmarks frente a otros modelos médicos. La diferencia práctica clave entre las dos carpetas es el compromiso calidad/recursos: BFP8 mantiene KL de 0,01657 frente a 0,13159 de BFP4, a cambio de 1,65 GB más de peso y mayor consumo (69,0 W frente a 61,9 W con 1 chip). A 2 y 4 chips, BFP4 también supera a BFP8 en throughput sostenido (88,93 frente a 76,17 tok/s con 2 chips).

## Limitaciones y advertencias
- Restricciones de licencia: los pesos están bajo Health AI Developer Foundations Terms of Use; la sección 3.2 y la Prohibited Use Policy se aplican a cualquiera que use o redistribuya el modelo. No es una licencia open source permisiva.
- Uso clínico: es un modelo de asistencia a desarrolladores, no un dispositivo médico; no debe usarse para diagnosis autónoma sin supervisión.
- Riesgo de alucinación: inherente a modelos de 4B parámetros; no hay datos publicados sobre tasas de error en producción.
- Cuantización: BFP4 introduce degradación notable (KL 0,13159, top-1 85,97% frente a 96,01% en BFP8); se recomienda BFP8 cuando la precisión médica sea crítica.
- Idiomas: la model card no declara cobertura idiomática; la capacidad multilingüe no está verificada.
- Ventana de contexto: no disponible, por lo que no se puede garantizar manejo de historiales clínicos largos.
- Dependencia de hardware: el formato de tiles BFP no es portable a GPU; requiere Tenstorrent y kernels compatibles.
- Corrección de pesos: la tarjeta indica que el 24 de diciembre de 2026 se reemplazaron los archivos BFP4 y BFP8 para corregir los pesos empaquetados; versiones anteriores deben descargarse de nuevo.
- Alcance: proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-tenstorrent-tensix/
- Runner Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización BFP-GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia y términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Colección MedGemma 2 en Hugging Face: https://huggingface.co/collections/google/medgemma-2
- GitHub de Google Health: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
