# saksornr/edge0-typhoon2.5-qwen3-30b-a3b

## Resumen

Edge0 Typhoon 2.5 Qwen3 30B A3B es una cuantizacion experimental del modelo Typhoon 2.5 Qwen3 30B A3B de Typhoon AI, que a su vez deriva de Qwen3-30B-A3B-Instruct-2507. El autor, saksornr, publica dos variantes de pesos de expertos cuantizados: una version INT4 empaquetada (packed INT4) y una version mixta ternaria/INT4 recuperada (recovered mixed ternary/INT4). El objetivo es reducir el espacio de almacenamiento de los pesos serializados manteniendo la mayor calidad posible en tareas de instrucciones y razonamiento multihop.

El modelo base emplea una arquitectura de mezcla de expertos (MoE) con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que lo situa en la categoria de modelos eficientes para inferencia. Esta cuantizacion concreta utiliza un formato propietario de Safetensors llamado `typhoon-expert-packed-v1`, que requiere un cargador especifico incluido en el repositorio para restaurar los pesos y generar texto.

La relevancia de esta ficha radica en su caracter experimental: no es un modelo nuevo entrenado desde cero, sino una exploracion de tecnicas de compresion extrema (hasta 3,374 bits efectivos por parametro en la variante mixta) sobre un modelo ya existente. Los resultados de evaluacion emparejada muestran que la variante packed INT4 conserva practicamente el rendimiento del BF16 original en IFEval y IFBench, mientras que la variante ternaria mixta sufre una degradacion notable en tareas en tailandes y HotpotQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer, derivada de Qwen3-30B-A3B-Instruct-2507 |
| Parametros totales | 30.000 millones (30B) |
| Parametros activos | aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 empaquetado (4,726 bits efectivos por parametro) y ternario/INT4 mixto (3,374 bits efectivos por parametro) |
| Idiomas soportados | tailandes (th) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con formato propietario `typhoon-expert-packed-v1` |

## Arquitectura y entrenamiento

El modelo base Typhoon 2.5 Qwen3 30B A3B es una adaptacion tailandesa de Qwen3-30B-A3B-Instruct-2507, un transformer con mezcla de expertos que activa aproximadamente 3B de sus 30B parametros por token. Esta cuantizacion no implica un reentrenamiento: se trata de una transformacion post-entrenamiento de los pesos de los expertos, empaquetados en un formato personalizado que requiere un cargador especifico. El cargador de referencia descomprime las proyecciones de los expertos activos para computo en BF16, mientras que el cargador de referencia para vLLM materializa los valores empaquetados como pesos BF16.

La innovacion tecnica principal es el formato `typhoon-expert-packed-v1`, que permite almacenar los pesos de los expertos en un espacio reducido (16,796 GiB para INT4 empaquetado y 11,992 GiB para la variante mixta) frente a los aproximadamente 60 GB que ocuparian los pesos en BF16. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens utilizados ni si hubo fases de RLHF o DPO en el modelo base. La model card no detalla el proceso de calibracion ni los criterios de seleccion de expertos para la cuantizacion mixta.

## Capacidades

- Generacion de texto conversacional en tailandes e ingles.
- Seguimiento de instrucciones verificables (IFEval, IFBench) con rendimiento cercano al BF16 en la variante packed INT4.
- Razonamiento multihop y respuesta a preguntas con recuperacion (HotpotQA), con degradacion moderada en la variante INT4 y severa en la mixta.
- Capacidad multilingue limitada a tailandes e ingles; no se documentan otros idiomas.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte explicito de agentes o razonamiento multi-paso mas alla de lo que ofrece el modelo base.
- No se documentan capacidades de vision, audio ni modo thinking explicito en esta cuantizacion.

## Casos de uso

- Despliegue en entornos con memoria limitada: la variante mixta ocupa 11,992 GiB de pesos serializados, lo que permite ejecutar un modelo de 30B en GPUs de 16 GB o en configuraciones con memoria unificada, a costa de perder calidad en tareas en tailandes.
- Evaluacion de tecnicas de cuantizacion extrema: investigadores pueden comparar el impacto de INT4 empaquetado frente a ternario mixto usando los scripts de evaluacion incluidos en el repositorio.
- Generacion de texto en tailandes para prototipos: la variante packed INT4 mantiene un 80,00% en IFEval tailandes frente al 80,47% del BF16, lo que la hace adecuada para aplicaciones de instrucciones simples en ese idioma.
- Respuesta a preguntas sobre documentos en ingles: con un 65,00% de exact match en HotpotQA, la variante INT4 puede usarse en pipelines de QA extractivo donde no se requiera precision maxima.
- Investigacion en formatos de pesos personalizados: el formato `typhoon-expert-packed-v1` y su cargador sirven como referencia para desarrollar tecnicas de empaquetado de expertos en modelos MoE.
- Pruebas de regresion de calidad tras cuantizacion: los informes de evaluacion emparejada permiten establecer lineas base para comparar futuras tecnicas de compresion sobre el mismo modelo base.

## Benchmarks y rendimiento

Los resultados proceden de la evaluacion emparejada publicada por el autor, con decodificacion greedy y los mismos ejemplos, prompts y limites de generacion para cada checkpoint. Las puntuaciones son porcentajes; HotpotQA reporta exact match (EM).

| Benchmark | Ejemplos | BF16 | Packed INT4 | Recovered mixed |
|---|---:|---:|---:|---:|
| English IFEval | 541 | 83,73 | 84,10 | 73,94 |
| Thai IFEval | 215 | 80,47 | 80,00 | 57,21 |
| English IFBench | 300 | 30,33 | 30,33 | 29,00 |
| English HotpotQA EM | 100 | 69,00 | 65,00 | 53,00 |
| Thai HotpotQA EM | 100 | 48,00 | 45,00 | 25,00 |

La variante packed INT4 iguala o supera ligeramente al BF16 en IFEval ingles (84,10 frente a 83,73) y mantiene el mismo resultado en IFBench ingles (30,33). La variante mixta recuperada sufre una caida severa en tailandes (57,21 en IFEval y 25,00 en HotpotQA) y una degradacion moderada en ingles. El autor advierte que las preguntas de Thai HotpotQA fueron traducidas por el modelo sin revision humana y que la recuperacion se hizo con un corpus offline.

## Requisitos de hardware

- VRAM estimada para inferencia: la variante packed INT4 requiere al menos 16,796 GiB solo para pesos, mas overhead de activaciones y cache KV; la variante mixta requiere 11,992 GiB para pesos.
- La variante mixta cabe teoricamente en GPUs consumer de 16 GB (RTX 4060 Ti 16GB, RTX 4070 Ti Super, RTX 4080) y en GPUs de 24 GB (RTX 3090, RTX 4090) con margen para activaciones.
- La variante packed INT4 necesita GPUs de 24 GB o superiores para operar con comodidad; en A100 40GB, H100 o L40S se puede desplegar sin problemas de memoria.
- Opciones de despliegue: el autor incluye un cargador de referencia y un cargador para vLLM que materializa los pesos empaquetados como BF16. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al materializarse los pesos como BF16 en vLLM, el rendimiento en inferencia sera similar al de un modelo de 30B en BF16 una vez cargado, con el ahorro limitado al almacenamiento en disco.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Edge0 Typhoon 2.5 Qwen3 30B A3B (esta ficha) | 30B | ~3B | no disponible | Apache 2.0 | Hugging Face |
| Typhoon 2.5 Qwen3 30B A3B (base) | 30B | ~3B | no disponible | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507 | 30B | ~3B | no disponible | Apache 2.0 | Hugging Face |

La comparativa se limita a la cadena de derivacion del propio modelo, ya que no se dispone de datos de benchmarks de alternativas en la informacion proporcionada. El modelo base Typhoon 2.5 ofrece pesos en BF16 con mayor calidad en tailandes, mientras que esta cuantizacion sacrifica parte de ese rendimiento a cambio de reducir el espacio de almacenamiento. Qwen3-30B-A3B-Instruct-2507 es el origen ultimo y no esta especializado en tailandes.

## Limitaciones y advertencias

- La variante mixta recuperada presenta una degradacion severa en tailandes (57,21 en IFEval frente a 80,47 del BF16) y en HotpotQA tailandes (25,00 frente a 48,00), por lo que no es recomendable para produccion en ese idioma.
- El formato `typhoon-expert-packed-v1` es propietario y requiere el cargador incluido; no es compatible con herramientas estandar como llama.cpp, Ollama o TGI sin conversion previa.
- El cargador de referencia descomprime los expertos activos a BF16, lo que anula el ahorro de memoria en tiempo de inferencia; el ahorro es principalmente de almacenamiento en disco.
- Las preguntas de Thai HotpotQA fueron traducidas por el modelo sin revision humana, lo que introduce incertidumbre en esos resultados.
- No se documentan sesgos conocidos, pero al derivar de Qwen3 y Typhoon 2.5 hereda los sesgos de sus datos de entrenamiento, no disponibles en esta ficha.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion puede incrementarlo en la variante mixta.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar la atribucion a Typhoon AI y Qwen segun los terminos de la licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un experimento reciente sin validacion independiente por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saksornr/edge0-typhoon2.5-qwen3-30b-a3b
- Modelo base Typhoon 2.5 Qwen3 30B A3B: https://huggingface.co/typhoon-ai/typhoon2.5-qwen3-30b-a3b
- Variante recovered mixed: https://huggingface.co/saksornr/edge0-typhoon2.5-qwen3-30b-a3b/tree/main/recovered-mixed
- Runbook tecnico y cargador: https://huggingface.co/saksornr/edge0-typhoon2.5-qwen3-30b-a3b/blob/main/TECHNICAL.md
- Comparativa completa de benchmarks: https://huggingface.co/saksornr/edge0-typhoon2.5-qwen3-30b-a3b/blob/main/reports/comparison_results.md
- Evaluacion de recuperacion: https://huggingface.co/saksornr/edge0-typhoon2.5-qwen3-30b-a3b/blob/main/reports/recovery_evaluation_results.md
- Licencia Apache 2.0: https://huggingface.co/saksornr/edge0-typhoon2.5-qwen3-30b-a3b/blob/main/LICENSE
- Model card upstream preservada: https://huggingface.co/saksornr/edge0-typhoon2.5-qwen3-30b-a3b/blob/main/UPSTREAM_README.md
