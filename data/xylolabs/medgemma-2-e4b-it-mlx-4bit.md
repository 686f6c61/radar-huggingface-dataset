# Xylolabs/medgemma-2-E4B-it-MLX-4bit

## Resumen

medgemma-2-E4B-it-MLX-4bit es una cuantizacion a 4 bits en formato MLX del modelo google/medgemma-2-E4B-it, un modelo multimodal de Google especializado en texto e imagen de ambito sanitario. Lo publica Xylolabs (Jiyong Youn) como derivado cuantizado del checkpoint oficial, orientado a ejecucion en Apple Silicon mediante las librerias mlx-lm y mlx-vlm. El modelo base pertenece a la familia MedGemma 2, construida sobre la arquitectura Gemma 4 sin modificaciones estructurales, y esta disenada para tareas clinicas de comprension de texto e imagen.

El modelo resuelve el problema de desplegar un modelo medico multimodal de tamano compacto (4B parametros efectivos) en hardware de consumo, manteniendo una fidelidad alta respecto al modelo BF16 original: la cuantizacion 4-bit reporta una divergencia KL de 0.0358 y un 94.4% de acuerdo top-1 en respuestas propias. Es relevante ahora porque la cuantizacion emplea OBS en dos pasadas con reajuste posterior de escalas y sesgos, mientras los codificadores de vision y audio permanecen en BF16, lo que preserva la calidad de las entradas multimodales.

El repositorio ocupa 5.2 GB y se distribuye en safetensors con pesos cuantizados a 4 bits. La licencia es la Health AI Developer Foundations Terms of Use de Google, con restricciones de uso especificas en la seccion 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (transformer multimodal, sin modificaciones sobre la base) |
| Parametros totales | 4B efectivos (variante E4B); recuento sin verificar |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX, OBS en dos pasadas); codificadores de vision y audio en BF16 |
| Idiomas soportados | no disponibles (la evaluacion de fidelidad incluye preguntas en ingles y coreano) |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es MedGemma 2 en su variante E4B (4B parametros efectivos), un checkpoint instruction-tuned multimodal construido sobre la arquitectura Gemma 4 sin cambios en la arquitectura base. MedGemma 2 es una actualizacion de la coleccion MedGemma entrenada para rendimiento en comprension de texto e imagen de dominio medico, y segun la model card pasa de respuesta multimodal pasiva a modelos con capacidad de razonamiento para flujos de trabajo clinicos. La familia se publica en dos variantes instruction-tuned: E4B (4B efectivos, multimodal compacto) y A4B (26B Mixture-of-Experts con 4B activos).

La cuantizacion de esta ficha la realiza Xylolabs sobre el checkpoint google/medgemma-2-E4B-it (commit 394ee9f08c07): el modelo de texto se cuantiza a 4 bits con OBS (Optimal Brain Surgeries) en dos pasadas y las escalas y sesgos se reajustan despues. Los codificadores de vision y audio se mantienen en BF16. El 25 de diciembre de 2026 se reemplazo model-00001-of-00002.safetensors con una calibracion sobre mas codigo y conversaciones, reduciendo la KL en respuestas propias de 0.0449 a 0.0358. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto y comprension de imagen (pipeline image-text-to-text).
- Razonamiento clinico y respuesta a preguntas medicas sobre texto e imagenes.
- Procesamiento de audio, ya que la model card menciona codificadores de audio mantenidos en BF16.
- Conversacion multi-turno (tag conversational).
- Capacidad de razonamiento destacada en la model card de MedGemma 2 como rasgo diferencial frente a MedGemma 1/1.5.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la evaluacion de fidelidad incluye ingles y coreano, pero no se confirma el conjunto de idiomas soportados.

## Casos de uso

- Resumen de hallazgos de imagen medica: el modelo recibe una imagen (por ejemplo, una radiografia) y un prompt textual y genera un resumen de hallazgos clave; la cuantizacion mantiene el codificador de vision en BF16 para no degradar la calidad de la entrada visual.
- Asistente clinico de apoyo a la documentacion: dado que es instruction-tuned y conversacional, puede gestionar interacciones multi-turno para redactar notas o resumir historiales a partir de texto e imagenes adjuntas.
- Evaluacion local en Apple Silicon para prototipado: con mlx-vlm y 5.14 GB de pesos, permite ejecutar un modelo medico multimodal en un Mac sin GPU dedicada, util para desarrolladores que iteran sobre prompts y pipelines antes de desplegar en servidor.
- Clasificacion y triaje de imagenes medicas en entornos con recursos limitados: al ser un modelo E4B compacto, encaja en despliegues edge o en portatiles para prefiltrar casos antes de derivarlos a revision humana.
- Generacion de codigo y conversaciones tecnicas: la recalibracion de diciembre de 2026 se hizo sobre mas codigo y conversaciones, lo que sugiere uso en tareas de asistencia tecnica ademas del dominio medico.
- Investigacion en IA sanitaria: como derivado cuantizado del checkpoint oficial, sirve para reproducir evaluaciones de fidelidad (KL y acuerdo top-1) y comparar regimenes de cuantizacion 3/4/6/8 bits sobre el mismo modelo base.

## Benchmarks y rendimiento

Los datos disponibles miden fidelidad de la cuantizacion frente al modelo BF16 (divergencia KL, menor es mejor, y acuerdo top-1), evaluados en una NVIDIA H200 sobre 120 preguntas en ingles y coreano, con WikiText-2 y texto held-out insertados como turno del modelo.

| Cuantizacion | Tamano | KL respuestas propias (top-1) | KL WikiText-2 (top-1) | KL held-out (top-1) |
|---|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 4.57 GB | 0.1411 (88.4%) | 0.1154 (85.2%) | 0.1122 (88.0%) |
| Xylolabs MLX 4-bit (esta ficha) | 5.14 GB | 0.0358 (94.4%) | 0.0313 (92.5%) | 0.0314 (93.4%) |
| Xylolabs MLX 6-bit | 7.02 GB | 0.0024 (98.4%) | 0.0027 (97.7%) | 0.0026 (98.0%) |
| Xylolabs MLX 8-bit | 8.89 GB | 0.0006 (99.4%) | 0.0011 (98.6%) | 0.0009 (98.8%) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: 5.14 GB de pesos en 4-bit; el repositorio completo ocupa 5.2 GB. Con overhead de ejecucion y cache KV, se recomienda al menos 8 GB de memoria unificada.
- GPU recomendadas: el formato es MLX, por lo que el destino principal es Apple Silicon (M1/M2/M3/M4 con memoria unificada). La evaluacion de fidelidad se realizo en NVIDIA H200, pero eso corresponde al modelo BF16 de referencia, no a la ejecucion MLX.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon; no esta pensado para GPU NVIDIA consumer en este formato.
- Opciones de despliegue: mlx-vlm y mlx-lm (libreria declarada: mlx). No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs medgemma-2-E4B-it-MLX-4bit | 4B efectivos | no disponible | MLX 4-bit | HAI-DEF Terms | 5.14 GB, KL 0.0358 |
| Xylolabs medgemma-2-E4B-it-MLX-3bit | 4B efectivos | no disponible | MLX 3-bit | HAI-DEF Terms | 4.57 GB, KL 0.1411 |
| Xylolabs medgemma-2-E4B-it-MLX-6bit | 4B efectivos | no disponible | MLX 6-bit | HAI-DEF Terms | 7.02 GB, KL 0.0024 |
| Xylolabs medgemma-2-E4B-it-MLX-8bit | 4B efectivos | no disponible | MLX 8-bit | HAI-DEF Terms | 8.89 GB, KL 0.0006 |
| google/medgemma-2-E4B-it (BF16) | 4B efectivos | no disponible | safetensors | HAI-DEF Terms | Referencia de fidelidad |

No se dispone de datos de modelos de otras familias (Llama, Qwen, etc.) en la informacion proporcionada para una comparativa cruzada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de dominio medico, cabe esperar sesgos propios de los datos clinicos de entrenamiento, pero no se documentan.
- Riesgo de alucinacion: no cuantificado; la model card no reporta tasas de alucinacion. En ambito clinico debe tratarse como herramienta de apoyo, no como sustituto de juicio medico.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible y el conjunto de idiomas soportados no se detalla; la evaluacion de fidelidad solo cubre ingles y coreano.
- Restricciones de licencia: los pesos estan sujetos a la Health AI Developer Foundations Terms of Use; las restricciones de la seccion 3.2 y la Prohibited Use Policy aplican a cualquiera que los use o redistribuya. No es una licencia permisiva tipo Apache o MIT.
- Caveat de produccion: el archivo model-00001-of-00002.safetensors fue reemplazado el 2026-12-25; si se descargo antes, hay que volver a descargarlo para obtener la calibracion actual (KL 0.0358 en lugar de 0.0449).
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion 4-bit introduce una perdida medible de fidelidad (94.4% de acuerdo top-1) frente al BF16; si la precision es critica, las variantes 6-bit u 8-bit reducen la KL en un orden de magnitud.
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente portable a stacks CUDA sin reconversion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-4bit
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Variante 3-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-3bit
- Variante 6-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-6bit
- Variante 8-bit: https://huggingface.co/Xylolabs/medgemma-2-E4B-it-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/medgemma-2-e4b-it-mlx-4bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Documentacion MedGemma: https://developers.google.com/health-ai-developer-foundations/medgemma
- Model Garden: https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2
- Coleccion MedGemma 2: https://huggingface.co/collections/google/medgemma-2
- GitHub MedGemma: https://github.com/google-health/medgemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/health/medgemma-2
- Blog de investigacion: https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers
