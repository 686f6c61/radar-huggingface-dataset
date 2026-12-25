# trymirai/NemoChonk-Nano-95B-A7B-Preview-S

## Resumen

NemoChonk-Nano-95B-A7B-Preview-S es una cuantizacion de 2 bits del modelo Mistral 5 Nano Preview (NemoChonk-Nano-95B-A7B), desarrollada por Mirai Labs y publicada bajo el identificador trymirai/NemoChonk-Nano-95B-A7B-Preview-S. El modelo base es un Mixture-of-Experts (MoE) de 95.000 millones de parametros totales con 7.000 millones activos por token, desarrollado por Mistral AI. Esta version cuantizada reduce el peso de los pesos del modelo de lenguaje a 29,0 GB, lo que permite ejecutar un MoE de gran escala en hardware local o en GPUs de consumo con VRAM limitada.

El checkpoint fue generado con la metodologia Mirai Small 2.0, basada en cuantizacion trellis con codificacion tail-biting y rotaciones Hadamard aleatorias, seguida de destilacion consciente de cuantizacion. Segun la model card, conserva aproximadamente el 99% del rendimiento del modelo original promediado en nueve benchmarks, con una divergencia KL de 0,028 sobre 20 conversaciones de evaluacion. Es relevante ahora porque demuestra que es posible comprimir un MoE de 95B a 2 bits con perdida de calidad marginal, acercando la inferencia de modelos frontera a equipos de desarrollo con recursos limitados.

La model card indica que el soporte de runtime aun esta en desarrollo: vLLM esta pendiente, la aplicacion y CLI de Mirai no pueden cargar este checkpoint todavia y no se incluye especulador. Tampoco se incluyen el codificador de vision ni la cabeza de prediccion multi-token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (heredada del modelo base Mistral 5 Nano Preview) |
| Parametros totales | 95.000 millones (95B, segun nombre del modelo base) |
| Parametros activos | 7.000 millones (7B, segun nombre A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (pesos del modelo de lenguaje); embeddings y cabeza de salida en enteros de 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | no disponible en la informacion proporcionada (repo con tamano de 0,0 GB en el momento de la consulta) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un Mixture-of-Experts de 95B parametros totales con 7B activos, segun la nomenclatura del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Esta version no reentrena el modelo desde cero: aplica post-training quantization (PTQ) seguido de destilacion consciente de cuantizacion (QAD) sobre los pesos del checkpoint original del 17 de diciembre.

El metodo de cuantizacion, denominado Mirai Small 2.0, emplea cuantizacion trellis con codificacion tail-biting (un trellis estilo QTIP cuyos estados inicial y final coinciden, de modo que no se gastan bits en el estado inicial) y asigna los bits de cada experto segun la KL medida. Se aplican rotaciones Hadamard aleatorias para reducir los valores atipicos de pesos. Los token embeddings y la cabeza de salida se almacenan como enteros de 4 bits. La model card advierte que las ejecuciones de KL y benchmarks usaron embeddings y cabeza de salida en precision completa, por lo que los ficheros almacenados pueden puntuar algo peor que la KL reportada. No se incluyen el codificador de vision ni la cabeza de prediccion multi-token.

## Capacidades

- Generacion de texto en ingles y razonamiento de multiples pasos, segun los benchmarks publicados (AIME, GPQA, MATH-500, MMLU-Pro).
- Razonamiento matematico avanzado: 90,0 en AIME 2025, 96,7 en AIME 2026 y 98,6 en MATH-500 con esta cuantizacion.
- Generacion y evaluacion de codigo: 89,3 en LiveCodeBench, identico al modelo original.
- Seguimiento de instrucciones: 92,6 en IFEval y 70,7 en IFBench.
- Razonamiento multilingue en matematicas: 92,6 en MGSM.
- Capacidades del modelo base (vision, prediccion multi-token): no incluidas en este checkpoint segun la model card.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local de un MoE de 95B en estacion de trabajo con GPU de 48-80 GB: los 29,0 GB de pesos permiten cargar el modelo en una unica A100 80GB, H100 o RTX 6000 Ada con margen para cache KV, algo inviable con los pesos en precision original.
- Razonamiento matematico para investigacion: con 98,6 en MATH-500 y 96,7 en AIME 2026, el modelo puede resolver problemas de competicion y servir como nucleo de pipelines de verificacion de demostraciones.
- Generacion y revision de codigo en pipelines de CI/CD: el resultado de 89,3 en LiveCodeBench sugiere capacidad solida para tareas de programacion competitiva y generacion de tests, aunque el soporte de tool calling no esta confirmado.
- Evaluacion y experimentacion con tecnicas de cuantizacion: el checkpoint y su evaluacion KL son una referencia reproducible para investigadores que estudian trellis quantization y destilacion QAD en arquitecturas MoE.
- Despliegue en entornos con restricciones de memoria: con 29,0 GB de pesos, cabe en nodos con una sola GPU de 40 GB o en configuraciones multi-GPU de consumo, util para prototipado de agentes de razonamiento.
- Seguimiento estricto de instrucciones en aplicaciones de produccion: 92,6 en IFEval lo hace adecuado para tareas de formateo estructurado y transformacion de documentos, siempre que el runtime de inferencia este disponible.
- Razonamiento multilingue en matematicas: el resultado de 92,6 en MGSM permite usarlo en tutoria o resolucion de problemas en varios idiomas, aunque la lista de idiomas no esta publicada.

## Benchmarks y rendimiento

| Benchmark | Original | Mirai-S (29,0 GB) | Mirai-XS (20,5 GB) |
|---|---:|---:|---:|
| AIME 2025 | 93,3 | 90,0 | 93,3 |
| AIME 2026 | 93,3 | 96,7 | 96,7 |
| GPQA Diamond | 87,9 | 85,9 | 84,8 |
| MATH-500 | 98,8 | 98,6 | 98,4 |
| MMLU-Pro (1.400 preguntas) | 83,8 | 83,5 | 80,7 |
| IFEval | 94,1 | 92,6 | 92,4 |
| IFBench | 73,3 | 70,7 | 70,3 |
| MGSM | 93,4 | 92,6 | 92,2 |
| LiveCodeBench | 89,3 | 89,3 | 88,1 |
| **Media** | **89,7** | **88,9** | **88,6** |

Datos de la model card: una ejecucion por modelo con temperatura 1,0, top-p 1,0, min-p 0,005 y hasta 32k tokens de salida. Cada AIME tiene 30 preguntas, de modo que una pregunta equivale a 3,3 puntos. El modelo conserva el 99% de la puntuacion media del original. La evaluacion KL por defecto (romakl) sobre 20 conversaciones reporta 0,028 KL y 94,7% de acuerdo top-1 frente al original, aunque estas cifras se obtuvieron con embeddings y cabeza de salida en precision completa.

## Requisitos de hardware

- VRAM para pesos: 29,0 GB en 2 bits (modelo de lenguaje). Con embeddings y cabeza en 4 bits conviene reservar algo de margen adicional.
- GPU de centro de datos: una A100 80GB, H100 80GB o H200 permite cargar el modelo con amplio espacio para cache KV; las A100 40GB o L40S 48GB son el minimo realista para contexto moderado.
- GPU de consumo: una RTX 4090 (24 GB) no permite cargar los pesos completos en 2 bits; sera necesario repartir el modelo entre dos GPU o usar cuantizaciones adicionales no disponibles.
- Despliegue: vLLM esta anunciado como siguiente paso, pero aun no soportado. La aplicacion y CLI de Mirai no pueden cargar este checkpoint todavia. Opciones alternativas como llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles. Al ser un MoE con 7B activos, el coste computacional por token es comparable al de un modelo denso de 7B, pero la memoria por token es la de un modelo de 95B cuantizado.
- No se incluye especulador, por lo que no hay aceleracion por decodificacion especulativa en este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medio (9 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-S (este) | 95B totales, 7B activos, 2 bits | no disponible | 88,9 | Mistral 5 Ecosystem Open-Weight License | Hugging Face, runtime pendiente |
| NemoChonk-Nano-95B-A7B-Preview-XS | 95B totales, 7B activos, menor huella (20,5 GB) | no disponible | 88,6 | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview (original) | 95B totales, 7B activos, precision completa | no disponible | 89,7 | Mistral 5 Ecosystem Open-Weight License | Hugging Face |
| Otras cuantizaciones de Mistral 5 Nano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Perdida de calidad por cuantizacion: la KL reportada se midio con embeddings y cabeza de salida en precision completa; los ficheros almacenados usan 4 bits, lo que anade 0,014 KL adicionales segun la model card.
- Funcionalidades ausentes: no incluye codificador de vision ni cabeza de prediccion multi-token del modelo base; cualquier tarea multimodal no es posible con este checkpoint.
- Runtime inmaduro: vLLM esta pendiente, la app y CLI de Mirai no cargan el checkpoint y no hay especulador. No se puede usar en produccion sin resolver antes la infraestructura de inferencia.
- Versión desactualizada: el checkpoint se hizo con los pesos del 17 de diciembre, anteriores a la actualizacion mas reciente de Mistral; el autor anuncia nuevas cuantizaciones S y XS.
- Licencia: Mistral 5 Ecosystem Open-Weight License. Los terminos de uso comercial deben consultarse en LICENSE.md; no es una licencia permisiva tipo Apache 2.0.
- Datos incompletos: la model card no publica idiomas soportados, longitud de contexto, tipos de cuantizacion disponibles ni formato de pesos.
- Riesgo de alucinacion y sesgos: no hay informacion especifica para esta cuantizacion; debe asumirse el comportamiento del modelo base.
- Repositorio incompleto en el momento de la consulta: tamano de 0,0 GB y la model card indica "The weights are uploading"; las descargas y likes eran 0.
- Benchmarks con una sola ejecucion por modelo y condiciones de muestreo fijas; las cifras de AIME tienen granularidad de 3,3 puntos por pregunta, lo que limita la precision de la comparativa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/trymirai/NemoChonk-Nano-95B-A7B-Preview-S
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Model card del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/README.md
- Version XS: https://huggingface.co/trymirai/NemoChonk-Nano-95B-A7B-Preview-XS
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
- Repositorio de assets: https://assets.trymirai.com/images/logo/ml_small_logo.svg
