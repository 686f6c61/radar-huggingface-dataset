# orca-zhang/SonicJev-9B

## Resumen

SonicJev-9B es un modelo multimodal de decisión y enrutamiento de herramientas (tool routing) desarrollado por orca-zhang, obtenido mediante destilación del modelo Cloudflare/clef-2 (57B) sobre el modelo base Qwen/Qwen3.5-9B. A diferencia de los LLM convencionales que generan tokens de forma autoregresiva para elegir una herramienta o clasificar una entrada, SonicJev sustituye la decodificación token a token por una cabeza de lectura lineal de 24 vías (`tool-route.json`) que evalúa texto, estado estructurado, imágenes y vídeo multi-fotograma en una sola pasada hacia adelante, devolviendo probabilidades calibradas.

El modelo tiene 8.953.803.264 parámetros (aproximadamente 9B) y se distribuye en formatos safetensors y GGUF, con variantes cuantizadas mediante la técnica SLIM-Q (Sensitivity- and Layer-Informed Mixed Quantization), que combina la energía de activación de `imatrix` con priors de sensibilidad arquitectónica para comprimir los pesos a IQ4_XS, IQ3_XS o IQ2_XS sin degradar la calibración de la cabeza de lectura. Su relevancia actual radica en que elimina la latencia asociada a la generación de JSON o prosa para tareas de clasificación, guardrails y selección de herramientas, ejecutándose de forma nativa en `llama.cpp` y `llama-server` sin parches personalizados.

El modelo está orientado a inglés y chino, se publica bajo licencia Apache 2.0 y su pipeline en Hugging Face es `image-text-to-text`. La versión de 9B es la que obtiene mejores resultados en los benchmarks publicados de enrutamiento de herramientas (11/11) y clasificación general (20/20), con un tamaño de GGUF de 4.097,8 MiB en cuantización IQ3_XS más un `mmproj` de 875,6 MiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-9B con cabeza de lectura lineal de 24 vías (single-pass readout) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS, IQ3_XS, IQ2_XS (SLIM-Q); safetensors en precisión completa |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

SonicJev-9B parte del modelo base Qwen/Qwen3.5-9B, un transformer multimodal con capacidad de procesamiento de texto e imagen, y le añade una cabeza de lectura lineal de 24 vías que sustituye la generación autoregresiva por una evaluación en una sola pasada. El modelo fue destilado a partir de Cloudflare/clef-2 (57B), utilizando las distribuciones de probabilidad suaves del modelo profesor como supervisión en cuatro ámbitos: enrutamiento de herramientas, clasificación general y guardrails, clasificación de visión y razonamiento temporal sobre vídeo de 4 fotogramas.

La compresión se realiza mediante SLIM-Q (Sensitivity- and Layer-Informed Mixed Quantization), que emplea la energía de activación calculada con `imatrix` junto con priors de sensibilidad arquitectónica (gestionados por `scripts/auto_quant_plan.py`) para asignar distintos niveles de cuantización a cada capa. El resultado son GGUF en IQ4_XS, IQ3_XS e IQ2_XS que mantienen la calibración de la cabeza de lectura. El modelo se ejecuta de forma nativa sobre el GGUF `qwen35` estándar de `llama.cpp` y `llama-server`, sin necesidad de parches en el runtime.

## Capacidades

- Evaluación multimodal en una sola pasada de texto, estado estructurado, imágenes y vídeo de 4 fotogramas, con salida de probabilidades calibradas en lugar de tokens generados.
- Enrutamiento de herramientas (tool routing) mediante cabeza de lectura lineal de 24 vías (`tool-route.json`).
- Clasificación general y guardrails (evaluado en suites como AG News, SST-2, BBH, Financial PhraseBank, JudgeBench, RAGTruth, WinoGrande, Banking77, MASSIVE 1.1 y DAIR Emotion).
- Clasificación de visión (evaluado en beans y cifar10).
- Razonamiento temporal sobre vídeo de 4 fotogramas.
- Capacidades multilingües en inglés y chino, con evaluación zero-shot en 20 idiomas sobre `sib200` (100,0% de precisión en la versión 4B y 9B según la model card).
- Soporte de tool calling y function calling a través del mecanismo de enrutamiento.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se menciona soporte de modo thinking, audio ni otras modalidades adicionales.

## Casos de uso

- Enrutamiento de herramientas en agentes: el modelo selecciona qué herramienta invocar ante una entrada de texto, imagen o vídeo en una sola pasada, con latencia de milisegundos en lugar de la generación completa de un JSON de llamada. Es adecuado porque la cabeza de lectura de 24 vías devuelve probabilidades calibradas directamente.
- Guardrails y moderación de contenido: clasificación de entradas de usuario en categorías de seguridad o política sin generar texto, lo que reduce la latencia y el coste computacional en pipelines de producción.
- Clasificación de imágenes en pipelines de visión: etiquetado de imágenes (evaluado en beans y cifar10 con 20/20 en la versión 9B) para tareas de triaje o filtrado previo a modelos generativos mayores.
- Razonamiento temporal sobre vídeo: análisis de secuencias de 4 fotogramas para detectar eventos o cambios temporales en aplicaciones de vigilancia, monitorización industrial o análisis de contenido.
- Clasificación de intenciones y sentimiento en atención al cliente: uso de la cabeza de lectura para enrutar consultas a departamentos o respuestas predefinidas, con evaluación en Banking77, MASSIVE 1.1 y DAIR Emotion.
- Detección de alucinaciones y verificación de respuestas: evaluación en RAGTruth y JudgeBench para integrar el modelo como juez o filtro en pipelines de generación aumentada por recuperación.
- Análisis financiero automatizado: clasificación de frases financieras (Financial PhraseBank) para triaje de noticias o informes.
- Despliegue en entornos con recursos limitados: la versión 9B en IQ3_XS ocupa 4.097,8 MiB de GGUF más 875,6 MiB de `mmproj`, lo que permite ejecutarla en GPUs de consumo y en CPU con `llama.cpp`.

## Benchmarks y rendimiento

Resultados publicados en la model card para la versión SonicJev-9B (cuantización IQ3_XS):

| Benchmark | SonicJev-9B | Original Jev (publicado) | SonicJev-0.8B | SonicJev-2B | SonicJev-4B | SonicJev-27B |
|---|---|---|---|---|---|---|
| Tool-Route (`eval.json`) | 11/11 (100,0%) | no disponible | 7/11 (63,6%) | 9/11 (81,8%) | 10/11 (90,9%) | 11/11 (100,0%) |
| General (`ag_news`+`sst2`) | 20/20 (100,0%) | no disponible | 16/20 (80,0%) | 18/20 (90,0%) | 19/20 (95,0%) | 19/20 (95,0%) |
| Vision (`beans`+`cifar10`) | 20/20 (100,0%) | no disponible | 20/20 (100,0%) | 19/20 (95,0%) | 19/20 (95,0%) | 20/20 (100,0%) |
| Video Temporal (4-frame) | 20/20 (100,0%) | no disponible | 20/20 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) | 20/20 (100,0%) |
| BBH | 64,6% | 94,3% | 45,8% | 60,4% | 54,2% | 72,9% |
| Financial PhraseBank | 62,0% | 77,0% | 32,0% | 48,0% | 62,0% | 74,0% |
| JudgeBench | 80,0% | 78,6% | 44,0% | 70,0% | 74,0% | 72,0% |
| RAGTruth | 40,0% | 77,3% | 38,0% | 44,0% | 38,0% | 68,0% |
| WinoGrande | 66,0% | 90,7% | 50,0% | 52,0% | 62,0% | 82,0% |
| JevBench (hard) | 24,0% | 74,1% | 26,0% | 22,0% | 24,0% | 34,0% |
| Banking77 | 22,0% | 80,3% | 32,0% | 42,0% | 22,0% | 34,0% |
| MASSIVE 1.1 | 84,0% | 81,7% | 56,0% | 54,0% | 72,0% | 88,0% |
| AG News | 98,0% | 91,0% | 90,0% | 98,0% | 94,0% | 98,0% |
| DAIR Emotion | 62,0% | 48,0% | 82,0% | 46,0% | 60,0% | 68,0% |

Rendimiento de inferencia publicado: A100 `pp512` de 4.020,6 tok/s para SonicJev-9B en IQ3_XS. La model card también reporta latencias comparativas en 8 hilos de CPU y RTX 4060 para los modelos 0.8B, 2B y 4B, pero no para la versión 9B.

## Requisitos de hardware

- VRAM estimada para inferencia: la versión 9B en IQ3_XS ocupa 4.097,8 MiB de GGUF más 875,6 MiB de `mmproj` (aproximadamente 5 GB en total); en IQ4_XS o safetensors la huella es mayor.
- GPU recomendadas: A100 (donde se reportan 4.020,6 tok/s en `pp512`), H100 y GPUs de consumo con al menos 6 GB de VRAM para la cuantización IQ3_XS.
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más de VRAM (por ejemplo, RTX 4060 en cuantización IQ3_XS), y también en CPU con `llama.cpp`.
- Opciones de despliegue: `llama.cpp`, `llama-server`, formatos GGUF nativos `qwen35`; compatible con endpoints de Hugging Face; la librería indicada es `transformers` para los pesos safetensors.
- Latencia y throughput estimados: 4.020,6 tok/s en `pp512` sobre A100 con IQ3_XS; no se han publicado datos de latencia por petición para la versión 9B en CPU o GPU de consumo (sí para las versiones 0.8B, 2B y 4B).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool-Route | General | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SonicJev-9B | 9B | no disponible | 11/11 (100,0%) | 20/20 (100,0%) | Apache 2.0 | Hugging Face, ModelScope, GGUF |
| SonicJev-4B | 4B | no disponible | 10/11 (90,9%) | 19/20 (95,0%) | Apache 2.0 | Hugging Face, ModelScope, GGUF |
| SonicJev-2B | 2B | no disponible | 9/11 (81,8%) | 18/20 (90,0%) | Apache 2.0 | Hugging Face, ModelScope, GGUF |
| Original Jev (publicado) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Cloudflare/clef-2 (profesor) | 57B | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no proporciona comparativas directas con modelos de la competencia (por ejemplo, otros modelos de enrutamiento o clasificación); las únicas referencias son el modelo profesor Cloudflare/clef-2 y la serie completa SonicJev de distintos tamaños.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al estar destilado de Cloudflare/clef-2 y entrenado sobre Qwen3.5-9B, puede heredar sesgos de ambos.
- Riesgo de alucinación: el modelo no genera texto libre, sino probabilidades sobre 24 vías; el riesgo se traslada a clasificaciones erróneas o mal calibradas, especialmente en las suites donde el rendimiento es bajo (JevBench hard 24,0%, Banking77 22,0%, RAGTruth 40,0%).
- Limitaciones de contexto o idioma: solo se declaran inglés y chino; no se especifica la longitud de contexto soportada. El rendimiento en tareas de razonamiento complejo (BBH 64,6%) es notablemente inferior al del modelo original Jev (94,3%).
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-9B y el profesor Cloudflare/clef-2 pueden tener condiciones adicionales que conviene verificar antes de producción.
- Caveats para producción: la cabeza de lectura de 24 vías está fijada a 24 categorías; para añadir o modificar herramientas será necesario reentrenar o ajustar la cabeza. Las cuantizaciones IQ2_XS e IQ3_XS pueden degradar la calibración en tareas fuera de las evaluadas. El modelo está pensado para decisión y enrutamiento, no para generación de texto libre de alta calidad.

## Enlaces

- Hugging Face: https://huggingface.co/orca-zhang/SonicJev-9B
- Repositorio GitHub: https://github.com/orca-zhang/SonicJev
- README en chino: https://github.com/orca-zhang/SonicJev/blob/master/README_zh.md
- ModelScope (serie SonicJev): https://modelscope.cn/models/orcazhang/SonicJev-2B
- Hugging Face SonicJev-2B: https://huggingface.co/orca-zhang/SonicJev-2B
- Licencia: https://github.com/orca-zhang/SonicJev/blob/master/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
