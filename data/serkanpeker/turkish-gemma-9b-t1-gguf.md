# serkanpeker/Turkish-Gemma-9b-T1-GGUF

## Resumen

Turkish-Gemma-9b-T1-GGUF es una coleccion de cuantizaciones GGUF para llama.cpp del modelo ytu-ce-cosmos/Turkish-Gemma-9b-T1, un ajuste en turco de la familia Gemma 2 de Google con 9.241.705.984 parametros. La publica el usuario serkanpeker y su valor diferencial no es el modelo en si, sino el proceso de cuantizacion: la mayoria de los ficheros emplean una importance matrix (imatrix) calculada sobre texto de Wikipedia en turco, lo que reduce la divergencia KL respecto al modelo BF16 original en comparacion con una cuantizacion sin matriz o con matriz en ingles.

El modelo resuelve un problema concreto de despliegue: hacer viable en hardware modesto un modelo de 9B especializado en turco sin degradar en exceso la calidad linguistica en ese idioma. Las cuantizaciones van desde Q8_0 (9,83 GB) hasta IQ3_M (4,49 GB), con metricas de divergencia KL medidas sobre 562 documentos paralelos de FLORES+ evaluados tanto en turco como en ingles.

Es relevante ahora porque la mayoria de cuantizaciones publicadas de modelos Gemma usan matrices de calibracion en ingles, lo que penaliza idiomas con morfologia aglutinante y vocabulario propio como el turco. Este repositorio cuantifica y publica empiricamente esa diferencia: en Q4_K_M, la matriz turca reduce la KL divergence en turco un 33% frente a la version sin matriz (0,0346 frente a 0,0515).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2, segun modelo base) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_M (sufijo -tr indica imatrix turca) |
| Idiomas soportados | tr, tur, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base ytu-ce-cosmos/Turkish-Gemma-9b-T1 es un ajuste de Gemma 2 de 9B parametros orientado al turco. La model card de esta cuantizacion no detalla la arquitectura interna ni el proceso de entrenamiento del modelo base, por lo que los datos de composicion del dataset de preentrenamiento, numero de tokens y uso de RLHF/DPO no estan disponibles en la informacion proporcionada. Si se confirma que la base es Gemma 2, la arquitectura seria un transformer decoder-only con atencion por ventanas alternada y atencion global, aunque este extremo no se verifica en la model card.

La innovacion tecnica documentada esta en el proceso de cuantizacion. Todas las variantes excepto Q8_0 usan una importance matrix calculada con 200 fragmentos de 512 tokens de Wikipedia en turco (wikimedia/wikipedia 20231101.tr), con articulos disjuntos del texto de evaluacion. La conversion se hizo con llama.cpp b12116 (commit 5851a8e). El repositorio base carecia de tokenizer.model, por lo que se uso el SentencePiece de Gemma 2 de unsloth/gemma-2-9b (revision 9145841); el vocabulario GGUF se verifico contra el tokenizer.json base: los 256.000 ids coinciden, 31 de ellos con diferencias solo de notacion. Los ids 7 y 8 corresponden a las etiquetas think del modelo y estan presentes en el vocabulario GGUF.

## Capacidades

- Generacion de texto conversacional en turco e ingles, con etiquetas think para razonamiento explicito segun la model card.
- Razonamiento de multiples pasos mediante modo thinking (los marcadores de razonamiento estan integrados en el vocabulario).
- Capacidades multilingues limitadas a turco e ingles segun los metadatos del repositorio.
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como API.
- Inferencia via llama.cpp y servidores compatibles (llama-server).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en turco: el modelo puede gestionar conversaciones multi-turno en turco con calidad cercana al BF16 usando Q4_K_M-tr (5,76 GB), adecuado para despliegue en una sola GPU consumer de 8-12 GB.
- Generacion de contenido editorial en turco: redaccion y resumen de articulos con la variante Q5_K_M-tr (6,65 GB), que mantiene el 95,7% de coincidencia en el token top respecto al BF16.
- Traduccion turco-ingles: dado que la KL divergence se midio sobre documentos paralelos FLORES+, el modelo es apto para tareas de traduccion entre ambos idiomas, aunque la calidad en turco es inferior por token (1,46-1,55 veces la KL del ingles).
- Despliegue en servidores sin GPU dedicada: la variante IQ3_M-tr (4,49 GB) permite ejecucion en CPU con llama.cpp, con una penalizacion de KL mayor (0,1211 en turco) pero funcional para tareas de baja exigencia.
- Prototipado e investigacion en PLN turca: util para experimentos academicos que requieran un modelo de 9B en turco con licencia Gemma y pesos ligeros.
- Asistentes conversacionales locales: Q4_K_M-tr o IQ4_XS-tr caben en GPUs consumer y permiten ejecucion offline en aplicaciones de escritorio o movil de gama alta.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye la imatrix y scripts de medicion (speker/turkish-tax en GitHub), lo que lo convierte en material de referencia para estudiar el impacto de matrices de calibracion por idioma.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Proporciona metricas de divergencia KL frente al GGUF BF16 sobre 562 documentos paralelos de FLORES+:

| Fichero | Tamano (GB) | KLD turco | KLD ingles | Mismo token top (turco) |
|---|---|---|---|---|
| Q8_0.gguf | 9,83 | 0,0014 | 0,0009 | 98,5% |
| Q6_K-tr.gguf | 7,59 | 0,0049 | 0,0032 | 97,1% |
| Q5_K_M-tr.gguf | 6,65 | 0,0108 | 0,0070 | 95,7% |
| Q4_K_M-tr.gguf | 5,76 | 0,0346 | 0,0227 | 92,4% |
| IQ4_XS-tr.gguf | 5,18 | 0,0500 | 0,0343 | 90,9% |
| IQ3_M-tr.gguf | 4,49 | 0,1211 | 0,0807 | 86,2% |
| Q4_K_M sin imatrix (referencia) | 5,76 | 0,0515 | 0,0345 | 90,7% |

En cuatro muestras de calibracion (semilla 42 para los ficheros subidos, y semillas 1, 2 y 3), la imatrix turca dio un 1,8% menos de KL divergence media en turco en Q4_K_M que una imatrix inglesa (0,03433 frente a 0,03496), con la diferencia en la misma direccion en las cuatro muestras. En ingles fue un 1,6% menor en tres de las cuatro muestras. El Q4_K_M-tr subido tiene un 33% menos de KL divergence en turco que Q4_K_M sin imatrix (0,0346 frente a 0,0515).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas overhead de contexto. Q8_0 requiere ~10-11 GB; Q6_K-tr ~8 GB; Q5_K_M-tr ~7 GB; Q4_K_M-tr ~6 GB; IQ4_XS-tr ~5,5 GB; IQ3_M-tr ~5 GB.
- GPU recomendadas: A100 o H100 para mayor throughput y contexto largo; RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3090/4080 (16-24 GB) para Q6_K o Q5_K_M.
- Cabe en GPU consumer: si. Q4_K_M-tr e IQ4_XS-tr caben en GPUs de 8 GB (RTX 3060 Ti, RTX 4060); IQ3_M-tr en GPUs de 6 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), Ollama, LM Studio y cualquier runtime compatible con GGUF. El tag endpoints_compatible sugiere soporte en endpoints de Hugging Face.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Turkish-Gemma-9b-T1-GGUF (este) | 9,24B | no disponible | tr, en | gemma | GGUF |
| ytu-ce-cosmos/Turkish-Gemma-9b-T1 (base) | 9,24B | no disponible | tr, en | gemma | safetensors |
| Gemma 2 9B (original) | 9B | 8.192 tokens (segun documentacion publica de Gemma 2) | multilingue | gemma | safetensors, GGUF |

La comparacion con otros modelos turcos de tamano similar (por ejemplo, ajustes de Llama 3 o Mistral en turco) no esta disponible en la informacion proporcionada. El dato diferencial frente al modelo base es el formato GGUF y la cuantizacion con imatrix turca, que no existe en el repositorio original.

## Limitaciones y advertencias

- La KL divergence mide distancia respecto al modelo BF16 en texto no usado para calibracion, no precision en tareas. No sustituye a una evaluacion funcional.
- El texto en turco muestra entre 1,46 y 1,55 veces la KL divergence por token del ingles en todos los ficheros subidos: el modelo es menos fiable en turco que en ingles a igual cuantizacion.
- FLORES+ puede formar parte de los datos de entrenamiento del modelo base, lo que podria inflar las metricas de evaluacion.
- Riesgo de alucinacion no cuantificado en la model card; aplican las limitaciones generales de los modelos de lenguaje de 9B.
- La licencia Gemma impone restricciones de uso comercial y una politica de usos prohibidos (Gemma Prohibited Use Policy, seccion 3.2 de los terminos). Es obligatorio conservar el fichero NOTICE y la copia de los terminos incluida como LICENSE.
- Los ficheros son versiones modificadas de los pesos originales; cualquier redistribucion debe cumplir los terminos de Gemma.
- El repositorio base no incluia tokenizer.model; la conversion uso el tokenizer de unsloth/gemma-2-9b, verificado contra el tokenizer.json base, pero conviene validar el comportamiento del tokenizador en produccion.
- No se documentan sesgos especificos ni evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/serkanpeker/Turkish-Gemma-9b-T1-GGUF
- Modelo base: https://huggingface.co/ytu-ce-cosmos/Turkish-Gemma-9b-T1
- Dataset de mediciones: https://huggingface.co/datasets/serkanpeker/turkish-tax
- Repositorio GitHub con scripts y logs: https://github.com/speker/turkish-tax
- Tokenizer usado en la conversion: https://huggingface.co/unsloth/gemma-2-9b
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
