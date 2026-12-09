# vantbhp/VME-LTF-Large-1.1-GGUF

## Resumen

VME-LTF-Large-1.1-GGUF es la distribucion cuantizada en formato GGUF del modelo VME-LTF-Large-1.1, desarrollado por el autor independiente vantbhp. Se trata de un transformer denso con arquitectura de bucles (looped transformer) descrito en la model card como "Mistral3 Looped Dense" con una configuracion de repeticion de capas "10-20-10", lo que da lugar a un modelo base de 40 capas que, en modo de dos pasadas, alcanza 60 capas efectivas. El modelo cuenta con 23.572.408.320 parametros totales y esta orientado principalmente al idioma vietnamita, con soporte adicional de ingles.

La relevancia de esta publicacion reside en su soporte nativo para el paradigma de razonamiento "System-2" mediante bucles de inferencia en llama.cpp. El autor distribuye cuantizaciones especificas etiquetadas como "Looped" (Q4_K_M, Q5_K_M y Q6_K) que requieren un parche unificado de llama.cpp para funcionar con el flag `--vme-loops`, permitiendo alternar entre un modo rapido de una pasada y un modo de razonamiento de dos pasadas. Incluye ademas un fichero JSON de paridad que documenta verificaciones de equivalencia numerica en CUDA Blackwell.

El modelo se publica bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para despliegues en GPU de consumo gracias a sus cuantizaciones de 14 a 19 GB. No obstante, la informacion publica disponible es muy limitada: no hay datos de benchmarks, no se detalla la composicion del dataset de entrenamiento ni el proceso de alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucles (looped transformer), descrito como "Mistral3 Looped Dense" con configuracion 10-20-10 |
| Parametros totales | 23.572.408.320 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M-Looped (14 GB), Q5_K_M-Looped (16 GB), Q6_K-Looped (19 GB) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso con mecanismo de bucles: la model card indica una estructura "10-20-10" sobre una base Mistral3, lo que sugiere un bloque inicial de 10 capas, un segmento central de 20 capas que se reutiliza en pasadas adicionales y un bloque final de 10 capas. En modo de una pasada el modelo opera con 40 capas efectivas; en modo de dos pasadas (`--vme-loops 2`) alcanza 60 capas efectivas, reutilizando el segmento central como mecanismo de razonamiento iterativo. El fichero de paridad incluido menciona una verificacion `zero_init_alpha0_identity`, lo que apunta a un parametro de mezcla (alpha) inicializado a cero para garantizar que el comportamiento en la primera pasada sea identico al de un transformer estandar.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La model card unicamente documenta un resultado de perplejidad en vietnamita de 3.5335 en una pasada frente a 3.5270 en dos pasadas, medido en el contexto de las pruebas de paridad. Tampoco se detalla la innovacion de decodificacion especulativa ni tecnicas de atencion alternativa.

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles.
- Razonamiento iterativo mediante el modo de dos pasadas (`--vme-loops 2`), que incrementa las capas efectivas de 40 a 60.
- Modo rapido de una pasada (`--vme-loops 1`) totalmente compatible con llama.cpp estandar.
- Etiquetas think para modos de razonamiento, segun los tags de la model card ("reasoning").
- Capacidades matematicas basicas demostradas en el ejemplo de la model card (resolucion de ecuaciones cuadraticas).
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente, aunque el modo de bucles esta orientado a razonamiento.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues limitadas a vietnamita e ingles.

## Casos de uso

- Razonamiento matematico en vietnamita: el modelo puede resolver problemas algebraicos y ecuaciones paso a paso en modo de dos pasadas, aprovechando las 60 capas efectivas para descomponer el razonamiento. El ejemplo de la model card resuelve x^2 - 5x + 6 = 0.
- Asistente conversacional en vietnamita para atencion al cliente: el modo de una pasada ofrece baja latencia para respuestas rapidas, con la posibilidad de conmutar a dos pasadas en consultas complejas.
- Procesamiento de documentos en vietnamita: tareas de resumen, extraccion de informacion y reescritura en un idioma con cobertura limitada en modelos abiertos de gran tamano.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q4_K_M de 14 GB cabe en GPUs de 16-24 GB de VRAM, permitiendo inferencia local sin infraestructura en la nube.
- Investigacion sobre looped transformers: el modelo sirve como banco de pruebas para estudiar el efecto del numero de pasadas en la calidad de la generacion, con paridad numerica verificada frente al modelo base.
- Traduccion y adaptacion vi-en: util para pipelines de localizacion entre vietnamita e ingles donde se requiera un modelo abierto con licencia permisiva.
- Prototipado de agentes con razonamiento iterativo: el flag `--vme-loops` permite experimentar con presupuestos de computo variables en inferencia sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento documentado es la perplejidad en vietnamita en las pruebas de paridad: 3.5335 en una pasada y 3.5270 en dos pasadas, con una diferencia absoluta maxima de log-probabilidad de 0.0 frente al modelo base en CUDA Blackwell.

| Metrica | Valor |
|---|---|
| Perplejidad vietnamita (1 pasada) | 3.5335 |
| Perplejidad vietnamita (2 pasadas) | 3.5270 |
| Max abs logprob diff (paridad CUDA Blackwell) | 0.0 |
| Caracteres CJK en salida de prueba | 0 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 14 GB para Q4_K_M, 16 GB para Q5_K_M y 19 GB para Q6_K, mas el overhead de contexto y del runtime.
- GPU recomendadas: el autor indica que Q4_K_M es adecuado para GPUs de 16-24 GB de VRAM. Las verificaciones de paridad se realizaron en CUDA Blackwell, lo que sugiere soporte en GPUs de la generacion RTX 50. No se documentan requisitos para A100 o H100.
- GPU de consumo: si, cabe en RTX 4080, RTX 4090, RTX 5080 y RTX 5090 con la cuantizacion Q4_K_M; Q6_K requiere al menos 24 GB.
- Opciones de despliegue: llama.cpp con el parche unificado VME Looped (obligatorio para el modo de bucles). Compatible con llama-cli; no se documenta soporte en vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles. El modo de dos pasadas duplica aproximadamente el coste computacional del segmento central de 20 capas, por lo que se espera una latencia notablemente superior al modo de una pasada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia estructural, el modelo se basa en Mistral3 y comparte categoria con otros transformers densos de ~23 mil millones de parametros, pero no se han publicado datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VME-LTF-Large-1.1 | 23,6 B | no disponible | Apache 2.0 | GGUF en HF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cobertura linguistica muy limitada: solo vietnamita e ingles; el rendimiento en castellano no esta documentado y probablemente sea deficiente.
- Ausencia total de benchmarks publicos: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad, lo que impide validar su calidad frente a alternativas.
- Dependencia de un parche no estandar de llama.cpp: el modo de bucles requiere el parche unificado VME; sin el, solo funciona el modo de una pasada.
- Riesgo de alucinacion: no documentado ni mitigado explicitamente en la model card.
- Sesgos conocidos: no documentados; la composicion del dataset de entrenamiento es desconocida.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en conversaciones de contexto largo.
- Madurez del proyecto: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; se trata de una publicacion reciente y sin validacion comunitaria.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la falta de evaluaciones de calidad y seguridad traslada todo el riesgo al desplegador.
- El modo de dos pasadas incrementa el coste de inferencia sin garantia de mejora proporcional en todas las tareas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/vantbhp/VME-LTF-Large-1.1-GGUF
- Modelo base: https://huggingface.co/vantbhp/VME-LTF-Large-1.1
- Paper, blog, repositorio del parche y demos: no disponibles en la informacion proporcionada.
