# ZYR3/PYRAX-2.5-Pro

## Resumen

PYRAX-2.5 Pro es un modelo de generacion de texto de 4.022.468.096 parametros desarrollado por ZYR3, especializado en codigo Python, correccion de errores y razonamiento con modo de pensamiento configurable. Se construye como un fine-tune de Qwen/Qwen3-4B-Thinking-2507 (con PYRAX-2.5 como paso intermedio), por lo que hereda la arquitectura transformer decoder-only de Qwen3 y su licencia Apache 2.0.

Su rasgo diferencial es el control explicitamente seleccionable de la profundidad de razonamiento: el modo `minimal` limita el pensamiento a unos 1.000 tokens (pensamiento) y el modo `medium`, el predeterminado, a unos 4.000 tokens. Segun las pruebas del autor, el modo `medium` alcanza un 86,0 % en HumanEvalFix Python y un 79,3 % en Java, frente al 62,2 % y 61,6 % respectivamente de PYRAX-2.5, y se situa a la par de Qwen3-4B-Thinking-2507 en HumanEvalFix Python con el arnes oficial de BigCode (82,9 % frente a 84,4 %).

Es relevante para desarrolladores que necesitan un modelo pequeno, desplegable en hardware consumer, con soporte de tool calling y modo de razonamiento ajustable por coste y latencia. El modelo es muy reciente (creado el 2027-01-01) y no tiene descargas ni likes registrados en el Hub en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo publica safetensors en precision completa; cuantizaciones GGUF/BnB no indicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamano del repo: 8,1 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen/Qwen3-4B-Thinking-2507, un transformer decoder-only de 4.022.468.096 parametros con la cabecera de chat template de Qwen3. ZYR3 parte tambien de su propia version anterior, PYRAX-2.5, que actua como base intermedia. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o refuerzo por verificacion.

La innovacion tecnica principal es la doble profundidad de pensamiento: el chat template admite el parametro `reasoning="minimal"` o `reasoning="medium"`, y tambien la instruccion `Reasoning: minimal` al final del system prompt. El prompt abre la etiqueta think y la respuesta contiene el razonamiento seguido de la etiqueta de cierre think, tras la cual aparece la respuesta. Las respuestas anteriores se excluyen automaticamente del historial de chat. Segun el autor, el limite de pensamiento se fija en 1.024 tokens para `minimal` y 4.096 para `medium` en las evaluaciones, con una muestra a temperatura 0,6 para `medium` y decodificacion greedy para `minimal` y para PYRAX-2.5.

## Capacidades

- Generacion de texto y conversacion multi-turno con plantilla de chat de Qwen3.
- Generacion y completado de codigo, con enfasis en Python.
- Correccion de errores (bug fixing) en Python y Java, incluyendo proyectos multi-fichero en el banco de pruebas interno del autor.
- Razonamiento matematico: GSM8K y MATH-500.
- Seguimiento de instrucciones estrictas (IFEval, IFBench).
- Modo de pensamiento configurable en dos niveles (`minimal` y `medium`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (la model card no lo declara explicitamente, aunque los tags incluyen `text-generation-inference` y `endpoints_compatible`).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; el codigo evaluado incluye Java ademas de Python.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Correccion automatica de errores en Python en pipelines de CI: el modelo puede recibir un fichero o diff con un bug y devolver un parche corregido; su 86,0 % en HumanEvalFix Python en modo `medium` lo hace adecuado para pre-commit o revisiones automatizadas en pull requests.
- Migracion y reparacion de codigo Java: el 79,3 % en HumanEvalFix Java permite usarlo en tareas de mantenimiento de bases de codigo heredadas donde los errores son sintacticos o semanticos acotados.
- Asistente de programacion en IDE: el modo `minimal` (hasta 1.000 tokens de pensamiento) reduce la latencia en autocompletado y ediciones rapidas, mientras que `medium` se reserva para preguntas complejas.
- Generacion de funciones a partir de especificaciones: con un 90,2 % en HumanEval+ y un 76,5 % en MBPP+, es utilizable en tareas de sintesis de codigo dentro de herramientas de desarrollo.
- Resolucion de problemas matematicos en aplicaciones educativas o de analisis: con un 96,2 % en GSM8K y un 86,0 % en MATH-500 en modo `medium`, puede servir como tutor o comprobador de ejercicios.
- Validacion de instrucciones en agentes de bajo coste: su 87,6 % en IFEval estricto permite usarlo como modelo de control de formato y reglas en pipelines donde el cumplimiento de instrucciones es critico.
- Analisis de proyectos pequenos de Python con varios ficheros: el banco de pruebas interno de 36 errores plantados en proyectos pequenos muestra un 75,0 % en modo `medium`, util para revisiones acotadas de repositorios pequenos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (porcentajes). Las cifras son ejecuciones propias del autor, no resultados oficiales de leaderboard.

| Area | Benchmark | Pro, medium | Pro, minimal | PYRAX-2.5 |
|---|---|---|---|---|
| Correccion de errores | HumanEvalFix Python (164) | 86,0 | 68,3 | 62,2 |
| Correccion de errores | HumanEvalFix Java (164) | 79,3 | 63,4 | 61,6 |
| Correccion de errores | Multi-file sandbox (36, interno) | 75,0 | 61,1 | 58,3 |
| Codigo | LiveCodeBench v6 (175) | 37,4 | 33,7 | 30,9 |
| Codigo | HumanEval+ (164) | 90,2 | 86,0 | 82,9 |
| Codigo | MBPP+ (378) | 76,5 | 72,5 | 68,0 |
| Codigo | BigCodeBench-Hard (148) | 19,6 | 12,2 | 20,3 |
| Instrucciones | IFEval (541), estricto | 87,6 | 87,4 | 78,2 |
| Instrucciones | IFBench (300), estricto | 42,0 | 36,3 | 30,7 |
| Matematicas | GSM8K (primeros 400) | 96,2 | 94,0 | 94,8 |
| Matematicas | MATH-500 (primeros 250) | 86,0 | 81,2 | 82,4 |

Comparacion con el modelo base en HumanEvalFix Python usando el arnes oficial de BigCode:

| Modelo | HumanEvalFix Python (164), codigo oficial | Rango del 95 % |
|---|---|---|
| Qwen3-4B-Thinking-2507 | 84,4 | 79,5 a 89,0 |
| PYRAX-2.5 Pro, medium | 82,9 | 77,6 a 87,8 |

El autor indica que la diferencia de 1,4 puntos esta dentro del margen de azar. La evaluacion oficial uso temperatura 0,2 y tres respuestas por bug en lugar de las 20 habituales, con pensamiento de hasta 4.096 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 4.022.468.096 parametros en safetensors, una carga en bfloat16/fp16 ronda los 8 GB de pesos, aunque el dato exacto no aparece en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, encaja en GPUs consumer de gama alta (por ejemplo RTX 4090) y en A100/H100 para despliegues en produccion.
- Encaje en GPU consumer: previsiblemente si en RTX 4090 y GPUs con 8 GB o mas en precision nativa; no confirmado por el autor.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM (el autor indica `chat_template_kwargs={"reasoning": "minimal"}`), text-generation-inference y endpoints compatibles segun los tags del Hub. llama.cpp, Ollama y TGI no se mencionan explicitamente.
- Latencia y throughput estimados: no disponibles. El modo `minimal` con decodificacion greedy y pensamiento de 1.024 tokens reduce el coste frente a `medium` (muestreo a temperatura 0,6 y pensamiento de 4.096 tokens), pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PYRAX-2.5 Pro | 4.022.468.096 | no disponible | 86,0 % HumanEvalFix Python; 90,2 % HumanEval+; 96,2 % GSM8K | Apache 2.0 | Hugging Face (0 descargas) |
| PYRAX-2.5 | no disponible | no disponible | 62,2 % HumanEvalFix Python; 82,9 % HumanEval+; 94,8 % GSM8K | no disponible | Hugging Face |
| Qwen3-4B-Thinking-2507 | ~4B (familia Qwen3-4B) | no disponible | 84,4 % HumanEvalFix Python con arnes oficial; 82,9 % HumanEval+ (no publicado en la ficha para el resto de benchmarks) | no disponible en la informacion | Hugging Face (Qwen) |

La comparacion con Qwen3-4B-Thinking-2507 solo se ha realizado en HumanEvalFix Python con el arnes oficial; el autor indica que no los ha comparado en el resto de benchmarks.

## Limitaciones y advertencias

- Los benchmarks publicados son ejecuciones propias del autor, no numeros oficiales de leaderboard; los resultados de BigCodeBench-Hard usan un entorno donde las respuestas de referencia pasan en 132 de 148 tareas.
- El banco de pruebas multi-file sandbox es interno (36 errores plantados) y el modelo practico el mismo formato de respuesta en proyectos generados, por lo que debe tratarse solo como senal interna; no es SWE-bench.
- La ventana de contexto no se especifica en la informacion disponible; no asumir contextos largos sin verificarlo.
- El modelo solo declara ingles como idioma; el rendimiento en otros idiomas no esta evaluado.
- En HumanEvalFix Python con arnes oficial, la diferencia con Qwen3-4B-Thinking-2507 (1,4 puntos) esta dentro del azar.
- En BigCodeBench-Hard, el modo `minimal` empeora claramente (12,2 % frente a 20,3 % de PYRAX-2.5), por lo que no es adecuado para tareas que requieran muchas librerias externas.
- El autor advierte que el nivel de razonamiento es una guia y que una pregunta dificil puede superar el limite de pensamiento; se recomienda truncar manualmente la etiqueta think a 1.024 o 4.096 tokens segun el modo.
- Riesgo de alucinacion en codigo y matematicas: no se han publicado evaluaciones de fiabilidad en produccion ni tasas de alucinacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin descargas ni validacion de terceros; conviene auditar sus evaluaciones antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ZYR3/PYRAX-2.5-Pro
- Modelo base intermedio: https://huggingface.co/ZYR3/PYRAX-2.5
- Modelo base original: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
