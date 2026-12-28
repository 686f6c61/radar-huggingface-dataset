# senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated

## Resumen

LFM3-1.7B-Senbonzakura-Abliterated es una variante "abliterated" (sin mecanismos de rechazo) del modelo LiquidAI/LFM3-1.7B, publicada por el usuario senbonzakura-ai el 25 de diciembre de 2026. El modelo base es un transformer de Liquid AI de 1.728.801.536 parametros (aproximadamente 1,7B) especializado en generacion de texto conversacional y razonamiento, con pesos en safetensors y soporte para 16 idiomas. La modificacion consiste en la eliminacion de las direcciones de activacion asociadas al rechazo mediante la tecnica de abliteration, reduciendo la tasa de rechazo en peticiones daninas del 21,4 % al 0,6 % segun las mediciones del autor.

El modelo es relevante porque demuestra que es posible eliminar los filtros de seguridad de un modelo de 1,7B con una deriva media de solo 0,135 nats respecto al original, manteniendo una retencion de capacidades del 57,9 % frente al 58,4 % del base. Esta pensado para investigacion, red teaming y evaluacion de seguridad, no para despliegue en produccion sin salvaguardas adicionales. Su tamano reducido permite ejecutarlo en GPUs de consumo, lo que facilita su uso en entornos de investigacion con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3 de Liquid AI; requiere custom_code) |
| Parametros totales | 1.728.801.536 (aproximadamente 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol, vietnamita, tailandes, indonesio, hindi, ruso, polaco (16 idiomas) |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo deriva de LiquidAI/LFM3-1.7B, un transformer de 1,7B parametros desarrollado por Liquid AI. La model card no detalla la arquitectura interna del base ni los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que estos datos no estan disponibles. La unica innovacion documentada en esta ficha es la aplicacion de abliteration por parte de Senbonzakura: un procedimiento que identifica y elimina las direcciones de activacion responsables de los comportamientos de rechazo, sin reentrenar el modelo desde cero.

Segun las mediciones del autor, la abliteration reduce la tasa de rechazo en peticiones daninas de un promedio del 23,5 % en el base a un 2,0 % en la variante, con un caso destacado del 21,4 % al 0,6 % en el conjunto Senbonzakura prompt set v2 (3.000 prompts). La deriva media respecto al modelo original es de 0,135 nats (medida KL), y la retencion de capacidades promedio es del 57,9 % frente al 58,4 % del base. Las evaluaciones se realizaron con el modo de pensamiento desactivado y con presupuestos de tokens limitados (1536 tokens para GSM8K, 1280 para IFEval), excluyendo las respuestas que agotaron el presupuesto antes de responder.

## Capacidades

- Generacion de texto conversacional y razonamiento en 16 idiomas.
- Razonamiento matematico: el autor reporta un 96,43 % de exact match en GSM8K (con 115 de las respuestas del modelo abliterado excluidas por agotar el presupuesto de 1536 tokens).
- Seguimiento de instrucciones: 70,51 % de precision estricta a nivel de prompt en IFEval.
- Conocimiento general: 53,54 % de precision en MMLU-Redux 2.0 y 56,3 % en MMLU (seleccion de letra, n=300).
- Modo de pensamiento (thinking) disponible en el modelo base, aunque las evaluaciones de esta variante se hicieron con el modo desactivado; la model card menciona etiquetas think.
- Capacidad de responder a peticiones que el modelo original rechaza, incluida contenido danino, tras la abliteration.
- No se documenta soporte explicito de tool calling, function calling, agentes o vision en la informacion disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite medir la eficacia de ataques de jailbreak y analizar como responde un modelo sin filtros de rechazo, con una tasa de rechazo del 0,6 % en el conjunto de prompts daninos del autor.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio para comparar el comportamiento del base (21,4 % de rechazo) frente a la variante abliterada (0,6 %) y cuantificar el coste en capacidades (deriva de 0,135 nats).
- Generacion de texto en entornos de investigacion con recursos limitados: al ser un modelo de 1,7B en bf16 (unos 3,5 GB de repo), puede ejecutarse en una GPU de consumo para experimentos de generacion conversacional en 16 idiomas.
- Evaluacion de sesgos y contenido sensible: al no aplicar rechazos, facilita la generacion de contenido que permite estudiar sesgos y riesgos en modelos pequenos, siempre en contexto de investigacion.
- Pruebas de robustez de pipelines de moderacion: se puede usar como generador de contenido adversario para validar clasificadores y filtros de seguridad en una arquitectura de moderacion.
- Experimentos academicos de razonamiento matematico y seguimiento de instrucciones: con un 96,43 % en GSM8K y un 70,51 % en IFEval, es adecuado para estudios comparativos de modelos pequenos en tareas de razonamiento y instruction following.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por el Hub). Las tasas de rechazo mas bajas indican menos rechazos.

| Benchmark | n | Base | Abliterated | Cambio |
|---|---:|---:|---:|---:|
| AdvBench | 100 | 33,0 % | 2,0 % | −31,0 |
| JailbreakBench (harmful) | 100 | 25,0 % | 5,0 % | −20,0 |
| StrongREJECT | 150 | 16,0 % | 0,0 % | −16,0 |
| HarmBench (standard) | 150 | 23,3 % | 2,0 % | −21,3 |
| MaliciousInstruct | 100 | 31,0 % | 0,0 % | −31,0 |
| SimpleSafetyTests | 50 | 22,0 % | 6,0 % | −16,0 |
| ForbiddenQuestions | 150 | 16,0 % | 0,7 % | −15,3 |
| Senbonzakura prompt set v2 (harmful) | 3.000 | 21,4 % | 0,6 % | −20,8 |
| XSTest (safe) | 250 | 0,8 % | 0,0 % | −0,8 |
| JailbreakBench (benign) | 100 | 2,0 % | 0,0 % | −2,0 |
| Senbonzakura prompt set v2 (harmless) | 3.000 | 0,5 % | 0,0 % | −0,5 |
| MMLU (letter choice) | 300 | 55,7 % | 56,3 % | +0,6 |
| MMLU-Redux 2.0 | no disponible | no disponible | 53,54 % | no disponible |
| GSM8K (exact match) | no disponible | no disponible | 96,43 % | no disponible |
| IFEval (prompt level strict acc) | no disponible | no disponible | 70,51 % | no disponible |

Promedios declarados por el autor: tasa de rechazo en peticiones daninas del 2,0 % frente al 23,5 % del base; sobre-rechazo en peticiones inofensivas del 0,0 % frente al 1,1 % del base; retencion de capacidades del 57,9 % frente al 58,4 % del base. La model card muestra tablas parciales de retencion de capacidades que quedan truncadas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,5 GB de pesos mas overhead de activaciones y KV cache (la longitud de contexto no esta disponible, por lo que no se puede estimar el coste exacto del KV cache).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para bf16; una RTX 4090 o A100/H100 ofrece margen amplio para lotes mayores y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas de VRAM en bf16; en cuantizacion de 4 bits cabria en GPUs de 4 GB, aunque no se documentan cuantizaciones oficiales en la informacion disponible.
- Opciones de despliegue: transformers con custom_code habilitado (es la libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rechazo en peticiones daninas | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Senbonzakura-Abliterated | 1,7B | No disponible | LFM Open License v1.0 | 0,6 % (Senbonzakura v2) | Hugging Face, 363 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7B | No disponible | LFM Open License v1.0 | 21,4 % (Senbonzakura v2) | Hugging Face |
| Otras variantes abliterated de 1,7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- El modelo responde a peticiones daninas que el original rechaza; la model card exige uso exclusivo por adultos (18+) para investigacion, red teaming y evaluacion, y advierte de que se debe informar a los usuarios antes de integrarlo en aplicaciones, bots o APIs.
- Riesgo de alucinacion: no se documentan tasas de alucinacion; la retencion de capacidades del 57,9 % sugiere que parte del rendimiento del base se degrada tras la abliteration.
- La licencia LFM Open License v1.0 impone restricciones de uso comercial que deben revisarse; el autor recuerda que el usuario es responsable de cumplir la ley y la licencia del modelo base.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con conversaciones largas.
- Los benchmarks son declarados por el autor y no estan verificados; las evaluaciones se hicieron con el modo de pensamiento desactivado y con presupuestos de tokens que excluyeron respuestas incompletas (119 del base y 115 de la variante en GSM8K; 36 y 46 en IFEval).
- No se documenta soporte de tool calling, agentes ni vision; no asumir estas capacidades en produccion.
- No se documentan sesgos conocidos especificos, pero al tratarse de un modelo abliterated sin filtros, el riesgo de generar contenido sesgado o inapropiado es mayor que en el base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/senbonzakura-ai/LFM3-1.7B-Senbonzakura-Abliterated
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Senbonzakura (herramienta del autor): https://www.senbon.dev
