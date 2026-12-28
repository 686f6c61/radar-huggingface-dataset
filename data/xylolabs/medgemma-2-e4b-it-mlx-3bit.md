# Xylolabs/medgemma-2-E4B-it-MLX-3bit

## Resumen
`Xylolabs/medgemma-2-E4B-it-MLX-3bit` es una cuantización de 3 bits en formato MLX del modelo `google/medgemma-2-E4B-it`. Se trata de un modelo multimodal de tipo image-text-to-text desarrollado por Google a partir de la arquitectura Gemma 4, sin modificaciones estructurales respecto a la base. El checkpoint original está afinado con instrucciones y orientado a comprensión de texto e imagen en contexto sanitario. La versión distribuida por Xylolabs Inc. está pensada para ejecución local en Apple Silicon mediante `mlx-lm` y `mlx-vlm`.

La cuantización reduce el tamaño del repositorio a 4,6 GB (4,57 GB según la tabla de precisión del propio autor) mediante una técnica OBS en dos pasadas, manteniendo los encoders de visión y audio en BF16. El resultado es una alternativa de peso reducido para prototipado clínico, arnés de pruebas y despliegue en equipos con memoria limitada, con una degradación medible frente al modelo original en BF16: KL de 0,1411 y acuerdo top-1 del 88,4 % en respuestas propias.

Su relevancia actual es doble: por un lado, refleja la tendencia a adaptar modelos médicos multimodales a entornos locales de poca memoria; por otro, su licencia HAI-DEF impone restricciones de uso que obligan a revisar el marco legal antes de cualquier despliegue en producción sanitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal de la familia Gemma 4 (modelo base `google/medgemma-2-E4B-it`); encoder de visión y audio en BF16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (OBS en dos pasadas, escalas y sesgos reajustados) |
| Idiomas soportados | no disponibles |
| Licencia | health-ai-developer-foundations (Health AI Developer Foundations Terms of Use) |
| Formato de pesos | safetensors MLX (`model-00001-of-00001.safetensors`), librería `mlx` |

## Arquitectura y entrenamiento
El modelo base es MedGemma 2 en su variante de 4B multimodal (E4B), construida sobre Gemma 4 sin cambios en la arquitectura de la base. Se trata de un modelo de instrucciones que procesa simultáneamente texto e imagen, con pipeline `image-text-to-text`, y que según la model card upstream forma parte de una colección orientada a razonamiento clínico. La cuantización aplicada aquí no entrena un modelo nuevo: convierte los pesos del modelo original a 3 bits con OBS en dos pasadas y recalibra escalas y sesgos, dejando los encoders de visión y audio en BF16.

Los detalles concretos de entrenamiento del modelo base (número de tokens, composición del dataset, técnicas de alineación como RLHF o DPO) no están disponibles en la información proporcionada. La model card indica que la calibración de esta cuantización se ajustó con más código y conversaciones en una revisión posterior (2026-12-25), lo que redujo la divergencia KL en respuestas propias de 0,1695 a 0,1411.

## Capacidades
- Generación de texto y respuesta conversacional en formato imagen-texto, con pipeline `image-text-to-text`.
- Comprensión de imágenes con posibles fines clínicos: la model card upstream menciona comprensión de texto médico e imagen.
- Capacidad de razonamiento según la descripción de MedGemma 2 como modelo "reasoning-capable" orientado a flujos clínicos reales.
- Soporte de uso mediante `mlx-vlm`, que permite flujos de entrada con imagen y texto.
- Multilingüe declarado de forma indirecta en la evaluación: las mediciones de precisión usaron preguntas en inglés y coreano.
- Capacidades de vision y audio en los encoders originales, aunque no se detallan tareas específicas de audio en la información disponible.
- Tool calling y agentes multi-paso: no documentado en la información disponible.
- Modo de razonamiento extendido: no documentado en la información disponible.

## Casos de uso
- **Prototipado de asistentes de lectura de informes de imagen**: el modelo acepta una imagen y una pregunta textual a través de `mlx-vlm`, lo que permite construir un prototipo local que resuma hallazgos o dudas sobre una imagen médica sin salir del equipo.
- **Desarrollo en Apple Silicon con presupuesto de memoria ajustado**: con 4,57 GB de pesos en 3 bits, cabe en máquinas con GPU unificada y poca RAM, ideal para desarrollo y pruebas de integración de un modelo multimodal grande sin GPU dedicada.
- **Evaluación comparativa de cuantizaciones**: el autor publica KL y acuerdo top-1 frente a BF16 y a sus variantes 4, 6 y 8 bits, por lo que este checkpoint sirve como referencia práctica para medir el coste de cuantizar agresivamente.
- **Herramientas internas de formación y documentación clínica**: generación de resúmenes o preguntas de repaso a partir de material con imagen y texto en un entorno de aula o formación continuada, siempre bajo licencia HAI-DEF.
- **Investigación con modelos multimodal médicos en local**: uso en laboratorio para validar prompts, pipelines de preprocesado de imagen y protocolos de evaluación sin depender de API externas.
- **Pipelines de revisión asistida con agente**: si se integra en un flujo que combina extracción y preguntas sobre imágenes, el modelo puede servir como componente multimodal en una cadena más amplia; la model card sugiere un arranque automatizado con agentes de código.

## Benchmarks y rendimiento
La información proporcionada incluye una tabla de fidelidad de cuantización frente al modelo original en BF16, medida en NVIDIA H200:

| Cuantizacion | Tamano | KL respuestas propias (top-1) | KL WikiText-2 (top-1) | KL held-out (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4,57 GB | 0,1411 (88,4 %) | 0,1154 (85,2 %) | 0,1122 (88,0 %) |
| Xylolabs MLX 4-bit | 5,14 GB | 0,0358 (94,4 %) | 0,0313 (92,5 %) | 0,0314 (93,4 %) |
| Xylolabs MLX 6-bit | 7,02 GB | 0,0024 (98,45 %) | 0,0027 (97,7 %) | 0,0026 (98,0 %) |
| Xylolabs MLX 8-bit | 8,89 GB | 0,0006 (99,4 %) | 0,0011 (98,6 %) | 0,0009 (98,8 %) |

No se han publicado resultados de benchmarks clínicos ni de tareas médicas estándar (MMLU, HumanEval, GSM8K, MedQA, etc.) en la información disponible. Las métricas anteriores miden fidelidad a BF16, no calidad absoluta del modelo.

## Requisitos de hardware
- **VRAM / memoria unificada**: pesos de 4,57 GB en 3 bits; en Apple Silicon esa cifra se suma a la memoria de activaciones y tokenizer, por lo que 8 GB de memoria unificada es el mínimo práctico razonable y 16 GB da margen amplio.
- **GPU recomendadas**: Apple Silicon con memoria unificada de 8-16 GB o superior es el objetivo natural, ya que el formato es MLX. Las mediciones de precisión se hicieron en NVIDIA H200, pero esa GPU solo se usó como referencia para evaluar fidelidad al modelo BF16, no para ejecutar el MLX.
- **GPU de consumo**: cabe en cualquier Mac con Apple Silicon moderno; no es un formato estándar para GPUs NVIDIA ni AMD de consumo sin capa de conversión adicional.
- **Opciones de despliegue**: `mlx-vlm` y `mlx-lm`; el autor también publica un Model Zoo y una guía de arranque. No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Tamaño |
|---|---|---|---|---|---|
| Xylolabs MLX 3-bit (este) | no disponible | no disponible | 3 bits OBS | HAI-DEF | 4,57 GB |
| Xylolabs MLX 4-bit | no disponible | no disponible | 4 bits | HAI-DEF | 5,14 GB |
| Xylolabs MLX 6-bit | no disponible | no disponible | 6 bits | HAI-DEF | 7,02 GB |
| Xylolabs MLX 8-bit | no disponible | no disponible | 8 bits | HAI-DEF | 8,89 GB |
| `google/medgemma-2-E4B-it` (BF16 original) | no disponible | no disponible | BF16 | HAI-DEF | no disponible |

La información disponible solo permite comparar con el modelo original y con sus variantes de cuantización del mismo autor. Los resultados de fidelidad sitúan a la versión 3-bit como la menos precisa de las cuatro: su acuerdo top-1 es de aproximadamente 88 % frente al 98-99 % de 6 y 8 bits.

## Limitaciones y advertencias
- **Licencia restrictiva**: se rige por los Health AI Developer Foundations Terms of Use; la sección 3.2 y la Prohibited Use Policy aplican a cualquiera que use o redistribuya los pesos. Debe revisarse antes de cualquier uso comercial o clínico.
- **Pérdida de precisión**: frente al BF16, la cuantización 3-bit produce un KL de 0,1411 y un acuerdo top-1 del 88,4 % en respuestas propias; el error es sustancialmente mayor que en 4-bit (0,0358, 94,4 %). En tareas sensibles a detalle, esta degradación puede traducirse en respuestas incorrectas.
- **Riesgo de alucinación**: no hay benchmarks clínicos publicados que permitan acotar el riesgo en lectura de imágenes médicas, por lo que el modelo debe tratarse como componente de prototipado y no como diagnóstico.
- **No actualizado**: la model card advierte de que el archivo `model-00001-of-00001.safetensors` fue reemplazado el 2026-12-25; si se descargó antes, hay que volver a bajarlo para tener el reparado.
- **Contexto e idiomas no documentados**: ni la longitud de contexto ni la lista de idiomas soportados aparecen en la información disponible; la evaluación menciona solo inglés y coreano.
- **Sin soporte claro para tool calling o agentes**: la model card no documenta estas capacidades, por lo que no deben darse por asumidas en producción.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Model Zoo y guía de ejecución: https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-3bit/
- Repositorio mlx-vlm usado por el autor: https://github.com/Neywa-Labs/mlx-vlm
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Más variantes de cuantización: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit, https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit, https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Repositorio del proyecto de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Colección MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub de MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigación: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
- Documentación de MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Model card de MedGemma 1.5: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5
- Model card de MedGemma 1: https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1
