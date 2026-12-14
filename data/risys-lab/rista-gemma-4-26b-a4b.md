# RISys-Lab/RISTA-Gemma-4-26B-A4B

## Resumen

RISTA-Gemma-4-26B-A4B es un ajuste fino de google/gemma-4-26B-A4B-it desarrollado por RISys-Lab (Khalifa University, EAU) para inteligencia de amenazas ciberneticas (CTI, cyber threat intelligence). El modelo parte de la arquitectura multimodal de Gemma 4 y se entrena en cuatro etapas exclusivamente sobre texto: mid-training en dominio CTI con replay general, dos fases de supervised fine-tuning (respuestas directas y trazas de razonamiento) y una fase final de RL con GRPO y recompensas verificables de 200 pasos.

El objetivo es cubrir tareas CTI estructuradas: mapeo de CVE a tecnicas, tacticas y mitigaciones de MITRE ATT&CK, mapeo CVE a CWE y CAPEC, prediccion de vectores CVSS v3.1 y v4.0, atribucion y perfilado de actores de amenaza, escritura de reglas Sigma y extraccion de entidades CTI. El modelo conserva la arquitectura, el tokenizador y la longitud de contexto del modelo base, con pesos en bfloat16 y un total de 25.805.936.206 parametros.

Es relevante porque aplica un pipeline de post-entrenamiento completo (mid-training, SFT y RL con recompensas verificables) a un dominio muy tecnico, y porque publica los checkpoints intermedios para investigacion. La model card advierte que el modo thinking debe permanecer activo: con thinking desactivado y prompts JSON estrictos el rendimiento en razonamiento cae de forma severa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (hereda la del modelo base google/gemma-4-26B-A4B-it); detalles de capas y atencion no disponibles en la informacion proporcionada |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el nombre A4B sugiere un diseno MoE con aproximadamente 4B activos, pero no se confirma en la informacion disponible) |
| Longitud de contexto | no disponible de forma explicita; los ejemplos de despliegue usan max-model-len 32768 |
| Tipos de cuantizacion | pesos publicados en bfloat16; no se detallan otras cuantizaciones oficiales |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura, el tokenizador y la longitud de contexto de google/gemma-4-26B-A4B-it. El ajuste fino es completo (full fine-tuning) sobre texto en cuatro fases: (1) mid-training sobre texto de dominio CTI combinado con replay general para preservar capacidades; (2) SFT1 sobre respuestas CTI cortas y directas con thinking desactivado; (3) SFT2 sobre trazas de razonamiento CTI y generales con thinking activado; y (4) RL con GRPO y recompensas verificables durante 200 pasos. El conjunto de datos de entrenamiento es RISys-Lab/RISTA-Datasets.

Las tareas de entrenamiento incluyen mapeo de CVE a ATT&CK, CVE a CWE, CVE a CAPEC, prediccion de vectores CVSS v3.1 y v4.0, atribucion de actores, escritura de reglas Sigma y extraccion de entidades CTI. El entrenamiento y la evaluacion se hicieron solo con texto: la entrada de imagen no fue entrenada ni evaluada, pese a que el pipeline declarado sea image-text-to-text. El modelo se entreno con Halo 1.3.0 en el marco de la competicion White Circle Halo, track ft-gemma.

## Capacidades

- Generacion de texto y razonamiento paso a paso en modo thinking, que viene activado por defecto en la plantilla de chat del repositorio (enable_thinking por defecto a true).
- Mapeo de CVE a tecnicas, tacticas y mitigaciones de MITRE ATT&CK.
- Mapeo de CVE a CWE y a CAPEC.
- Prediccion de vectores CVSS v3.1 y v4.0.
- Atribucion y perfilado de actores de amenaza.
- Escritura de reglas de deteccion Sigma.
- Extraccion de entidades CTI.
- Respuestas conversacionales multi-turno con rol de sistema.
- No hay evidencia de soporte de tool calling ni de capacidades de agente en la informacion disponible.
- Capacidades multilingues limitadas al ingles.
- Capacidad de vision no entrenada ni evaluada, aunque la arquitectura base sea multimodal.

## Casos de uso

- Triaje de vulnerabilidades: dado un CVE, el modelo devuelve la tecnica ATT&CK, la debilidad CWE y el vector CVSS estimado, lo que permite clasificar y priorizar parches en un SOC con una sola llamada y salida JSON verificable.
- Enriquecimiento de alertas SIEM: integrado en un pipeline que recibe descripciones de procedimientos y devuelve la tecnica ATT&CK correspondiente, el modelo aporta contexto estructurado a alertas que de otro modo requeririan analisis manual.
- Generacion de reglas Sigma: a partir de una descripcion de comportamiento malicioso, el modelo redacta reglas de deteccion listas para revisar, lo que acelera la creacion de detecciones en equipos de threat detection engineering.
- Perfilado de actores de amenaza: el modelo sintetiza atribuciones y perfiles a partir de texto CTI, util para informes de inteligencia y para alimentar bases de conocimiento de actores.
- Extraccion de entidades CTI: procesamiento por lotes de informes y articulos para poblar un grafo de conocimiento con IOC, actores, campanas y tecnicas, aprovechando el modo thinking para tareas de razonamiento sobre texto largo.
- Asistente de analisis en mesa de ayuda de ciberseguridad: con la plantilla de chat y un rol de sistema de analista CTI, el modelo mantiene conversaciones multi-turno para resolver dudas sobre mapeos y vectores, siempre que se mantenga el thinking activado.
- Investigacion academica en post-entrenamiento de dominio: los checkpoints intermedios (MT, SFT1, SFT2) permiten estudiar el efecto de cada etapa sobre el rendimiento, aunque para produccion se recomienda este modelo final.

## Benchmarks y rendimiento

La model card incluye resultados parciales medidos con thinking activado, semillas 42, 43 y 44, y el mismo harness y scorer para ambos modelos. Los datos disponibles son:

| Benchmark | RISTA | Gemma base | Notas |
|---|---|---|---|
| MMLU-Pro (test completo, prompt JSON-only, thinking off) | 59,29 | 83,24 | Caida severa al forzar JSON sin thinking |
| MMLU-Pro (test completo, 5-shot chain-of-thought, thinking off) | 79,87 | 81,96 | Una semilla |
| MATH-500 (prompt estandar "reason step by step" con respuesta boxed, thinking off) | 89,4 | 94,2 | Una semilla |

La model card menciona una seccion de resultados sobre CTI-15 (15 conjuntos de test publicos de CTI) y habilidades generales, pero los valores numericos de esa tabla no estan incluidos en la informacion proporcionada. No se han publicado en la informacion disponible los resultados completos de CTI-15.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 52 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere GPUs de 80 GB o configuraciones multi-GPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o varias GPUs de 48 GB en paralelo; el repo ocupa 51,6 GB.
- No cabe en GPUs de consumo como RTX 4090 (24 GB) en bfloat16 sin cuantizacion; no se han publicado cuantizaciones oficiales GGUF ni AWQ/GPTQ en la informacion disponible.
- Opciones de despliegue documentadas: vLLM con `--reasoning-parser gemma4 --max-model-len 32768 --language-model-only`, y Transformers con `AutoModelForMultimodalLM` y `AutoProcessor`.
- Ajustes de muestreo recomendados: temperature 1.0, top_p 0.95, top_k 64; hasta 16.384 tokens nuevos, ya que las respuestas con thinking suelen ocupar varios miles de tokens.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RISTA-Gemma-4-26B-A4B | 25,8B | no disponible (ejemplos con 32.768) | Ajuste CTI sobre Gemma 4 | apache-2.0 | Hugging Face, checkpoints intermedios publicados |
| google/gemma-4-26B-A4B-it | 25,8B (aprox.) | el del base | Modelo general multimodal | licencia Gemma 4 | Hugging Face |
| RISTA-Gemma-4-26B-A4B-SFT2 | mismo que el base | el del base | Checkpoint intermedio de investigacion | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otros modelos especializados en CTI en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado solo con texto; la entrada de imagen no fue entrenada ni evaluada, por lo que no debe usarse como modelo de vision en produccion.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- Con thinking desactivado y prompts que exigen JSON estricto, el rendimiento en razonamiento cae drasticamente (59,29 frente a 83,24 en MMLU-Pro completo). La recomendacion del autor es mantener el thinking activado o evitar prompts JSON-only en tareas de razonamiento.
- Las respuestas con thinking pueden ocupar varios miles de tokens; hay que dimensionar max_tokens y la latencia en consecuencia.
- Riesgo de alucinacion en mapeos CTI: las salidas deben validarse contra fuentes oficiales (MITRE ATT&CK, NVD, FIRST) antes de usarse en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al derivar de un modelo general, puede heredar sesgos del base.
- La licencia apache-2.0 se acompania de un enlace a la licencia de Gemma 4 de Google; conviene revisar las condiciones de uso comercial del modelo base antes de desplegar.
- El modelo es un ajuste fino de investigacion (0 descargas, 0 likes en el momento de la ficha); no hay evidencia de uso en produccion ni de mantenimiento a largo plazo.
- El uso de la plantilla con contenido en formato de lista de partes de texto es importante: con cadenas planas la plantilla genera un espacio menos tras el system prompt y los prompts difieren de los evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint MT: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-MT
- Checkpoint SFT1: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT1
- Checkpoint SFT2: https://huggingface.co/RISys-Lab/RISTA-Gemma-4-26B-A4B-SFT2
- Dataset: https://huggingface.co/datasets/RISys-Lab/RISTA-Datasets
- Competicion White Circle Halo: https://whitecircle.com/halo/competition
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Perfil del autor: https://github.com/naufalso
