# Thinking-Space/OneShot-OPD-Math-OLMo-3-7B

## Resumen

OneShot-OPD-Math-OLMo-3-7B es un modelo de lenguaje de 7.298 millones de parametros desarrollado por Thinking-Space, obtenido mediante destilacion on-policy (On-Policy Distillation, OPD) a partir de OLMo-3-7B-Instruct (profesor) hacia OLMo-3-7B-Instruct-DPO (estudiante). El proceso de entrenamiento utiliza un unico prompt de dificultad media, identificado como `t22`, extraido del dataset DAPO-Math-17k y exportado en el paso 300, durante 300 pasos de optimizacion con 64 rollouts por paso y una tasa de aprendizaje de 1e-6 con AdamW.

El modelo esta especializado en razonamiento matematico y resuelve problemas de aritmetica, algebra y competiciones tipo AMC o AIME mediante cadenas de razonamiento paso a paso con respuesta final en formato `\boxed{}`. Su relevancia reside en que demuestra que la destilacion on-policy puede producir mejoras sustanciales en capacidades de razonamiento con un unico ejemplo de entrenamiento, lo que reduce drasticamente el coste computacional frente a pipelines de RLHF o destilacion clasica con datasets masivos.

La arquitectura subyacente corresponde a la familia OLMo 3 de AI2 (transformer decoder-only), con pesos en formato safetensors, licencia Apache 2.0 y soporte exclusivo para ingles. El repositorio ocupa 14,6 GB y esta disponible en Hugging Face con 201 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia OLMo 3 de AI2) |
| Parametros totales | 7.298.011.136 (aproximadamente 7,3 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el entrenamiento uso un maximo de 1.024 tokens de prompt y 7.168 de respuesta |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors; compatible con cuantizacion via transformers/bitsandbytes y conversiones a GGUF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OLMo 3 de AI2, un transformer decoder-only denso de aproximadamente 7,3 mil millones de parametros. El punto de partida es OLMo-3-7B-Instruct-DPO, un checkpoint ya ajustado con DPO para alineamiento instruccional. Sobre ese estudiante se aplica destilacion on-policy (OPD) con OLMo-3-7B-Instruct como profesor, muestreando tokens del estudiante y minimizando la divergencia frente a la distribucion del profesor.

La innovacion tecnica principal es el regimen "one-shot": el entrenamiento utiliza un unico prompt de dificultad media (`t22`) del dataset DAPO-Math-17k, exportado en el paso 300. Se ejecutan 300 pasos con 64 rollouts por paso y una tasa de aprendizaje de 1e-6 con AdamW. Los limites de secuencia son 1.024 tokens de prompt y 7.168 tokens de respuesta. El articulo asociado, "Rethinking On-Policy Distillation of Large Language Models II: One Training Example" (arXiv:2609.04172), documenta el metodo y los resultados. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron etapas adicionales de RLHF o DPO tras la destilacion.

## Capacidades

- Generacion de texto en ingles con estilo conversacional (chat template aplicado via `apply_chat_template`).
- Razonamiento matematico paso a paso, con respuestas finales en formato `\boxed{}`.
- Resolucion de problemas de algebra, aritmetica y competiciones tipo MATH-500, AMC 2023 y AIME 2025.
- Cadenas de razonamiento largas: el modelo fue entrenado con respuestas de hasta 7.168 tokens, y la generacion de ejemplo usa `max_new_tokens=16384`.
- Soporte de conversaciones multi-turno mediante el chat template de OLMo 3.
- Capacidad de seguir instrucciones de formato (por ejemplo, "put your final answer within `\boxed{}`").
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion proporcionada.
- Capacidad multilingue limitada: solo ingles declarado.

## Casos de uso

- Tutoria matematica automatizada: el modelo puede recibir un problema de algebra o calculo y devolver una solucion paso a paso con la respuesta final en `\boxed{}`, gracias a su entrenamiento especifico en cadenas de razonamiento matematico.
- Generacion de problemas resueltos para plataformas educativas: util para producir soluciones detalladas de ejercicios de secundaria y competiciones, con la estructura de razonamiento que espera el alumnado.
- Evaluacion de razonamiento en pipelines de investigacion: sirve como baseline destilado para comparar tecnicas de OPD frente a modelos entrenados con RLHF o destilacion clasica, dado que el articulo reporta resultados en MATH-500, AMC 2023 y AIME 2025.
- Asistente de resolucion de problemas en entornos de estudio: integrable via transformers con `device_map="auto"` para prototipos de aplicaciones de chat educativo en ingles.
- Generacion de datos sinteticos de razonamiento matematico: el modelo puede producir trazas de solucion que luego se filtran y se usan para entrenar modelos mas pequenos o para aumentar datasets de matematicas.
- Verificacion de soluciones candidatas: dado un problema y una solucion propuesta, el modelo puede razonar sobre los pasos y emitir una respuesta final, util en pipelines de evaluacion automatica de ejercicios.
- Prototipado de agentes de razonamiento en ingles: aunque no se documenta tool calling, su formato conversacional y su capacidad de razonamiento largo permiten usarlo como nucleo de un agente que orquesta llamadas externas desde el codigo del usuario.

## Benchmarks y rendimiento

| Benchmark | Estudiante base (OLMo-3-7B-Instruct-DPO) | OneShot-OPD-Math-OLMo-3-7B | Profesor (OLMo-3-7B-Instruct) |
|---|---:|---:|---:|
| MATH-500 | 79,65 | 87,83 | 90,70 |
| AMC 2023 | 61,88 | 76,88 | 80,30 |
| AIME 2025 | 17,50 | 29,17 | 32,10 |
| Media (MATH-500, AMC 2023) | 70,77 | 82,36 | 85,50 |

Los datos provienen de la model card del autor. La mejora media entre el estudiante base y el modelo destilado es de 11,59 puntos en la media de MATH-500 y AMC 2023, y el modelo destilado se aproxima al profesor con una diferencia de 3,14 puntos en esa misma media.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 14,6 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica se recomienda al menos 18-24 GB de VRAM para secuencias largas (hasta 7.168 tokens de respuesta).
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 7,3 GB de pesos, alrededor de 10-12 GB totales con overhead.
- VRAM estimada con cuantizacion de 4 bits: aproximadamente 3,7 GB de pesos, alrededor de 6-8 GB totales, viable en GPUs consumer de gama alta.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en bf16 con secuencias largas; RTX 4090 (24 GB) es suficiente en bf16 para respuestas de hasta varios miles de tokens y holgada en 8 bits.
- GPUs consumer: cabe en RTX 4090 (24 GB) en bf16 y en RTX 3090 (24 GB); en 4 bits puede ejecutarse en GPUs de 8-12 GB como RTX 4070 o RTX 3060 Ti, con limitaciones de longitud de contexto.
- Opciones de despliegue: transformers (metodo documentado en la model card), vLLM y TGI para serving en produccion, llama.cpp/Ollama tras conversion a GGUF (no se proporciona GGUF oficial en el repositorio).
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion de ejemplo usa `max_new_tokens=16384`, lo que sugiere que las respuestas pueden ser muy largas y, por tanto, con latencias altas en GPUs consumer.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | AMC 2023 | AIME 2025 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| OneShot-OPD-Math-OLMo-3-7B | 7,3 B | No disponible | 87,83 | 76,88 | 29,17 | Apache 2.0 | Hugging Face |
| OLMo-3-7B-Instruct-DPO (estudiante base) | 7,3 B | No disponible | 79,65 | 61,88 | 17,50 | Apache 2.0 | Hugging Face |
| OLMo-3-7B-Instruct (profesor) | 7,3 B | No disponible | 90,70 | 80,30 | 32,10 | Apache 2.0 | Hugging Face |

La comparativa se limita a los tres modelos documentados en la model card. No se dispone de datos de benchmarks de otros modelos de 7 B en la informacion proporcionada para ampliar la tabla sin inventar cifras.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; el rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera inferior.
- La destilacion se realizo con un unico prompt (`t22`) de dificultad media; el modelo puede mostrar un ajuste excesivo a ese estilo de problema y degradarse en dominios matematicos distintos (geometria avanzada, analisis, probabilidad) o en tareas no matematicas.
- Riesgo de alucinacion en pasos intermedios de razonamiento: aunque la respuesta final sea correcta en muchos casos, las trazas pueden contener errores logicos no detectados.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.
- La longitud de contexto efectiva no esta declarada; el entrenamiento uso 1.024 tokens de prompt y 7.168 de respuesta, por lo que contextos muy largos pueden degradar la calidad.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los modelos base (OLMo 3 de AI2) y del dataset DAPO-Math-17k antes de redistribuir derivados.
- No se han publicado evaluaciones de sesgo, seguridad ni robustez frente a prompts adversarios.
- El modelo tiene 201 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion con soporte comunitario limitado.
- El articulo asociado (arXiv:2609.04172) y el repositorio de GitHub son la referencia principal; conviene verificar su disponibilidad y vigencia antes de basar decisiones de produccion en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thinking-Space/OneShot-OPD-Math-OLMo-3-7B
- Articulo: https://arxiv.org/abs/2609.04172 (PDF: https://arxiv.org/pdf/2609.04172)
- Pagina del articulo en Hugging Face: https://huggingface.co/papers/2609.04172
- Repositorio GitHub: https://github.com/Thinking-Space/One-Shot-OPD
- Coleccion en Hugging Face: https://huggingface.co/collections/Thinking-Space/one-shot-opd
- Modelo base (estudiante): https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO
- Modelo profesor: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Dataset: https://huggingface.co/datasets/BytedTsinghua-SIA/DAPO-Math-17k
- Anuncio en X: https://x.com/HBX_hbx/status/2095716853196747175
