# notthatsundar/lattice-e2b-GGUF

## Resumen

Lattice E2B es un ajuste fino mediante LoRA del modelo `google/gemma-4-E2B-it` de Google, orientado a controlar el asistente integrado de Lattice, una hoja de calculo de codigo abierto. El modelo emite comandos sobre libros de trabajo a traves del formato de tool-call propio de Lattice, responde preguntas sobre formulas y datos, y genera scripts. Lo publica el desarrollador independiente notthatsundar (shaansundar) junto al proyecto Lattice, y esta pensado para ejecutarse en maquinas con poca memoria.

El repositorio contiene un unico archivo GGUF cuantizado a Q4_K_M de 3,2 GB, generado con llama.cpp. El modelo base tiene 4.628.569.635 parametros y la variante GGUF es exclusivamente de texto: no incluye proyector multimodal (`mmproj`), por lo que la capacidad de vision del Gemma original no esta disponible.

Es relevante porque demuestra un ajuste fino muy ligero (158 pasos, learning rate 1e-4) que mejora de forma sustancial el uso de herramientas estructuradas en un modelo pequeno, a costa de una regresion medible en matematicas. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino LoRA sobre `google/gemma-4-E2B-it` |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens probados con `--ctx-size 16384` (maximo del modelo base no disponible) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`lattice-e2b-Q4_K_M.gguf`, 3,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4 de Google con aproximadamente 4.600 millones de parametros, y se ajusta con un LoRA nuevo sobre el. El entrenamiento se realizo durante 158 pasos con learning rate 1e-4, seleccionando el checkpoint unicamente con conjuntos de desarrollo. Los datos proceden de generadores propios del proyecto Lattice: comandos de libro de trabajo, preguntas y respuestas sobre formulas y datos, preguntas de uso extraidas de la documentacion de Lattice, tareas reales de ExcelForum provenientes del dataset Spreadsheet-RL (CC-BY-SA-4.0), mas mezclas de matematicas y datos generales de repeticion (replay). Entre las fuentes usadas en el conjunto del proyecto figuran OpenR1-Math-220k (Apache-2.0), OpenMathReasoning (CC-BY-4.0), NL2Formula (Apache-2.0), FinQA (CC-BY-4.0) y xLAM function-calling-60k (CC-BY-4.0). Los datos se descontaminaron contra el test de GSM8K, el test de MATH y todas las instrucciones de SpreadsheetBench.

La innovacion principal no es arquitectonica sino de formato: el ajuste ensena al modelo a emitir llamadas a herramientas en el esquema concreto de Lattice, algo que el modelo base practicamente no hace (0% en comandos de libro de trabajo antes del ajuste). No se menciona decodificacion especulativa, atencion lineal ni otras tecnicas de inferencia en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles.
- Emision de comandos de libro de trabajo en el formato de tool-call de Lattice (crear hojas, escribir celdas, aplicar formulas, etc.).
- Respuesta a preguntas sobre formulas y analisis de datos dentro de la hoja de calculo.
- Generacion de scripts para automatizacion.
- Respuesta a preguntas de uso ("how-to") a partir de la documentacion de Lattice.
- Tool calling estructurado segun el esquema propio de Lattice; fuera de ese formato se comporta como un Gemma 4 E2B ligeramente ajustado.
- Modo de razonamiento (thinking): el router de la aplicacion decide cuando activarlo; las etiquetas think estan presentes en el modelo base.
- Capacidad matematica residual (GSM8K 89,7% con thinking), aunque degradada respecto al base.
- Vision: no disponible en esta variante GGUF (sin proyector multimodal).
- Multilingue: limitado a ingles segun la model card.

## Casos de uso

- Asistente integrado en Lattice: el caso de uso central. El modelo traduce instrucciones en lenguaje natural a comandos sobre el libro de trabajo mediante el formato de tool-call de la aplicacion, con una precision del 70,5% en el conjunto de comandos de libro de trabajo medido con el agente real.
- Generacion y explicacion de formulas: responde preguntas sobre formulas y datos con un 71,9% de acierto en el arnes de usuario final, adecuado para un panel de ayuda dentro de la hoja de calculo.
- Automatizacion de tareas de hoja de calculo en equipos con poca memoria: al ocupar unos 4,9 GB residentes en CPU con contexto de 16.384 tokens, puede desplegarse en portatiles sin GPU dedicada.
- Generacion de scripts de automatizacion: con un 57,5% en el arnes de usuario final y un 90% en el arnes de evaluacion, es util para producir scripts de manipulacion de datos dentro del ecosistema Lattice.
- Respuesta a dudas de uso del producto: entrenado con la documentacion de Lattice, sirve como asistente de onboarding que responde preguntas sobre como realizar operaciones en la aplicacion.
- Procesamiento de tareas reales de ExcelForum: con un 24% de exito en tareas del mundo real, puede emplearse como primer borrador en flujos asistidos donde un humano revisa el resultado.
- Despliegue local en escritorio: al ser un unico GGUF servido por `llama-server`, encaja en aplicaciones de escritorio que requieren inferencia sin conexion y sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados del arnes de usuario final (el GGUF exacto servido por llama.cpp y dirigido por el asistente de Lattice, tareas fallidas contadas como incorrectas, ejecutado el 2026-10-13):

| Suite (n) | E2B (este modelo) | E4B (hermano mayor) |
|---|---|---|
| Comandos de libro de trabajo (288) | 70,5% | 55,9% |
| Formulas / preguntas sobre datos (96) | 71,9% | 66,7% |
| Tareas reales de ExcelForum (100) | 24,0% | 31,0% |
| How-to de Lattice desde la documentacion (36) | 41,7% | 41,7% |
| Scripting (40) | 57,5% | 10,0% |

Resultados del arnes de evaluacion en entrenamiento (checkpoint 158):

| Suite (n) | Gemma 4 E2B base | Este modelo |
|---|---|---|
| Comandos de libro de trabajo (288) | 0% | 87,2% (familias held-out: 50,0%) |
| Formulas / preguntas sobre datos (96) | 6,3% | 83,3% (held-out: 58,3%) |
| Tareas reales de ExcelForum (100) | 0% | 30% |
| How-to de Lattice desde la documentacion (36) | 25,0% | 52,8% |
| Scripting (40) | 0% | 90% |
| GSM8K, thinking (1.319) | 90,9% | 89,7% |
| MATH-500, thinking (500) | 89,4% | 82,8% |

Los dos arneses discrepan entre si y la model card no aisla la causa. Las tasas held-out se basan en 24 y 12 tareas, con una incertidumbre aproximada de ±10-15 puntos.

## Requisitos de hardware

- VRAM/RAM estimada: unos 4,9 GB residentes en CPU con `--ctx-size 16384` (medido con llama.cpp build b11555). Un contexto menor reduce la cache KV, aunque no se ha probado.
- GPU recomendadas: no se especifican; el modelo se ha probado en CPU y en Metal (Apple Silicon). Por tamano, cabe en GPUs consumer con 8 GB o mas de VRAM.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM, aunque la model card solo documenta ejecucion en CPU y Metal.
- Despliegue: `llama-server` de llama.cpp (build b11555 probado). mistral.rs v0.9.4 rechaza el archivo porque la arquitectura `gemma4` solo se admite como modelo multimodal y este GGUF no incluye proyector.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comandos de libro (usuario final) | Scripting (usuario final) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lattice E2B (este) | 4.628.569.635 | 16.384 probados | 70,5% | 57,5% | Apache-2.0 | GGUF Q4_K_M |
| Lattice E4B (hermano mayor) | no disponible | no disponible | 55,9% | 10,0% | Apache-2.0 | GGUF en `lattice-e4b-GGUF` |
| Gemma 4 E2B base | 4.628.569.635 | no disponible | 0% | 0% | Apache-2.0 (terminos Gemma 4) | pesos originales en Google |

El modelo base sirve como referencia de partida: sin ajuste no emite practicamente ninguna llamada a herramienta en el formato de Lattice. El hermano E4B, pese a ser mayor, rinde peor en comandos de libro de trabajo y scripting dentro de la aplicacion, aunque supera al E2B en tareas reales de ExcelForum (31,0% frente a 24,0%). No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en matematicas: MATH-500 con thinking cae de 89,4% a 82,8% (-6,6 puntos, por encima del ruido para 500 problemas). No debe usarse donde importe la capacidad matematica de Gemma.
- Solo texto: el codificador de vision no se exporto a GGUF; no hay soporte de imagenes.
- Fuera del formato de tool-call de Lattice, es un Gemma 4 E2B ligeramente ajustado, sin ventajas claras sobre el base.
- Solo ingles: la model card declara unicamente `en`.
- Rendimiento modesto en tareas reales de ExcelForum (24% en el arnes de usuario final), lo que limita su uso sin supervision humana.
- Las familias held-out de los conjuntos de evaluacion son pequenas (24 y 12 tareas), con incertidumbre de ±10-15 puntos.
- Los dos arneses de evaluacion dan resultados distintos y la model card no explica la discrepancia; conviene tratar las cifras como orientativas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica; como modelo pequeno ajustado con LoRA, es esperable en preguntas fuera de dominio.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache-2.0, pero algunas fuentes de entrenamiento son CC-BY y requieren atribucion; las notas de licencia estan en el repositorio de entrenamiento (`data/dataset_manifest.json`, `plan/muse/V2_PLAN.md`).
- Incompatibilidad con mistral.rs v0.9.4 por la ausencia de proyector multimodal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/notthatsundar/lattice-e2b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Proyecto Lattice: https://github.com/shaansundar/lattice
- Codigo de entrenamiento y benchmarks: https://github.com/shaansundar/gemma-e4b-lattice-finetune
- Hermano mayor: `lattice-e4b-GGUF` (en Hugging Face)
- Terminos de licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset Spreadsheet-RL: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset NL2Formula: https://huggingface.co/datasets/xTronz/nl2formula
- Dataset FinQA: https://huggingface.co/datasets/ibm-research/finqa
- Dataset xLAM function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
