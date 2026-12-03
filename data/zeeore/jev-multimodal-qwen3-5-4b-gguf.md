# ZeeoRe/jev-multimodal-qwen3.5-4b-GGUF

## Resumen

JEV Multimodal Qwen3.5-4B GGUF es la versión cuantizada en formato GGUF de un modelo multimodal derivado de Qwen/Qwen3.5-4B, publicado por el usuario ZeeoRe. A diferencia de un modelo generativo convencional, este checkpoint está especializado en toma de decisiones "system-one": recibe texto, imágenes y fotogramas de vídeo y devuelve directamente una respuesta estructurada (`choice`, `noul`, `score` o `box`) sin generar tokens de respuesta. Es decir, actúa como un clasificador y localizador multimodal de baja latencia en lugar de un generador de lenguaje.

El modelo resuelve el problema de convertir una decisión multimodal en una salida tipada y consumible por software: selección entre opciones, juicio sí/no, puntuación ordinal y localización de un objeto mediante una caja delimitadora con coordenadas normalizadas en `[0, 1]` y una confianza de localización. Esto lo hace útil para pipelines de enrutamiento, moderación, grounding visual y agentes que necesitan decisiones rápidas y deterministas en lugar de texto libre.

Con 4.207.724.037 parámetros totales y una ventana de contexto de 32.768 tokens (según el ejemplo de despliegue con `-c 32768`), el modelo se distribuye en múltiples niveles de cuantización (desde Q8_0 hasta Q1_0 mixed), con tamaños que van de 4,747 GiB a 1,641 GiB incluyendo el proyector visual. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino. Su relevancia actual radica en ofrecer decisiones multimodales ligeras ejecutables en local con llama.cpp, sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con proyector visual; inferencia vía llama.cpp-jev |
| Parametros totales | 4.207.724.037 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configuración de despliegue indicada) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0, Q3_K_M, IQ3_XXS, IQ2_XS, Q1_0 mixed; proyectores visuales mmproj-Q8_0, mmproj-BF16, mmproj-Q4_0 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con proyectores visuales mmproj en GGUF) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer de 4.207.724.037 parámetros, y le añade un proyector visual que permite procesar imágenes y fotogramas de vídeo además de texto. La variante JEV no genera texto: está entrenada para producir salidas estructuradas directamente (decisión entre opciones, juicio booleano, puntuación ordinal y caja delimitadora), lo que el autor describe como "system-one", es decir, respuestas rápidas e intuitivas en lugar de razonamiento multi-paso.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona que la evaluación se realizó sobre una "confirmation fold" de 2.386 registros distribuidos en 27 suites de evaluación, y que las cuantizaciones se generaron con imatrix. El despliegue requiere una build específica de llama.cpp (llama.cpp-jev) con soporte de vídeo (`-DMTMD_VIDEO=ON`).

## Capacidades

- Toma de decisiones multimodal: devuelve `choice` (selección entre opciones), `noul` (juicio sí/no), `score` (puntuación ordinal) y `box` (localización de un objeto en imagen).
- Entrada de texto, imágenes y fotogramas de vídeo (el vídeo requiere FFmpeg en el `PATH`).
- Localización visual con coordenadas normalizadas en `[0, 1]` y confianza de localización asociada.
- Respuestas sin generación de tokens: la salida es estructurada y directa, lo que reduce latencia frente a modelos generativos.
- API tipada mediante endpoints `/v1/systemone` (texto e imagen) y `/v1/multimodal` (vídeo) en llama.cpp-jev, con cabecera `X-Laya-Response-Schema: typesafe`.
- Soporte multilingüe limitado a inglés y chino.
- No se documenta tool calling, function calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de texto, el modelo responde `noul` a preguntas como "¿trata este mensaje sobre una disputa de facturación?" y permite dirigir el ticket al equipo adecuado sin generar texto libre.
- Moderación de contenido: clasificación `choice` entre categorías predefinidas de contenido permitido o prohibido, con salida determinista y consumible por un sistema de reglas.
- Grounding visual en pipelines de visión: localización de un objeto concreto en una imagen mediante `box` con coordenadas normalizadas, útil para recortes automáticos o anotación asistida.
- Análisis de vídeo por fotogramas: envío de fotogramas a `/v1/multimodal` para decidir presencia o ausencia de eventos en secuencias, con FFmpeg como dependencia de decodificación.
- Puntuación ordinal en encuestas o feedback: uso de `score` para asignar un nivel ordenado (por ejemplo, gravedad de una incidencia) sin generar explicaciones.
- Agentes con decisiones rápidas: integración como "system-one" dentro de un agente mayor, donde el LLM principal delega decisiones binarias o de selección en este modelo para reducir latencia y coste.
- Despliegue local en CPU o GPU de consumo: con la cuantización Q4_K_M (3,021 GiB totales) puede servirse en entornos con recursos limitados usando `-ngl 0` para CPU.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una "confirmation fold" de 2.386 registros en 27 suites de evaluación. H es la media armónica de la precisión de decisión y la precisión de caja única con Acc@IoU ≥ 0,5. ΔH es la diferencia en puntos porcentuales respecto al control de esa cuantización.

| Cuantización | Proyector visual | Tamaño total (GiB) | Precisión de decisión | Box Acc@0.5 | H publicado | ΔH (pp) |
|---|---|---:|---:|---:|---:|---:|
| Q4_K_M | mmproj-Q8_0 | 3,021 | 81,10% | 88,30% | 84,55% | +0,65 |
| Q8_0 | mmproj-Q8_0 | 4,747 | 81,49% | 87,34% | 84,31% | +0,10 |
| Q4_0 | mmproj-Q8_0 | 2,843 | 81,16% | 87,66% | 84,28% | +0,12 |
| Q3_K_M | mmproj-BF16 | 2,927 | 81,10% | 87,82% | 84,33% | +1,00 |
| IQ3_XXS | mmproj-BF16 | 2,452 | 80,04% | 87,50% | 83,61% | +0,03 |
| IQ2_XS | mmproj-Q4_0 | 1,844 | 75,54% | 85,42% | 80,18% | +1,06 |
| Q1_0 mixed | mmproj-Q4_0 | 1,641 | 34,63% | 9,62% | 15,05% | +10,32 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GiB para Q4_K_M (3,021 GiB de pesos totales incluyendo proyector) y hasta unos 4,8 GiB para Q8_0 (4,747 GiB).
- GPU recomendadas: cualquier GPU con al menos 4-6 GiB de VRAM para las cuantizaciones pequeñas; no se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, las cuantizaciones Q4_K_M, Q4_0, Q3_K_M, IQ3_XXS e IQ2_XS caben en GPUs consumer con 4-6 GiB. La Q1_0 mixed cabe en menos de 2 GiB pero degrada gravemente la precisión.
- Despliegue: exclusivamente mediante llama.cpp-jev (build específica con `-DMTMD_VIDEO=ON` para vídeo). No se documenta soporte para vLLM, TGI, Ollama ni otros motores.
- CPU: soportado compilando con `-DGGML_CUDA=OFF` y lanzando con `-ngl 0`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| JEV Multimodal Qwen3.5-4B GGUF | 4.207.724.037 | 32.768 | Decisiones multimodales tipadas (sin generación) | Apache 2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | 4.207.724.037 | no disponible | Generación de texto multimodal | no disponible | safetensors |
| Alternativas de grounding/decisiones multimodales de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks comparativos con otros modelos de grounding o clasificación multimodal, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- La cuantización Q1_0 mixed degrada drásticamente el rendimiento: 34,63% de precisión de decisión y 9,62% de Box Acc@0.5, frente a más del 80% en las cuantizaciones Q3 y superiores. No es apta para producción.
- El modelo no genera texto: solo produce salidas estructuradas. No sirve para tareas de generación libre, resumen o diálogo abierto.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Requiere una build específica de llama.cpp (llama.cpp-jev) fijada a un commit concreto, lo que limita la portabilidad y complica el mantenimiento.
- El vídeo requiere FFmpeg instalado en el `PATH`.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de robustez fuera de la "confirmation fold" del autor.
- La evaluación se basa en un único conjunto de 2.386 registros en 27 suites; no hay validación independiente publicada.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-4B conviene verificar las condiciones del modelo base.
- El repositorio ocupa 69,7 GB por incluir todas las cuantizaciones; la descarga selectiva de un solo archivo es necesaria en la práctica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeeoRe/jev-multimodal-qwen3.5-4b-GGUF
- Checkpoint nativo: https://huggingface.co/ZeeoRe/jev-multimodal-qwen3.5-4b
- Repositorio llama.cpp-jev: https://github.com/2351548518/llama.cpp-jev
- Ejemplos de API: https://github.com/2351548518/llama.cpp-jev/blob/f4f439f1679239e87c44a93b7d9b5ce74864b92a/tools/server/README.md#post-v1systemone-typesafe-compatible-system-one-api
- Resultados de evaluación: https://huggingface.co/ZeeoRe/jev-multimodal-qwen3.5-4b-GGUF/blob/main/evaluation/gguf-comparison.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
