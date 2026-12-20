# PureTensorAI/Jais-3-0.9B-NVFP4A16

## Resumen

Jais-3-0.9B-NVFP4A16 es una cuantizacion NVFP4 (W4A16) del modelo Jais-3-0.9B de inception42, publicada por PureTensorAI. Se trata de un checkpoint de 0,9 GB que reduce el peso del modelo original en BF16 (2,16 GB) a pesos de 4 bits con activaciones en 16 bits, manteniendo embeddings, cabeza de salida y normas en BF16. El modelo base es un transformer de 28 bloques orientado a generacion de texto conversacional en arabe e ingles, con una ventana de contexto no especificada en la informacion disponible.

La relevancia de esta ficha radica en que la cuantizacion de este modelo concreto es tecnicamente dificil: el autor documenta que una receta GPTQ estandar pierde entre 11 y 25 puntos en MMLU o falla por completo, y que la causa es un token inicial con norma cuadratica millones de veces superior en una capa MLP temprana. PureTensorAI propone un GPTQ con estadisticas de calibracion limitadas por token y calibracion mixta (texto con y sin plantilla de chat), logrando una perdida de 2,5 puntos en MMLU, 2,1 en ArabicMMLU y 3,0 en GSM8K frente al modelo en BF16.

El checkpoint se publica como lanzamiento de prueba, sin afiliacion ni respaldo de los autores del modelo base, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 28 bloques con capas Linear cuantizadas (arquitectura exacta del base: no disponible) |
| Parametros totales | 0,9 B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4A16 (W4A16): valores 4-bit E2M1, escala FP8 E4M3 por grupo de 16, escala FP32 por tensor; formato compressed-tensors `nvfp4-pack-quantized` |
| Idiomas soportados | arabe (ar), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), 0,89 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 28 bloques. En esta version cuantizada se cuantizan los pesos de todas las capas `Linear` de los 28 bloques, mientras que los embeddings de tokens, la cabeza de salida, todas las normas y todas las activaciones permanecen en BF16. La cuantizacion se realizo con GPTQ (`block_size` 128, `dampening_frac` 0.01, `actorder` estatico) usando llm-compressor 0.15.0, compressed-tensors 0.20.1, transformers 5.21.0 y torch 2.14.1.

La innovacion tecnica documentada es un limite sobre el peso por token en las estadisticas de calibracion. En este modelo, una capa MLP temprana recibe en la primera posicion un token cuya norma cuadratica es millones de veces mayor que la de cualquier otra posicion, de modo que ese unico token concentra mas de un 99,9% de las estadisticas de calibracion de la capa. La capa afectada depende del arranque del texto: el bloque 1 si el prompt empieza con el token de inicio, el bloque 3 si no lo hace. El tokenizador del modelo no anade el token de inicio, por lo que las completaciones sin plantilla y los benchmarks estandar operan en el segundo regimen. La calibracion empleada usa 2.048 muestras de hasta 2.048 tokens: 1.024 pares de instruccion y respuesta en arabe (primeras filas de `arbml/CIDAR`) y 1.024 de `mlabonne/open-perfectblend`, con una de cada dos filas en texto plano sin plantilla de chat ni token de inicio. La plantilla de chat del modelo base exige un campo de razonamiento en los turnos de asistente; en calibracion y evaluacion se paso un `reasoning_content` vacio. No se dispone de datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional en arabe e ingles.
- Razonamiento y conocimiento general evaluado en MMLU (44,74 de accuracy) y ArabicMMLU (44,92 de accuracy).
- Razonamiento matematico basico evaluado en GSM8K (42,46 de exact match).
- Soporte de plantilla de chat con campo de razonamiento en los turnos de asistente (etiquetas think).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues limitadas a arabe e ingles.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistentes conversacionales en arabe para entornos con recursos limitados: el checkpoint de 0,89 GB puede desplegarse en GPU de gama media o consumer y gestionar conversaciones multi-turno en arabe e ingles con la plantilla de chat del modelo base.
- Clasificacion y respuesta a preguntas en arabe: con 44,92 de accuracy en ArabicMMLU, es adecuado para tareas de QA de dificultad media donde el coste de inferencia y el espacio en disco son prioritarios frente a la precision maxima.
- Generacion de texto en ingles en pipelines de bajo presupuesto: 44,74 en MMLU permite usarlo como generador de borradores o completaciones en aplicaciones donde un modelo de 0,9 B sea suficiente.
- Prototipado e investigacion en cuantizacion: el checkpoint documenta en detalle el fallo de GPTQ estandar y la receta corregida, por lo que sirve como caso de estudio reproducible para estudiar cuantizacion de modelos pequenos con tokens atipicos.
- Evaluacion comparativa de cuantizaciones: al incluir numeros de BF16 frente a cuantizado (MMLU, ArabicMMLU, GSM8K, perplejidad WikiText-2 y divergencia KL), es util como referencia en estudios de degradacion por cuantizacion.
- Despliegue en vLLM: el formato compressed-tensors `nvfp4-pack-quantized` esta etiquetado para vLLM, lo que permite servirlo como endpoint de generacion de texto con pesos de 4 bits.
- Tareas de generacion de texto sin plantilla de chat: la calibracion incluye texto plano sin token de inicio, por lo que el checkpoint mantiene calidad en completaciones directas y benchmarks estandar.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), con BF16 como referencia y evaluados con lm-evaluation-harness 0.4.13, sin plantilla de chat y con extraccion flexible en GSM8K:

| Benchmark | BF16 | Este checkpoint | Cambio | Test pareado |
|---|---:|---:|---:|---|
| ArabicMMLU, accuracy (14.455 preguntas) | 47,00 | 44,92 | -2,08 | 1.251 perdidas, 950 ganadas, p = 2e-10 |
| GSM8K, exact match (1.319 problemas) | 45,49 | 42,46 | -3,03 | 164 perdidas, 124 ganadas, p = 0,02 |
| MMLU, accuracy (14.042 preguntas) | 47,24 | 44,74 | -2,50 | 1.066 perdidas, 715 ganadas, p = 9e-17 |
| Perplejidad WikiText-2 (131.072 tokens) | 15,37 | 16,08 | +0,71 | no disponible |

Divergencia KL frente a BF16 (distribucion completa del siguiente token, teacher-forced, ventanas de 1.024 tokens):

| Texto | Tokens | KL media | Percentil 99 KL | Mismo token top que BF16 |
|---|---:|---:|---:|---:|
| WikiText-2 test (ingles) | 131.072 | 0,079 | 0,60 | 85,8% |
| Chat (`HuggingFaceH4/ultrachat_200k`, `test_sft`, 256 conversaciones, ingles) | 243.954 | 0,070 | 0,62 | 88,0% |
| Arabe (`arbml/CIDAR`, 256 pares desde la fila 9.000) | 72.413 | 0,101 | 0,93 | 84,2% |
| WikiText-2 test sin token de inicio | 130.944 | 0,083 | 0,68 | 85,4% |

Comparacion de recetas de calibracion medida por el autor en el mismo harness:

| Calibracion | MMLU | ArabicMMLU | GSM8K | KL sin token de inicio |
|---|---:|---:|---:|---:|
| Referencia BF16 | 47,24 | 47,00 | 45,49 | 0 |
| GPTQ estandar, todas las filas con plantilla de chat | 23,74 | 30,80 | 0,08 | 2,07 |
| GPTQ estandar, una de cada dos filas en texto plano | 33,88 | 36,01 | 20,92 | 0,136 |
| Round-to-nearest, sin calibracion | 43,63 | 40,97 | 31,99 | 0,141 |

Una segunda compilacion de la misma receta con filas de calibracion distintas (no publicada) obtuvo 44,86 en MMLU, 44,01 en ArabicMMLU y 43,37 en GSM8K, segun el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 0,89 GB en disco; con activaciones en 16 bits y overhead de runtime, la inferencia cabe comodamente en GPU de 4 GB o menos (estimacion propia, no publicada por el autor).
- GPU recomendadas: cualquier GPU con soporte de NVFP4 o, en su defecto, de compressed-tensors via vLLM; la informacion disponible no detalla modelos concretos.
- Cabe en GPU consumer: si, por el tamano de 0,89 GB; el autor no especifica modelos concretos.
- Opciones de despliegue: vLLM (etiquetado en la model card), transformers con compressed-tensors y llm-compressor para recalibracion. Soporte de llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos similares en la informacion disponible. Como referencia interna, el propio modelo base en BF16 (`inception42/Jais-3-0.9B`) ocupa 2,16 GB frente a 0,89 GB de este checkpoint, con las diferencias de calidad de la tabla de benchmarks.

| Modelo | Parametros | Contexto | MMLU | ArabicMMLU | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|---|---|
| Jais-3-0.9B-NVFP4A16 | 0,9 B | no disponible | 44,74 | 44,92 | 42,46 | Apache 2.0 | safetensors (W4A16) |
| inception42/Jais-3-0.9B (BF16) | 0,9 B | no disponible | 47,24 | 47,00 | 45,49 | no disponible | safetensors (BF16) |

## Limitaciones y advertencias

- Es un lanzamiento de prueba y no esta afiliado ni respaldado por los autores del modelo base.
- Perdida de calidad documentada frente a BF16: -2,5 puntos en MMLU, -2,1 en ArabicMMLU, -3,0 en GSM8K y +0,71 de perplejidad en WikiText-2.
- El tokenizador no anade el token de inicio; las evaluaciones y completaciones sin plantilla operan en un regimen distinto al del chat, y el checkpoint debe usarse con la calibracion mixta que incluye ese regimen.
- La plantilla de chat del modelo base exige un campo de razonamiento en los turnos de asistente; debe pasarse un `reasoning_content` vacio cuando no se use razonamiento.
- Idiomas limitados a arabe e ingles; el rendimiento en otros idiomas no esta documentado.
- Las metricas de KL en chat y arabe son optimistas porque comparten familia de dataset con la calibracion (filas distintas), segun el propio autor.
- Los resultados de benchmarks estan declarados por el autor y marcados como no verificados.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero esperables en un modelo de 0,9 B con 44-47 de accuracy en MMLU.
- Licencia Apache 2.0: permite uso comercial, pero la model card no detalla restricciones adicionales.
- El recuento de parametros no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/PureTensorAI/Jais-3-0.9B-NVFP4A16
- Modelo base: https://huggingface.co/inception42/Jais-3-0.9B
- Paper referenciado (arxiv:2506.07900): https://arxiv.org/abs/2506.07900
- Paper referenciado (arxiv:2402.17762): https://arxiv.org/abs/2402.17762
- Paper referenciado (arxiv:2611.10224): https://arxiv.org/abs/2611.10224
- Dataset de calibracion arabe: https://huggingface.co/datasets/arbml/CIDAR
- Dataset de calibracion ingles: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset de evaluacion de chat: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
