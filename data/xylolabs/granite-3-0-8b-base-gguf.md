# Xylolabs/granite-3.0-8b-base-GGUF

## Resumen

Granite-3.0-8b-base-GGUF es una colección de cuantizaciones GGUF del modelo base ibm-granite/granite-3.0-8b-base, publicadas por Xylolabs para su uso con llama.cpp. El modelo original es un transformer decoder-only de 8.170.835.968 parámetros (aproximadamente 8,17 mil millones) desarrollado por IBM Research como parte de la familia Granite 3.0, orientada a aplicaciones empresariales de generación de texto. Esta versión no es un modelo nuevo, sino una redistribución cuantizada del checkpoint base, calibrada con matrices de importancia (imatrix) para reducir la pérdida de calidad en cuantizaciones agresivas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B en hardware de consumo con una degradación medible y documentada: el autor publica métricas de divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada. La escalera cubre desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB), además de variantes IQ propias de Xylolabs (IQ1_S hasta IQ4_NL) pensadas para entornos con memoria muy limitada.

El modelo base está liberado bajo licencia Apache 2.0, lo que facilita su uso comercial, y el contexto nativo del modelo original es de 128K tokens según la documentación de IBM (no confirmado en la información proporcionada). La model card de esta cuantización no detalla idiomas ni datos de entrenamiento del modelo base, por lo que varios campos de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Granite 3.0) |
| Parametros totales | 8.170.835.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la model card de la cuantizacion cita 32K en su tabla de hardware) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer decoder-only de 8B parámetros. La información proporcionada no incluye detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o instrucción. Tampoco se documentan innovaciones arquitectónicas específicas (atención lineal, decodificación especulativa, SSM híbrido) en la model card de esta cuantización; cualquier afirmación al respecto requeriría consultar la documentación oficial de IBM para Granite 3.0.

La aportación técnica de esta publicación es el proceso de cuantización: el autor aplica calibración con imatrix para construir la escalera GGUF, y publica una evaluación de fidelidad frente a la referencia BF16 mediante divergencia KL media y acuerdo top-1 en WikiText-2 y en un conjunto de prosa reservada. Las variantes IQ propias (IQ1_S a IQ4_NL) se marcan como "pending" y las inferiores a 4,5 bits por peso se etiquetan explícitamente para uso con memoria limitada, lo que indica que el autor prioriza la transparencia sobre la recomendación indiscriminada de cuantizaciones extremas.

## Capacidades

- Generación de texto autoregresiva: al ser un modelo base (no instruct), está diseñado para continuación de texto y no para seguir instrucciones conversacionales sin ajuste adicional.
- Razonamiento y conocimiento general: capacidades heredadas del checkpoint Granite 3.0 8B base; la model card no detalla evaluaciones específicas.
- Código y matemáticas: no se documentan métricas ni capacidades específicas en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada para esta variante base.
- Soporte de agentes y razonamiento multi-paso: no documentado; al ser un modelo base, no incorpora plantilla de chat ni modo de razonamiento explícito.
- Capacidades multilingües: no disponible.
- Capacidades especiales (visión, audio, thinking mode): no disponible; el pipeline declarado es únicamente text-generation.

## Casos de uso

- Generación de texto y continuación de documentos: el modelo base puede utilizarse para autocompletar prosa técnica, artículos o documentación, aprovechando su naturaleza de modelo de lenguaje puro sin necesidad de plantilla de chat.
- Fine-tuning posterior sobre dominio específico: al ser un checkpoint base con licencia Apache 2.0, es adecuado como punto de partida para ajuste supervisado en tareas verticales (legal, sanitario, financiero) sin restricciones de uso comercial.
- Extracción y reescritura de contenido a gran escala: con cuantizaciones Q4_K_M (4,94 GB) o Q5_K_M (5,80 GB) puede desplegarse en una sola GPU de consumo para procesar lotes de texto en pipelines offline.
- Prototipado e investigación en entornos con VRAM limitada: las variantes IQ2 e IQ3 (desde 1,836 GB) permiten experimentar con un modelo de 8B en GPUs de 4-6 GB o en CPU, aceptando la pérdida de fidelidad documentada en la tabla de divergencia KL.
- Evaluación comparativa de cuantizaciones: la tabla de KL y top-1 publicada por el autor permite medir el impacto real de cada nivel de compresión antes de elegir un fichero para producción.
- Despliegue en estaciones de trabajo Apple Silicon: la model card cita Mac Studio M5 Max con 128 GB ejecutando Q8_0 a 32K de contexto, lo que habilita uso local en hardware de escritorio sin GPU dedicada.
- Servicio de inferencia ligero con llama.cpp: integrable mediante `llama-cli -hf Xylolabs/granite-3.0-8b-base-GGUF:Q4_K_M` o a través de servidores compatibles con la API de llama.cpp para aplicaciones internas de bajo coste.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización frente a la referencia BF16:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,199882 | 81,28% | 0,305275 | 73,47% |
| Q3_K_M | 4,00 GB | 0,068131 | 89,06% | 0,082745 | 86,28% |
| IQ4_XS | 4,43 GB | 0,027567 | 92,85% | 0,027803 | 91,28% |
| Q4_K_S | 4,69 GB | 0,024077 | 93,07% | 0,024957 | 91,75% |
| Q4_K_M | 4,94 GB | 0,020249 | 93,75% | 0,019896 | 92,84% |
| Q5_K_M | 5,80 GB | 0,007192 | 95,97% | 0,007352 | 95,29% |
| Q6_K | 6,71 GB | 0,002709 | 97,46% | 0,002960 | 97,02% |
| Q8_0 | 8,68 GB | 0,000816 | 98,47% | 0,001057 | 98,07% |

Las variantes IQ propias de Xylolabs (IQ1_S a IQ4_NL) figuran como "pending" y no tienen métricas publicadas en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde ~2 GB con IQ1_S (1,836 GB de pesos) hasta ~9-10 GB con Q8_0 (8,68 GB de pesos) más overhead de contexto KV.
- GPU recomendadas: la model card cita RTX 4090/3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB) y RTX PRO 6000 (96 GB) ejecutando Q8_0 con contexto de 32K.
- Cabe en GPU de consumo: sí. Q4_K_M (4,94 GB) es viable en GPUs de 8 GB; Q5_K_M (5,80 GB) en 8-12 GB; Q8_0 (8,68 GB) en 12 GB o más.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio. El tag "endpoints_compatible" sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada. La model card no incluye mediciones de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Granite 3.0 8B base (esta cuantizacion) | 8,17B | no disponible (32K citado en tabla de hardware) | Apache 2.0 | GGUF | Escalera de cuantizaciones con evaluacion KL publicada |
| ibm-granite/granite-3.0-8b-base | 8,17B | no disponible | Apache 2.0 | safetensors | Checkpoint original BF16; referencia de calidad |
| Llama 3.1 8B | 8,03B | 128K | Llama 3.1 Community License | safetensors, GGUF | Requiere aceptar licencia; no Apache 2.0 |
| Mistral 7B v0.3 | 7,25B | 32K | Apache 2.0 | safetensors, GGUF | Alternativa de tamano similar con licencia permisiva |
| Qwen2.5 7B | 7,62B | 128K | Apache 2.0 (mayoria de variantes) | safetensors, GGUF | Contexto mayor; ecosistema amplio de cuantizaciones |

La comparativa se limita a parametros, contexto, licencia y disponibilidad; no se dispone de benchmarks de tareas para el modelo Granite 3.0 8B en la información proporcionada, por lo que no se comparan puntuaciones de rendimiento.

## Limitaciones y advertencias

- Es un modelo base, no instruct: no sigue instrucciones ni mantiene conversaciones multi-turno de forma fiable sin fine-tuning o plantilla de chat adecuada.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ3 e IQ2, IQ1) degradan notablemente la fidelidad: Q2_K baja al 81,28% de acuerdo top-1 en WikiText-2 y al 73,47% en held-out, lo que puede ser inaceptable para tareas sensibles.
- Las variantes IQ propias de Xylolabs están marcadas como "pending": no tienen evaluación publicada, por lo que su calidad es desconocida más allá de la indicación del autor.
- Riesgo de alucinación inherente a los modelos de lenguaje de 8B; no se documentan mitigaciones específicas.
- Idiomas soportados no documentados en esta ficha; no se puede garantizar un rendimiento multilingüe sin consultar la documentación del modelo base.
- Sesgos conocidos: no documentados en la información proporcionada; se recomienda evaluar el checkpoint base de IBM antes de desplegar en producción.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del modelo base original y citar adecuadamente a IBM y a Xylolabs.
- El tamaño del repositorio (71,6 GB) implica que descargar la escalera completa consume un ancho de banda considerable; conviene descargar solo el fichero necesario.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/granite-3.0-8b-base-GGUF
- Modelo base en Hugging Face: https://huggingface.co/ibm-granite/granite-3.0-8b-base
- Repositorio de herramientas de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- llama.cpp (runtime compatible): https://github.com/ggerganov/llama.cpp
