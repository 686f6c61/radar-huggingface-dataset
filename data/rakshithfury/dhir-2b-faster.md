# RakshithFury/dhir-2b-faster

## Resumen

Dhir-2B Faster es una variante optimizada del modelo zenteiq-ai/Dhir-2B, un modelo de generacion de texto de 2.030 millones de parametros orientado al ecosistema linguistico indic. Lo desarrolla el usuario independiente RakshithFury y su aportacion principal no es un reentrenamiento, sino un conjunto de kernels CUDA y Triton personalizados para arquitecturas NVIDIA Blackwell (sm_120) que aceleran la inferencia manteniendo los pesos originales en precision completa BF16, sin cuantizacion.

El modelo resuelve un problema concreto de eficiencia: la implementacion estandar de Hugging Face lanza mas de 1.700 operaciones GPU pequenas por token, lo que deja la tarjeta infrautilizada. La variante fusiona operaciones (normalizacion, RoPE, atencion, SwiGLU) y reduce el numero de lanzamientos a unos 250 por token, elevando la utilizacion de GPU por encima del 95 % en decodificacion.

Es relevante ahora porque demuestra que es posible obtener aceleraciones de entre 3,7x y 6,1x en decodificacion y de hasta 1,74x en time-to-first-token sobre hardware Blackwell reciente sin sacrificar precision ni recurrir a tecnicas de compresion. El modelo base conserva su licencia Apache 2.0 y su soporte para once idiomas, con enfasis en hindi y otras lenguas indicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base zenteiq-ai/Dhir-2B) con kernels personalizados CUDA/Triton para sm_120 |
| Parametros totales | 2.030.167.040 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 16.384 tokens en los benchmarks; limite nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (la variante se distribuye en BF16 de precision completa; el modelo base puede admitir otras) |
| Idiomas soportados | en, hi, gu, bn, kn, ml, mr, or, pa, ta, te |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), con codigo personalizado (custom_code) |
| Tamano del repo | 4,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base zenteiq-ai/Dhir-2B es un transformer decoder-only de aproximadamente 2.000 millones de parametros. La variante Dhir-2B Faster no modifica los pesos ni el entrenamiento: redistribuye el checkpoint original en BF16 e incorpora un motor de inferencia propio con kernels escritos a mano para la arquitectura Blackwell (sm_120). Entre las optimizaciones destacan un kernel fusionado de RMSNorm con suma residual (4,9x a 6,4x mas rapido), un kernel que combina QK-RMSNorm por cabeza, RoPE, transposicion y escritura en KV cache (14,7x mas rapido a T=512), un kernel de Flash-Decoding con Split-KV y GQA 2:1 para decodificacion, y un kernel Triton de atencion causal para prefill.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO) en la documentacion proporcionada. La innovacion tecnica documentada se limita al plano de la inferencia: reduccion de lanzamientos de kernel, eliminacion de copias del KV cache mediante preasignacion estatica, uso de tablas cos/sin precalculadas en FP32 y aprovechamiento nativo del agrupamiento GQA para cargar K y V una sola vez por grupo.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, etiqueta conversational).
- Cobertura multilingue de once idiomas, con hindi como lengua indic principal y soporte para gujarati, bengali, kannada, malayu, marathi, oriya, punyabi, tamil y telugu.
- Inferencia en precision completa BF16 sin perdida de calidad por cuantizacion.
- Aceleracion especifica en hardware Blackwell mediante kernels CUDA y Triton propios.
- Compatibilidad con el ecosistema transformers y con codigo personalizado (custom_code) para cargar el motor optimizado.
- Procesamiento de contextos largos: los benchmarks cubren hasta 16.384 tokens tanto en prefill como en decodificacion.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en lenguas indicas: el modelo puede gestionar conversaciones multi-turno en hindi, tamil o bengali con una ventana de contexto de hasta 16K tokens, adecuada para historiales largos de soporte.
- Despliegue en estaciones de trabajo con GPU Blackwell consumer: gracias a los kernels optimizados, un unico RTX 5070 Ti puede servir decodificacion a 119-170 tokens por segundo en BF16, suficiente para asistentes interactivos en local.
- Generacion de contenido multilingue para mercados del subcontinente: redaccion y traduccion entre ingles y las diez lenguas indicas soportadas sin cuantizacion, preservando la calidad del modelo base.
- Procesamiento por lotes de documentos largos: con prefill a 15.500-21.400 tokens por segundo, es viable indexar o resumir corpus extensos en pipelines offline.
- Investigacion sobre eficiencia de inferencia: el repositorio incluye trazas de PyTorch Profiler, auditoria de precision y resultados JSON en bruto, lo que lo convierte en material de referencia para estudiar optimizacion de kernels en sm_120.
- Prototipado de asistentes conversacionales en entornos con recursos limitados: al caber en una GPU consumer y mantener BF16, evita los compromisos de calidad asociados a la cuantizacion en fases de validacion.
- Evaluacion comparativa de motores de inferencia: sirve como banco de pruebas para medir el impacto de kernels fusionados frente a Hugging Face Eager y torch.compile en la misma GPU.

## Benchmarks y rendimiento

Decodificacion (B=1, Eager frente a Eager, RTX 5070 Ti):

| Longitud de secuencia | HF Eager | Variante Blackwell | Aceleracion | Utilizacion GPU |
|---|---:|---:|---:|---:|
| 128 | 23,57 ms (42,4 t/s) | 5,89 ms (169,7 t/s) | 4,00x | 57,1 % → 95,6 % |
| 512 | 23,44 ms (42,7 t/s) | 5,92 ms (168,9 t/s) | 3,96x | 57,8 % → 96,1 % |
| 2.048 | 23,27 ms (43,0 t/s) | 6,29 ms (159,0 t/s) | 3,70x | 73,7 % → 96,4 % |
| 8.192 | 32,32 ms (30,9 t/s) | 7,28 ms (137,4 t/s) | 4,44x | 87,9 % → 96,6 % |
| 16.300 | 51,02 ms (19,6 t/s) | 8,37 ms (119,5 t/s) | 6,10x | 89,6 % → 97,3 % |

Prefill / TTFT (B=1):

| Longitud de prompt | HF TTFT (SDPA) | Variante Blackwell | Aceleracion | Throughput |
|---|---:|---:|---:|---:|
| 512 | 34,12 ms | 23,92 ms | 1,43x | 21.408 tok/s |
| 2.048 | 127,99 ms | 95,56 ms | 1,34x | 21.431 tok/s |
| 8.192 | 699,95 ms | 441,52 ms | 1,59x | 18.554 tok/s |
| 16.384 | 1.832,07 ms | 1.051,96 ms | 1,74x | 15.575 tok/s |

Generacion completa de 128 tokens: 3,97x mas rapida (3,00 s a 0,76 s). Decodificacion de un token: 1,58x mas rapida que torch.compile. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: el checkpoint BF16 ocupa aproximadamente 4,1 GB; se recomienda al menos 8-10 GB de VRAM para margen de KV cache y activaciones en contextos largos.
- GPU recomendadas: NVIDIA Blackwell sm_120 (RTX 5070 Ti es la referencia medida). Los kernels personalizados estan escritos especificamente para sm_120, por lo que en arquitecturas anteriores se usaria la ruta estandar de transformers.
- Cabe en GPU consumer: si, en RTX 5070 Ti y previsiblemente en otras tarjetas Blackwell con 12 GB o mas.
- Opciones de despliegue: transformers con el codigo personalizado del repositorio; el motor propio incluido; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput medidos: 5,89-8,37 ms por token en decodificacion segun contexto (119-170 t/s) y TTFT de 23,92-1.051,96 ms para prompts de 512 a 16K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---:|---|---|---|
| Dhir-2B Faster | 2,03 B | hasta 16K en benchmarks | Apache 2.0 | Kernels sm_120, BF16, enfoque en lenguas indicas |
| zenteiq-ai/Dhir-2B | 2,03 B | no disponible | Apache 2.0 | Modelo base sin optimizaciones; sirve de referencia en los benchmarks |
| Modelos indic de tamano similar | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La unica comparacion documentada es contra el propio modelo base ejecutado con Hugging Face Eager y torch.compile, con las cifras recogidas en la seccion de benchmarks.

## Limitaciones y advertencias

- Los kernels personalizados estan escritos para sm_120 (Blackwell); en GPUs Ampere, Ada u Hopper no se aplicarian las aceleraciones y habria que recurrir a la ruta estandar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y procede de un autor independiente: no hay validacion externa de la auditoria de precision ni de los benchmarks.
- No se documentan datos de sesgos, tasas de alucinacion ni evaluaciones de calidad del modelo base en la informacion disponible.
- El limite nativo de contexto del modelo base no se especifica; los 16K corresponden a las longitudes medidas en los benchmarks, no necesariamente al maximo soportado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base zenteiq-ai/Dhir-2B antes de un uso comercial en produccion.
- El rendimiento medido corresponde a B=1; no se aportan datos de throughput con lotes mayores ni de despliegue multiusuario.
- La cobertura linguistica se limita a los once idiomas declarados; el rendimiento fuera de ellos no esta evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RakshithFury/dhir-2b-faster
- Modelo base: https://huggingface.co/zenteiq-ai/Dhir-2B
