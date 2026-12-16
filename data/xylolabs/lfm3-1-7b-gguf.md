# Xylolabs/LFM3-1.7B-GGUF

## Resumen

LFM3-1.7B-GGUF es la version cuantizada en formato GGUF del modelo LiquidAI/LFM3-1.7B, publicada por Xylolabs. Se trata de un modelo conversacional de 1.728.801.600 parametros (aproximadamente 1,7 mil millones) orientado a generacion de texto, distribuido como cuantizaciones listas para usar con llama.cpp. El repositorio incluye desde una version BF16 (3,47 GB) hasta cuantizaciones de muy baja precision como IQ1_S (487 MB), pasando por una bateria de variantes MIX con calibracion mediante imatrix.

El modelo base pertenece a la familia LFM3 de LiquidAI, y esta ficha se centra en la distribucion GGUF de Xylolabs, que anade cuantizaciones propias con metricas de fidelidad publicadas (KL divergence y top-1 frente a BF16 sobre WikiText-2, chat y texto held-out). Es relevante ahora porque permite ejecutar un modelo de 1,7B en hardware muy limitado, incluso en CPU o GPU de gama baja, manteniendo una fidelidad verificada frente al modelo original.

La licencia es lfm1.0 (etiquetada como "other" en el Hub), lo que condiciona el uso comercial. El repositorio tiene 19,7 GB en total y acumula 14.035 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM3 de LiquidAI; detalles de arquitectura no especificados en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (aprox. 1,7B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de llama-cli usa -c 4096, pero no se confirma como contexto maximo del modelo) |
| Tipos de cuantizacion | BF16, Q8_0, MIX-Q6_K, MIX-Q5_K_M, MIX-Q4_K_M, MIX-IQ4_XS, MIX-Q3_K_M, MIX-Q2_K, IQ1_S, IQ2_S, IQ2_M, IQ2_XS, IQ2_XXS, IQ1_M, IQ3_XXS, IQ3_S, IQ3_M, Q4_K_S, IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (license: other en el Hub) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base LiquidAI/LFM3-1.7B en la informacion disponible. La model card de esta distribucion no describe la arquitectura (transformer, MoE, SSM o hibrida), ni los datos de entrenamiento (numero de tokens, composicion del dataset, tecnicas de alineacion como RLHF o DPO). Tampoco se detallan innovaciones tecnicas del modelo base.

Lo que si documenta la model card es el proceso de cuantizacion: Xylolabs parte de la revision upstream `f382538cba9c99c6706a608e91c567c7b530b751` de LiquidAI/LFM3-1.7B y genera cuantizaciones GGUF con un fichero imatrix propio (3.658.144 bytes de datos de calibracion). Las variantes MIX aplican tipos de tensor ajustados por capa y se evaluan con metricas de divergencia KL y top-1 frente a BF16 sobre tres conjuntos: WikiText-2, chat y texto held-out, con una ponderacion media equitativa de los tres splits. Las cuantizaciones de 4,5 bits por peso o superiores retienen todos los items correctos en BF16 y superan la comparacion con Q4_K_M estandar.

## Capacidades

- Generacion de texto conversacional (el repositorio esta etiquetado como "conversational" y "endpoints_compatible").
- Ejecucion local mediante llama.cpp (se requiere la version b12531 o superior con soporte LFM3).
- Compatibilidad con endpoints (etiqueta endpoints_compatible en el Hub).
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Razonamiento, codigo, matematicas, vision, tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Inferencia local en CPU o GPU de gama baja: las cuantizaciones IQ1_S (487 MB) e IQ2_K (651 MB) permiten ejecutar el modelo en equipos con poca memoria, usando llama.cpp b12531 o superior. Adecuado para prototipos y pruebas offline.
- Chat conversacional embebido en aplicaciones de escritorio: el modelo esta etiquetado como conversacional y la cuantizacion MIX-Q4_K_M (1,09 GB) ofrece un equilibrio entre tamano y fidelidad (top-1 del 88,95% en WikiText-2 frente a BF16), apto para asistentes integrados en aplicaciones locales.
- Despliegue en dispositivos edge con memoria limitada: las variantes MIX-IQ4_XS (1,0 GB) y MIX-Q3_K_M (872 MB) estan pensadas para entornos con restricciones de memoria, segun indica la propia model card ("for memory-limited use").
- Evaluacion y comparacion de cuantizaciones: el repositorio publica metricas KL y top-1 por cuantizacion, lo que permite a investigadores seleccionar el nivel de compresion adecuado segun la tolerancia a perdida de fidelidad en su tarea.
- Integracion en pipelines con endpoints compatibles: la etiqueta endpoints_compatible sugiere que el modelo puede servirse a traves de interfaces compatibles con la API de endpoints, aunque no se detalla el servidor concreto.
- Generacion de texto en entornos sin GPU: al ser GGUF, puede ejecutarse en CPU con llama-cli, util para pruebas de concepto y entornos de desarrollo sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente publica metricas de fidelidad de cuantizacion frente a BF16:

| Cuantizacion | Bytes | bpw | Mean KL | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 |
|---|---|---|---|---|---|---|
| BF16 | 3.466.625.568 | 16,0418 | 0,000000 | 0,000000 / 100,000% | 0,000000 / 99,980% | 0,000000 / 100,000% |
| Q8_0 | 1.846.237.920 | 8,5434 | 0,003382 | 0,003029 / 97,108% | 0,002407 / 97,843% | 0,004711 / 95,882% |
| MIX-Q6_K | 1.427.495.648 | 6,6064 | 0,011109 | 0,009675 / 94,706% | 0,008362 / 96,167% | 0,015291 / 93,471% |
| MIX-Q5_K_M | 1.258.660.320 | 5,8244 | 0,024086 | 0,024431 / 92,103% | 0,018961 / 94,206% | 0,028867 / 91,225% |
| MIX-Q4_K_M | 1.092.391.392 | 5,0555 | 0,055928 | 0,051033 / 88,951% | 0,047796 / 90,225% | 0,068954 / 86,206% |
| MIX-IQ4_XS | 999.981.792 | 4,6274 | 0,098494 | 0,088222 / 85,230% | 0,079256 / 87,882% | 0,128004 / 81,471% |
| MIX-Q3_K_M | 872.110.816 | 4,0363 | 0,204621 | 0,177787 / 79,775% | 0,153397 / 83,157% | 0,282679 / 72,863% |
| MIX-Q2_K | 651.256.800 | 3,0155 | 0,491281 | 0,460006 / 67,422% | 0,420535 / 71,843% | 0,593301 / 63,235% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero GGUF mas el overhead de contexto. Para MIX-Q4_K_M (1,09 GB) se necesitan en torno a 1,2-1,5 GB; para BF16 (3,47 GB), en torno a 3,6-4 GB; para IQ1_S (487 MB), menos de 1 GB.
- GPU recomendadas: no se especifican en la informacion. Por tamano, el modelo cabe en cualquier GPU consumer con 4 GB o mas de VRAM en cuantizaciones Q4 o inferiores (por ejemplo RTX 3060, RTX 4060, RTX 4090). En BF16 requiere al menos 4 GB.
- Cabe en GPU consumer: si, en todas las cuantizaciones MIX-Q4_K_M e inferiores; incluso en BF16 cabe en GPU con 4 GB o mas.
- Opciones de despliegue: llama.cpp (b12531 o superior con soporte LFM3), segun indica la model card. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base LFM3-1.7B en la informacion proporcionada, por lo que no es posible comparar su calidad frente a alternativas. A continuacion se comparan solo aspectos estructurales con modelos de tamano similar en formato GGUF:

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM3-1.7B-GGUF | 1,7B | no disponible | lfm1.0 | GGUF | Hugging Face, 14.035 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,7B | no disponible | lfm1.0 | no disponible | Hugging Face (modelo base) |
| Alternativas de 1-2B en GGUF | no disponible | no disponible | variable | GGUF | no disponible |

No se han identificado en la informacion proporcionada modelos comparables concretos con datos verificables.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser un modelo de 1,7B, cabe esperar mayor propension a errores facticos que modelos de mayor tamano, aunque no se aportan datos.
- Limitaciones de contexto o idioma: la longitud de contexto maxima no se especifica (el ejemplo usa 4096 tokens); los idiomas soportados no se detallan.
- Restricciones de licencia: la licencia es lfm1.0 (etiquetada como "other" en el Hub), lo que implica condiciones especificas para uso comercial que deben revisarse en el fichero LICENSE antes de desplegar en produccion.
- Las cuantizaciones por debajo de 4,5 bits por peso (MIX-Q3_K_M, MIX-Q2_K e inferiores) muestran perdidas notables de fidelidad: MIX-Q2_K cae al 67,42% de top-1 en WikiText-2 y su Mean KL es de 0,491281, frente a 0,055928 de MIX-Q4_K_M. La propia model card las marca como "for memory-limited use".
- Varias cuantizaciones (IQ1_S, IQ2_S, IQ3_XXS, Q4_K_S, IQ2_M, IQ3_M, IQ2_XXS, IQ1_M, IQ3_S, IQ2_XS, IQ4_NL) aparecen como "pending" en la model card, por lo que su calidad no esta verificada.
- Requiere llama.cpp b12531 o superior con soporte LFM3; versiones anteriores no cargaran el modelo correctamente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Revision upstream utilizada: https://huggingface.co/LiquidAI/LFM3-1.7B/tree/f382538cba9c99c6706a608e91c567c7b530b751
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado en tags (arxiv:2612.00514): https://arxiv.org/abs/2612.00514
