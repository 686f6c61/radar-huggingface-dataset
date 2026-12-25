# Xylolabs/GLM-5.4-EXL3-3.0bpw

## Resumen

GLM-5.4-EXL3-3.0bpw es una cuantización en formato EXL3 (ExLlamaV3) a unos 3,0 bits por peso (bpw) del modelo GLM-5.4 de Z.ai, publicada por Xylolabs. El modelo base es un transformer con arquitectura Loop Transformer y mezcla de expertos (MoE) de 754.000 millones de parámetros en total, de los cuales 28 de sus 78 capas se ejecutan dos veces por token. Esta versión cuantizada conserva únicamente el modelo de texto, sin la torre de visión ni el módulo MTP.

La ficha es relevante ahora por dos motivos. Primero, permite ejecutar en hardware NVIDIA de gama alta un modelo que en BF16 ocupa 754.000 millones de parámetros reduciendo el tamaño del repositorio a 288,5 GB. Segundo, el autor reporta una divergencia KL de 0,0460 frente a BF16 sobre respuestas propias del modelo y un 94,2 % de coincidencia top-1, lo que hace la cuantización viable para uso en producción con APIs compatibles con OpenAI.

El modelo está etiquetado como modelo conversacional y de razonamiento, con soporte para los idiomas inglés y chino y una licencia GLM-5.4 heredada del modelo base. Se sirve mediante TabbyAPI sobre ExLlamaV3, con una rama específica del repositorio de Xylolabs que aún no está fusionada en la versión publicada de ExLlamaV3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer con mezcla de expertos (MoE); 78 capas, 28 de ellas ejecutadas dos veces por token |
| Parametros totales | 754.000 millones (modelo base); 144.173.038.594 en los pesos completos declarados en metadatos del Hub |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en la configuración de ejemplo de TabbyAPI (`--max-seq-len 32768`, `--cache-size 32768`) |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (formato de ExLlamaV3) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | GLM-5.4 (`license: other`, `license_name: glm-5.4`) |
| Formato de pesos | safetensors en formato EXL3 (librería `exllamav3`) |

## Arquitectura y entrenamiento

GLM-5.4 es el primer modelo insignia de Z.ai construido sobre la arquitectura Loop Transformer, que según la model card alcanza niveles de capacidad comparables a modelos de 2 a 3 billones de parámetros. La arquitectura es un transformer con mezcla de expertos en el que 28 de las 78 capas se aplican dos veces por token, una innovación de reciclado de capas que aumenta la profundidad efectiva sin multiplicar el número de parámetros del modelo. La model card del modelo base describe el enfoque como "Generalized Coding", orientado a usar el código como base para resolver un rango más amplio de tareas.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. Esta ficha es una cuantización del modelo BF16 original `zai-org/GLM-5.4-BF16` (revisión `a546af7b52`), realizada por Xylolabs con su propio pipeline de cuantización. La cuantización EXL3 se evalúa frente al modelo BF16 midiendo divergencia KL y coincidencia top-1, con resultados de 0,0460 y 0,0405 de KL sobre dos conjuntos de respuestas del propio modelo, 0,1323 sobre WikiText-2, 0,0786 sobre texto retenido en coreano y código, y 94,2 % de coincidencia top-1.

## Capacidades

- Generación de texto y razonamiento: el modelo "piensa antes de responder"; se puede reducir el esfuerzo de razonamiento con `"chat_template_kwargs": {"reasoning_effort": "low"}` en la petición.
- Generación y comprensión de código, con el enfoque "Generalized Coding" declarado por el autor del modelo base.
- Conversación multi-turno en inglés y chino.
- Capacidades de agente y razonamiento multi-paso, según las etiquetas `reasoning` y el prompt de arranque rápido orientado a agentes de código.
- Compatibilidad con API compatible con OpenAI a través de TabbyAPI (puerto 5000).
- Sin capacidades de visión en esta cuantización: la model card indica explícitamente que estos archivos contienen el modelo de texto, sin visión ni MTP.

## Casos de uso

- Asistencia a agentes de código en local: el modelo puede servirse en TabbyAPI con una API compatible con OpenAI en el puerto 5000, de modo que un agente de programación apunte a `http://localhost:5000/v1` y consuma razonamiento y generación de código sin salida a la nube, siempre que se disponga de tres GPU H200 o equivalentes.
- Atención al cliente multilingüe: con 32.768 tokens de contexto en la configuración recomendada, el modelo mantiene conversaciones multi-turno en inglés y chino con historial extenso, y la reducción de `reasoning_effort` a `low` limita la latencia en interacciones en tiempo real.
- Ingeniería de datos y código sobre repositorios grandes: la ventana de 32.768 tokens permite pasar archivos completos o diffs extensos para tareas de revisión, migración y refactorización, con una cuantización de 3,0 bpw que mantiene el 94,2 % de coincidencia top-1 con BF16.
- Investigación sobre arquitecturas Loop Transformer: el formato EXL3 permite cargar el modelo con ExLlamaV3 y medir la divergencia KL de la cuantización frente al BF16 original usando los scripts e informes publicados en `BENCHMARKS.md` y `accuracy-by-size.csv`.
- Evaluación de cuantizaciones de bajo bit para modelos MoE: los datos de KL por tamaño de archivo y coincidencia top-1 publicados por el autor sirven como referencia para comparar técnicas de cuantización en modelos de cientos de miles de millones de parámetros.
- Servicio de generación de texto con vLLM, SGLang, TokenSpeed o Transformers: aunque la cuantización EXL3 se sirve con ExLlamaV3, la model card del modelo base documenta recetas de despliegue para esos frameworks, útiles si se despliega el BF16 en lugar de la cuantización.
- Análisis de texto en inglés y chino con requisitos de confidencialidad: al ejecutarse en GPU propias con TabbyAPI, los datos no salen del entorno, condición que cumple casos de resumen, clasificación y extracción sobre documentación interna bilingüe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card del autor solo reporta métricas de fidelidad de la cuantización frente al modelo BF16:

| Metrica | Valor |
|---|---|
| KL divergencia, respuestas A | 0,0460 |
| KL divergencia, respuestas B | 0,0405 |
| KL divergencia, WikiText-2 | 0,1323 |
| KL divergencia, texto retenido (coreano y código) | 0,0786 |
| Coincidencia top-1 con BF16 | 94,2 % |
| Respuestas correctas | 27/27 |

La evaluación se realizó con nueve preguntas cortas en inglés, coreano y código, formuladas tres veces cada una en TabbyAPI. Las respuestas A provienen de un GGUF IQ3_S del propio autor y las respuestas B de un GGUF de otro publicador. El detalle completo está en `BENCHMARKS.md` y `accuracy-by-size.csv`, en el repositorio del modelo.

## Requisitos de hardware

- VRAM para inferencia: el autor reporta 303 GB de memoria GPU con `--max-seq-len 32768` y `--cache-size 32768`. El repositorio ocupa 288,5 GB en disco.
- GPU recomendadas: la model card cita tres NVIDIA H200 como configuración de referencia, con aproximadamente 18 tokens por segundo.
- Consumer GPU: no disponible; el tamaño de 303 GB de VRAM supera cualquier GPU de consumo actual y requiere varios aceleradores de centro de datos.
- Opciones de despliegue: TabbyAPI sobre ExLlamaV3 es la vía documentada, usando la rama `glm-5.4` de `XylolabsInc/exllamav3` en el commit `497da54f675b6aba4a3a30a0d455cef43dab3c9c`, ya que la versión publicada de ExLlamaV3 aún no carga el modelo. Para el modelo base BF16 existen recetas de SGLang, vLLM, TokenSpeed y Transformers.
- Requisitos de software: git, Python 3.10 a 3.14 y GPU NVIDIA.
- Latencia y throughput: alrededor de 18 tokens por segundo en tres NVIDIA H200 según el autor; no disponible para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-EXL3-3.0bpw (esta ficha) | 754.000 M totales; 144.173 M en pesos del Hub | 32.768 tokens (configuración de ejemplo) | EXL3, safetensors | GLM-5.4 | Hugging Face, vía TabbyAPI y rama de ExLlamaV3 |
| zai-org/GLM-5.4-BF16 | 754.000 M totales | no disponible | BF16 | GLM-5.4 | Hugging Face, SGLang, vLLM, TokenSpeed, Transformers |
| GGUF IQ3_S del autor (referencia de comparación en la model card) | no disponible | no disponible | GGUF cuantizado | GLM-5.4 | no disponible desde esta ficha |

Los dos modelos comparables directos son el propio GLM-5.4 en BF16 y las cuantizaciones GGUF que el autor usa como referencia de KL en su evaluación. No se dispone de datos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación; la fidelidad reportada es frente a BF16, no frente a hechos verificables.
- Idioma: la cuantización solo declara inglés y chino. La evaluación de fidelidad incluye coreano como texto retenido, pero no como idioma soportado.
- Licencia: `other` con `license_name: glm-5.4`, heredada del modelo base. Antes de uso comercial hay que revisar `LICENSE` y `NOTICE` en el repositorio; la información disponible no detalla las restricciones.
- Dependencia de código no publicado en el upstream: la versión publicada de ExLlamaV3 no carga el modelo; es obligatorio aplicar la rama `glm-5.4` de Xylolabs, lo que introduce riesgo de mantenimiento frente a futuras versiones de ExLlamaV3.
- Sin visión ni MTP: esta cuantización no incluye la torre de visión ni el módulo MTP del modelo base, por lo que no sirve para tareas de imagen ni para decodificación especulativa con MTP.
- Requisitos de memoria muy altos: 303 GB de VRAM y 288,5 GB de disco hacen inviable el despliegue fuera de configuraciones multi-GPU de centro de datos.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, creado el 2026-12-24; no hay validación de terceros publicada.
- El parámetro de pesos completos del Hub (144.173.038.594) no coincide con los 754.000 millones que la model card atribuye al modelo base; conviene verificar el recuento real de parámetros antes de dimensionar hardware.
- Latencia: el razonamiento previo a la respuesta añade latencia; la model card recomienda reducir `reasoning_effort` a `low` para acortarlo, lo que puede afectar la calidad en tareas complejas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-3.0bpw
- Informe de benchmarks de la cuantización: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-3.0bpw/blob/main/BENCHMARKS.md
- Tabla de precisión por tamaño: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-3.0bpw/blob/main/accuracy-by-size.csv
- Documento de licencia: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-3.0bpw/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/GLM-5.4-EXL3-3.0bpw/blob/main/NOTICE
- Modelo base GLM-5.4-BF16: https://huggingface.co/zai-org/GLM-5.4-BF16
- Blog de GLM-5.4: https://z.ai/blog/glm-5.4
- Informe técnico GLM-5 (arXiv:2602.15763): https://arxiv.org/abs/2602.15763
- API de Z.ai para GLM-5.4: https://docs.z.ai/guides/llm/GLM-5.4
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Rama glm-5.4 de ExLlamaV3 de Xylolabs: https://github.com/XylolabsInc/exllamav3/tree/glm-5.4
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Receta de SGLang para GLM-5.4: https://cookbook.sglang.io/autoregressive/GLM/GLM-5.4
- Receta de vLLM para GLM-5.4: https://recipes.vllm.ai/zai-org/GLM-5.4
- Receta de TokenSpeed para GLM-5.4: https://lightseek.org/tokenspeed/recipes/models#glm-5-4
- Documentación de GLM Loop en Transformers: https://github.com/huggingface/transformers/blob/main/docs/source/en/model_doc/glm_loop.md
