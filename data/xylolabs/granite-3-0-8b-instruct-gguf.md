# Xylolabs/granite-3.0-8b-instruct-GGUF

## Resumen

Xylolabs/granite-3.0-8b-instruct-GGUF es una coleccion de cuantizaciones GGUF del modelo IBM Granite 3.0 8B Instruct, publicada por Xylolabs para su uso con llama.cpp. El modelo base es un transformer denso de 8.170.848.256 parametros desarrollado por IBM, orientado a generacion de texto conversacional e instrucciones. Esta publicacion no introduce un modelo nuevo, sino una escalera de cuantizaciones calibradas con imatrix que abarca desde Q2_K (3,10 GB) hasta Q8_0 (8,68 GB), ademas de variantes IQ propias de Xylolabs en el rango de 1,8 a 4,7 GB.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 8B con licencia Apache 2.0 en hardware de consumo, manteniendo una calidad medible respecto a la referencia BF16. El autor publica metricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y un corpus held-out, lo que facilita elegir el nivel de cuantizacion segun la restriccion de memoria.

La ficha se centra en el paquete GGUF y en las caracteristicas conocidas del modelo base Granite 3.0 8B Instruct. Los datos no presentes en la informacion proporcionada se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base IBM Granite 3.0 8B Instruct) |
| Parametros totales | 8.170.848.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K tokens (segun tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0; variantes Xylolabs IQ4_NL, IQ3_M, IQ3_S, IQ3_XXS, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 8B parametros de la familia IBM Granite 3.0, afinado para instrucciones. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base.

La aportacion de esta publicacion es el proceso de cuantizacion: el autor genera GGUF calibrados con imatrix para llama.cpp y evalua la fidelidad de cada nivel frente a una referencia BF16 mediante divergencia KL y acuerdo top-1 de token. Las cuantizaciones IQ por debajo de 4,5 bits por peso estan marcadas como "pending" y orientadas a entornos con memoria limitada, con tipos de tensor ajustados al tamano de variantes publicas equivalentes.

## Capacidades

- Generacion de texto conversacional e instrucciones en ingles (idiomas adicionales no confirmados en la informacion disponible).
- Razonamiento de un solo turno y multi-turno dentro de la ventana de contexto de 32K tokens.
- Ejecucion local en CPU y GPU mediante llama.cpp, con soporte de servidor compatible con endpoints.
- No se confirma en la informacion proporcionada soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito para el modelo base.
- Capacidad de operar con huella de memoria reducida gracias a las variantes IQ1 e IQ2 (desde 1,836 GB).

## Casos de uso

- Asistente conversacional local en estaciones de trabajo: con Q4_K_M (4,94 GB) cabe en GPUs de 8 GB y ofrece un acuerdo top-1 del 93,16% en WikiText-2, adecuado para chat interno sin conexion.
- Generacion de texto en portatiles sin GPU dedicada: la variante IQ2_XS (2,501 GB) permite ejecutar el modelo en CPU con memoria RAM limitada, a costa de mayor divergencia.
- Prototipado rapido de aplicaciones de texto: `llama-cli -hf Xylolabs/granite-3.0-8b-instruct-GGUF:Q4_K_M` arranca el modelo en un solo comando, util para validar prompts antes de desplegar.
- Servicio de inferencia ligero: el tag `endpoints_compatible` permite exponer el modelo mediante el servidor de llama.cpp para integrarlo en aplicaciones web internas.
- Procesamiento de documentos largos: la ventana de 32K tokens admite resumenes y extraccion sobre contratos o informes de decenas de paginas en una sola pasada.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas permiten seleccionar el nivel de cuantizacion segun el presupuesto de memoria y el umbral de calidad exigido en produccion.
- Despliegue en hardware de gama alta: con Q8_0 (8,68 GB) en una RTX 4090 o H100 se obtiene el 98,54% de acuerdo top-1, practicamente indistinguible de la referencia BF16.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1) frente a la referencia BF16, no resultados de benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,10 GB | 0,305592 | 79,98% | 0,365238 | 73,28% |
| Q3_K_M | 4,00 GB | 0,109187 | 87,59% | 0,112910 | 84,87% |
| IQ4_XS | 4,43 GB | 0,043943 | 92,06% | 0,040426 | 90,65% |
| Q4_K_S | 4,69 GB | 0,036546 | 92,34% | 0,036182 | 90,89% |
| Q4_K_M | 4,94 GB | 0,031078 | 93,16% | 0,030345 | 91,63% |
| Q5_K_M | 5,80 GB | 0,011178 | 95,78% | 0,011061 | 94,98% |
| Q6_K | 6,71 GB | 0,003906 | 97,45% | 0,004314 | 96,75% |
| Q8_0 | 8,68 GB | 0,001120 | 98,54% | 0,001423 | 98,40% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: desde ~2 GB con IQ1_S hasta ~9 GB con Q8_0, mas el espacio para la cache KV segun la longitud de contexto.
- GPU recomendadas por el autor: RTX 4090 / 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), RTX PRO 6000 (96 GB) y Mac Studio M5 Max (128 GB), todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: Q4_K_M (4,94 GB) en GPUs de 8 GB; Q8_0 (8,68 GB) en GPUs de 12 GB o superiores.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF; Ollama y vLLM no se mencionan en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/granite-3.0-8b-instruct-GGUF | 8,17B | 32K | Apache 2.0 | GGUF | Cuantizaciones con metricas KL publicadas |
| ibm-granite/granite-3.0-8b-instruct | 8,17B | 32K (segun autor) | Apache 2.0 | safetensors | Modelo base de referencia |
| Alternativas de 8B con licencia permisiva | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de tareas que permitan comparar el rendimiento del modelo base frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_NL, IQ3_*, IQ2_*, IQ1_*) estan marcadas como "pending" y destinadas a entornos con memoria limitada; la degradacion de calidad es notable (Q2_K baja al 79,98% de acuerdo top-1).
- El modelo puede alucinar; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Los idiomas soportados no estan confirmados; el uso en castellano no esta validado por el autor.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base IBM Granite 3.0.
- La ventana de contexto de 32K incrementa el consumo de memoria de la cache KV; en GPUs de 8 GB puede ser necesario reducir el contexto.
- No se confirma soporte de tool calling ni de agentes, por lo que no debe asumirse en produccion sin validacion previa.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/granite-3.0-8b-instruct-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-3.0-8b-instruct
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
