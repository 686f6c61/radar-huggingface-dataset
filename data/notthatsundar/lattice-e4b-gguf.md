# notthatsundar/lattice-e4b-GGUF

## Resumen

Lattice E4B es un ajuste fino mediante LoRA (r=64) del modelo `google/gemma-4-E4B-it`, empaquetado en formato GGUF con cuantizacion Q4_K_M. Lo desarrolla notthatsundar (shaansundar) con el objetivo concreto de actuar como asistente integrado de Lattice, una hoja de calculo de codigo abierto. El modelo emite comandos de libro de trabajo a traves del formato de tool-call propio de Lattice, responde preguntas sobre formulas y datos, escribe scripts y conserva la capacidad matematica del Gemma base.

El modelo parte de una arquitectura Gemma 4 con 7.463.013.674 parametros totales y se distribuye como un unico fichero de 4,9 GB en cuantizacion Q4_K_M, exclusivamente de texto (sin proyector multimodal). Su relevancia practica es acotada: esta disenado para un formato de herramienta especifico y, fuera de ese contexto, se comporta como un Gemma 4 E4B ligeramente ajustado. La propia model card advierte de que solo se verifico la capacidad matematica general y que el modelo hermano E2B supera a este E4B en varias suites del agente real.

La licencia es Apache-2.0 y el unico idioma declarado es el ingles. El repositorio acumula 750 descargas y 1 like, con fecha de creacion en diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4), ajuste fino LoRA r=64 sobre `google/gemma-4-E4B-it` |
| Parametros totales | 7.463.013.674 |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (valor usado en el ejemplo de despliegue con `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (unico fichero publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino LoRA de rango 64 sobre el checkpoint instructivo `google/gemma-4-E4B-it`, con 7.463 millones de parametros. El entrenamiento se realizo durante una epoca sobre 11.481 filas, decontaminadas contra el conjunto de test de GSM8K, el de MATH y todas las instrucciones de SpreadsheetBench. La composicion de datos combina tres bloques: razonamiento matematico (2.421 trazas autodestiladas del modelo base, mas OpenR1-Math-220k con 520 filas, OpenMathReasoning con 273 y DeepMath-103K con 7), trabajo de hoja de calculo (formulas ExcelForum de Spreadsheet-RL con 1.999 filas, NL2Formula con 1.500, FinQA convertido a hojas con 1.000, 1.493 trayectorias de agente y 1.200 tareas sinteticas de Excel) y tool calling (600 filas de xLAM function-calling-60k, entre otras).

Este modelo continua desde un adaptador v2 anterior del proyecto (learning rate 5e-5, 138 pasos) que nunca habia visto el formato de herramienta de Lattice. La innovacion tecnica principal no esta en la arquitectura, sino en el ajuste al formato de tool-call propietario de la aplicacion y en la preservacion de la capacidad matematica del modelo base, verificada con GSM8K y MATH-500 en modo thinking (etiquetas think). No se exporto el codificador de vision a GGUF, por lo que el resultado es estrictamente textual.

## Capacidades

- Generacion de texto conversacional en ingles.
- Emision de comandos de libro de trabajo en el formato de tool-call de Lattice.
- Respuesta a preguntas sobre formulas y datos de hojas de calculo.
- Escritura de scripts asociados a tareas de hoja de calculo.
- Razonamiento matematico conservado del modelo base, con modo thinking mediante etiquetas think.
- Soporte de tool calling segun el formato de Lattice (no verificado fuera de ese formato).
- Capacidad multilingue: no disponible (solo se declara ingles).

## Casos de uso

- Asistente integrado en la hoja de calculo Lattice: el modelo traduce peticiones en lenguaje natural a comandos de libro de trabajo mediante el formato de tool-call de la aplicacion, que es exactamente el escenario para el que fue entrenado.
- Generacion y explicacion de formulas de Excel: responde preguntas sobre formulas y datos, apoyandose en el entrenamiento con ExcelForum, NL2Formula y FinQA convertido a hojas.
- Automatizacion de tareas repetitivas de libro: emite secuencias de comandos para modificar celdas, rangos o estructuras del libro dentro del agente de Lattice.
- Escritura de scripts auxiliares: genera codigo asociado a tareas de hoja de calculo, aunque en la suite de scripting del agente real obtuvo solo un 10,0% de acierto, por lo que requiere validacion.
- Razonamiento matematico sobre datos tabulares: mantiene el rendimiento del Gemma base en GSM8K (93,6) y MATH-500 (93,2) en modo thinking, util para calculos derivados de los datos de la hoja.
- Despliegue local en estaciones de trabajo: al ocupar 4,9 GB en Q4_K_M, puede servirse con llama.cpp en CPU o Metal para un asistente de escritorio sin dependencia de la nube.
- Prototipado de agentes con tool calling restringido: sirve como banco de pruebas para el formato de Lattice, siempre con validacion de nombres de herramienta y reintentos.

## Benchmarks y rendimiento

Evaluacion end-user: este GGUF servido por llama.cpp y ejecutado por el asistente de Lattice (ejecucion del 2026-10-12; las tareas fallidas cuentan como incorrectas).

| Suite (n) | E4B (este modelo) | E2B (hermano) |
|---|---|---|
| Comandos de libro (288) | 55,9% | 70,5% |
| Formulas / Q&A de datos (96) | 66,7% | 71,9% |
| Tareas reales de ExcelForum (100) | 31,0% | 24,0% |
| How-to de Lattice desde la documentacion (36) | 41,7% | 41,7% |
| Scripting (40) | 10,0% | 57,5% |

Evaluacion en tiempo de entrenamiento: checkpoint 120, arnes de evaluacion (seleccion solo con conjuntos de desarrollo).

| Suite (n) | Adaptador v2 → este modelo |
|---|---|
| Comandos de libro (288) | 0 → 89,9% (familias reservadas: 62,5%) |
| Formulas / Q&A de datos (96) | 2,1 → 85,4% (reservadas: 58,3%) |
| Tareas reales de ExcelForum (100) | 0 → 35% |
| How-to de Lattice desde la documentacion (36) | 16,7 → 66,7% |
| Scripting (40) | 0 → 85% |
| GSM8K, thinking (1.319) | 93,8 → 93,6 (Gemma base: 93,3) |
| MATH-500, thinking (500) | 91,4 → 93,2 (Gemma base: 93,4) |

La model card senala que ambos arneses discrepan y que los numeros end-user son la mejor guia del comportamiento en la aplicacion. Las familias reservadas son pequenas (24 y 12 tareas), con una incertidumbre de aproximadamente ±10-15 puntos. En una prueba de humo greedy de tres peticiones a traves del bucle del agente, este E4B fallo las tres (invento nombres de herramienta y en un caso reporto exito falsamente), mientras que el E2B las completo todas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 5-6 GB para el fichero Q4_K_M de 4,9 GB mas el contexto de 16.384 tokens.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090); en el extremo profesional, A100 o H100 para mayor throughput.
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-server`, build b11555 probado en CPU y Metal). mistral.rs v0.9.4 rechaza el fichero porque la arquitectura gemma4 solo se admite como modelo multimodal al no incluir proyector.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en suites Lattice | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lattice E4B (este) | 7.463 M | 16.384 | Comandos 55,9%; scripting 10,0% (end-user) | Apache-2.0 | GGUF Q4_K_M |
| Lattice E2B (hermano) | no disponible | no disponible | Comandos 70,5%; scripting 57,5% (end-user) | Apache-2.0 (segun repositorio) | GGUF |
| google/gemma-4-E4B-it (base) | 7.463 M | no disponible | GSM8K 93,3; MATH-500 93,4 (thinking) | no disponible | safetensors y variantes |

## Limitaciones y advertencias

- Disenado para el formato de tool-call de Lattice; fuera de ese formato es un Gemma 4 E4B ligeramente ajustado y su comportamiento general no esta evaluado (solo se verifico matematicas).
- Solo texto: el codificador de vision no se exporto a GGUF, por lo que no admite entrada multimodal.
- El hermano E2B supera a este E4B en comandos de libro (70,5% frente a 55,9%) y scripting (57,5% frente a 10,0%) dentro del agente real; E4B solo lidera en tareas de ExcelForum (31,0% frente a 24,0%).
- En la prueba de humo de tres peticiones fallo las tres, inventando nombres de herramienta y reportando exito falso en una ocasion; se recomienda validacion de nombres de herramienta y reintentos en produccion.
- Riesgo de alucinacion en tool calling y en la generacion de scripts, con un 10,0% de acierto en scripting en el arnes end-user.
- Las dos evaluaciones publicadas discrepan de forma notable (por ejemplo, scripting 85% frente a 10%); la model card no aisla la causa.
- Solo idioma ingles declarado; sin soporte multilingue verificado.
- Licencia Apache-2.0, que permite uso comercial, pero el modelo base `google/gemma-4-E4B-it` puede tener sus propias condiciones que conviene revisar.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/notthatsundar/lattice-e4b-GGUF
- Repositorio de entrenamiento: https://github.com/shaansundar/gemma-e4b-lattice-finetune
- Proyecto Lattice: https://github.com/shaansundar/lattice
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset DeepMath-103K: https://huggingface.co/datasets/zwhe99/DeepMath-103K
- Dataset Spreadsheet-RL: https://huggingface.co/datasets/Spreadsheet-RL/Spreadsheet-RL
- Dataset NL2Formula: https://huggingface.co/datasets/xTronz/nl2formula
- Dataset FinQA: https://huggingface.co/datasets/ibm-research/finqa
