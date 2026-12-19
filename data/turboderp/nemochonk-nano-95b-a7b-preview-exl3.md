# turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3 es una cuantizacion en formato EXL3 realizada por turboderp sobre el modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de la familia Mistral con arquitectura de mezcla de expertos (MoE) y capacidad de procesamiento de imagen y texto. El modelo base tiene 95.000 millones de parametros totales con 7.000 millones activos por token, lo que permite un rendimiento computacional propio de un modelo de 7B con la capacidad representacional de uno de 95B.

Esta ficha se centra en la version cuantizada en EXL3, pensada para reducir el peso del modelo en memoria y facilitar su despliegue en GPUs de consumo o en configuraciones con VRAM limitada. Los archivos cuantizados en EXL3 requieren ExLlamaV3 version 1.7.5 o la rama dev para su carga y ejecucion.

La relevancia actual de esta publicacion radica en que ofrece cuantizaciones de multiples tasas de bits por peso (desde 2,12 bpw hasta 4,12 bpw) de un modelo MoE multimodal de gran tamano, lo que permite ajustar el equilibrio entre calidad y requisitos de hardware segun el caso de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 en 2,12 bpw, 2,60 bpw, 3,12 bpw, 3,60 bpw y 4,12 bpw |
| Idiomas soportados | 45 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | EXL3 (cuantizacion especifica de ExLlamaV3) |
| Tamano del repositorio | 62,5 GB |
| Pipeline | image-text-to-text (multimodal) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos (MoE) de tipo transformer, con 95.000 millones de parametros totales de los cuales 7.000 millones se activan por token. Esta configuracion permite que el coste computacional de inferencia se aproxime al de un modelo denso de 7B mientras se conserva la capacidad de un modelo de 95B. Adicionalmente, el pipeline image-text-to-text indica que el modelo incorpora capacidades multimodales, aceptando tanto texto como imagenes como entrada.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de alineacion como RLHF o DPO, ni innovaciones tecnicas especificas del modelo base. La cuantizacion EXL3 es una tecnica de compresion de pesos desarrollada para ExLlamaV3 que reduce la precision de los pesos a tasas de 2,12 a 4,12 bits por peso, manteniendo un equilibrio entre tamano y calidad de inferencia.

## Capacidades

- Generacion de texto en 45 idiomas, incluyendo castellano, ingles, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, hindi y muchos otros.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text), lo que permite tareas de comprension de imagenes y generacion de texto condicionada por imagenes.
- Razonamiento y generacion de codigo implicitas en un modelo de la familia Mistral, aunque no se detallan capacidades especificas de tool calling, function calling ni agentes en la informacion disponible.
- Capacidad multilingue amplia con 45 idiomas soportados.
- No se mencionan capacidades especiales como modo de razonamiento extendido (thinking), audio o vision avanzada mas alla del pipeline multimodal declarado.

## Casos de uso

- Atencion al cliente multilingue: el modelo puede gestionar conversaciones en 45 idiomas, lo que permite atender usuarios en castellano, ingles, frances, arabe, hindi y otros sin necesidad de modelos separados por idioma. La arquitectura MoE con 7B activos mantiene costes de inferencia contenidos.
- Analisis de imagenes con descripcion textual: gracias a su pipeline image-text-to-text, el modelo puede recibir imagenes y generar descripciones, respuestas a preguntas sobre el contenido visual o resumenes de documentos escaneados.
- Despliegue en GPUs de consumo: las cuantizaciones EXL3 de 2,12 a 4,12 bpw permiten cargar el modelo en configuraciones de VRAM reducida, facilitando su uso en estaciones de trabajo con RTX 4090 o similares, segun la tasa de bits elegida.
- Generacion de codigo y asistencia tecnica: el modelo base de la familia Mistral esta orientado a tareas de generacion de texto y codigo, por lo que puede integrarse en asistentes de programacion y documentacion tecnica.
- Investigacion en eficiencia de modelos MoE: la disponibilidad de multiples tasas de cuantizacion permite estudiar el impacto de la compresion en la calidad de salida y en el rendimiento, comparando 2,12 bpw frente a 4,12 bpw.
- Procesamiento de documentos multilingues: el modelo puede resumir, traducir y extraer informacion de documentos en cualquiera de los 45 idiomas soportados, aprovechando la ventana de contexto (longitud no disponible en la informacion proporcionada).
- Evaluacion de modelos cuantizados en produccion: los equipos pueden desplegar la version de 4,12 bpw para maxima calidad o la de 2,12 bpw para maximizar el throughput en entornos con memoria limitada, usando ExLlamaV3 como motor de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Benchmarks coming soon".

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la tasa de bits por peso. Para 2,12 bpw, el peso aproximado del modelo seria de unos 25 GB; para 4,12 bpw, unos 49 GB (calculado sobre 95B parametros a 2,12 y 4,12 bits por peso, sin contar overhead de activaciones y cache KV).
- GPU recomendadas: no se especifican en la informacion disponible. Por tamano, las cuantizaciones de menor bpw podrian caber en GPUs de consumo de 24 GB (RTX 4090) solo si el peso efectivo es inferior a ese limite, lo que no ocurre para 95B a 2,12 bpw (aproximadamente 25 GB), por lo que se requeririan GPUs de 32 GB o superiores, o configuraciones multi-GPU.
- Cabe en consumer GPU: no para una unica RTX 4090 de 24 GB segun la estimacion de peso; seria necesario al menos una GPU de 32 GB (por ejemplo, RTX 5090 si estuviera disponible) o repartir el modelo entre varias GPUs.
- Opciones de despliegue: ExLlamaV3 version 1.7.5 o rama dev, que es el motor requerido para cargar los archivos EXL3. No se mencionan otras opciones como vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a los datos estructurales disponibles:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3 | 95B | 7B | no disponible | mistral-5-ecosystem-open-weight-license | EXL3 |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95B | 7B | no disponible | mistral-5-ecosystem-open-weight-license | safetensors (presumible) |
| Otros modelos MoE de ~95B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion EXL3 a tasas bajas (2,12 bpw) puede degradar la calidad de salida en comparacion con el modelo base en precision completa; se recomienda validar la tasa de bits adecuada para cada caso de uso.
- Requiere ExLlamaV3 version 1.7.5 o la rama dev, lo que limita la compatibilidad con otros motores de inferencia populares como vLLM, llama.cpp, Ollama o TGI.
- La licencia mistral-5-ecosystem-open-weight-license es una licencia "other" con condiciones especificas que deben revisarse antes de su uso comercial; no es una licencia permisiva estandar como Apache 2.0 o MIT.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa del rendimiento en tareas concretas (MMLU, HumanEval, GSM8K, etc.).
- La longitud de contexto no esta disponible en la informacion proporcionada, lo que impide evaluar su idoneidad para tareas que requieran ventanas largas.
- Riesgo de alucinacion inherente a los modelos de lenguaje generativos; no se dispone de datos especificos sobre tasas de alucinacion en este modelo.
- Sesgos conocidos: no se dispone de informacion sobre sesgos especificos del modelo base ni de la cuantizacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria extensa.
- El tamano del repositorio (62,5 GB) incluye multiples ramas de cuantizacion; el usuario debe descargar solo la rama correspondiente a la tasa de bits deseada.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Rama 2.12 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_2.12bpw
- Rama 2.60 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_2.60bpw
- Rama 3.12 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_3.12bpw
- Rama 3.60 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_3.60bpw
- Rama 4.12 bpw: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3/tree/sc_4.12bpw
