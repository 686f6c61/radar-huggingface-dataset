# RISys-Lab/RISTA-Gemma-4-26B-A4B

## Resumen

RISTA-Gemma-4-26B-A4B es un ajuste fino de google/gemma-4-26B-A4B-it desarrollado por RISys-Lab (Khalifa University, EAU) para inteligencia de amenazas ciberneticas (CTI). El modelo parte de la arquitectura Gemma 4 de Google, con 25.805.936.206 parametros totales y una configuracion MoE (la nomenclatura A4B indica aproximadamente 4.000 millones de parametros activos), y se distribuye en safetensors en bfloat16 bajo licencia Apache 2.0.

El entrenamiento se realizo en cuatro fases de ajuste completo sobre texto: mid-training con texto de dominio CTI y replay general, SFT sobre respuestas CTI cortas con el modo de razonamiento desactivado, SFT sobre trazas de razonamiento CTI y generales con el modo de razonamiento activado, y 200 pasos de RL con GRPO y recompensas verificables. Las tareas cubiertas incluyen mapeo de CVE, reglas de deteccion y descripciones de procedimientos a tecnicas, tacticas y mitigaciones de MITRE ATT&CK, mapeo CVE a CWE, prediccion de vectores CVSS v3.1 y v4.0, mapeo CAPEC, atribucion y perfiles de actores de amenaza, escritura de reglas Sigma y extraccion de entidades CTI.

Es relevante porque ofrece un modelo especializado en CTI con modo de razonamiento activado por defecto y resultados medidos frente al modelo base, publicado junto a checkpoints intermedios de investigacion. Aunque la pipeline declarada es image-text-to-text, el autor indica explicitamente que el entrenamiento y la evaluacion fueron solo de texto y que la entrada de imagen no se entreno ni se evaluo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de google/gemma-4-26B-A4B-it; detalles internos no disponibles) |
| Parametros totales | 25.805.936.206 |
| Parametros activos | Aproximadamente 4.000 millones (segun la nomenclatura A4B; cifra exacta no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (la configuracion de ejemplo de vLLM usa max-model-len 32768) |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 (enlace a la licencia de Gemma 4 en ai.google.dev) |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura, el tokenizador y la longitud de contexto del modelo base google/gemma-4-26B-A4B-it, una arquitectura de mezcla de expertos (MoE) con 25.805.936.206 parametros totales. El ajuste fino fue completo (full fine-tuning) y exclusivamente sobre texto, en cuatro etapas: mid-training con texto del dominio CTI mas replay general; SFT1 sobre respuestas CTI cortas y directas con el modo de razonamiento desactivado; SFT2 sobre trazas de razonamiento CTI y generales con el modo de razonamiento activado; y RL con GRPO y recompensas verificables durante 200 pasos. El entrenamiento se realizo con Halo 1.3.0 en el marco de la competicion White Circle Halo, track ft-gemma.

Las tareas de entrenamiento abarcan mapeo de CVE, reglas de deteccion y descripciones de procedimientos a tecnicas, tacticas y mitigaciones de MITRE ATT&CK; mapeo de CVE a CWE; prediccion de vectores CVSS v3.1 y v4.0; mapeo CAPEC; atribucion y perfiles de actores de amenaza; escritura de reglas Sigma; y extraccion de entidades CTI. La plantilla de chat del repositorio activa el modo de razonamiento por defecto (enable_thinking vale true), de modo que no requiere argumentos adicionales. Los ajustes de muestreo recomendados son temperature 1.0, top_p 0.95 y top_k 64, con hasta 16.384 tokens nuevos en las evaluaciones.

## Capacidades

- Generacion de texto y razonamiento paso a paso con modo de razonamiento activado por defecto (etiquetas think gestionadas por la plantilla de chat).
- Razonamiento cibernetico especializado: mapeo a MITRE ATT&CK (tecnicas, tacticas, mitigaciones), mapeo CVE a CWE, prediccion de vectores CVSS v3.1 y v4.0, mapeo CAPEC.
- Escritura de reglas de deteccion Sigma y extraccion de entidades CTI.
- Atribucion y generacion de perfiles de actores de amenaza.
- Capacidades generales heredadas del modelo base: MMLU-Pro y MATH-500 evaluados en la model card (con modo de razonamiento desactivado, 79,87 frente a 81,96 en MMLU-Pro 5-shot CoT y 89,4 frente a 94,2 en MATH-500).
- Conversacion multiturno mediante plantilla de chat compatible con transformers y con el servidor OpenAI-compatible de vLLM.
- Salida en JSON cuando el prompt lo solicita, aunque con perdida de precision en tareas de razonamiento si se fuerza JSON estricto con el modo de razonamiento desactivado.
- Capacidad multimodal de imagen: la pipeline declarada es image-text-to-text, pero el autor indica que la imagen no se entreno ni se evaluo.
- No se documenta soporte explicito de tool calling, function calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Triaje de alertas SOC: el modelo mapea descripciones de procedimientos y reglas de deteccion a tecnicas y tacticas de MITRE ATT&CK, lo que permite clasificar alertas de forma automatica y consistente en pipelines de seguridad.
- Enriquecimiento de vulnerabilidades: a partir de un identificador CVE, el modelo predice el mapeo a CWE y el vector CVSS v3.1 o v4.0, util para priorizar parches en gestion de vulnerabilidades.
- Generacion de reglas Sigma: el modelo redacta reglas de deteccion Sigma a partir de descripciones de comportamiento malicioso, integrable en flujos de ingenieria de deteccion.
- Extraccion de entidades CTI: procesamiento de informes de amenazas para extraer indicadores, actores, campanas y tecnicas, alimentando bases de conocimiento de inteligencia.
- Perfilado y atribucion de actores: generacion de perfiles de grupos de amenaza y atribucion de campanas a partir de descripciones de TTP, con modo de razonamiento activado para tareas de analisis.
- Asistente de analisis CTI conversacional: despliegue via vLLM con el parser de razonamiento gemma4 para separar el razonamiento de la respuesta final en un asistente multi-turno para analistas.
- Evaluacion de tareas generales de razonamiento: el modelo mantiene un rendimiento cercano al base en MMLU-Pro y MATH-500 con prompts estandar, por lo que puede usarse como modelo general con especializacion CTI.

## Benchmarks y rendimiento

La model card presenta resultados medidos con el modo de razonamiento activado, semillas 42, 43 y 44 (una respuesta por item y semilla, puntuaciones promediadas por semilla), con el mismo harness y scorer para ambos modelos. Las diferencias se calculan por pares sobre items con 2 errores estandar entre parentesis. La seccion de resultados publicos CTI-15 aparece truncada en la informacion proporcionada, por lo que no se pueden reproducir las cifras de CTI-15.

| Benchmark | RISTA-Gemma-4-26B-A4B | Gemma 4 26B-A4B base | Condiciones |
|---|---|---|---|
| MMLU-Pro (test completo, 5-shot CoT oficial) | 79,87 | 81,96 | Razonamiento desactivado, una semilla |
| MATH-500 (prompt estandar "reason step by step" con respuesta en caja) | 89,4 | 94,2 | Razonamiento desactivado, una semilla |
| MMLU-Pro (test completo, prompt JSON-only) | 59,29 | 83,24 | Razonamiento desactivado, una semilla |
| CTI-15 (15 conjuntos de test publicos de CTI) | No disponible (seccion truncada) | No disponible | Razonamiento activado |

## Requisitos de hardware

- VRAM estimada para inferencia: con 25.805.936.206 parametros en bfloat16, los pesos ocupan aproximadamente 51,6 GB (tamano del repo), por lo que se necesita al menos una GPU de 80 GB para cargar los pesos completos en bfloat16, mas margen para KV cache y activaciones.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para despliegue en bfloat16 sin cuantizar. No se dispone de datos de cuantizacion publicados para estimar requisitos en GPUs consumer.
- GPU consumer: no cabe en GPUs consumer de 24 GB en bfloat16 sin cuantizacion, y no se publican pesos GGUF ni cuantizaciones alternativas.
- Opciones de despliegue: vLLM con el parser de razonamiento gemma4 (comando documentado con max-model-len 32768 y language-model-only) y transformers con AutoProcessor y AutoModelForMultimodalLM. No se documenta soporte de llama.cpp, Ollama ni TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada. Las evaluaciones permitian hasta 16.384 tokens nuevos y las respuestas con razonamiento suelen ocupar varios miles de tokens, lo que implica costes de generacion elevados.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Especializacion | Disponibilidad |
|---|---|---|---|---|---|
| RISTA-Gemma-4-26B-A4B | 25.805.936.206 (MoE, ~4B activos) | No disponible (ejemplo con 32768) | Apache 2.0 | CTI (MITRE ATT&CK, CVE/CWE, CVSS, Sigma) | Hugging Face, 60 descargas, 0 likes |
| google/gemma-4-26B-A4B-it | No disponible | No disponible | Licencia Gemma 4 | General multimodal | Modelo base en Hugging Face |
| RISTA-Gemma-4-26B-A4B-MT | No disponible | No disponible | Apache 2.0 | Checkpoint intermedio de investigacion (mid-training) | Hugging Face |
| RISTA-Gemma-4-26B-A4B-SFT1 | No disponible | No disponible | Apache 2.0 | Checkpoint intermedio (SFT con razonamiento desactivado) | Hugging Face |
| RISTA-Gemma-4-26B-A4B-SFT2 | No disponible | No disponible | Apache 2.0 | Checkpoint intermedio (SFT con razonamiento activado) | Hugging Face |

No se dispone de datos de benchmarks de modelos CTI alternativos en la informacion proporcionada para una comparativa de rendimiento.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado solo en ingles; no hay soporte multilingue documentado.
- Aunque la pipeline declarada es image-text-to-text, la entrada de imagen no se entreno ni se evaluo; no debe asumirse capacidad visual fiable.
- Con el modo de razonamiento desactivado y prompts que exigen JSON estricto, la precision cae notablemente en tareas de razonamiento (59,29 frente a 83,24 en MMLU-Pro). El autor recomienda no usar JSON-only en tareas de razonamiento con razonamiento desactivado.
- El modo de razonamiento activado genera respuestas de varios miles de tokens, con el consiguiente coste de latencia y tokens; las evaluaciones permitian hasta 16.384 tokens nuevos.
- Riesgo de alucinacion en tareas CTI: no se documentan tasas de alucinacion ni verificacion de salidas; las predicciones de mapeo a ATT&CK, CWE o vectores CVSS deberian validarse antes de uso en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 con enlace a la licencia de Gemma 4; deben revisarse las condiciones de la licencia del modelo base para uso comercial.
- El modelo tiene 60 descargas y 0 likes en el Hub, con fecha de creacion en diciembre de 2026; el ecosistema de herramientas y validacion independiente es limitado.
- Los resultados publicados usan un harness que solicita un unico objeto JSON por tarea, lo que puede no reflejar el rendimiento en prompts libres.
- El despliegue en transformers requiere pasar el contenido de los mensajes como lista de partes de texto para replicar la plantilla usada en las evaluaciones; con cadenas simples la plantilla difiere ligeramente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint MT: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-MT
- Checkpoint SFT1: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT1
- Checkpoint SFT2: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT2
- Dataset: https://huggingface.co/datasets/RISys-Lab/RISTA-Datasets
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Perfil del autor: https://github.com/naufalso
