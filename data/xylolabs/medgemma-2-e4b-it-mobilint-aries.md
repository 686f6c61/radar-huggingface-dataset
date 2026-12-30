# Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES

## Resumen

Medgemma-2-E4B-it-Mobilint-ARIES es una compilación cuantizada del modelo Google MedGemma 2 en su variante E4B instruida (multimodal de 4B parámetros, texto, visión y audio) para aceleradores NPU Mobilint ARIES (MLA100), distribuida en formato `.mxqpack`. La desarrolla Xylolabs a partir de `google/medgemma-2-E4B-it` mediante su compilador `mblt-open-compiler`, y separa el códec de texto, el codificador de visión y el codificador de audio en tres paquetes independientes.

El paquete cubre un hueco concreto: llevar un modelo médico multimodal de Google a hardware de inferencia dedicado con bajo consumo (24,3 W medidos) y cuantización calibrada para mantener casi la misma calidad que FP32 (KL de 0,0032 en WikiText-2 y 98,8 % de top-1). Es relevante para despliegues clínicos en borde y entornos con restricciones de energía, donde no es viable una GPU de referencia.

La compilación se mide sobre MLA100 con firmware 1.2.8, decodificación greedy y prefill por lotes `Global8` de 8 núcleos con `M=64`. La licencia de los archivos compilados es propietaria de Xylolabs (Xylolabs Proprietary License 1.0) y el modelo original queda sujeto a los Health AI Developer Foundations Terms of Use de Google.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 sin modificaciones estructurales, multimodal (texto, visión, audio); compilada a formato propietario MLA100 |
| Parametros totales | No disponible en la información proporcionada (la nomenclatura del modelo base indica variante E4B) |
| Parametros activos | No disponible (la variante A4B descrita en la model card base es un MoE de 26B; esta ficha corresponde a E4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 (códec de texto, Global8); W8A8 (codificador de audio, Global8, M=64); W8A16 (codificador de visión, Global8, M=64) |
| Idiomas soportados | Inglés (en), coreano (ko), multilingüe |
| Licencia | Xylolabs Proprietary License 1.0 sobre los archivos compilados; modelo base bajo Health AI Developer Foundations Terms of Use (section 3.2 y Prohibited Use Policy aplicables) |
| Formato de pesos | `.mxqpack` (Mobilint MXQPack); librería `mobilint`; repositorio de 8,8 GB |

Detalle de los paquetes incluidos:

| Archivo | Precisión | Tamaño | DRAM de la NPU | Calidad | Rendimiento en MLA100 |
|---|---|---|---|---|---|
| `medgemma2_e4b_it_w8a16o16_global8.mxqpack` | W8A16 (Global8) | 8,28 GB | 4,39 GiB | Wiki KL 0,0032 (98,8 % top-1), Chat KL 0,0022 (98,8 % top-1), 8/8 QA | 11,36 tok/s, TTFT@512 2.074 ms, 24,3 W, 2,14 J/tok |
| `medgemma2_e4b_it_audio_global8_m64.mxqpack` | W8A8 (Global8, M=64) | 313 MB | 282 MiB de pesos | 0,9894 de coseno frente a FP32, paridad 0-ULP en silicio, 13/13 ASR literal | 299,7 ms de codificación de audio (96 tokens / WAV de 3,96 s) |
| `medgemma2_e4b_it_vision_global8_m64.mxqpack` | W8A16 (Global8, M=64) | 184 MB | 164 MiB de pesos | Paridad 0-ULP en silicio (64 tokens, IDs y top-5 exactos) | 390,5 ms de codificación de visión, 11,46 tok/s emparejado |

## Arquitectura y entrenamiento

La compilación parte del modelo base `google/medgemma-2-E4B-it` (commit `394ee9f08c`), un MedGemma 2 basado en la arquitectura Gemma 4 sin modificaciones estructurales y entrenado por Google para comprensión de texto e imagen de dominio médico. La model card del modelo base indica que MedGemma 2 se orienta a modelos con capacidad de razonamiento en flujos clínicos, tanto en la variante E4B de 4B instruida multimodal como en la variante A4B de 26B tipo MoE.

Xylolabs no reentrena el modelo: recompila los pesos con `mblt-open-compiler` y los empaqueta en tres módulos (decodificador de texto, codificador de visión y codificador de audio) con cuantización `Global8` de 8 núcleos y prefill por lotes `M=64`. Los detalles de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Los archivos `.mxqpack` se reconstruyeron el 2026-12-28 sin cambios en pesos, tamaños ni resultados.

## Capacidades

- Generación de texto médico con instrucciones de chat multi-turno (`--chat`).
- Comprensión de imagen: el codificador de visión procesa imágenes (PPM en la guía rápida) con un máximo de 64 soft tokens (`--max-soft-tokens 64`).
- Transcripción y comprensión de audio: el codificador de audio procesa WAV de 16 kHz y se validó con 13/13 casos de ASR literal.
- Entrada multimodal combinada de imagen y texto (pipeline `image-text-to-text`) y de audio y texto.
- Capacidad de razonamiento orientada a flujos clínicos, según la model card del modelo base.
- Soporte multilingüe en inglés y coreano, comprobado en la evaluación de chat EN+KO.
- Ejecución fijada a decodificación greedy y a configuración Global8 / M=64 en MLA100 (firmware 1.2.8).
- Soporte de etiquetas think: no se menciona en la información disponible.
- Tool calling y function calling: no disponible en la información proporcionada.

## Casos de uso

- Transcripción de notas clínicas habladas: el paquete de audio transcribe un WAV de 16 kHz en 299,7 ms para 3,96 s de entrada, con 13/13 de ASR literal, lo que permite integrar dictado médico en un dispositivo de borde sin conexión.
- Triaje asistido con imagen: con 64 soft tokens de visión y 390,5 ms de codificación por imagen, se puede describir una imagen clínica (por ejemplo, una radiografía enviada como PPM) y generar una respuesta en menos de un segundo de preprocesado en la NPU.
- Copiloto de consulta sin conexión: el códec de texto mantiene 98,8 % de top-1 frente a FP32 con 4,39 GiB de DRAM, adecuado para terminales clínicas con electricidad limitada (24,3 W medidos, 2,14 J/tok).
- Documentación clínica multilingüe: al cubrir inglés y coreano con KL de chat de 0,0022, sirve para resúmenes y preguntas y respuestas en entornos hospitalarios con personal bilingüe.
- Pasarelas de preguntas y respuestas sobre protocolos médicos: el paquete de texto superó 8/8 casos de QA en la evaluación publicada, útil para asistentes internos de consulta sobre guías clínicas.
- Despliegue en dispositivos de bajo consumo de una NPU dedicada: los 11,36 tok/s y el TTFT de 2.074 ms a 512 tokens permiten asistentes conversacionales con presupuesto energético acotado en vehículos de emergencia o centros rurales.
- Evaluación comparativa de cuantización en silicio: al publicar paridad 0-ULP y KL frente a FP32, el paquete sirve como referencia reproducible para validar nuevos modelos médicos en MLA100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los datos publicados son métricas de cuantización e inferencia en MLA100:

| Metrica | Resultado |
|---|---|
| KL de texto (WikiText-2, 256 tokens) frente a FP32 | 0,0032 |
| Top-1 de texto (WikiText-2) | 98,8 % |
| KL de chat (EN+KO) frente a FP32 | 0,0022 |
| Top-1 de chat (EN+KO) | 98,8 % |
| Casos de QA superados | 8/8 |
| Throughput de texto | 11,36 tok/s |
| TTFT a 512 tokens | 2.074 ms |
| Consumo | 24,3 W |
| Energía por token | 2,14 J/tok |
| Coseno del codificador de audio frente a FP32 | 0,9894 |
| Paridad del codificador de audio | 0-ULP en silicio, 13/13 ASR literal |
| Codificación de audio (96 tokens / 3,96 s WAV) | 299,7 ms |
| Paridad del codificador de visión | 0-ULP en silicio (64 tokens, IDs y top-5 exactos) |
| Codificación de visión | 390,5 ms |
| Throughput emparejado visión y texto | 11,46 tok/s |

No hay comparación publicada con modelos similares en la información proporcionada.

## Requisitos de hardware

- Acelerador obligatorio: NPU Mobilint ARIES (MLA100), dispositivo `/dev/aries0`, con el controlador `aries-open-driver` y `aries-rt` v0.1.5 o superior.
- Firmware de referencia: 1.2.8.
- Memoria de la NPU: 4,39 GiB de DRAM para el decodificador de texto; 282 MiB de pesos para el codificador de audio y 164 MiB para el codificador de visión.
- Tamaño en disco: repositorio de 8,8 GB; el paquete de texto ocupa 8,28 GB y los codificadores, 313 MB y 184 MB.
- Compatibilidad con GPU consumer: no aplica; los pesos `.mxqpack` están compilados para MLA100 y no se distribuyen en GGUF, safetensors ni otros formatos de uso general.
- Opciones de despliegue: exclusivamente `aries-rt` mediante `aries-rt pack-llm`, con los modificadores `--vision-pack` y `--audio-pack`, y las opciones `--image`, `--audio`, `--max-soft-tokens`, `--chat`, `--prompt` y `--max-tokens`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 11,36 tok/s en texto, TTFT de 2.074 ms a 512 tokens, 390,5 ms por imagen y 299,7 ms por fragmento de audio de 3,96 s; 24,3 W y 2,14 J/tok.

## Comparativa con modelos similares

No se dispone de resultados de benchmarks de este paquete frente a alternativas en la información proporcionada. La única comparación publicada es contra la versión FP32 del modelo base en la propia NPU (tabla de benchmarks posterior). Como referencia de categoría, el propio ecosistema MedGemma 2 incluye las variantes:

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medgemma-2-E4B-it-Mobilint-ARIES | Multimodal instruido, cuantizado para MLA100 | E4B (total no disponible) | No disponible | Xylolabs Proprietary 1.0 + HAI-DEF Terms of Use | Hugging Face, formato `.mxqpack` |
| MedGemma 2 A4B (it) | MoE instruido | 26B totales, A4B activos | No disponible | HAI-DEF Terms of Use | Model Garden, Hugging Face, GitHub de Google |
| MedGemma 1 y 1.5 | Variantes multimodales | No disponible | No disponible | HAI-DEF Terms of Use | Model cards de Google |

No se han identificado en la información disponible otros modelos cuantizados para MLA100 con los que comparar.

## Limitaciones y advertencias

- Licencia propietaria: los archivos compilados y los textos están bajo Xylolabs Proprietary License 1.0; el modelo original mantiene los Health AI Developer Foundations Terms of Use y las restricciones de la sección 3.2 y de la Prohibited Use Policy, aplicables a cualquiera que use o redistribuya los archivos.
- uso clínico: se trata de un modelo de dominio médico; no se documenta validación regulatoria ni aptitud para decisiones clínicas autónomas en la información disponible.
- Riesgo de alucinación: no se publican evaluaciones de seguridad ni tasas de alucinación; el modelo base es un modelo de lenguaje y puede generar contenido incorrecto pese a la cuantización casi sin pérdida.
- Hardware cerrado: la inferencia requiere una NPU MLA100 con firmware 1.2.8; no hay pesos en safetensors ni GGUF para ejecutar en GPU o CPU.
- Configuración restrictiva: los resultados publicados usan decodificación greedy, prefill `Global8` de 8 núcleos y `M=64`; el comportamiento con otros ajustes de muestreo no está documentado.
- Visión limitada a 64 soft tokens en la guía de referencia, lo que puede reducir el detalle recuperable de imágenes complejas.
- Idiomas: inglés y coreano verificados; el resto de idiomas se etiqueta como multilingüe sin evaluación publicada.
- Contexto: no se especifica la longitud máxima de contexto soportada por la compilación.
- Independencia: es un proyecto comunitario no afiliado, respaldado ni patrocinado por Mobilint; Mobilint y ARIES son marcas de Mobilint, Inc.
- Descargas y validación externa: 0 descargas y 0 likes en el momento de la consulta, sin revisión independiente publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-Mobilint-ARIES
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it (árbol del commit `394ee9f08c`: https://huggingface.co/google/medgemma-2-E4B-it/tree/394ee9f08c07a240872abc64a7b63e0bb8cbc13b)
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mobilint-aries/
- Compilador `mblt-open-compiler`: https://github.com/XylolabsInc/mblt-open-compiler
- Benchmarks de la NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación HAI-DEF: https://developers.google.com/health-ai-developer-foundations/medgemma
- Términos de uso HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
- Archivos del repositorio citados: `LICENSE`, `LICENSE-ORIGINAL`, `NOTICE`, `BENCHMARKS.md`, `MANIFEST`, `PROHIBITED_USE_POLICY.md`
- Artículos referenciados en las etiquetas del repositorio (identificadores arXiv): 2604.05081, 2405.03162, 2601.13918, 2308.16458, 2410.21591, 2605.20176, 2506.04405, 2505.11733, 2412.19260, 2203.14371, 2009.13081, 2603.09018, 1909.06146, 2511.15718, 2510.01179, 2411.15640, 1605.01397, 2404.05590, 2102.09542. No se detalla en la información proporcionada a qué aspecto concreto corresponde cada uno.
