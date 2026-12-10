# Sultang116/Llama-3.1-8B-Instruct-GPTQ-W8A16-PTQ-LSS

## Resumen

Este checkpoint es una cuantizacion GPTQ de solo pesos (W8A16) del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por el usuario Sultang116. No se trata de un modelo nuevo, sino de una version comprimida del modelo instructivo de Meta con pesos en enteros de 8 bits y activaciones en bfloat16, generada con llm-compressor y empaquetada en formato compressed-tensors para su uso con vLLM.

La motivacion del autor es de investigacion: el checkpoint forma parte de una rejilla controlada de experimentos (coleccion PTQ-LSS) que estudia como la cuantizacion post-entrenamiento afecta al comportamiento de modelos usados en simulacion social, por ejemplo en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la coleccion se construyen desde los modelos base en bfloat16 con la misma receta, datos de calibracion y versiones de herramientas, variando solo el metodo (RTN, GPTQ, AWQ), el numero de bits y el modelo base.

El modelo conserva la arquitectura y capacidades del Llama 3.1 8B Instruct original (transformer denso, 8.030 millones de parametros, contexto de 128.000 tokens), pero con un peso en disco de aproximadamente 9,2 GB y una perdida de calidad medida practicamente nula frente al bf16. Es relevante para quien necesite desplegar Llama 3.1 8B con menor huella de memoria manteniendo la fidelidad numerica del original en un entorno vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), cuantizacion GPTQ weight-only W8A16 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1 Instruct: 128.000 tokens) |
| Tipos de cuantizacion | Pesos int8, group size 128, simetrica; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponibles en la model card; el base Llama 3.1 soporta oficialmente ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; libreria vLLM |

## Arquitectura y entrenamiento

El modelo subyacente es Llama 3.1 8B Instruct, un transformer denso con atencion por grupos (GQA) y tokenizador BPE de 128.256 entradas. Este checkpoint no reentrena el modelo: aplica cuantizacion post-entrenamiento GPTQ sobre los pesos en bfloat16 de la revision `0e9e39f249a16976918f6564b8830bc894c89659`. Los pesos se almacenan como enteros de 8 bits con estrategia de grupo de tamano 128, simetrica, con observador `memoryless_minmax`; las activaciones permanecen en bfloat16 (esquema A16), de modo que solo se comprime el almacenamiento de pesos, no el computo de activaciones.

Los hiperparametros de GPTQ reportados son `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. La calibracion se realizo con C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. La capa `lm_head` se excluyo de la cuantizacion y se mantiene en bfloat16. Las herramientas usadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico con vLLM 0.25.0. El autor incluye una huella de integridad (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto conversacional e instructiva, heredada del Llama 3.1 8B Instruct original.
- Razonamiento y respuesta a preguntas de conocimiento general (evaluado con MMLU 5-shot).
- Generacion de codigo y matematicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, propio del formato instructivo de Llama 3.1.
- Capacidad de seguir instrucciones multi-turno y mantener contexto largo.
- Capacidades multilingues del base (ocho idiomas oficiales de Llama 3.1), aunque la calibracion de cuantizacion se hizo solo con datos en ingles.
- No incorpora vision, audio ni modo de razonamiento explicito con etiquetas think.
- Uso previsto declarado por el autor: checkpoint de investigacion para simulacion social, no ajustado ni evaluado para otros fines.

## Casos de uso

- Simulacion social y prediccion de respuestas a encuestas: el modelo se uso como variable independiente en un estudio de cuantizacion para medir el efecto de la compresion en tareas de prediccion de respuestas y de efectos de tratamiento, comparando con el bf16.
- Despliegue de bajo coste de un asistente instructivo: al ocupar unos 9,2 GB de pesos, permite servir Llama 3.1 8B en GPUs con menos memoria que el bf16 (que requiere unos 16 GB), manteniendo calidad practicamente identica.
- Evaluacion de pipelines de cuantizacion: sirve como referencia para comparar recetas GPTQ frente a RTN o AWQ en la misma rejilla experimental del autor.
- Atencion al cliente automatizada: el modelo hereda la ventana de contexto larga y el seguimiento de instrucciones del base, adecuado para conversaciones multi-turno con historial extenso.
- Generacion de codigo asistida: puede integrarse en herramientas de autocompletado o revision siempre que se valide la calidad, ya que el autor no lo evaluo especificamente en codigo.
- Investigacion academica sobre fidelidad de modelos cuantizados: util para reproducir experimentos con la misma receta, calibracion y versiones de herramientas documentadas.
- Prototipado en vLLM: permite levantar un endpoint compatible con OpenAI mediante `vllm serve` para pruebas de integracion antes de pasar a produccion.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2) | Incremento PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo | 7,217 | +0,01 % | 0,6820 | 99,91 % |

Los datos proceden de la model card del autor. La perplejidad se mide sobre WikiText-2 raw test con ventanas no solapadas de 2048 tokens, y MMLU con 5 ejemplos. No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 9,2 GB solo para pesos; con cache KV y overhead de vLLM conviene reservar entre 12 y 16 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; tambien funciona en GPUs de consumo con al menos 16 GB.
- Cabe en consumer GPU: si, en RTX 4080, RTX 4090, RTX 3090 y modelos con 16 GB o mas; en GPUs de 12 GB puede requerir reducir la longitud de contexto o el numero de secuencias concurrentes.
- Opciones de despliegue: vLLM es el backend validado por el autor (probado con vLLM 0.25.0). El formato compressed-tensors pack-quantized esta pensado para vLLM; no se documenta soporte para llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GPTQ W8A16) | 8,03 B | no disponible (base: 128k) | int8 group 128, A16 | Llama 3.1 Community | Hugging Face, vLLM |
| meta-llama/Llama-3.1-8B-Instruct | 8,03 B | 128k | bf16 | Llama 3.1 Community | Hugging Face |
| Otras celdas de la coleccion PTQ-LSS | 8,03 B (segun base) | no disponible | RTN / GPTQ / AWQ a 8 y 4 bits | Llama 3.1 Community | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de modelos comparables alternativos en la informacion proporcionada; la comparacion se limita a las variantes del propio autor y al base bf16.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor declara que no esta ajustado ni evaluado para usos distintos de la simulacion social; no hay garantias de calidad en produccion.
- Riesgo de alucinacion: inherente al modelo base Llama 3.1 Instruct, no mitigado por la cuantizacion.
- Sesgos: no se documentan analisis de sesgo especificos para este checkpoint; hereda los del base y los de los datos de calibracion C4 en ingles.
- Idioma: la calibracion se hizo solo con datos en ingles, por lo que el rendimiento en otros idiomas puede degradarse mas que en ingles respecto al bf16.
- Licencia: Llama 3.1 Community License, con politica de uso aceptable de Llama 3.1; el uso comercial esta permitido bajo los terminos de dicha licencia, pero requiere cumplir sus condiciones (incluida la atribucion "Built with Llama").
- Formato: al estar empaquetado con compressed-tensors, el soporte fuera de vLLM es limitado; no se documenta compatibilidad con llama.cpp u Ollama.
- Perdida de calidad: minima segun las metricas del autor (PPL +0,01 %, MMLU 99,91 % de recuperacion), pero medida solo en WikiText-2 y MMLU, no en tareas generativas o de codigo.
- Repositorio con muy poca traccion (27 descargas, 0 likes) y creado en 2026; conviene verificar los hashes SHA-256 antes de usarlo en entornos sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
