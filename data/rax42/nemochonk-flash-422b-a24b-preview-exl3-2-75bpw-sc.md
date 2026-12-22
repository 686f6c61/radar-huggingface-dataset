# rax42/NemoChonk-Flash-422B-A24B-Preview-EXL3-2.75bpw-SC

## Resumen

NemoChonk-Flash-422B-A24B-Preview-EXL3-2.75bpw-SC es una cuantizacion EXL3 de 2,75 bits por peso (bpw) realizada por el usuario rax42 sobre el modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, un modelo de tipo mixture-of-experts (MoE) con 422.000 millones de parametros totales y 24.000 millones activos segun la nomenclatura del nombre. La cuantizacion emplea la libreria exllamav3 y un esquema de auto-calibracion ("SC") que asigna bits por tensor segun su sensibilidad medida con divergencia KL, con el objetivo de reducir el peso de 228,5 GiB (formato MXFP4 de referencia) a 136,2 GiB manteniendo una perplejidad cercana a la del modelo sin cuantizar a ese bitrate.

El modelo resuelve el problema de desplegar un MoE de gran tamano en infraestructura con VRAM limitada: a 2,77 bpw efectivos en las capas de texto, la perdida de calidad medida (KLD medio de 0,0219 frente a 0,0509 de una cuantizacion EXL3 2,50 bpw sin calibracion) es sustancialmente menor que la de esquemas mas agresivos. Es relevante ahora porque permite ejecutar un modelo de 422B parametros totales en configuraciones de una o dos GPU de 80-96 GB, algo inviable con pesos en BF16 o incluso MXFP4.

El pipeline declarado es image-text-to-text, lo que indica que el modelo base admite entrada de imagen ademas de texto, aunque la model card de la cuantizacion no detalla las capacidades multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), segun nomenclatura del modelo base; detalles de capas no disponibles |
| Parametros totales | 422B (segun nombre del modelo base); 78.160.558.891 parametros reportados en metadatos del Hub para el checkpoint cuantizado |
| Parametros activos | 24B (segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2,75 bpw objetivo (2,77 bpw efectivo en capas de texto); asignacion por tensor: MoE (w1, w2) con patrones 5x(2,2), 20x(3,2), 8x(3,3), 1x(4,3), 2x(4,4); mixers 4-8 bits; shared FFN 5-7; dense FFN 5-6; MoE latent 7-8; lm_head 6 bits |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other" en el Hub) |
| Formato de pesos | safetensors con cuantizacion EXL3 (libreria exllamav3) |

## Arquitectura y entrenamiento

La cuantizacion se aplica sobre un modelo base MoE de 422B parametros totales y 24B activos. La receta de cuantizacion documentada por el autor incluye: cuantizador EXL3 con parametros `mul1`, `out_scales=auto` y `head_bits=6`; asignacion de bits por tensor basada en sensibilidad medida con KLD por tensor (`sc_measure.py`), con deflactacion PAV por capa y optimizacion mediante `sc_optimize.py -ks 1.0 -mink 2 -al 1.8`; calibracion con 384 filas generadas por el propio modelo en dominio (1,15 millones de tokens, `reasoning_effort=high`) y Hessianos de MoE ponderados por afinidad (`-mae 0.01`). Antes del escalado por canal y la rotacion de Hadamard se ponen a cero las neuronas muertas decaidas (media viva < 3e-4).

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni sobre innovaciones de arquitectura mas alla de su condicion de MoE. La model card solo documenta el proceso de cuantizacion, no el preentrenamiento.

## Capacidades

- Generacion de texto conversacional (pipeline declarado: conversational).
- Entrada de imagen ademas de texto (pipeline image-text-to-text), aunque sin detalle de resolucion, numero de imagenes ni tareas visuales soportadas.
- Razonamiento con modo de esfuerzo configurable: la calibracion y evaluacion usan `reasoning_effort=high`, lo que indica soporte de un parametro de esfuerzo de razonamiento.
- Capacidad de generacion de datos sinteticos en dominio: el propio modelo genero las 384 filas de calibracion (1,15M tokens).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (aunque el modo de razonamiento de alto esfuerzo es indicativo).
- Capacidades multilingues: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue de un MoE de 422B en una unica GPU de 80-96 GB: con 136,2 GiB de pesos en capas de texto y cabeza, el modelo cabe en configuraciones de dos GPU de 80 GB o una GPU de 141 GB (H200) con margen para KV cache, algo imposible con pesos MXFP4 (228,5 GiB). Adecuado cuando se necesita la calidad de un modelo de este tamano con presupuesto de VRAM restringido.
- Investigacion sobre cuantizacion de MoE: la receta documentada (sensibilidad KLD por tensor, deflactacion PAV, Hessianos ponderados por afinidad) sirve como referencia reproducible para estudiar el compromiso entre bitrate y calidad en modelos MoE de gran escala.
- Evaluacion comparativa de esquemas de cuantizacion: el conjunto de metricas publicadas (PPL, KLD medio, mediana, p90, p99) sobre 22 filas en dominio permite comparar directamente EXL3 2,75 bpw SC frente a EXL3 2,50 bpw y MXFP4 en un mismo banco de pruebas.
- Generacion de datos sinteticos en dominio con `reasoning_effort=high`: el modelo ya se ha usado para generar 384 filas de calibracion de alta calidad; el mismo flujo sirve para crear datasets de entrenamiento o evaluacion en un dominio concreto.
- Asistentes conversacionales con entrada multimodal: al declarar pipeline image-text-to-text, puede emplearse en aplicaciones que reciben imagenes y texto y producen respuestas conversacionales, siempre que se valide el soporte visual real del modelo base.
- Prototipado de pipelines de razonamiento de alto esfuerzo: el parametro `reasoning_effort=high` permite activar cadenas de razonamiento mas largas para tareas complejas de analisis o resolucion de problemas, con la contrapartida de mayor coste de tokens de salida.

## Benchmarks y rendimiento

Evaluacion publicada por el autor con `eval/qbench.py` sobre 22 filas en dominio retenidas (5.544 tokens de prompt y 55.691 tokens de respuesta, `reasoning_effort=high`):

| Modelo | bpw por capa | Tamano de pesos | PPL | KLD medio | KLD mediano | KLD p90 | KLD p99 |
|---|---:|---:|---:|---:|---:|---:|---:|
| HF MXFP4 (ref) | 4,63 | 228,5 GiB | 1,7186 | — | — | — | — |
| Noise floor (2^-9 por capa) | 4,63 | 228,5 GiB | 1,7186 | 0,001659 | 0,000139 | 0,003665 | 0,022494 |
| EXL3 2,50 bpw (plain) | 2,61 | 128,5 GiB | 1,8065 | 0,050862 | 0,007044 | 0,122887 | 0,629513 |
| EXL3 2,75 bpw (SC) | 2,77 | 136,2 GiB | 1,7539 | 0,021896 | 0,002304 | 0,047502 | 0,290725 |

La cuantizacion SC a 2,75 bpw reduce el KLD medio un 57 % respecto a EXL3 2,50 bpw (0,0219 frente a 0,0509) y la PPL de 1,8065 a 1,7539, a cambio de 7,7 GiB adicionales de pesos. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 136,2 GiB para capas de texto y cabeza en EXL3 2,75 bpw; el repositorio completo ocupa 156,4 GB en disco. Hay que anadir KV cache y overhead del runtime, que dependen de la longitud de contexto (no disponible).
- GPU recomendadas: dos GPU de 80 GB (A100/H100) o una H200 de 141 GB; el modelo no cabe en una unica GPU de 80 GB con los pesos completos.
- GPU consumer: no cabe en ninguna GPU consumer actual (24-48 GB) con los pesos completos; requeriria offloading a CPU/RAM, no documentado por el autor.
- Opciones de despliegue: exllamav3 (libreria declarada). No hay evidencia de soporte en vLLM, llama.cpp, Ollama o TGI para este formato EXL3.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (PPL / KLD medio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview EXL3 2,75 bpw SC | 422B totales / 24B activos | no disponible | 1,7539 / 0,0219 | mistral-5-ecosystem-open-weight-license | Hugging Face (rax42) |
| NemoChonk-Flash-422B-A24B-Preview EXL3 2,50 bpw (plain) | 422B totales / 24B activos | no disponible | 1,8065 / 0,0509 | mistral-5-ecosystem-open-weight-license | Hugging Face (mismo autor) |
| NemoChonk-Flash-422B-A24B-Preview HF MXFP4 | 422B totales / 24B activos | no disponible | 1,7186 / — | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| NemoChonk-Flash-422B-A24B-Preview (pesos completos) | 422B totales / 24B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |

No se dispone de datos sobre modelos comparables de otros fabricantes en la misma categoria (MoE de ~400B totales / ~24B activos) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- La cuantizacion a 2,75 bpw introduce perdida de calidad medible: KLD p99 de 0,2907 frente al suelo de ruido de 0,0225, es decir, la cola de peor caso se degrada mas de diez veces respecto a la referencia MXFP4.
- La evaluacion se realizo sobre solo 22 filas en dominio generadas por el propio modelo, lo que limita la generalizacion de las metricas a otros dominios y tareas.
- La licencia mistral-5-ecosystem-open-weight-license ("other" en el Hub) impone restricciones que deben revisarse en LICENSE.md antes de cualquier uso comercial; no se detallan los terminos en la informacion disponible.
- No hay informacion sobre longitud de contexto, idiomas soportados ni capacidades multimodales concretas, lo que impide garantizar su comportamiento en produccion para esos usos.
- El formato EXL3 solo es ejecutable con exllamav3; no hay constancia de compatibilidad con otros runtimes, lo que limita la portabilidad del despliegue.
- El modelo cuantizado tiene 3 descargas y 0 likes en el Hub en el momento de la consulta, y fue creado y actualizado el mismo dia (22 de diciembre de 2026), por lo que carece de validacion comunitaria.
- Los metadatos del Hub reportan 78.160.558.891 parametros para el checkpoint cuantizado, cifra que no coincide con los 422B del nombre del modelo base; conviene verificar el recuento real de parametros antes de planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/rax42/NemoChonk-Flash-422B-A24B-Preview-EXL3-2.75bpw-SC
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Libreria exllamav3: no se proporciona enlace en la informacion disponible
- Licencia (LICENSE.md): no se proporciona enlace directo en la informacion disponible
- Otros enlaces (papers, blogs, repos, demos): no disponible
