# tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB

## Resumen

Qwen4-35B-A3B Uncensored JEH-SCOPE es una cuantizacion hibrida en formato GGUF del checkpoint sin censura de AtomicChat sobre el modelo base Qwen4-35B-A3B de Qwen. La publica tjarvis91 (Thomas D. Jarvis, JE Horizon LLC) y su aportacion tecnica concreta es sustituir el shard de embeddings por capa (PLE, *per-layer embedding*) de 11,52 GB en Q4_0 por una tabla PLE de 5,76 GB ajustada con el metodo SCOPE en Q2_0, manteniendo el shard principal IQ2_XXS byte a byte identico al original. El resultado es un paquete de 17,38 GB frente a los 23,14 GB del checkpoint de AtomicChat, un ahorro del 25 % en descarga.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35B parametros totales y 3B activos por token, lo que lo situa en la gama de modelos eficientes en inferencia pero con capacidad de representacion de un modelo denso grande. El GGUF almacena 56.376.690.560 parametros, cifra que incluye la tabla PLE de 20,48B entradas, los embeddings n-gram y los pesos de prediccion multi-token; de ahi la etiqueta de 56B que muestra el Hub frente a los 35B nominales del modelo.

La relevancia de esta ficha es doble: por un lado documenta una tecnica de cuantizacion selectiva que reduce el peso en disco sin tocar los pesos principales; por otro, advierte de que el modelo derivado elimina los rechazos del checkpoint original y no incorpora ninguna salvaguarda de contenido. Es una pieza pensada para entornos controlados de investigacion y despliegue local con llama.cpp, no para produccion orientada al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) Qwen4-35B-A3B |
| Parametros totales | 35B nominales; 56.376.690.560 parametros almacenados en el GGUF (incluye tabla PLE de 20,48B entradas, embeddings n-gram y pesos de prediccion multi-token) |
| Parametros activos | 3B por token |
| Longitud de contexto | 4096 tokens en las pruebas publicadas (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | Shard principal IQ2_XXS; shard PLE Q2_0 ajustado con SCOPE (hibrido) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con capas de mezcla de expertos: 35B parametros totales con 3B activos por token, lo que reduce el coste computacional por token a costa de mantener una huella de memoria grande. El checkpoint original en safetensors incorpora ademas embeddings n-gram y cabezas de prediccion multi-token (MTP), pesos que no participan en el calculo por token pero si ocupan espacio en disco; por eso el recuento almacenado asciende a 56,8B parametros en el checkpoint original y 56,38B en este GGUF.

Sobre el entrenamiento del modelo base no hay informacion en la documentacion disponible: no se detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. Lo que si documenta el autor de esta cuantizacion es el proceso de compresion: el shard principal se mantiene en IQ2_XXS sin modificaciones respecto a AtomicChat, y la innovacion esta en el shard PLE, donde se aplica un ajuste SCOPE que reduce la tabla de embeddings por capa de Q4_0 a Q2_0. El autor publica un parche (`qwen4-pretok.patch`) para arboles de llama.cpp que carecen del mapeo del tokenizador `qwen4` al pre-tokenizador de Qwen35; la compilacion probada esta fijada al commit `72a780e6a6b5e64aee96379f67765760003d7948` con un cambio de un hunk que ya esta en upstream. La compatibilidad con binarios estandar de llama.cpp no esta verificada.

## Capacidades

- Generacion de texto conversacional multi-turno, con el checkpoint de AtomicChat orientado a reducir rechazos.
- Razonamiento y generacion de codigo: las pruebas de velocidad del autor usan salidas de codigo de 68 a 364 tokens.
- Modo *thinking* desactivable: las mediciones se hicieron con "thinking off", lo que implica que el modelo base soporta etiquetas think.
- Inferencia eficiente en MoE: solo 3B parametros activos por token, lo que permite decodificacion rapida incluso con parte de los expertos en CPU.
- Compatibilidad con llama.cpp y llama-server, incluido el reparto de capas MoE a CPU mediante `--n-cpu-moe`.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision y audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en GPU de consumo: con 17,38 GB y reparto de expertos a CPU (`--n-cpu-moe 30`), el modelo corre en una RTX 5070 Ti con 6.049 MiB de VRAM pico y 40,8 tok/s de decodificacion mediana; util para prototipado e investigacion en una sola maquina.
- Entornos con VRAM muy limitada: en una RTX 5050 de 8 GB con `--n-cpu-moe 41` alcanza 24,6 tok/s con 2.386 MiB de VRAM, lo que permite experimentar con un MoE de 35B en hardware de gama baja.
- Generacion de codigo en local: las pruebas de generacion larga (68-364 tokens) a 49-83 tok/s en la 5070 Ti lo hacen viable para autocompletado y generacion de fragmentos en un IDE, sin dependencia de la nube.
- Investigacion sobre cuantizacion: el paquete sirve como referencia reproducible para estudiar el impacto de comprimir solo la tabla PLE, con metricas de acuerdo top-1, KL y perplejidad frente a Q8_0 publicadas por el autor.
- Experimentacion con modelos sin censura en entornos controlados: equipos de seguridad o alineacion pueden usarlo para estudiar comportamientos de rechazo y generacion de contenido sensible, siempre en un sandbox aislado.
- Servicio de chat conversacional interno: con contexto de 4096 tokens y decodificacion de 40-60 tok/s en consumer, es adecuado para asistentes internos de baja concurrencia donde el coste de GPU importa mas que la latencia punta.
- Pruebas de pipeline con llama-server: la invocacion documentada (`-ngl 99 --n-cpu-moe 30 -c 4096 -fa on -t 8`) permite integrarlo en flujos de evaluacion automatizada con la API compatible de llama.cpp.

## Benchmarks y rendimiento

El autor no publica benchmarks estandar (MMLU, HumanEval, GSM8K); indica explicitamente que quedan fuera del alcance de la evaluacion. Lo que si publica es una comparacion de calidad frente a logits Q8_0 sobre una muestra de texto (48 chunks, 12.240 posiciones puntuadas, contexto de 512 tokens):

| Build | Tamano (GB decimales) | Acuerdo top-1 vs Q8_0 | KL media vs Q8_0 | Perplejidad |
|---|---:|---:|---:|---:|
| JEH-SCOPE hybrid | 17,38 | 88,12 % | 0,3474 | 2,004 |
| AtomicChat IQ2_XXS | 23,14 | 90,00 % | 0,2577 | 1,836 |
| AtomicChat Q8_0 (referencia) | 59,99 | — | — | 1,588 |

Frente a AtomicChat IQ2_XXS, el acuerdo top-1 cae 1,88 puntos porcentuales, la KL media sube un 34,84 % y la perplejidad empeora un 9,10 %. El autor cita ademas una referencia cruzada de otra estirpe (LAMQ, 18,56 GB, base Qwen4-35B-A3B y runtime CUDA propio) con 91,13 % de acuerdo top-1, KL 0,2255 y perplejidad 1,666, pero advierte que no es directamente comparable por usar distinto base y runtime.

Rendimiento de decodificacion medido con llama-server, contexto 4096, Flash Attention activada, seis hilos de CPU, decodificacion greedy y thinking desactivado:

| GPU | `--n-cpu-moe` | Decodificacion mediana (tok/s) | Generacion larga (tok/s) | VRAM pico (MiB) |
|---|---:|---:|---:|---:|
| RTX 5070 Ti | 30 | 40,8 | 49 | 6.049 |
| RTX 5070 Ti | 12 | 60,9 | 83 | 9.757 |
| RTX 5050 8 GB | 41 | 24,6 | — | 2.386 |

Las cifras de la 5070 Ti incluyen unos 1,3 GB de uso de escritorio. La ejecucion de perplejidad alcanzo un pico de 8.079 MiB.

## Requisitos de hardware

- VRAM estimada: entre 2,4 GB (RTX 5050 con 41 capas MoE en CPU) y 9,8 GB (RTX 5070 Ti con 12 capas MoE en CPU), segun el reparto entre GPU y CPU.
- GPU recomendadas: RTX 5070 Ti para el equilibrio medido (40-61 tok/s); RTX 5050 de 8 GB como minimo practico (24,6 tok/s); A100 y H100 no estan probadas en la documentacion, aunque por VRAM podrian alojar el modelo completo con `--n-cpu-moe 0`.
- Cabe en GPU de consumo: si, en RTX 5070 Ti y RTX 5050 de 8 GB con reparto de expertos a CPU. El peso total de 17,38 GB no cabe entero en ninguna consumer de 16 GB o menos sin ese reparto.
- Opciones de despliegue: llama.cpp y llama-server (probados); vLLM, TGI y Ollama no estan documentados para este GGUF. Requiere una build reciente con soporte `qwen4exp`; el autor fija el commit `72a780e6a6b5e64aee96379f67765760003d7948` y advierte que la compatibilidad con binarios estandar no esta verificada.
- Latencia y throughput: 40,8 tok/s medianos con 30 capas MoE en CPU; 60,9 tok/s con 12 capas; 24,6 tok/s en RTX 5050. La generacion larga sube a 49-83 tok/s en la 5070 Ti.
- Almacenamiento: los dos shards deben residir en el mismo directorio y se pasa el shard 1 al servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (acuerdo top-1 vs Q8_0) | Tamano | Licencia |
|---|---|---:|---:|---:|---|
| JEH-SCOPE (este) | 35B MoE / 3B activos | 4096 en pruebas | 88,12 % | 17,38 GB | Apache-2.0 |
| AtomicChat Qwen4-35B-A3B Uncensored GGUF (IQ2_XXS) | 35B MoE / 3B activos | no disponible | 90,00 % | 23,14 GB | Apache-2.0 |
| AtomicChat Qwen4-35B-A3B Uncensored GGUF (Q8_0) | 35B MoE / 3B activos | no disponible | referencia | 59,99 GB | Apache-2.0 |
| LAMQ (referencia cruzada, no comparable directamente) | base Qwen4-35B-A3B | no disponible | 91,13 % | 18,56 GB | no disponible |

La comparativa se limita a variantes del mismo modelo base porque la documentacion no proporciona datos de benchmarks estandar que permitan contrastar con otras familias. La eleccion entre JEH-SCOPE e IQ2_XXS es un compromiso entre 5,76 GB menos de descarga y una perdida medible de calidad (1,88 puntos de acuerdo top-1, +34,84 % de KL, +9,10 % de perplejidad).

## Limitaciones y advertencias

- Sin salvaguardas de contenido: el checkpoint de AtomicChat reduce rechazos y esta cuantizacion no anade ninguna proteccion; puede generar texto danino, explicito, sesgado o inexacto.
- Perdida de calidad medible frente al IQ2_XXS original: 1,88 puntos de acuerdo top-1, +34,84 % de KL y +9,10 % de perplejidad. No es una cuantizacion sin perdida.
- Evaluacion limitada: una sola muestra de texto, 48 chunks, 12.240 posiciones y contexto de 512 tokens; sin MMLU ni otros benchmarks estandar, y sin medicion de seguridad.
- Compatibilidad de runtime no verificada: requiere una build de llama.cpp con soporte `qwen4exp`; los binarios estandar pueden no funcionar y el autor incluye un parche para arboles que carecen del mapeo del tokenizador.
- Contexto practico limitado: las pruebas se hicieron a 4096 tokens; el contexto nativo del modelo base no se documenta en esta ficha.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue ni sobre calidad por idioma.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias y la responsabilidad sobre el contenido generado recae en el desplegador.
- Riesgo de alucinacion: inherente al modelo base y no cuantificado en la documentacion; la perplejidad de 2,004 frente a 1,588 de Q8_0 sugiere mayor incertidumbre en la distribucion de salida.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/tjarvis91/Qwen4-35B-A3B-Uncensored-JEH-SCOPE-17.4GB
- Modelo base en el Hub: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Informe de investigacion JEH-SCOPE: https://jehorizon.com/research/jeh-scope/
- Repositorio de investigacion en GitHub: https://github.com/jarvist0254/research
- Sitio de JE Horizon: https://jehorizon.com
- Discord de JE Horizon: https://discord.gg/PtuHZDv5ju
