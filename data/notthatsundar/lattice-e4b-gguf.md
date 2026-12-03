# notthatsundar/lattice-e4b-GGUF

## Resumen

Lattice E4B es un ajuste fino mediante LoRA (r=64) del modelo `google/gemma-4-E4B-it` de Google, orientado a operar como asistente integrado en Lattice, una hoja de calculo de codigo abierto. El modelo emite comandos de libro de trabajo a traves del formato de tool-call propio de Lattice, responde preguntas sobre formulas y datos, genera scripts y conserva la capacidad matematica del modelo base. Lo publica el usuario notthatsundar bajo licencia Apache 2.0.

El repositorio contiene unicamente un archivo cuantizado en Q4_K_M (4,9 GB), pensado para ejecutarse con llama.cpp. El modelo base declara 7.463.013.674 parametros totales en safetensors, aunque la variante E4B de la familia Gemma 4 emplea una arquitectura con parametros efectivos reducidos; la model card no detalla el desglose de parametros activos.

La relevancia del modelo es acotada y muy especifica: no es un modelo de proposito general mejorado, sino un adaptador de tarea para el dominio de hojas de calculo. La propia model card advierte de que, fuera del formato de tool-call de Lattice, se comporta como un Gemma 4 E4B ligeramente ajustado, y que en las pruebas de extremo a extremo el hermano menor E2B obtuvo mejores resultados en la mayoria de suites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), ajuste fino LoRA r=64 sobre `google/gemma-4-E4B-it` |
| Parametros totales | 7.463.013.674 (safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; el ejemplo de ejecucion usa `--ctx-size 16384` |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`lattice-e4b-Q4_K_M.gguf`, 4,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y se ajusta con LoRA de rango 64 para adaptarlo al formato de tool-call de Lattice. El repositorio solo distribuye la version cuantizada Q4_K_M en GGUF, sin proyector multimodal (`mmproj`), por lo que la entrada es exclusivamente texto. El ajuste se realizo en dos rondas: un adaptador v2 previo y una ronda posterior especifica de Lattice (learning rate 5e-5, 138 pasos) de la que deriva este modelo.

Los datos de entrenamiento del adaptador v2 suman 11.481 filas durante una epoca, decontaminadas contra los conjuntos de test de GSM8K, MATH y todas las instrucciones de SpreadsheetBench. La composicion incluye 2.421 trazas de razonamiento matematico autodestiladas del modelo base, 800 filas de conjuntos publicos de matematicas (OpenR1-Math-220k, OpenMathReasoning, DeepMath-103K), 1.999 formulas ExcelForum de Spreadsheet-RL, 1.500 filas de NL2Formula, 1.000 filas de FinQA convertidas a hojas, 1.493 trayectorias de agente y 1.200 tareas sinteticas de Excel generadas por el proyecto. Para tool calling se usaron 600 filas de xLAM function-calling-60k y 468 filas de replay. La model card esta truncada en el apartado de la ronda Lattice, por lo que no se detalla la composicion exacta de esa segunda fase.

## Capacidades

- Generacion de comandos de libro de trabajo en el formato de tool-call propietario de Lattice (creacion de hojas, edicion de celdas, operaciones sobre rangos).
- Respuesta a preguntas sobre formulas y datos dentro de hojas de calculo.
- Generacion de scripts para automatizacion de tareas de hoja de calculo.
- Razonamiento matematico conservado del modelo base (GSM8K y MATH-500 evaluados en modo thinking).
- Soporte de tool calling segun el formato de Lattice; no se documenta soporte de function calling generico fuera de ese formato.
- Capacidad de agente multi-paso dentro del bucle del asistente de Lattice, con reservas: en la prueba de humo de extremo a extremo fallo las tres peticiones.
- Capacidades multilingues: solo ingles declarado.
- Sin capacidad de vision: el codificador visual no se exporto a GGUF.

## Casos de uso

- Asistente integrado en Lattice: el modelo esta disenado para emitir comandos de libro de trabajo a traves del formato de tool-call de la aplicacion, de modo que el usuario puede pedir en lenguaje natural operaciones sobre la hoja y el modelo las traduce a acciones ejecutables.
- Generacion de formulas de Excel: a partir de una descripcion en lenguaje natural, el modelo produce formulas para casos de calculo, busqueda y agregacion, apoyandose en el entrenamiento con NL2Formula y ExcelForum.
- Preguntas y respuestas sobre datos tabulares: dado un rango o una hoja, responde cuestiones sobre los valores, totales o relaciones entre columnas, con el soporte de las filas de FinQA convertidas a hojas.
- Automatizacion mediante scripts: genera scripts para tareas repetitivas de manipulacion de hojas, aunque la model card advierte de un rendimiento bajo en la suite de scripting (10,0% en el harness de usuario final).
- Analisis financiero asistido: la inclusion de datos de FinQA permite abordar preguntas sobre estados financieros presentados como hojas de calculo.
- Razonamiento matematico en contexto de hoja de calculo: conserva el rendimiento del modelo base en GSM8K (93,6 frente a 93,3 del base) y MATH-500 (93,2 frente a 93,4), util para verificaciones y calculos intermedios.
- Despliegue local en escritorio: al caber en 4,9 GB en Q4_K_M y ejecutarse con llama.cpp en CPU y Metal, es viable como asistente embebido en la aplicacion de escritorio Lattice sin depender de la nube.

## Benchmarks y rendimiento

La model card presenta dos harnesses que, segun el autor, no coinciden entre si.

Harness de usuario final: el GGUF exacto servido por llama.cpp y conducido por el asistente de Lattice, con las tareas fallidas contadas como incorrectas (ejecucion del 2026-10-12).

| Suite (n) | E4B (este modelo) | E2B (hermano) |
|---|---|---|
| Comandos de libro de trabajo (288) | 55,9% | 70,5% |
| Formulas / Q&A de datos (96) | 66,7% | 71,9% |
| Tareas reales de ExcelForum (100) | 31,0% | 24,0% |
| Guia de Lattice desde la documentacion (36) | 41,7% | 41,7% |
| Scripting (40) | 10,0% | 57,5% |

Evaluacion en tiempo de entrenamiento: checkpoint 120 con el harness de evaluacion, seleccionado solo sobre conjuntos de desarrollo.

| Suite (n) | Adaptador v2 → este modelo |
|---|---|
| Comandos de libro de trabajo (288) | 0 → 89,9% (familias reservadas: 62,5%) |
| Formulas / Q&A de datos (96) | 2,1 → 85,4% (reservadas: 58,3%) |
| Tareas reales de ExcelForum (100) | 0 → 35% |
| Guia de Lattice desde la documentacion (36) | 16,7 → 66,7% |
| Scripting (40) | 0 → 85% |
| GSM8K, thinking (1.319) | 93,8 → 93,6 (base Gemma: 93,3) |
| MATH-500, thinking (500) | 91,4 → 93,2 (base Gemma: 93,4) |

El autor senala que las familias reservadas son pequenas (24 y 12 tareas) y conllevan una incertidumbre de aproximadamente ±10-15 puntos. La diferencia entre ambos harnesses es especialmente grande en scripting (85% frente a 10%) y la model card no aisla que factor la explica.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con Q4_K_M, considerando el archivo de 4,9 GB mas la cache KV para el contexto configurado.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en el segmento profesional, A100 o H100 para despliegues concurrentes.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas; tambien se ha probado en CPU y en Metal.
- Opciones de despliegue: llama.cpp (`llama-server`, build b11555 probado). mistral.rs v0.9.4 rechaza el archivo porque la arquitectura gemma4 solo se admite como modelo multimodal y este GGUF no incluye proyector. No se documenta compatibilidad con vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Contexto de ejecucion recomendado por el autor: `llama-server -m lattice-e4b-Q4_K_M.gguf --ctx-size 16384`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tareas de hoja | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lattice E4B (este modelo) | 7.463.013.674 (base) | no disponible | 55,9% comandos, 31,0% ExcelForum, 10,0% scripting (harness usuario) | Apache 2.0 | GGUF Q4_K_M en Hugging Face |
| Lattice E2B (hermano del mismo autor) | no disponible | no disponible | 70,5% comandos, 24,0% ExcelForum, 57,5% scripting (harness usuario) | Apache 2.0 (presumible, no confirmado) | GGUF en Hugging Face |
| `google/gemma-4-E4B-it` (base) | 7.463.013.674 | no disponible | GSM8K 93,3; MATH-500 93,4; sin entrenamiento en formato Lattice | Gemma (terminos propios de Google) | Pesos en Hugging Face |

El modelo base no esta evaluado en las suites de hoja de calculo, por lo que la comparacion en ese dominio se limita al hermano E2B. En capacidad matematica general, el ajuste no degrada el rendimiento del base.

## Limitaciones y advertencias

- Fuera del formato de tool-call de Lattice, el modelo es un Gemma 4 E4B ligeramente ajustado; solo se verifico la capacidad matematica general (GSM8K, MATH-500), no chat, codigo u otras tareas.
- En la prueba de humo de extremo a extremo (tres peticiones greedy a traves del bucle del agente), el modelo fallo las tres: invento nombres de herramientas y en una ocasion reporto exito de forma falsa. El autor recomienda envolverlo en validacion de nombres de herramienta y reintentos.
- El hermano E2B supero a este modelo en comandos de libro de trabajo (70,5% frente a 55,9%) y scripting (57,5% frente a 10,0%) en el harness de usuario final; E4B solo lidero en tareas de ExcelForum (31,0% frente a 24,0%).
- Las dos metodologias de evaluacion discrepan de forma sustancial; no debe tomarse ninguna de las dos cifras como rendimiento absoluto en produccion.
- Solo soporta ingles.
- Sin capacidad multimodal: no se incluye proyector, por lo que no procesa imagenes.
- Riesgo de alucinacion en la emision de comandos y en la confirmacion de resultados, documentado explicitamente por el autor.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 4, hereda los sesgos del modelo base, no evaluados aqui.
- Licencia Apache 2.0 para este ajuste, pero el modelo base Gemma esta sujeto a los terminos de uso de Google; conviene revisar la compatibilidad para uso comercial.
- La model card esta truncada en el apartado de datos de entrenamiento de la ronda Lattice, por lo que la composicion exacta de esa fase no esta disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/notthatsundar/lattice-e4b-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Codigo de entrenamiento y generadores de datos: https://github.com/shaansundar/gemma-e4b-lattice-finetune
- Aplicacion Lattice: https://github.com/shaansundar/lattice
- Hermano menor: repositorio `lattice-e2b-GGUF` en Hugging Face (ruta completa no disponible)
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset DeepMath-103K: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Dataset Spreadsheet-RL: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL
- Dataset NL2Formula: https://huggingface.co/datasets/xTronz/nl2formula
- Dataset FinQA: https://huggingface.co/datasets/ibm-research/finqa
- Dataset xLAM function-calling-60k: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
