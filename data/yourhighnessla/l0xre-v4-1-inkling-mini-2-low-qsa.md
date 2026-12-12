# YourHighnessLA/L0xRE-v4.1-Inkling-Mini-2-Low-QSA

## Resumen

L0xRE-v4.1-Inkling-Mini-2-Low-QSA es una cuantización GGUF del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario YourHighnessLA bajo el pipeline propio L0xRE (versión v0.1.8). El artefacto principal es un fichero de 10.236.899.776 bytes (unos 10,2 GB) que incorpora indexadores QSA entrenados, proyecciones densas Escha K=4 en los bloques 0-4 y 18-22, expertos enrutados Escha K=4/K=3, un drafter especulativo DFlash2 en Q6_K y un proyector de visión Q8_0. El modelo declara soporte de contexto de 1.048.576 tokens (1M) y 524.288 tokens (512K) en GPUs de 12 GB o más.

El dato de parámetros totales registrado en safetensors es de 494.488.832 parámetros, lo que sitúa al modelo en la categoría de modelos pequeños (aproximadamente 0,5B), aunque la presencia de expertos enrutados sugiere una arquitectura de mezcla de expertos (MoE) con parámetros activos inferiores al total. El repositorio ocupa 11 GB, coherente con la suma del modelo principal, el drafter especulativo y el proyector de visión.

La relevancia de esta ficha radica en su enfoque en eficiencia extrema: contexto de un millón de tokens en hardware de consumo (RTX 3060 de 12 GB), decodificación especulativa integrada y cuantización agresiva. No obstante, conviene señalar que se trata de una publicación con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, y con una model card que no detalla la composición del dataset de entrenamiento ni los resultados de benchmarks estándar (MMLU, HumanEval, GSM8K).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas QSA (indexadores entrenados), proyecciones densas Escha K=4 y expertos enrutados Escha K=4/K=3 (MoE) |
| Parametros totales | 494.488.832 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (1M) y 524.288 tokens (512K) |
| Tipos de cuantizacion | GGUF cuantizado (modelo principal); drafter DFlash2 Q6_K; proyector de visión Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors como referencia de parámetros del modelo base) |

## Arquitectura y entrenamiento

La arquitectura combina capas transformer convencionales con mecanismos QSA (indexadores globales entrenados) que permiten gestionar ventanas de contexto de hasta 1M tokens. El modelo incorpora proyecciones densas Escha K=4 en los bloques 0-4 y 18-22, junto con expertos enrutados Escha K=4/K=3, lo que apunta a un diseño de mezcla de expertos con enrutamiento por bloque. Adicionalmente incluye un proyector de visión Q8_0 (mmproj) para capacidades multimodales y un drafter especulativo DFlash2 en Q6_K que habilita decodificación especulativa con hasta 7 tokens de borrador (`--spec-draft-n-max 7`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card únicamente indica que el modelo base es thinkingmachines/Inkling-2-Mini y que la cuantización fue promovida por L0xRE v0.1.8 con el tag `V4.1 s2`. La innovación técnica destacable es la integración de indexadores QSA entrenados dentro del propio GGUF, lo que según el autor permite alcanzar contexto de 1M tokens en GPUs de 12 GB, junto con la decodificación especulativa mediante el drafter DFlash2 empaquetado.

## Capacidades

- Generación de texto conversacional (tag `conversational`).
- Razonamiento multi-paso y contexto largo: soporte declarado de hasta 1.048.576 tokens.
- Capacidades de visión mediante el proyector `mmproj-Inkling-2-Mini-Q8_0.gguf` (carga bajo demanda).
- Decodificación especulativa integrada mediante el drafter DFlash2 Q6_K, con configuración de hasta 7 tokens de borrador.
- Recuperación de información en contexto largo (long retrieval): la model card reporta 5/5 aciertos en needles T3 hasta 505K tokens y 2/2 en MultiKey-2 y 3/3 en MultiKey-3 en el rango 32K-128K.
- Compatibilidad con endpoints (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso explícito: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Modo thinking explícito: no disponible.

## Casos de uso

- Procesamiento de documentos extensos en hardware de consumo: con 1M tokens de contexto y un pico de 11.229 MiB de VRAM en RTX 3060, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada sin fragmentación.
- Recuperación de información en corpus largos: los resultados de long retrieval (5/5 needles T3 hasta 505K) lo hacen adecuado para sistemas de preguntas y respuestas sobre archivos masivos donde se necesita localizar datos concretos enterrados en el contexto.
- Generación de código asistida en local: el rendimiento de 90,68 tok/s en código y 117/150 pass@1 en Matched Club N/150 lo sitúan como opción para autocompletado y generación de código en estaciones de trabajo sin GPU de datacenter.
- Análisis de imágenes con contexto textual largo: el proyector de visión Q8_0 permite combinar entrada visual con ventanas de contexto extensas, útil para inspección de diagramas técnicos, capturas de interfaz o documentación escaneada junto a su texto asociado.
- Despliegue en entornos con restricciones de VRAM: al caber en 12 GB (RTX 3060, RTX 4070, RTX 5070), es viable en portátiles y equipos de escritorio de gama media para prototipado e inferencia local.
- Servicio de chat conversacional de bajo coste: con 55 tok/s en narrativa y licencia Apache 2.0, puede integrarse en aplicaciones de atención al cliente o asistentes internos sin coste de licencia.
- Evaluación e investigación de decodificación especulativa: el drafter DFlash2 Q6_K empaquetado y la configuración `--spec-draft-n-max 7` permiten reproducir y estudiar el impacto de la decodificación especulativa en throughput y calidad.

## Benchmarks y rendimiento

| Metrica | Resultado | Contexto |
|---|---|---|
| Perplejidad (held3_11.txt, 6x4K) | 9,7952 ± 0,22846 | Mejora de -0,183 frente a V3 dec6 (9,978) |
| Long retrieval T3 (RTX 5090) | 5/5 hasta 505K | Needles T3 |
| MultiKey-2 (32K-128K) | 2/2 | Recuperación multi-clave |
| MultiKey-3 (32K-128K) | 3/3 | Recuperación multi-clave |
| Matched Club N/150 | 117/150 pass@1 (78,0%); 119/150 pass@2 | Evaluación de código |
| Throughput narrativa (RTX 3060, 1M) | 55,06 tok/s | `-b 2048 -ub 1024 --spec-draft-n-max 7` |
| Throughput código (RTX 3060, 1M) | 90,68 tok/s | Misma configuración |
| Prefill 10K (RTX 3060, 1M) | 904,10 tok/s | Misma configuración |
| Prefill 90K (RTX 3060, 1M) | 705,75 tok/s | Misma configuración |
| VRAM pico (RTX 3060, 1M) | 11.229 MiB | Misma configuración |
| Throughput narrativa (RTX 3060, 512K) | 55,25 tok/s | `-b 1024 -ub 512 --spec-draft-n-max 7` |
| Throughput código (RTX 3060, 512K) | 93,17 tok/s | Misma configuración |
| Prefill 90K (RTX 3060, 512K) | 768,50 tok/s | Misma configuración |
| VRAM pico (RTX 3060, 512K) | 11.081 MiB | Misma configuración |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 11.229 MiB de pico con contexto de 1M en RTX 3060 12 GB; 11.081 MiB con contexto de 512K.
- GPU recomendadas: RTX 3060 12 GB (verificada por el autor), RTX 5090 (usada para las pruebas de long retrieval). Cualquier GPU con 12 GB o más de VRAM.
- Cabe en GPU de consumo: sí, en modelos con 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 5070, RTX 4080, RTX 5080, etc.).
- Opciones de despliegue: requiere el runtime L0xRE v0.1.8 o superior; los artefactos son GGUF, por lo que la compatibilidad con llama.cpp, Ollama o vLLM depende del soporte de dicho runtime para los indexadores QSA y el drafter DFlash2 (no confirmado en la información disponible). El tag `endpoints_compatible` sugiere compatibilidad con endpoints.
- Latencia y throughput: 55,06 tok/s en narrativa y 90,68 tok/s en código con contexto de 1M en RTX 3060; prefill de 904,10 tok/s a 10K y 705,75 tok/s a 90K. En contexto de 512K: 55,25 tok/s narrativa, 93,17 tok/s código y 768,50 tok/s de prefill a 90K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| L0xRE-v4.1-Inkling-Mini-2-Low-QSA | 494.488.832 (MoE, activos no disponibles) | 1M / 512K | Apache 2.0 | GGUF en HF, requiere runtime L0xRE v0.1.8+ |
| thinkingmachines/Inkling-2-Mini (modelo base) | no disponible | no disponible | no disponible | HF (referencia del base_model) |
| Alternativas de ~0,5B con contexto largo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría en cuanto a parámetros, contexto y rendimiento. El único punto de comparación documentado es el propio modelo base (thinkingmachines/Inkling-2-Mini) y la versión previa V3 dec6 del pipeline L0xRE, frente a la que esta versión mejora la perplejidad en -0,183.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación comunitaria independiente de los resultados reportados por el autor.
- Los benchmarks de la model card (perplejidad, long retrieval, throughput, Matched Club) son autoinformados por el autor y no han sido replicados de forma independiente.
- Requiere el runtime L0xRE v0.1.8 o superior; no se confirma compatibilidad con llama.cpp, Ollama, vLLM u otros motores estándar, lo que limita la portabilidad.
- Idiomas soportados no especificados: riesgo de comportamiento degradado en castellano u otros idiomas distintos del inglés.
- No se detalla la composición del dataset de entrenamiento ni si se aplicaron RLHF/DPO, por lo que no se pueden evaluar sesgos conocidos.
- Riesgo de alucinación inherente a modelos de ~0,5B parámetros: la capacidad de razonamiento y la fidelidad factual son limitadas en comparación con modelos de mayor tamaño.
- Aunque el contexto declarado es de 1M tokens, el rendimiento de recuperación verificado se limita a needles T3 hasta 505K y MultiKey en 32K-128K; no hay evidencia de calidad sostenida en todo el rango de 1M.
- La licencia Apache 2.0 permite uso comercial, pero al ser una cuantización de un modelo base de terceros conviene verificar la licencia del modelo base thinkingmachines/Inkling-2-Mini antes de producción.
- Verificar los digests contra `SHA256SUMS` antes de usar los pesos; el repositorio incluye `build_receipt_v4_1.json` para trazabilidad.
- El tag `region:us` y la falta de pipeline declarado añaden incertidumbre sobre el soporte y mantenimiento del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-v4.1-Inkling-Mini-2-Low-QSA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Artefactos del repositorio: `L0xRE-v4.1-Inkling-Mini-2-Low-QSA.gguf`, `Inkling-2-Mini-DFlash2-Q6_K.gguf`, `mmproj-Inkling-2-Mini-Q8_0.gguf`, `SHA256SUMS`, `build_receipt_v4_1.json`
- Repositorio, paper o demo del runtime L0xRE: no disponible en la información proporcionada.
