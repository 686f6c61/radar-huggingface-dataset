# zephyr-m/saltic-coder

## Resumen

Saltic Coder es un ajuste fino (fine-tuning) del modelo Gemma 4 E2B instruct (`unsloth/gemma-4-E2B-it`) especializado en generar codigo en Saltic, un lenguaje de programacion compilado a codigo nativo del procesador. Lo desarrolla el usuario zephyr-m y se publica bajo licencia Apache 2.0 en Hugging Face, con pesos en formato GGUF y un adaptador LoRA adjunto en el repositorio.

El modelo resuelve un problema muy concreto: que un modelo pequeno de unos 2000 millones de parametros activos escriba programas correctos en un lenguaje de nicho sin necesidad de incluir documentacion ni ejemplos en el contexto. El conocimiento del lenguaje esta destilado en los pesos mediante QLoRA (r = 16 en la rama principal, r = 64 en la variante `v0.4-r64-sft`) y entrenamiento con GRPO usando el compilador de Saltic como senal de recompensa.

Es relevante porque demuestra un flujo completo de autoentrenamiento para lenguajes de programacion de nicho: datos sinteticos, ajuste supervisado, aprendizaje por refuerzo con verificacion por compilador y evaluacion automatica con `pass@k`. Todo el proceso se ejecuta en hardware modesto (una GPU T4 gratuita de Kaggle), lo que lo convierte en una referencia practica para quien quiera replicar la metodologia con otros lenguajes o dominios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base Gemma 4 E2B instruct), ajuste fino con LoRA/QLoRA |
| Parametros totales | No disponible (el autor indica "aproximadamente 2000 millones de parametros activos" para la base) |
| Parametros activos | Aproximadamente 2000 millones (base Gemma 4 E2B) |
| Longitud de contexto | No disponible (los ejemplos de ejecucion usan `-c 4096`) |
| Tipos de cuantizacion | BF16 (8,7 GB), Q8_0 (5,0 GB), Q4_K_M (3,4 GB) |
| Idiomas soportados | Ruso (ru) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (inferencia) y adaptador LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gemma-4-E2B-it`, un transformer de aproximadamente 2000 millones de parametros activos. Sobre esa base se aplica un adaptador LoRA entrenado con QLoRA mediante Unsloth. La rama principal `v0.4` usa rango r = 16 (unos 24 millones de parametros de adaptador) y la variante `v0.4-r64-sft` usa r = 64 (unos 96 millones), entrenada con 634 pasos sobre los datos de v0.1 y v0.2 (programas multiplicados por tres).

El entrenamiento combina varias fases. La version v0.1 se entreno sobre aproximadamente 200 000 lineas de codigo Saltic repartidas en 4466 ejemplos de tipo "archivo" y "habilidad". La v0.2 anadio 205 programas canonicos con salida via `io.show` multiplicados por tres, mas 400 ejemplos antiguos, en 127 pasos y 34 minutos. La v0.3 y la v0.4 aplicaron GRPO (mediante TRL) usando el compilador de Saltic como verificador, con 205 tareas y 408 correcciones basadas en errores reales de compilacion; cada ronda de autoentrenamiento duro unas 2,5 horas. El autor senala que la rama de rango 64 solo con ajuste supervisado supero a la de rango 16 con autoentrenamiento en la primera etapa del benchmark.

## Capacidades

- Generacion de codigo en el lenguaje Saltic, con conocimiento del lenguaje integrado en los pesos y sin necesidad de documentacion en el contexto.
- Generacion de texto conversacional en ruso e ingles (hereda la capacidad instruct de la base Gemma 4 E2B).
- Razonamiento de varios pasos para construir programas que usan funciones, bucles, `Box`, `enum`, gestion de errores y `rescue`.
- Salida de programas que compilan y se ejecutan correctamente, evaluable de forma automatica con el compilador y la salida del programa.
- Capacidad de seguir instrucciones de tarea y producir codigo con temperatura 0 recomendada por el autor.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Generacion de programas Saltic en un asistente local: el modelo escribe funciones completas sin cargar documentacion en el contexto, lo que permite usar ventanas cortas y un flujo de autocompletado o chat con temperatura 0.
- Integracion en un pipeline de CI para Saltic: dado un enunciado de tarea, el modelo produce codigo que se compila y ejecuta automaticamente; el compilador actua como verificador y se puede usar `pass@1` como metrica de regresion.
- Autoentrenamiento iterativo con verificacion por compilador: el modelo sirve como generador de candidatos para GRPO o para recolectar errores de compilacion reales y anadir correcciones al dataset.
- Ensenanza y exploracion del lenguaje Saltic: al tener el conocimiento del lenguaje en los pesos, se puede usar como tutor conversacional en ruso o ingles que muestra ejemplos de sintaxis y corrige programas.
- Despliegue en hardware de consumo: con Q4_K_M (3,4 GB) cabe en GPUs de 4 GB de VRAM, lo que permite ejecutar el modelo en portatiles o estaciones modestas mediante `llama-server`.
- Generacion en lote de ejemplos sinteticos: el modelo puede producir programas Saltic para ampliar datasets de entrenamiento de otros modelos o para pruebas del compilador.
- Evaluacion comparativa de versiones: los tags `v0.2`, `v0.3` y `v0.4-r64-sft` permiten reproducir el benchmark de 14 tareas y comparar el efecto de cada ronda de entrenamiento.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor en el `model-index` de la model card (no verificados de forma independiente).

| Version | Resueltas (de 14) | pass@1 | pass@4 | Compila |
|---|---|---|---|---|
| v0.4 | 11 / 14 | 64,3 % | 78,6 % | 82,1 % |
| v0.4-r64-sft | 11 / 14 | 68 % | no disponible | 89 % |
| v0.3 | 11 / 14 | 57 % | no disponible | 86 % |
| v0.2 | 11 / 14 | 50 % | no disponible | 73 % |
| v0.1 | 0 / 14 | 0 % | no disponible | 39 % |
| Base (Gemma 4 E2B) | 0 / 14 | 0 % | no disponible | 0 % |

El benchmark `saltic-bench-r1` (etapa 1) consta de 14 tareas evaluadas con el compilador Saltic y la salida del programa; cada tarea se intenta cuatro veces y se considera resuelta si al menos un intento pasa. La etapa 2 (36 tareas adicionales, sin solapamiento con los datos de entrenamiento) se evaluo solo en v0.4: 18 de 36 resueltas, `pass@1` del 32 % y tasa de compilacion del 78 %. En el conjunto completo de 50 tareas, v0.4 resuelve 29 con `pass@1` del 41 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB con Q4_K_M, 5,0 GB con Q8_0 y 8,7 GB con BF16 (tamanos de archivo indicados por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para Q4_K_M; el autor entreno sobre una T4 gratuita de Kaggle, por lo que una T4, RTX 3060/4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, con Q4_K_M en tarjetas de 4 GB o mas; para Q8_0 se recomienda 6-8 GB y para BF16 10-12 GB.
- Si la VRAM es menor que el tamano del archivo, el autor indica sustituir `-ngl 99` por `-ngl 20` para descargar parte de las capas a CPU.
- Opciones de despliegue: `llama-server` (llama.cpp) con carga directa desde el repo de Hugging Face; tambien es compatible con `llama.cpp` y Ollama al estar en formato GGUF, y expone una API compatible con OpenAI en `http://localhost:8080/v1/chat/completions`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Saltic | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saltic Coder v0.4 | ~2B activos (base Gemma 4 E2B) | no disponible | pass@1 64,3 % en etapa 1 | Apache 2.0 | GGUF + LoRA en HF |
| Saltic Coder v0.4-r64-sft | ~2B activos (base Gemma 4 E2B) | no disponible | pass@1 68 % en etapa 1 | Apache 2.0 | GGUF en HF |
| Gemma 4 E2B instruct (base) | ~2B activos | no disponible | 0 / 14 en etapa 1 | Apache 2.0 | HF |
| Otros modelos de codigo generalistas | no disponible | no disponible | no disponible (no evaluados en Saltic) | no disponible | no disponible |

La comparativa con modelos de codigo generalistas no es posible con los datos proporcionados: el benchmark es especifico de Saltic y solo se han publicado resultados para las versiones de este modelo y su base.

## Limitaciones y advertencias

- El conocimiento de Saltic reside en el adaptador LoRA y es sensible a la cuantizacion: el autor advierte que con Q4_K_M el modelo "confunde" la sintaxis de Saltic, por lo que recomienda Q8_0 o BF16 cuando la precision importa.
- Riesgo de alucinacion de sintaxis: versiones tempranas (v0.1) inventaban sintaxis y usaban `out` en lugar de imprimir con `io.show`; el problema se corrigio parcialmente con datos canonicos, pero sigue habiendo tareas no resueltas (`fizzbuzz`, `lamp-enum`, y en etapa 2: `swapcase`, `snake-case`, `common-prefix`, `pangram`, tareas de parentesis, espiral y arrays como `kadane`, `leaders` y `equilibrium`).
- Rendimiento limitado fuera de la etapa 1: en la etapa 2 el `pass@1` baja al 32 %, lo que indica poca generalizacion a tareas mas complejas.
- Idiomas: solo ruso e ingles; no hay soporte declarado de castellano ni de otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la licencia del modelo base Gemma 4 E2B.
- Caveat de produccion: el autor recomienda temperatura 0 y contexto de 4096 tokens en los ejemplos; no hay datos de latencia ni de estabilidad en cargas concurrentes.
- El recuento de parametros no esta verificado por la plataforma y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zephyr-m/saltic-coder
- Repositorio del lenguaje Saltic: https://github.com/zephyr-m/saltic
- Versiones anteriores (tags): https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.3 y https://huggingface.co/Zephyr-M/saltic-coder/tree/v0.2
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it
- Graficos de entrenamiento: https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.4.png, https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.3.png y https://huggingface.co/Zephyr-M/saltic-coder/resolve/main/charts/saltic-coder-gemma4-e2b-v0.2.png
