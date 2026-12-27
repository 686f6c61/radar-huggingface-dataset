# turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3 es una coleccion de cuantizaciones EXL3 (ExLlamaV3) del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por turboderp. El modelo base es un modelo de 95 000 millones de parametros con arquitectura Mixture of Experts (MoE) y aproximadamente 7 000 millones de parametros activos por token, segun indica el propio nombre del repositorio. Esta cuantizacion esta orientada a ejecutar ese modelo en GPUs de consumo o de gama profesional con VRAM limitada, reduciendo el peso de 16 bits a entre 2,12 y 4,12 bits por peso.

La relevancia de esta publicacion radica en que permite desplegar en local un modelo multimodal (entrada de texto e imagen) de gran escala con una huella de memoria muy reducida. ExLlamaV3 es el motor de inferencia asociado a este formato, y turboderp es el desarrollador principal de ExLlama, por lo que las cuantizaciones publicadas estan alineadas con el ecosistema de inferencia local de alto rendimiento.

El repositorio se actualizo el 26 de diciembre de 2026 e incluye plantillas de chat actualizadas por el autor. El modelo base esta bajo la licencia mistral-5-ecosystem-open-weight-license, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), segun el nombre del modelo base; detalles internos no disponibles |
| Parametros totales | 95 000 millones (95B, segun el nombre del modelo) |
| Parametros activos | 7 000 millones (A7B, segun el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 en 2,12 bpw, 2,60 bpw, 3,12 bpw, 3,60 bpw y 4,12 bpw (ramas del repositorio) |
| Idiomas soportados | 46 idiomas, incluidos en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | EXL3 (ExLlamaV3), con ramas por nivel de bits por peso |
| Pipeline | image-text-to-text (multimodal) |
| Tamano del repositorio | 202,0 GB |
| Cuantizado por | turboderp |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture of Experts con 95 000 millones de parametros totales y 7 000 millones activos por token, lo que permite un coste computacional por token comparable al de un modelo denso de 7B mientras se mantiene una capacidad de representacion de un modelo de 95B. No se dispone de informacion detallada sobre la configuracion interna del MoE (numero de expertos, capa de enrutamiento, atencion lineal o estandar, decodificacion especulativa) en la informacion proporcionada.

Tampoco se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO o entrenamiento por refuerzo. La unica informacion sobre el proceso de adaptacion es que turboderp ha realizado las cuantizaciones EXL3 y ha actualizado las plantillas de chat incluidas en el repositorio. Las cuantizaciones EXL3 reducen el peso de los parametros a un rango de 2,12 a 4,12 bits por peso mediante cuantizacion de grupo (probablemente de pesos y activaciones, aunque no se detalla la tecnica exacta), lo que permite cargar un modelo de 95B en GPUs con VRAM limitada a cambio de una degradacion controlada en perplejidad y divergencia KL, segun las graficas incluidas en la model card (qb_kld_vram y qb_ppl_vram).

## Capacidades

- Generacion de texto en 46 idiomas.
- Capacidades multimodales: procesamiento de imagen y texto conjuntamente (pipeline image-text-to-text).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible, pero es una capacidad esperable en un modelo de este tipo; se indica como no disponible.
- Matematicas: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: no disponible.
- Vision: si, segun el tag multimodal y el pipeline image-text-to-text.
- Audio: no disponible.

## Casos de uso

- Analisis de imagenes en local: el modelo recibe imagenes y texto y genera descripciones, respuestas o resumenes visuales. Al ser una cuantizacion EXL3 de 2 a 4 bits, puede ejecutarse en una unica GPU de consumo o profesional sin depender de APIs externas.
- Asistentes multimodales en castellano: con 46 idiomas soportados, incluido el espanol, se puede usar para atencion al cliente o accesibilidad que requiera comprender capturas de pantalla, documentos escaneados o fotos.
- Procesamiento de documentos con OCR implicito: extraccion de informacion de facturas, formularios o recibos en imagen mediante preguntas en lenguaje natural, con el modelo funcionando sobre hardware local.
- Generacion de codigo offline para entornos con requisitos de privacidad: aunque no se confirma tool calling, el modelo puede integrarse en editores o pipelines locales donde no se permite enviar datos a servicios en la nube.
- Prototipado rapido de aplicaciones multimodales: la disponibilidad de cinco niveles de cuantizacion (2,12 a 4,12 bpw) permite ajustar la calidad frente al consumo de VRAM segun el hardware disponible.
- Investigacion academica y benchmarking local: con 7 000 millones de parametros activos por token, es adecuado para experimentar con arquitecturas MoE de gran escala en entornos con recursos acotados.
- Despliegue multilingue en regiones con conectividad limitada: los 46 idiomas y la ejecucion local lo hacen util para aplicaciones en zonas sin acceso estable a APIs en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye unicamente dos graficas de calidad de cuantizacion (qb_kld_vram y qb_ppl_vram) que muestran la divergencia KL y la perplejidad en funcion de la VRAM para los distintos niveles de bpw, pero no se proporcionan valores numericos legibles en el texto extraido.

## Requisitos de hardware

- VRAM estimada: depende de la rama de cuantizacion. Con 2,12 bpw, el peso del modelo ronda los 25 GB; con 4,12 bpw, aproximadamente 49 GB. Estas cifras son estimaciones a partir de 95 000 millones de parametros y no estan confirmadas en la model card.
- GPU recomendadas: segun la VRAM estimada, las ramas de menor bpw (2,12 y 2,60) podrian caber en una RTX 4090 (24 GB) de forma ajustada o en GPUs profesionales como A6000 (48 GB) o A100 40/80 GB; las ramas de mayor bpw (3,60 y 4,12) requieren GPUs de 48 GB o mas, como A100 80 GB, H100 o dos RTX 4090 en configuracion multi-GPU.
- Cabe en consumer GPU: si, con las ramas de 2,12 y 2,60 bpw en GPUs de 24 GB o mas, siempre que el resto de la aplicacion (procesador de vision, KV cache) quepa en el margen restante. No se confirma en la informacion disponible.
- Opciones de despliegue: ExLlamaV3 (formato nativo), tabbyAPI (servidor compatible con ExLlama), y otros motores que soporten EXL3. No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. Con 7 000 millones de parametros activos por token, el rendimiento esperado es propio de un modelo de 7B activo, pero no se han publicado mediciones concretas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada. No obstante, por categoria (MoE multimodal de gran escala cuantizado para ejecucion local), los candidatos habituales serian el modelo base sin cuantizar mistralai/NemoChonk-Nano-95B-A7B-Preview (95B totales, 7B activos, licencia mistral-5-ecosystem-open-weight-license) y otras cuantizaciones del mismo modelo base en formatos como GGUF o AWQ, de las que no se dispone de datos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3 (este) | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (turboderp) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Otras cuantizaciones del modelo base | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantizacion EXL3 a 2,12 bpw introduce degradacion de calidad medible en perplejidad y divergencia KL respecto al modelo base; para tareas sensibles se recomienda usar 3,60 o 4,12 bpw.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de alucinacion para este modelo ni para el base en la informacion disponible.
- La licencia mistral-5-ecosystem-open-weight-license es de tipo "other" y no es una licencia open source estandar; es necesario revisar el archivo LICENSE.md del repositorio antes de cualquier uso comercial.
- El modelo base es una "Preview", lo que sugiere que puede ser una version provisional sujeta a cambios o retirada.
- No se dispone de informacion sobre la longitud de contexto, lo que limita la planificacion de aplicaciones con conversaciones o documentos largos.
- El repo ocupa 202 GB en total por incluir cinco ramas de cuantizacion; es necesario descargar solo la rama deseada.
- La ejecucion requiere ExLlamaV3 o un motor compatible con EXL3; no es compatible con llama.cpp ni Ollama segun la informacion disponible.
- El modelo base es multimodal, pero no se detalla que tipo de procesador de vision utiliza ni sus requisitos adicionales de memoria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Rama 2,12 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_2.12bpw
- Rama 2,60 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_2.60bpw
- Rama 3,12 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_3.12bpw
- Rama 3,60 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_3.60bpw
- Rama 4,12 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_4.12bpw
- Grafica de calidad KLD vs VRAM: https://cdn-uploads.huggingface.co/production/uploads/6383dc174c48969dcf1b4fce/oOPkFy3ZwH5yyXDl21KPZ.png
- Grafica de perplejidad vs VRAM: https://cdn-uploads.huggingface.co/production/uploads/6383dc174c48969dcf1b4fce/ngyrpdxTDysD58i1sFkmL.png
