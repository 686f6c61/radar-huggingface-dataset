# TernaryNet/T-NemoChonk-Nano-95B-A7B-Preview-GGUF

## Resumen

T-NemoChonk-Nano-95B-A7B-Preview-GGUF es una cuantizacion ternaria del modelo MoE mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por TernaryNet el 23 de diciembre de 2026. Se trata de un unico fichero GGUF de 24,65 GB (2,07 bits por peso) que empaqueta los expertos enrutados en pesos ternarios y de nueve niveles en formatos packed exactos, ejecutables mediante un fork propio de llama.cpp (`TernaryNet/llama.cpp`). El modelo base tiene 95.262.226.655 parametros totales con arquitectura MoE (la denominacion A7B indica aproximadamente 7.000 millones de parametros activos por token, segun la nomenclatura del modelo original).

Su relevancia radica en la eficiencia del formato: frente a la cuantizacion UD-IQ2_XXS de Unsloth (26,76 GB) reduce el tamano un 7,9 % manteniendo una precision practicamente identica (89,5 % frente a 89,4 % de media en seis benchmarks de razonamiento, codigo, conocimiento y seguimiento de instrucciones), con una penalizacion de 4,7 puntos respecto a los pesos originales de Mistral (93,6 %). El modelo soporta razonamiento extendido con etiquetas think y respuestas de hasta 131.072 tokens, lo que lo orienta a tareas de matematicas competitivas, programacion y agentes. En la informacion disponible no se detallan ni el numero de idiomas soportados ni la longitud de contexto de entrada completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) transformer, segun la nomenclatura A7B del modelo base |
| Parametros totales | 95.262.226.655 (95,26 B) |
| Parametros activos | aproximadamente 7 B (segun el sufijo A7B del nombre; dato exacto no disponible) |
| Longitud de contexto | no disponible como ventana de entrada; las evaluaciones permiten respuestas de hasta 131.072 tokens de salida |
| Tipos de cuantizacion | ternaria y de nueve niveles empaquetada (packed), 2,07 bits por peso en promedio; GGUF |
| Idiomas soportados | no disponibles |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | GGUF (un unico fichero de 24,65 GB; tamano del repo 24,7 GB) |

## Arquitectura y entrenamiento

El artefacto es una cuantizacion post-entrenamiento del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, de arquitectura MoE con 95,26 mil millones de parametros totales y unos 7 mil millones activos por token. Los expertos enrutados se almacenan como pesos ternarios y de nueve niveles en formatos packed exactos, lo que permite la ejecucion con kernels especificos de llama.cpp del fork de TernaryNet. Todos los operadores de computo del fichero se ejecutan en GPU salvo la busqueda de embeddings de tokens.

La model card no detalla la composicion del dataset, el volumen de tokens de entrenamiento ni si hubo RLHF o DPO; toda esa informacion corresponde al modelo base y no esta disponible en la documentacion proporcionada. Si se documenta el protocolo de evaluacion: prompts renderizados una sola vez con el chat template y el tokenizador del modelo original, esfuerzo de razonamiento alto (modo think activado por defecto), temperatura 1.0 y muestreo neutro (top-p 1.0, top-k 0, min-p 0). El fichero incluye el template de chat corregido en la release `t-nemochonk-v1.0-ce0c72e` del fork.

## Capacidades

- Generacion de texto y razonamiento extendido en modo think, con esfuerzo de razonamiento configurable hasta "high" por defecto.
- Razonamiento matematico de nivel competitivo: evaluado en AIME 2025 y HMMT February 2026 con 30 y 33 problemas por muestra.
- Generacion de codigo: evaluado en LiveCodeBench v6 con 175 problemas.
- Conocimiento general y cientifico: evaluado en MMLU-Pro y GPQA Diamond.
- Seguimiento de instrucciones a nivel de prompt: evaluado en IFEval.
- Capacidad conversacional multi-turno segun el tag `conversational` y el pipeline de chat de llama.cpp.
- Respuestas largas: hasta 131.072 tokens de salida por respuesta.
- Compatibilidad con endpoints estandar de llama-server (tag `endpoints_compatible`).
- Vision y audicion: no disponibles en este fichero (el modelo original de Mistral incluye un codificador de vision que no se ha portado aun).
- Tool calling, function calling y agentes multi-paso: no documentados explicitamente en la informacion disponible.

## Casos de uso

- Razonamiento matematico asistido: resolucion de problemas de competicion (estilo AIME/HMMT) con cadenas de razonamiento largas; la ventana de salida de 131.072 tokens permite soluciones detalladas que el modelo finaliza en el 97 % de los casos, con 95,2 % de acierto en AIME 2025.
- Generacion y revision de codigo en local: con 86,0 % de acierto en LiveCodeBench v6, puede integrarse en un pipeline de revision de codigo o generacion de tests ejecutado en una unica GPU de 48 GB o repartido en dos GPUs consumer, sin depender de APIs externas.
- Despliegue conversacional autoalojado: el fichero GGUF se carga directamente en llama-server con endpoints compatibles, lo que facilita un asistente interno con chat template listo y consumo de 24,65 GB de memoria de pesos.
- Estudio e investigacion en cuantizacion ternaria: el artefacto permite reproducir entre los resultados del repo el compromiso precision/velocidad frente a UD-IQ2_XXS y frente a los pesos de Mistral, con prompts, semillas y graders fijados en la tarjeta.
- Evaluacion de flujos de razonamiento con etiquetas think en entornos controlados: util para comparar comportamiento entre distintos limites de salida (65.536 frente a 131.072 tokens), con tasas de respuestas inacabadas documentadas por benchmark.
- Entrenamiento y ajuste eficiente en hardware limitado: los pesos base cuantizados de 24,65 GB dejan margen en GPUs profesionales de 48 GB para procesos de evaluacion o loRA con presupuesto de memoria ajustado, aunque el fork de llama.cpp solo documenta inferencia.
- Respuestas a preguntas tecnicas de dominio cientifico: con 86,2 % en GPQA Diamond y 84,1 % en el subconjunto de MMLU-Pro, es adecuado para asistencia en consultas tecnicas con verificacion humana.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card. Se evaluaron 4.244 respuestas por fichero cuantizado en seis benchmarks, con un limite de 131.072 tokens de salida; porcentaje de acierto y error estandar agrupado por pregunta entre parentesis para las diferencias emparejadas.

| Benchmark | Muestras | T-NemoChonk-Nano | UD-IQ2_XXS | vs UD-IQ2_XXS | Original | vs original |
|---|---|---|---|---|---|---|
| AIME 2025 | 16 | 95,2 | 96,0 | -0,8 (2,2) | 100,0 | -6,7 (4,6) |
| HMMT February 2026 | 16 | 92,6 | 93,0 | -0,4 (1,6) | 100,0 | -9,1 (5,1) |
| GPQA Diamond | 4 | 86,2 | 83,7 | +2,5 (1,3) | 90,9 | -5,6 (2,2) |
| LiveCodeBench v6 | 4 | 86,0 | 87,9 | -1,9 (1,3) | 90,9 | -4,0 (2,0) |
| IFEval (prompt-level strict) | 1 | 92,8 | 92,8 | 0,0 (1,0) | 93,0 | -0,2 (1,1) |
| MMLU-Pro (subconjunto de 1.203 preguntas) | 1 | 84,1 | 83,1 | +1,0 (0,9) | 87,1 | -3,0 (0,8) |
| **Media de los 6** | | **89,5** | **89,4** | +0,1 (0,6) | 93,6 | -4,7 (1,3) |

Conclusiones de los datos: ninguna diferencia frente a UD-IQ2_XXS supera dos errores estandar; ambos ficheros quedan entre cuatro y cinco puntos por debajo del original. Con limite de salida de 65.536 tokens, las medias son 87,8 (este fichero), 88,3 (UD-IQ2_XXS) y 92,2 (original), con diferencias emparejadas de -0,5 (0,6) y -5,5 (1,5) respectivamente.

Porcentaje de respuestas inacabadas en cada limite:

| | AIME 2025 | HMMT | GPQA | LiveCodeBench | IFEval | MMLU-Pro |
|---|---|---|---|---|---|---|
| T-NemoChonk-Nano, 65.536 | 1,7 | 7,8 | 3,2 | 6,1 | 0,0 | 0,7 |
| UD-IQ2_XXS, 65.536 | 1,3 | 5,1 | 0,8 | 4,7 | 0,2 | 0,0 |
| T-NemoChonk-Nano, 131.072 | 0,4 | 2,7 | 0,6 | 1,4 | 0,0 | 0,0 |
| UD-IQ2_XXS, 131.072 | 0,2 | 0,9 | 0,4 | 1,3 | 0,2 | 0,0 |
| Original, 131.072 | 0,0 | 0,0 | 0,5 | 0,6 | 0,0 | 0,0 |

Velocidad (llama-batched-bench, prompt de 512 tokens y 256 generados, 1, 4, 16 y 32 peticiones, dos RTX PRO 6000 Blackwell Server Edition con capas repartidas, KV cache F16): el dato de decodificacion para 1 peticion es de 147 tokens/s frente a 175 tokens/s de UD-IQ2_XXS en el mismo hardware. El resto de la tabla de velocidad esta truncado en la informacion proporcionada.

## Requisitos de hardware

- VRAM para inferencia: 24,65 GB de pesos (2,07 bits por peso) mas KV cache F16 y buffers de contexto; la configuracion documentada usa 1 x NVIDIA RTX PRO 6000 Blackwell Server Edition (48 GB) para evaluacion y 2 x RTX PRO 6000 para la prueba de velocidad.
- GPU recomendadas segun la documentacion: RTX PRO 6000 Blackwell Server Edition (1 o 2 tarjetas). El modelo original de Mistral se ejecuta en 1 x NVIDIA H100.
- Cabe en GPU consumer de 32 GB (RTX 5090) con contexto moderado; en GPUs de 24 GB el margen es muy justo y depende del KV cache. No hay datos publicados para tarjetas de 24 GB o menos.
- Opciones de despliegue: llama-server y llama-batched-bench del fork `TernaryNet/llama.cpp` (release `t-nemochonk-v1.0-ce0c72e`, commit `6c80e60c2` para las pruebas de velocidad). El fichero no se ejecuta en el llama.cpp upstream sin ese fork; el modelo original se ejecuta en vLLM con build propia de Mistral (`16916ca8`).
- Latencia y throughput: 147 tokens/s de decodificacion por peticion a concurrencia 1 en 2 x RTX PRO 6000; el modelo original en vLLM sobre H100 aparece como "pending" en la tarjeta. Los datos para concurrencias de 4, 16 y 32 estan truncados en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Precisicion | Media en 6 benchmarks | Hardware de referencia | Formato y motor | Licencia |
|---|---|---|---|---|---|---|
| T-NemoChonk-Nano-95B (este) | 24,65 GB (2,07 bits/peso) | ternaria y 9 niveles, packed | 89,5 | 1 x RTX PRO 6000 Blackwell Server Edition (llama-server) | GGUF, fork TernaryNet de llama.cpp | mistral-5-ecosystem-open-weight-license |
| Mistral NemoChonk-Nano-95B original | 63,3 GB (expertos enrutados a 4 bits) | pesos de Mistral con expertos a 4 bits | 93,6 | 1 x H100 (vLLM) | pesos de Mistral en vLLM | mistral-5-ecosystem-open-weight-license |
| Unsloth UD-IQ2_XXS | 26,76 GB | cuantizacion IQ2_XXS (no ternaria) | 89,4 | 1 x RTX PRO 6000 (llama-server upstream o fork) | GGUF, llama.cpp upstream | misma licencia base |

Diferencias clave: este fichero ocupa un 7,9 % menos que UD-IQ2_XXS con precision estadisticamente equivalente y un 61 % menos que el original, a costa de 4,7 puntos de precision y de una velocidad de decodificacion 16 % inferior a UD-IQ2_XXS a concurrencia 1. El original conserva ademas un codificador de vision y una capa draft (decodificacion especulativa) que no se han portado aun a esta cuantizacion.

## Limitaciones y advertencias

- Perdida de precision de 4,7 puntos porcentuales de media respecto a los pesos originales; las brechas mas grandes se dan en GPQA Diamond (-5,6) y HMMT (-9,1), aunque los intervalos de confianza de los dos benchmarks de matematicas son amplios por el bajo numero de pares (30 y 33).
- Requiere obligatoriamente el fork `TernaryNet/llama.cpp`; no es compatible con el llama.cpp upstream ni con vLLM, TGI u Ollama sin adaptacion. Esto limita el despliegue a los binarios publicados por el autor.
- Los numeros de velocidad solo se han medido con llama-batched-bench en 2 x RTX PRO 6000, no en llama-server y no en hardware de consumo.
- El fichero carece de codificador de vision y de capa draft: las capacidades multimodales del original no estan presentes.
- Los benchmarks se ejecutaron con esfuerzo de razonamiento "high" y temperatura 1,0; el rendimiento con configuraciones de muestreo distintas o modos de razonamiento reducidos no esta documentado.
- Con limite de 65.536 tokens de salida las respuestas inacabadas llegan al 7,8 % en HMMT y al 6,1 % en LiveCodeBench; en produccion con limites de salida menores la precision practica cae.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones de uso comercial; es necesario revisar el `LICENSE.md` antes de implementar en produccion, ya que la model card solo enlaza el fichero sin resumen de clausulas.
- Sesgos, idiomas soportados y riesgo de alucinacion no estan documentados en la informacion disponible.
- La cuantizacion es solo de inferencia: no hay soporte documentado para reentrenamiento o fine-tuning de los pesos cuantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TernaryNet/T-NemoChonk-Nano-95B-A7B-Preview-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de llama.cpp del autor: https://github.com/TernaryNet/llama.cpp (release `t-nemochonk-v1.0-ce0c72e`, commit `6c80e60c2`)
- Licencia: LICENSE.md en el repositorio del modelo
