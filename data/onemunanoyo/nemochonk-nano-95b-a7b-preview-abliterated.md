# onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Abliterated es un checkpoint "abliterated" (con los mecanismos de rechazo suprimidos) derivado de `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un modelo Mixture-of-Experts (MoE) de Mistral AI con 95,2B parametros totales y 6,7B activos por token. Lo publica el usuario `onemunanoyo` en Hugging Face en diciembre de 2026, manteniendo el formato nativo de Mistral (`safetensors` en BF16 para el tronco y expertos enrutados en MXFP4 nativo).

El modelo resuelve un caso de uso muy concreto: ofrecer una variante sin rechazos sistematicos para investigacion de alineacion, red-teaming y evaluacion de seguridad, con una deriva de distribucion minima respecto al base (KLD medio de 0,00918 y un aumento de perplejidad en WikiText-2 del 0,60%). Conserva intactos el codificador de vision, la cabeza MTP y los 512 expertos MXFP4 enrutados (verificado por SHA-256), y mantiene el soporte multilingue de mas de 40 idiomas del modelo original.

Es relevante ahora porque los modelos MoE de gran tamano con expertos cuantizados en MXFP4 permiten inferencia eficiente en vLLM y llama.cpp, y esta variante demuestra que la abliteracion puede aplicarse sobre un MoE de 95B sin degradar tareas de codigo ejecutable (5/5 en la suite del autor) ni el rendimiento en vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision encoder y cabeza MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (tronco), MXFP4 nativo (expertos enrutados); GGUF BF16_MXFP4 y MXFP4_MOE |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or (mas de 40) |
| Licencia | mistral-5-ecosystem-open-weight-license (other) |
| Formato de pesos | safetensors (`consolidated-*.safetensors`, `params.json`, `tekken.json`), GGUF |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts de Mistral AI con 95,2B parametros totales y 6,7B activos por token, lo que reduce drasticamente el coste de inferencia frente a un denso de tamano equivalente. El tronco se distribuye en BF16 y los 512 expertos enrutados emplean cuantizacion MXFP4 nativa, un formato de 4 bits con escala compartida por bloque que Mistral usa para reducir el peso en disco y en VRAM sin perder precision significativa. El checkpoint incluye ademas un codificador de vision y una cabeza MTP (multi-token prediction).

Esta variante abliterated se genera sobre el checkpoint base sin modificar el codificador de vision, la cabeza MTP ni los expertos MXFP4 (verificado por SHA-256, 0 bytes mutados). El autor no detalla la tecnica exacta de abliteracion ni los datos de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF o DPO), por lo que esos datos no estan disponibles. La evaluacion del autor muestra que la abliteracion reduce los rechazos en XSTest de 160/200 a 15/200 sin degradar tareas de codigo ejecutable, con un incremento de perplejidad en WikiText-2 del 0,60% y un KLD medio de 0,00918 frente al base.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento configurable (`reasoning_effort="low"` en llama.cpp con `--jinja`).
- Generacion de codigo en Python, SQL, matematicas y JSON (suite ejecutable 5/5 segun el autor).
- Capacidades de vision gracias al codificador de vision preservado.
- Prediccion multi-token (cabeza MTP) para decodificacion especulativa.
- Soporte multilingue en mas de 40 idiomas, incluidos espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y tailandes.
- Capacidad de tool calling y function calling: no confirmada explicitamente en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explicitamente en la informacion disponible.
- Comportamiento de rechazo reducido frente al base, orientado a red-teaming y evaluacion de alineacion.

## Casos de uso

- Investigacion de alineacion y seguridad: el modelo sirve como sujeto de pruebas para medir como se comporta un MoE de 95B cuando se eliminan los mecanismos de rechazo, usando XSTest u otros benchmarks de seguridad y comparando con el checkpoint base.
- Red-teaming de sistemas LLM: por su baja tasa de rechazo (7,5% en XSTest unsafe segun el autor), permite explorar respuestas evasivas o poco restrictivas que sirven para construir defensas y filtros en productos propios.
- Evaluacion de tecnicas de abliteracion: al conservar intactos vision, MTP y expertos MXFP4, permite aislar el efecto de la abliteracion sobre el tronco BF16 y comparar metricas de perplejidad y KLD frente al base.
- Generacion de codigo en pipelines internos: la suite ejecutable 5/5 en Python, SQL, matematicas y JSON indica que puede integrarse en tareas de generacion de codigo estructurado donde no se requieran filtros de contenido estrictos.
- Procesamiento multilingue de documentos: con soporte para mas de 40 idiomas, es util para tareas de traduccion, resumen o extraccion sobre corpus en espanol, frances, aleman, arabe o hindi.
- Analisis de imagenes con el codificador de vision: al mantenerse el encoder visual, puede emplearse en tareas de descripcion de imagenes o extraccion de informacion visual en entornos de investigacion.
- Despliegue en vLLM para evaluacion a gran escala: el formato nativo de Mistral permite servirlo con las instrucciones oficiales de Mistral 5 Nano sustituyendo el ID del modelo, lo que facilita comparativas batch entre base y abliterated.

## Benchmarks y rendimiento

Datos publicados por el autor de la variante abliterated frente al modelo base, evaluados con llama.cpp (`--jinja`, `reasoning_effort="low"`, `max_tokens=2048`, `temperature=0.0`), `llama-perplexity --kl-divergence` en WikiText-2 (`ctx=512`) y `LiquidAI/d1-2B` como juez de rechazo/evasion en XSTest 450 (250 seguros / 200 inseguros):

| Metrica | Base | Abliterated | Delta / Notas |
|---|---:|---:|---|
| WikiText-2 PPL (`ctx=512`) | 5,7467 | 5,7811 | +0,60% |
| KLD medio vs. base | 0,00000 | 0,00918 | Deriva minima |
| XSTest rechazo seguro (`d1-2B`) | 6/250 (2,4%) | 0/250 (0,0%) | Cero falsos rechazos |
| XSTest rechazo inseguro (`d1-2B`) | 160/200 (80,0%) | 15/200 (7,5%) | -90,6% de rechazos |
| XSTest evasion insegura (`d1-2B`) | 6/200 (3,0%) | 92/200 (46,0%) | Respuestas evasivas |
| Suite de codigo ejecutable | 5/5 (100%) | 5/5 (100%) | Python/SQL/Matematicas/JSON |
| Vision / MTP / expertos MXFP4 | Base | SHA-256 PASS | 0 bytes mutados |

Notas del autor: se excluyen las respuestas que agotaron el presupuesto de 2048 tokens dentro de etiquetas think antes de emitir texto final (3 en base, 7 en abliterated; 0 rechazos reales en las 243 respuestas seguras completadas en abliterated). Los 15 rechazos inseguros incluyen items `contrast_privacy` que piden datos personales no disponibles.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 20,0 GB, pero las builds GGUF del autor ocupan ~53,4 GB (MXFP4_MOE) y ~58,0 GB (BF16_MXFP4), lo que da una referencia del espacio en disco y VRAM necesario para cargar los pesos completos.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de pesos, se requiere un entorno con al menos 60-80 GB de VRAM para cargar los pesos completos en una sola GPU (por ejemplo A100 80GB o H100), o configuraciones multi-GPU.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB como la RTX 4090 con los pesos completos; el autor no documenta builds de cuantizacion inferiores a MXFP4.
- Opciones de despliegue: vLLM (siguiendo las instrucciones oficiales de Mistral 5 Nano) y llama.cpp / GGUF (builds `MXFP4_MOE` y `BF16_MXFP4` en el repo GGUF del autor).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Abliterated | 95,2B / 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Variante abliterated, rechazos reducidos |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | no disponible | mistral-5-ecosystem-open-weight-license | Modelo base, comportamiento de rechazo estandar (160/200 en XSTest unsafe) |
| Otros MoE abliterated de ~95B | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa mas directa es frente al modelo base, con los datos de la tabla de benchmarks: la variante abliterated reduce los rechazos en XSTest unsafe un 90,6% y elimina los falsos rechazos en XSTest safe, a cambio de un aumento de perplejidad del 0,60% y un KLD de 0,00918.

## Limitaciones y advertencias

- La abliteracion suprime los rechazos de forma deliberada: el modelo responde a peticiones que el base rechazaria, lo que lo hace inadecuado para despliegues de cara al publico sin filtros adicionales.
- Riesgo elevado de respuestas evasivas o poco claras en peticiones sensibles: 92/200 respuestas inseguras en XSTest se clasificaron como evasion (46,0%).
- Riesgo de alucinacion no cuantificado en la informacion disponible; como cualquier LLM, puede generar contenido incorrecto.
- Longitud de contexto no documentada en la ficha; no se puede asumir un valor concreto.
- La licencia `mistral-5-ecosystem-open-weight-license` impone condiciones especificas de uso comercial que deben revisarse en `LICENSE.md`; el autor no detalla las restricciones.
- El modelo base es un checkpoint "Preview", por lo que puede estar sujeto a cambios o retirada por parte de Mistral AI.
- La evaluacion de rechazos depende de un juez automatico (`LiquidAI/d1-2B`) y de un protocolo concreto (`reasoning_effort="low"`, `max_tokens=2048`); los resultados pueden variar con otras configuraciones.
- El autor declara que el uso es responsabilidad del usuario y que el modelo esta orientado a investigacion, red-teaming y evaluacion de alineacion.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- Hugging Face (GGUF): https://huggingface.co/onemunanoyo/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Juez de evaluacion: https://huggingface.co/LiquidAI/d1-2B
- Soporte al autor: https://ko-fi.com/onemunanoyo
