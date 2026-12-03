# Zahid2005/Maria-1B-SMQA

## Resumen

Maria-1B-SMQA es un modelo de lenguaje de pesos abiertos de 1.070 millones de parametros (1,07B) desarrollado por el usuario Zahid2005 y publicado en Hugging Face bajo licencia Apache 2.0. Su principal aportacion es la arquitectura Soft-Mixture Query Attention (SMQA), una variante de la atencion que busca desacoplar la capacidad expresiva de las consultas (queries) del coste fisico de la cache KV, manteniendo la huella de memoria de Grouped-Query Attention (GQA).

El modelo parte del checkpoint fundacional Maria-1B, preentrenado con 20.000 millones de tokens, y se adapta a la arquitectura SMQA de 5 ranuras mediante una operacion de proyeccion exacta ("projection surgery"). La arquitectura consta de 18 capas, tamano oculto de 2.048, FFN SwiGLU de 5.632 y un vocabulario de 128.256 tokens, con una longitud de contexto de 8.192 tokens y RoPE con theta de 500.000.

Es relevante porque propone una alternativa tecnica a MLA (DeepSeek) y a GQA para atencion de contexto largo: segun la model card, a L=16.384 reduce la latencia de atencion forward a 63,18 ms frente a 153,60 ms de MLA y 174,58 ms de MHA, con una huella de VRAM de 605,9 MB. No obstante, el modelo es muy pequeno y los resultados de perplejidad reportados son elevados, lo que lo situa como una prueba de concepto de arquitectura mas que como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Soft-Mixture Query Attention (SMQA) y RoPE |
| Parametros totales | 1.073.515.904 (1,07B); 811.192.320 sin embeddings |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (RoPE theta = 500.000,0) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; sin GGUF oficial) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors (FP16), con custom_code (trust_remote_code) |

## Arquitectura y entrenamiento

SMQA es una variante de atencion que combina conceptos de GQA y de mezcla suave (soft mixture). Emplea 16 cabezas de consulta base organizadas en 4 grupos KV (4 bases por grupo), mas 1 cabeza compartida que atiende al contexto KV medio global. Un router dependiente de la entrada asigna pesos softmax sobre las 4 bases de cada grupo, de modo que la representacion de las queries se mezcla de forma continua y diferenciable. Esto preserva la huella de memoria de GQA (solo 4 cabezas KV, 2.048 B/token en FP16) sin recurrir a estimadores straight-through ni descartar tokens.

El entrenamiento parte del checkpoint Maria-1B con 20.000 millones de tokens de preentrenamiento y se adapta a la arquitectura SMQA mediante una operacion de proyeccion exacta. La model card no detalla la composicion del dataset, el numero de tokens de la fase de adaptacion ni si hubo RLHF o DPO. La innovacion tecnica destacable es la reduccion de latencia en atencion de contexto largo: 63,18 ms a L=16.384 frente a 153,60 ms de MLA y 174,58 ms de MHA, con 605,9 MB de VRAM pico en forward.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Razonamiento basico y continuacion de texto; no se documentan modos de pensamiento ni etiquetas think.
- Codigo y matematicas: no se documentan capacidades especificas ni benchmarks al respecto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: atencion de contexto largo eficiente (hasta 8.192 tokens) gracias a SMQA.
- Vision y audio: no soportados.

## Casos de uso

- Investigacion en arquitecturas de atencion: sirve como banco de pruebas reproducible para comparar SMQA con GQA, MHA y MLA en tareas de perplejidad y latencia, dado que el codigo es abierto y los pesos estan en SafeTensors.
- Experimentos de contexto largo en laboratorio: con 8.192 tokens de ventana y RoPE theta de 500.000, permite medir el comportamiento de la atencion soft-mixture en secuencias largas sin requerir GPUs de gran memoria.
- Prototipado de pipelines de generacion de texto en ingles: util para validar integraciones con `transformers` y `trust_remote_code` antes de migrar a modelos mayores.
- Docencia y formacion: modelo pequeno (1,07B) que cabe en GPUs de consumo en FP16, adecuado para explicar el funcionamiento interno de la atencion y la cache KV.
- Benchmarking de kernels de atencion: su implementacion SDPA permite comparar latencias de kernels personalizados frente a implementaciones estandar.
- Fine-tuning ligero: al ser Apache 2.0 y de 1,07B parametros, es viable ajustarlo con LoRA en una sola GPU para tareas especificas en ingles.

## Benchmarks y rendimiento

Resultados reportados en la model card (paridad iso-parametrica de ~9,45M parametros no-embedding):

| Mecanismo | WikiText-2 PPL | WikiText-103 PPL | Latencia forward L=16.384 | VRAM pico forward |
|---|---|---|---|---|
| SMQA (Maria-1B-SMQA) | 457,06 ± 6,12 | 563,25 | 63,18 ms (2,43x) | 605,9 MB |
| MLA (DeepSeek-V2) | 437,18 ± 4,52 | 565,31 | 153,60 ms | 989,4 MB |
| MoE-Attention (Top-1) | 462,00 ± 10,69 | 566,73 | 55,24 ms | 515,4 MB |
| Residual MoB (v2) | 477,88 ± 3,57 | 573,55 | 77,35 ms | 676,7 MB |
| GQA (16Q/4KV) | 557,06 ± 21,74 | 655,32 | 153,25 ms | 775,3 MB |
| MHA (16Q/16KV) | 570,97 ± 27,36 | 700,77 | 174,58 ms | 914,0 MB |

Segun la model card, SMQA supera a GQA en 100,00 puntos de perplejidad (p = 0,0108, d de Cohen = 6,26) y a MHA en 113,91 puntos (p = 0,0151). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,6 GB en FP16 para los pesos (repo de 2,6 GB); en cuantizacion de 8 bits o 4 bits se reduciria a ~1,3 GB y ~0,7 GB respectivamente, aunque no se publican pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son validas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requerido por el custom_code); vLLM, llama.cpp, Ollama y TGI no estan documentados como soportados.
- Latencia y throughput: la model card reporta 63,18 ms de atencion forward a L=16.384; no se publican cifras de throughput de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maria-1B-SMQA | 1,07B | 8.192 | SMQA (soft mixture) | Apache 2.0 | Hugging Face |
| DeepSeek-V2 (MLA) | 236B totales (MoE) | 128K | Multi-head Latent Attention | DeepSeek License | Hugging Face |
| Modelos GQA de ~1B (p. ej. familia Llama 3.2 1B) | ~1,2B | 128K | GQA | Llama 3.2 Community License | Hugging Face |

La comparacion directa con DeepSeek-V2 es asimetrica por diferencia de escala; se incluye solo como referencia del mecanismo MLA evaluado en la model card. No se dispone de datos de benchmarks estandar para comparar el rendimiento de Maria-1B-SMQA con modelos de proposito general del mismo tamano.

## Limitaciones y advertencias

- Modelo muy pequeno (1,07B) con perplejidad elevada en WikiText-2 (457,06) y WikiText-103 (563,25); no es adecuado para tareas de produccion que requieran calidad de texto alta.
- Solo soporta ingles; no hay evidencia de capacidades multilingues.
- No se documentan sesgos, pero al derivar de un preentrenamiento de 20.000 millones de tokens sin detalle de composicion, pueden heredar sesgos del corpus.
- Riesgo de alucinacion elevado dado el tamano y la falta de alineacion documentada (no se menciona RLHF ni DPO).
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del autor; conviene auditar el codigo antes de usarlo en entornos sensibles.
- No hay pesos cuantizados oficiales (GGUF, AWQ, GPTQ) ni soporte documentado en vLLM, llama.cpp u Ollama.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo limita su aplicacion practica.
- Los benchmarks de la model card corresponden a experimentos iso-parametricos de ~9,45M parametros no-embedding, no al modelo completo de 1,07B; deben interpretarse como evidencia del mecanismo de atencion, no del rendimiento final del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Zahid2005/Maria-1B-SMQA
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
