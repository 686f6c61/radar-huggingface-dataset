# Xylolabs/medgemma-2-E4B-it-MLX-3bit

## Resumen
MedGemma 2 E4B (E4B = "effective 4B") es un modelo multimodal instruction-tuned de Google, derivado de la arquitectura Gemma 4, especializado en comprensión de texto e imagen de dominio médico y construido para flujos de trabajo clínicos reales. Su variante E4B apunta a despliegues en el borde, dispositivos móviles y entornos con memoria limitada, y se publica junto a una variante MoE de 26B (A4B) orientada a servidor.

Este repositorio concreto, `Xylolabs/medgemma-2-E4B-it-MLX-3bit`, es una cuantización de 3 bits en formato MLX de `google/medgemma-2-E4B-it`, realizada por Xylolabs Inc. mediante cuantización OBS en dos pasadas, con reajuste posterior de escalas y sesgos. Los codificadores de visión y audio permanecen en BF16, lo que reduce a 4,57 GB el peso del texto y hace viable ejecutar el modelo multimodal en Apple Silicon con memoria unificada.

La relevancia práctica es doble: por un lado, acerca un modelo clínico multimodal con razonamiento y soporte de audio/visión a hardware de consumo (portátiles Mac); por otro, la licencia Health AI Developer Foundations impone restricciones de uso que todo desarrollador debe revisar antes de integrarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Gemma 4 multimodal (texto + visión + audio), sin modificaciones sobre la arquitectura base de Gemma 4 |
| Parámetros totales | 4B efectivos (tamaño "E4B"); el recuento exacto de parámetros no está verificado en la ficha del repositorio |
| Parámetros activos | No disponible (la variante MoE del mismo lanzamiento es A4B de 26B; este repo corresponde a la variante densa E4B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 3 bits MLX (cuantización OBS en dos pasadas con reajuste de escalas y sesgos); codificadores de visión y audio en BF16 |
| Idiomas soportados | No disponible en la ficha (evaluaciones de precisión realizadas en inglés y coreano) |
| Licencia | Health AI Developer Foundations Terms of Use (Google), con restricciones de uso en la sección 3.2 |
| Formato de pesos | MLX safetensors (tamaño de pesos de texto: 4,57 GB) |

## Arquitectura y entrenamiento
El modelo base es la variante E4B de MedGemma 2, construida sobre Gemma 4 sin cambios en la arquitectura subyacente. Es un modelo multimodal instruction-tuned que acepta texto, imagen y audio: el pipeline declarado es `image-text-to-text`, y el repositorio confirma la presencia de codificadores de visión y audio que, en esta cuantización, se mantienen en BF16 para no degradar la percepción visual y auditiva.

El proceso de cuantización de Xylolabs se aplica solo al modelo de texto, en dos pasadas con OBS (Optimized Bit Search) y reajuste posterior de escalas y sesgos. La calibración se realizó sobre un corpus de texto más amplio y con más código y conversaciones que las versiones anteriores del cuantizador, y se midió la divergencia KL respecto al modelo BF16 de referencia (ejecutado en una NVIDIA H200), con evaluaciones propias sobre 120 preguntas en inglés y coreano, además de WikiText-2 y texto retenido insertado como turno del modelo. El detalle de los datos de preentrenamiento originales de MedGemma 2 (volumen de tokens, composición del dataset, uso de RLHF/DPO) no está disponible en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento multimodal en dominio médico: se describe como un paso de respuesta pasiva a modelos con capacidad de razonamiento para flujos clínicos.
- Comprensión de imagen médica: el pipeline es image-text-to-text y los codificadores de visión se conservan en BF16 (útil para resúmenes de hallazgos de imagen, por ejemplo "Summarize key imaging findings for pneumonia").
- Comprensión de audio: los codificadores de audio también permanecen en BF16, por lo que el modelo conserva entrada de audio.
- Uso conversacional instruction-tuned con etiquetas think, según la naturaleza de razonamiento descrita en la ficha.
- Soporte multilingüe: no disponible explícitamente; las evaluaciones de la cuantización se hicieron en inglés y coreano.
- Compatibilidad con `mlx-lm` y `mlx-vlm`, lo que habilita ejecución en Apple Silicon.
- Tool calling / function calling y soporte de agentes: no disponible en la información proporcionada.

## Casos de uso
- Asistente de lectura de imágenes médicas en entornos con poca memoria: ejecutar el modelo con `mlx-vlm` en un Mac para obtener resúmenes estructurados de hallazgos radiológicos en 4,57 GB de pesos, sin GPU dedicada.
- Aplicaciones clínicas de borde y móviles: la variante E4B se diseñó explícitamente para despliegue en el borde y dispositivos móviles, por lo que aplica a apps de triaje o preconsulta que corren en hardware local con memoria unificada.
- Prototipado rápido de productos sanitarios: desarrolladores que validan una idea de asistente clínico pueden usar el cuantizado de 3 bits para iterar en local antes de escalar a la variante A4B de 26B en servidor.
- Integración con agentes de código: la model card incluye un flujo "Slowstart for humans" y un prompt para agentes de codificación que ejecutan el modelo en `mlx-vlm`, adecuado para pruebas automáticas de pipelines multimodales.
- Investigación reproducible sobre cuantización: los datos de KL y concordancia top-1 permiten usar este repo como caso de estudio de la degradación de un modelo multimodal al pasar a 3 bits (KL propia 0,1411 frente a 0,0358 en 4 bits).
- Asistencia a la documentación clínica a partir de audio: dado que el codificador de audio permanece en BF16, el modelo puede consumir grabaciones de consulta junto con texto para extraer resúmenes, dentro de los términos de uso de HAI-DEF.
- Evaluación comparativa de modelos médicos abiertos: la familia de cuantizaciones (3/4/6/8 bits) permite medir el compromiso entre tamaño (4,57 a 8,89 GB) y fidelidad respecto a BF16.

## Benchmarks y rendimiento
Los datos publicados comparan cuantizaciones del mismo modelo base, no con otros modelos. La métrica es divergencia KL respecto a BF16 (menor es mejor) y concordancia top-1, medida sobre respuestas propias (120 preguntas en inglés y coreano), WikiText-2 y texto retenido insertado como turno del modelo.

| Cuantización | Tamaño | KL respuestas propias (top-1) | KL WikiText-2 (top-1) | KL texto retenido (top-1) | Answer check |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit (este repo) | 4,57 GB | 0,1411 (88,4 %) | 0,1154 (85,2 %) | 0,1122 (88,0 %) | 7/7 |
| Xylolabs MLX 4-bit | 5,14 GB | 0,0358 (94,4 %) | 0,0313 (92,5 %) | 0,0314 (93,4 %) | 7/7 |
| Xylolabs MLX 6-bit | 7,02 GB | 0,0024 (98,4 %) | 0,0027 (97,7 %) | 0,0026 (98,0 %) | 7/7 |
| Xylolabs MLX 8-bit | 8,89 GB | 0,0006 (99,4 %) | 0,0011 (98,6 %) | 0,0009 (98,8 %) | 7/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Inferencia en Apple Silicon con `mlx-lm` / `mlx-vlm` y memoria unificada; no se publican requisitos de VRAM para CUDA.
- Tamaño de pesos del texto cuantizado: 4,57 GB. Los codificadores de visión y audio se mantienen en BF16, por lo que el total en memoria será superior a esa cifra.
- El repositorio completo ocupa 9,2 GB, lo que ha de tenerse en cuenta en el almacenamiento de descarga.
- Cabe en equipos de consumo con memoria unificada: la ficha lo posiciona explícitamente para "setups with little memory" al estar por debajo de 4,5 bits por peso.
- Opciones de despliegue: `mlx-vlm` (comando `python -m mlx_vlm.generate --model Xylolabs/medgemma-2-E4B-it-MLX-3bit --prompt ...`) y `mlx-lm`. No se indican soportes de vLLM, llama.cpp, Ollama o TGI para estos pesos MLX.
- Para referencia de cuantización: las mediciones de precisión se realizaron en una NVIDIA H200, pero con el modelo BF16 de origen, no con estos pesos.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MedGemma 2 E4B MLX 3-bit (este repo) | 4B efectivos | No disponible | KL propia 0,1411; top-1 88,4 % (vs. BF16) | HAI-DEF Terms of Use | Hugging Face, MLX |
| Google MedGemma 2 E4B-it (BF16) | 4B efectivos | No disponible | Referencia de las mediciones | HAI-DEF Terms of Use | Hugging Face, Model Garden |
| Google MedGemma 2 A4B-it (MoE) | 26B totales | No disponible | No disponible | HAI-DEF Terms of Use | Hugging Face |
| Xylolabs MedGemma 2 E4B MLX 4-bit | 4B efectivos | No disponible | KL propia 0,0358; top-1 94,4 % | HAI-DEF Terms of Use | Hugging Face, MLX |

No se han facilitado comparaciones con modelos de otros proveedores; no disponible.

## Limitaciones y advertencias
- Licencia restrictiva: los pesos están bajo los Health AI Developer Foundations Terms of Use, cuyas restricciones de uso (sección 3.2) y Prohibited Use Policy aplican a cualquiera que los use o redistribuya. No es una licencia permisiva de uso comercial sin condiciones.
- Degradación significativa por cuantización: la KL propia es de 0,1411 y la concordancia top-1 del 88,4 %, sensiblemente peor que 4 bits (0,0358 y 94,4 %). Para uso clínico real conviene valorar 4 bits o superior.
- Riesgo de alucinación: es un modelo de lenguaje médico; cualquier salida debe validarse por profesionales. Los términos HAI-DEF exigen condiciones de supervisión.
- Sesgos: los datos de evaluación de la cuantización son pequeños (120 preguntas, inglés y coreano) y no se han publicado evaluaciones de sesgo ni de robustez clínica.
- Idiomas: no se declara lista oficial de idiomas; el soporte multilingüe no está garantizado más allá de los dos idiomas evaluados.
- Longitud de contexto no documentada en la información disponible, lo que impide planificar conversaciones largas con margen.
- Tool calling, soporte de agentes y razonamiento multi-paso no están confirmados en la ficha; no asumir su disponibilidad.
- Los pesos MLX solo son utilizables en el ecosistema Apple/Metal; para despliegue en CUDA habrá que recurrir al modelo base o a otras cuantizaciones.
- Modificado respecto al original: los pesos han sido modificados por Jiyong Youn (hletrd), Xylolabs Inc.; consultar el fichero NOTICE para trazar los cambios.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-3bit/
- Repositorio mlx-vlm de Neywa-Labs: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio Xylolabs de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Términos de la licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentación de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- Repositorio GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Paper Gemma: https://arxiv.org/abs/2403.08295
