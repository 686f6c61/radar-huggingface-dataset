# WarCollarIndustries/Nanbeige4.3-3B-Chiseled

## Resumen

Nanbeige4.3-3B-Chiseled es un ajuste fino (finetune) del modelo Nanbeige4.3-3B, publicado por WarCollarIndustries bajo licencia Apache 2.0. El objetivo declarado del ajuste es reducir el consumo excesivo de tokens de razonamiento del modelo base —que promedia unas 121.000 tokens de salida por tarea en el Artificial Analysis Intelligence Index— sin sacrificar precision; de hecho, la mejora reportada es de +2,63 puntos porcentuales de exactitud junto a un 33,4 % menos de tokens por respuesta correcta.

El modelo base emplea una arquitectura Looped Transformer: pasa los estados ocultos por las mismas 22 capas fisicas dos veces, logrando una profundidad efectiva de 44 capas sin duplicar el numero de parametros. Con 4.169.800.704 parametros totales segun los metadatos del Hub (etiquetado como 3B en el nombre), el modelo base alcanzo una puntuacion de 15 en el Artificial Analysis Intelligence Index, liderando los modelos open-weight por debajo de 20B en el momento de su evaluacion.

La relevancia de esta variante radica en la eficiencia: en produccion, un modelo de razonamiento que genera decenas de miles de tokens por consulta tiene un coste de inferencia prohibitivo. Chiseled reduce el numero de fallos por limite de tokens un 51,5 % y acorta las completaciones un 31,3 % de media, lo que lo hace mas viable para despliegues con presupuesto de tokens acotado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (22 capas fisicas recorridas dos veces, profundidad efectiva de 44 capas) |
| Parametros totales | 4.169.800.704 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | FP16 en el repositorio; demos publicadas en Q8_0; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Looped Transformer de Nanbeige4.3-3B: en lugar de apilar 44 capas distintas, reutiliza las mismas 22 capas fisicas pasando los estados ocultos por ellas en dos iteraciones. Este diseno aumenta la profundidad computacional efectiva sin incrementar el numero de parametros, lo que explica que un modelo de 4,17B parametros compita con modelos de mayor tamano en tareas de razonamiento.

El ajuste Chiseled se orienta a la eficiencia de razonamiento. Segun la model card, el entrenamiento busca reducir los tokens que conducen a sobrepensamiento, bucles de razonamiento repetitivos y prosa innecesaria. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica el metodo concreto de ajuste (SFT, destilacion de trayectorias, etc.). El modelo soporta decodificacion especulativa mediante el modelo borrador `Nanbeige/Nanbeige4.3-3B-Dflash2` con el metodo `dflash`, integrable en vLLM.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento matematico de competicion: 90,0 % en AIME (60 items) en FP16.
- Generacion de codigo: 92,7 % en HumanEval (164 items) y resultados en MBPP+.
- Razonamiento cientifico: 73,23 % en GPQA Diamond con contexto de 16K.
- Modo de razonamiento con etiquetas think, compatible con el parser `qwen3` de vLLM.
- Soporte de agentes y razonamiento multi-paso: evaluado en repositorios ML multi-turno (59,1 % de tasa de aprobacion, 1,86x respecto al base) y en Terminal-Bench ML (94,4 %).
- Seguimiento de instrucciones: 84,0 % en IFEval.
- Capacidades multilingues limitadas a ingles y chino.
- No se mencionan capacidades de vision, audio ni tool calling explicito en la informacion disponible.

## Casos de uso

- Agentes de codigo en entornos de terminal: el modelo obtiene un 94,4 % en Terminal-Bench ML con un 16,5 % menos de tokens que el base, lo que lo hace adecuado para agentes que ejecutan comandos y editan repositorios dentro de un presupuesto de tokens acotado.
- Razonamiento matematico en produccion: con un 90 % en AIME y un 10,9 % de ahorro de tokens frente al base, puede emplearse en tutores o verificadores de problemas donde la latencia y el coste por consulta importan.
- Atencion al cliente bilingue (ingles/chino): el soporte de ambos idiomas y el modo conversacional permiten gestionar dialogos multi-turno con una ventana de 32.768 tokens.
- Generacion de codigo asistida: el 92,7 % en HumanEval y el soporte de vLLM con decodificacion especulativa permiten integrarlo en pipelines de autocompletado o revision de codigo con throughput alto.
- Analisis de evidencia cientifica: el 79,86 % en el conjunto ML Evidence y el 73,23 % en GPQA Diamond lo hacen util para tareas de pregunta-respuesta sobre literatura tecnica.
- Evaluacion de instrucciones complejas: el 84,0 % en IFEval y la reduccion del 49,3 % de tokens en BBH lo orientan a tareas de seguimiento estricto de formato con menos sobrepensamiento.
- Despliegue en hardware modesto: con 4,17B parametros en FP16 (unos 8,4 GB de pesos) cabe en GPUs de consumo de gama alta, lo que permite prototipado local de agentes de razonamiento.

## Benchmarks y rendimiento

Resultados en FP16 publicados en la model card (comparativa base frente a Chiseled):

| Suite | Base | Chiseled (FP16) | Delta |
|---|---:|---:|---:|
| 5-Suite Combined (2.691 items) | 82,65 % | 85,28 % | +2,63 pp |
| Fallos por limite de tokens (2.691) | 270 | 131 | -51,5 % |
| Tokens medios de completacion | 2.675,7 | 1.838,5 | -31,3 % |
| Tokens por respuesta correcta | 3.237,6 | 2.155,7 | -33,4 % |
| Core 8-Bench (1.583) | 83,01 % | 85,60 % | +41 items |
| AIME (60) | 85,00 % | 90,00 % | +3 items |
| GPQA Diamond 16K (198) | 71,72 % | 73,23 % | +3 items |
| Unseen External (1.028) | 65,37 % | 66,73 % | +14 items |

| Benchmark individual | Base | Chiseled | Ahorro de tokens |
|---|---:|---:|---:|
| HumanEval (164) | 91,5 % | 92,7 % | -28,6 % |
| ARC-Challenge (319) | 94,4 % | 95,9 % | -40,2 % |
| MMLU-Pro (200) | 67,0 % | 70,0 % | -36,6 % |
| BBH (200) | 84,5 % | 87,5 % | -49,3 % |
| IFEval (200) | 75,0 % | 84,0 % | -28,1 % |
| TruthfulQA (200) | 77,0 % | 76,5 % | -38,1 % |
| AIME (60) | 85,0 % | 90,0 % | -10,9 % |
| ML Single-Turn Hard (102) | 45,1 % | 53,9 % | -21,8 % |
| Multi-Turn Hard ML Repos (22) | 31,8 % | 59,1 % | 1,86x tasa de aprobacion |
| Terminal-Bench ML (18) | 88,9 % | 94,4 % | -16,5 % |

En el subconjunto emparejado de 1.066 preguntas que ambos modelos respondieron correctamente, Chiseled uso un 34,3 % menos de tokens de completacion de media. En TruthfulQA acerto una pregunta menos de 200. En demos Q8_0, una respuesta aritmetica tardo 1,33 s frente a 1,94 s del base (medianas de tres ejecuciones en caliente).

## Requisitos de hardware

- VRAM estimada en FP16: unos 8,4 GB solo de pesos, mas KV cache; con contexto de 32.768 tokens se recomienda al menos 16 GB de VRAM.
- En cuantizacion Q8_0 (demos publicadas) el modelo ocupa aproximadamente la mitad, viable en GPUs de 12-16 GB.
- GPUs recomendadas para produccion: A100 40/80 GB o H100 para servir con vLLM y decodificacion especulativa a contexto completo.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion Q8_0 o inferior.
- Opciones de despliegue: vLLM (con `--reasoning-parser qwen3` y `--trust-remote-code`), transformers con `trust_remote_code=True`; el ejemplo de decodificacion especulativa usa `Nanbeige/Nanbeige4.3-3B-Dflash2` con metodo `dflash`.
- Latencia y throughput: en Q8_0, 1,33 s frente a 1,94 s del base en una respuesta aritmetica; 5,92 s y 596 tokens frente a 7,19 s y 728 tokens en una generacion SVG. No hay datos de throughput agregado en vLLM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Chiseled | 4,17B | 32.768 | 85,28 % en 5-Suite; 90 % AIME | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | 4,17B | 32.768 | 82,65 % en 5-Suite; 85 % AIME | Apache 2.0 | Hugging Face |
| Modelos open-weight <20B | no disponible | no disponible | Puntuacion 15 en Artificial Analysis Intelligence Index para el base | no disponible | no disponible |

La model card afirma que el base lideraba los modelos open-weight por debajo de 20B en el Artificial Analysis Intelligence Index en el momento de la evaluacion, pero no se enumeran los modelos concretos comparados en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay evaluacion en castellano ni en otros idiomas.
- Riesgo de alucinacion: en TruthfulQA el ajuste empeora ligeramente (76,5 % frente a 77,0 % del base).
- El modelo requiere `trust_remote_code=True` en transformers y vLLM, lo que implica ejecutar codigo personalizado del repositorio.
- El ajuste esta orientado a reducir tokens de razonamiento; en tareas que se beneficien de cadenas de pensamiento muy largas podria perder precision, aunque los benchmarks publicados no muestran ese efecto salvo en TruthfulQA.
- Los benchmarks son autoinformados por el autor del ajuste (WarCollarIndustries) y no se han verificado de forma independiente en la informacion disponible.
- El nombre comercial indica 3B pero los metadatos del Hub registran 4.169.800.704 parametros; conviene dimensionar el hardware con la cifra real.
- Licencia Apache 2.0: permite uso comercial con atribucion; el modelo deriva de Nanbeige/Nanbeige4.3-3B bajo la misma licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/WarCollarIndustries/Nanbeige4.3-3B-Chiseled
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo borrador para decodificacion especulativa: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-Dflash2
- Articulo de Artificial Analysis sobre Nanbeige4.3-3B: https://artificialanalysis.ai/articles/nanbeige4-3-3b-is-the-highest-scoring-open-weights-model-under-20b-total-parameters
