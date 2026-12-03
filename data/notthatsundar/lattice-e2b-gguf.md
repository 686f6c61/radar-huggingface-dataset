# notthatsundar/lattice-e2b-GGUF

## Resumen

Lattice E2B es un ajuste fino (LoRA) del modelo `google/gemma-4-E2B-it` de Google, desarrollado por notthatsundar, orientado a operar como asistente integrado de Lattice, una hoja de calculo de codigo abierto. El modelo emite comandos sobre libros de trabajo mediante el formato de tool-call propio de Lattice, responde preguntas sobre formulas y datos, y genera scripts, todo ello pensado para ejecutarse en maquinas de baja memoria. Esta distribucion concreta es un unico fichero GGUF cuantizado a Q4_K_M de 3,2 GB, unicamente texto.

El modelo base Gemma 4 E2B cuenta con 4.628.569.635 parametros totales y, segun la model card, es un modelo pequeno de la familia Gemma 4. El ajuste se realizo con LoRA durante 158 pasos a una tasa de aprendizaje de 1e-4, seleccionando el checkpoint por conjuntos de desarrollo. La relevancia actual reside en que demuestra que un modelo de ~4,6B cuantizado a 4 bits puede superar en tareas especificas de hoja de calculo a un hermano mayor (E4B) dentro del agente de la aplicacion, a costa de un deterioro medible en matematicas.

La ficha se basa exclusivamente en la model card publicada y en los metadatos de Hugging Face; los datos no presentes se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles internos no disponibles) |
| Parametros totales | 4.628.569.635 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens (configuracion probada con `--ctx-size 16384`; no se documenta el maximo nativo) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`lattice-e2b-Q4_K_M.gguf`, 3,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E2B-it`, un transformer de la familia Gemma 4 con 4.628.569.635 parametros. El ajuste se realizo con un LoRA nuevo sobre el modelo instruct, con 158 pasos y tasa de aprendizaje 1e-4, seleccionando el checkpoint mediante conjuntos de desarrollo. La model card no detalla la arquitectura interna (atencion, capas, uso de atencion lineal u otras innovaciones), por lo que esos datos se consideran no disponibles.

Los datos de entrenamiento combinan datos generados por el propio proyecto Lattice (comandos de libro de trabajo, preguntas y respuestas sobre formulas y datos, preguntas de como-usar extraidas de la documentacion de Lattice, tareas de ExcelForum procedentes de Spreadsheet-RL con licencia CC-BY-SA-4.0) junto con mezclas de matematicas y replay general. Entre las fuentes citadas figuran OpenR1-Math-220k (Apache-2.0), OpenMathReasoning (CC-BY-4.0), NL2Formula (Apache-2.0), FinQA (CC-BY-4.0) y xLAM function-calling-60k (CC-BY-4.0). Los datos se descontaminaron contra el conjunto de test de GSM8K, el de MATH y todas las instrucciones de SpreadsheetBench. No se documenta el numero total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Emision de comandos de libro de trabajo mediante el formato de tool-call de Lattice (creacion y modificacion de hojas, celdas y rangos).
- Respuesta a preguntas sobre formulas y datos dentro de la hoja de calculo.
- Generacion de scripts asociados a tareas de la aplicacion (57,5% en el conjunto de scripting con el agente desplegado).
- Respuesta a preguntas de como-usar a partir de la documentacion de Lattice.
- Razonamiento matematico con modo thinking (herencia de Gemma 4 E2B, con regresion respecto al base).
- Soporte de tool calling, limitado al formato propio de Lattice; fuera de ese formato se comporta como un Gemma 4 E2B ligeramente ajustado.
- Capacidades multilingues: solo ingles declarado.
- Vision: no disponible en esta distribucion (el codificador visual no se exporto a GGUF y no se incluye `mmproj`).

## Casos de uso

- Asistente integrado en Lattice: el modelo emite comandos estructurados sobre el libro de trabajo a traves del formato de tool-call de la aplicacion, lo que permite automatizar la creacion y edicion de hojas desde lenguaje natural en equipos de baja memoria.
- Preguntas y respuestas sobre formulas y datos: responde consultas sobre el contenido de la hoja y sugiere formulas, con un 71,9% de acierto en el conjunto de 96 tareas del arnes de usuario final.
- Generacion de scripts para la hoja de calculo: produce scripts para tareas repetitivas o de transformacion de datos, con un 57,5% en el conjunto de scripting del agente desplegado, muy por encima del hermano E4B (10,0%).
- Automatizacion de tareas de ExcelForum: aborda tareas reales extraidas de foros (24,0% en el arnes de usuario final), util como borrador asistido que un humano revisa.
- Despliegue local en portatiles y equipos sin GPU dedicada: con Q4_K_M y contexto de 16.384 tokens requiere unos 4,9 GB residentes en CPU, lo que lo hace viable en maquinas de memoria moderada.
- Ayuda contextual sobre el uso de Lattice: responde preguntas de como-usar a partir de la documentacion del proyecto (41,7% en el arnes de usuario final, 52,8% en el arnes de evaluacion).
- Prototipado de agentes de hoja de calculo: sirve como referencia para integrar tool calling de dominio especifico en pipelines propios mediante llama.cpp.

## Benchmarks y rendimiento

Dos arneses miden el modelo y sus resultados no coinciden; la model card advierte que los numeros de usuario final reflejan mejor el comportamiento en la aplicacion.

Arnes de usuario final (GGUF Q4_K_M servido por llama.cpp y conducido por el asistente desplegado de Lattice; tareas fallidas cuentan como incorrectas; ejecutado el 2026-10-13):

| Suite (n) | E2B (este modelo) | E4B (hermano) |
|---|---|---|
| Comandos de libro de trabajo (288) | 70,5% | 55,9% |
| Formulas / Q&A de datos (96) | 71,9% | 66,7% |
| Tareas reales de ExcelForum (100) | 24,0% | 31,0% |
| Como-usar Lattice desde la documentacion (36) | 41,7% | 41,7% |
| Scripting (40) | 57,5% | 10,0% |

Evaluacion en tiempo de entrenamiento (checkpoint 158, arnes de evaluacion; columna izquierda = modelo base Gemma 4 E2B):

| Suite (n) | Base → este modelo |
|---|---|
| Comandos de libro de trabajo (288) | 0 → 87,2% (familias retenidas: 50,0%) |
| Formulas / Q&A de datos (96) | 6,3 → 83,3% (retenidas: 58,3%) |
| Tareas reales de ExcelForum (100) | 0 → 30% |
| Como-usar Lattice desde la documentacion (36) | 25,0 → 52,8% |
| Scripting (40) | 0 → 90% |
| GSM8K, thinking (1.319) | 90,9 → 89,7 |
| MATH-500, thinking (500) | 89,4 → 82,8 |

Las familias retenidas son pequenas (24 y 12 tareas), con una incertidumbre aproximada de ±10-15 puntos. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: unos 4,9 GB residentes en CPU con `--ctx-size 16384` (medido con llama.cpp `llama-server`, build b11555). Un contexto menor reduce la cache KV, aunque no se ha probado.
- Tamano del fichero: 3,2 GB (Q4_K_M).
- GPU recomendadas: no se especifican en la model card; se ha probado en CPU y Metal. Cualquier GPU consumer con al menos ~5 GB de memoria libre deberia poder alojarlo, pero no hay datos publicados de rendimiento en GPU dedicada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del fichero y el consumo medido en CPU; no se documentan modelos concretos.
- Opciones de despliegue: llama.cpp (`llama-server`). mistral.rs v0.9.4 rechaza cargar el fichero porque la arquitectura `gemma4` solo se admite como modelo multimodal y no se incluye proyector. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Lattice E2B (este) | 4.628.569.635 | 16.384 (probado) | Apache-2.0 | GGUF Q4_K_M | Especializado en tool-call de Lattice; texto unicamente |
| Lattice E4B (hermano) | no disponible | no disponible | no disponible | GGUF | Mayor en comandos de libro de trabajo (55,9% vs 70,5% del E2B) pero muy inferior en scripting (10,0% vs 57,5%) |
| Gemma 4 E2B-it (base) | 4.628.569.635 | no disponible | Apache-2.0 (terminos Gemma 4) | Pesos originales | Sin formato de tool-call de Lattice; mejor en MATH-500 (89,4% vs 82,8%) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en matematicas: MATH-500 con thinking baja de 89,4% a 82,8% (-6,6 puntos, por encima del ruido para 500 problemas). No debe usarse donde importe la capacidad matematica de Gemma.
- Solo texto: el codificador visual no se exporto a GGUF; no hay soporte multimodal.
- Dependencia del formato: esta disenado para el formato de tool-call de Lattice; fuera de el es un Gemma 4 E2B ligeramente ajustado.
- Solo ingles declarado; no se documenta soporte multilingue.
- Diferencias entre arneses: los resultados del arnes de evaluacion son superiores a los de usuario final en todas las suites medidas en ambos, y la model card no aisla la causa.
- Familias retenidas con pocos ejemplos (24 y 12 tareas) y ±10-15 puntos de incertidumbre.
- El smoke test de tres peticiones no constituye una evaluacion representativa.
- Riesgo de alucinacion y sesgos: no documentados especificamente en la informacion disponible; al ser un modelo pequeno ajustado con datos sinteticos, es esperable un riesgo de alucinacion en tareas fuera del dominio.
- Licencia Apache-2.0 compatible con uso comercial, pero algunas fuentes de entrenamiento exigen atribucion (CC-BY) o share-alike (CC-BY-SA-4.0); deben respetarse las notas de licencia del repositorio de entrenamiento.
- Incompatibilidad con mistral.rs v0.9.4 por ausencia de proyector multimodal.

## Enlaces

- Hugging Face: https://huggingface.co/notthatsundar/lattice-e2b-GGUF
- Repositorio de Lattice: https://github.com/shaansundar/lattice
- Codigo de entrenamiento, generadores de datos y benchmark: https://github.com/shaansundar/gemma-e4b-lattice-finetune
- Modelo hermano: `lattice-e4b-GGUF`
- Terminos de licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset Spreadsheet-RL: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset NL2Formula: https://huggingface.co/datasets/xTronz/nl2formula
- Dataset FinQA: https://huggingface.co/datasets/ibm-research/finqa
- Dataset xLAM function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
