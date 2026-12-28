# ray0rf1re/hyperNix.4.0.2-nano-core

## Resumen

hyperNix.4.0.2-nano-core es un modelo de lenguaje de 3,48 millones de parametros desarrollado por ray0rf1re, entrenado desde cero con la libreria propietaria HyperNix (arquitectura HyperNix0xV3) y publicado en Hugging Face. Se trata de un modelo base de generacion de texto en ingles, resultado de un ajuste continuado (continued pretraining) sobre ray0rf1re/hyperNix.4.0.1-nano, orientado a producir texto mas limpio y coherente que su version padre.

El modelo es relevante como ejercicio de investigacion en modelos de lenguaje de escala muy reducida: entrena en una unica GPU consumer (GTX 1080 de 8 GB) durante 6,5 horas, con 149,4 millones de tokens en esta etapa y una ventana de contexto configurada de 512 tokens (ampliada desde 128 en la version anterior). Su licencia MITNC-1.0 no es de codigo abierto aprobada por la OSI y excluye explicitamente a Anthropic y afiliados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (transformer, libreria hypernix) |
| Parametros totales | 3.481.172 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana Tidepool) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | MITNC-1.0 (LicenseRef-MITNC-1.0, source-available, no aprobada por OSI) |
| Formato de pesos | safetensors (repo principal); copia en formato Transformers en ray0rf1re/hyperNix.4.0.2-nano-core-hf |

## Arquitectura y entrenamiento

El modelo pertenece a la familia HyperNix0xV3 y se ejecuta mediante la libreria hypernix (version 0.73.3), con un mecanismo de ventana de atencion denominado Tidepool, ampliado de 128 a 512 tokens en esta etapa sin cambiar el layout de pesos ni el tokenizador. El entrenamiento de esta fase uso 149.413.888 tokens en 2.806 pasos, con 1.664 tokens de contexto por paso (212.992 tokens por paso efectivos), optimizador PressureCookerV7 balanced con momento en fp32 y LR pico de 0,0008 con decaimiento coseno. La perdida en validacion bajo de 5,514 a 3,700.

Los datos se transmitieron en streaming desde HuggingFaceFW/fineweb-edu (85,2 M tokens), HuggingFaceTB/smollm-corpus (31,0 M), wikimedia/wikipedia (25,0 M), HuggingFaceTB/finemath (8,0 M) y una coleccion personalizada de citas de Abirate/english_quotes (0,18 M). El modelo padre se entreno ademas con fineweb-edu, AO3-2020, Stack v3 y Nemotron-Pretraining-SFT-v1. No se menciona RLHF, DPO ni ajuste por instrucciones en esta etapa; es un modelo base sin alineamiento.

## Capacidades

- Generacion de texto en ingles a partir de un prompt, con decodificacion autoregresiva estandar (temperatura, top-p, repetition penalty).
- Continuacion de texto y finalizacion de fragmentos; el autor muestra ejemplos de prompts sobre el ciclo del agua, codigo Python, aritmetica e historia.
- No dispone de modo de razonamiento explicito, tool calling, function calling ni soporte de agentes.
- No soporta vision, audio ni modalidades adicionales.
- Capacidad multilingue limitada al ingles; no hay indicios de entrenamiento en otros idiomas.
- Capacidades muy limitadas en codigo, matematicas y hechos: los ejemplos no editados de la model card muestran salidas incoherentes en Python, aritmetica y texto factual.

## Casos de uso

- Investigacion academica sobre dinamicas de entrenamiento a escala minima: util para estudiar curvas de perdida, efectos del LR, ampliacion de ventana de atencion y tecnicas de optimizacion (PressureCookerV7) con presupuesto de una sola GPU consumer.
- Experimentos de tokenizacion y arquitectura: al ser un modelo de 3,48 M de parametros entrenado desde cero, permite iterar rapidamente sobre cambios de configuracion (ventana, layout de pesos, tokenizador) sin coste computacional apreciable.
- Benchmarking de infraestructura de inferencia: su tamano permite probar pipelines de hypernix.wrap, integracion con lm-evaluation-harness y scripts de evaluacion como ArithMark en entornos de bajo recurso.
- Docencia y demostraciones: sirve para ilustrar de forma tangible las limitaciones de los modelos de lenguaje pequenos (alucinacion, coherencia local, ausencia de alineamiento) en cursos o talleres.
- Generacion de texto de relleno o plantillas en ingles donde no se requiera precision factual, siempre con revision humana y sin uso en produccion orientada al usuario.
- Base para experimentos de ajuste fino (fine-tuning) sobre dominios muy acotados, aprovechando su bajo coste de entrenamiento en GPU consumer.

## Benchmarks y rendimiento

Evaluaciones zero-shot en float32 con lm-evaluation-harness (acc_norm) y scripts ArithMark de AxiomicLabs, ejecutadas localmente con hypernix.wrap:

| Modelo | Int Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-4 | AM-3 | AM-2 |
|---|---|---|---|---|---|---|---|---|
| hyperNix.4.0.1-nano | n/a | 26,99 | 33,46 | 22,10 | 53,70 | n/a | 28,70 | n/a |
| hyperNix.4.0.1-nano-core | n/a | 26,83 | 31,36 | 21,42 | 53,70 | n/a | 27,80 | n/a |
| hyperNix.4-nano | n/a | 26,41 | 31,99 | 22,10 | 55,06 | n/a | 29,20 | n/a |
| hyperNix.4.0.2-nano-core | 3,69 | 26,81 | 32,45 | 20,90 | 53,21 | n/a | 28,80 | n/a |
| hyperNix.4.0.2-nano | 4,71 | 27,05 | 31,44 | 20,82 | 54,95 | n/a | 30,00 | n/a |

Los resultados son cercanos al azar en la mayoria de tareas, coherente con un modelo de 3,48 M de parametros. Existe una submission pendiente al leaderboard Open SLM de AxiomicLabs.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 (3,48 M de parametros ocupan aproximadamente 14 MB en pesos, mas overhead de runtime y buffers de contexto); en cuantizacion int8 o int4 seria aun menor, aunque no se distribuyen pesos cuantizados.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor lo entreno en una NVIDIA GeForce GTX 1080 de 8 GB. Tambien es viable en CPU.
- Cabe en cualquier GPU consumer, incluso integradas, y en Raspberry Pi o entornos embebidos con suficiente RAM.
- Opciones de despliegue: libreria hypernix (hypernix.wrap), copia en formato Transformers con trust_remote_code=True; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; por el tamano, la generacion es practicamente instantanea en CPU y GPU modernas, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| hyperNix.4.0.2-nano-core | 3,48 M | 512 | MITNC-1.0 (source-available) | Hugging Face, libreria hypernix |
| SmolLM2-135M (HuggingFaceTB) | 135 M | 2.048 | Apache 2.0 | Hugging Face, Transformers, llama.cpp, vLLM |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Hugging Face, amplio ecosistema |
| TinyStories-1M (roneneldan) | ~1 M | 512 | MIT | Hugging Face, Transformers |

Los modelos comparables de la misma categoria (modelos muy pequenos en ingles) tienen ordenes de magnitud mas parametros, contexto mas largo y licencias permisivas estandar; hyperNix.4.0.2-nano-core destaca por su escala extrema y su licencia restrictiva hacia partes excluidas. No se dispone de comparativas de rendimiento directas con estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion muy pequeno: el autor advierte explicitamente de hechos incorrectos, codigo roto y aritmetica erronea.
- Sin ajuste de seguridad ni alineamiento (no safety tuning); puede generar contenido inapropiado o sin filtro.
- Ventana de contexto de solo 512 tokens, insuficiente para tareas que requieran contexto largo.
- Solo entrenado en ingles; no se espera buen rendimiento en castellano ni en otros idiomas.
- Riesgo alto de alucinacion y de incoherencia a partir de pocas decenas de tokens, como muestran los ejemplos sin editar de la model card.
- Licencia MITNC-1.0: no es una licencia de codigo abierto aprobada por la OSI; excluye a Anthropic, PBC y afiliados, y reserva derechos de mineria de texto y datos frente a esas partes. Revisar el archivo LICENSE antes de cualquier uso comercial o redistribucion.
- Los datasets y componentes del modelo base conservan sus propios terminos; la licencia no relicencia materiales de terceros.
- No apto para produccion orientada al usuario sin revision humana y sin validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core
- Copia en formato Transformers: https://huggingface.co/ray0rf1re/hyperNix.4.0.2-nano-core-hf
- Modelo base: https://huggingface.co/ray0rf1re/hyperNix.4.0.1-nano
- Licencia MITNC-1.0: https://github.com/the-shop/mitnc/blob/main/LICENSE
- Discusion del leaderboard Open SLM: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/discussions/438
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- Dataset wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset finemath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset english_quotes: https://huggingface.co/datasets/Abirate/english_quotes
