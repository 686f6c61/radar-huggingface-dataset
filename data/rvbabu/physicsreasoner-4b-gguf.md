# rvbabu/PhysicsReasoner-4B-GGUF

## Resumen

PhysicsReasoner-4B-GGUF es la version cuantizada a 4 bits (Q4_K_M, con matriz de importancia) de PhysicsReasoner-4B, un modelo de razonamiento fisico de 4.205.751.296 parametros desarrollado por rvbabu. Se trata de un ajuste fino mediante aprendizaje por refuerzo (GRPO) sobre Qwen3.5-4B, entrenado con problemas de fisica de verificacion automatica. El modelo genera una justificacion breve y termina siempre con la respuesta final dentro de `\boxed{}`.

Su proposito es resolver problemas de fisica de nivel de instituto y preparacion universitaria (examenes CBSE de clases 10-12 y competitivos estilo JEE Main), funcionando de forma completamente offline en equipos modestos mediante llama.cpp y las aplicaciones construidas sobre el.

El archivo GGUF ocupa 2,74 GB y rinde a menos de un punto porcentual del modelo en precision completa (bf16, 9,3 GB), por lo que es la opcion practica para portatiles con 8 GB de memoria o mas. Es relevante ahora porque permite ejecutar un modelo especializado en fisica con calidad cercana a la version completa en hardware de consumo, sin conexion a red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-4B, ajustado con GRPO); detalles internos no disponibles |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No es MoE, no aplica |
| Longitud de contexto | 8.192 tokens (configuracion usada en la evaluacion); contexto maximo del modelo base no disponible |
| Tipos de cuantizacion | Q4_K_M con matriz de importancia (imatrix); solo se distribuye esta cuantizacion en este repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B (arquitectura transformer) y se ajusta con aprendizaje por refuerzo mediante GRPO sobre problemas de fisica con comprobacion automatica de respuestas. Segun la model card, no se usaron datos de entrenamiento de capacidad general: el ajuste se limita al razonamiento fisico, y el dataset declarado en los metadatos es TIGER-Lab/WebInstruct-verified. No se indica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

La cuantizacion Q4_K_M se genero con matriz de importancia (imatrix) y comprime los pesos bf16 de 9,3 GB hasta 2,74 GB, con una perdida inferior a 1,5 puntos porcentuales en las evaluaciones de fisica. El modelo se entrena y evalua con "thinking" desactivado; la instruccion recomendada pide razonamiento breve y respuesta final en `\boxed{}` (numero y unidad para respuestas numericas, solo la letra para opcion multiple, la expresion para formulas).

## Capacidades

- Razonamiento fisico guiado: genera una justificacion breve y devuelve la respuesta final en `\boxed{}`, con formato especifico para respuestas numericas con unidades, opciones multiples y expresiones formulaicas.
- Resolucion de problemas de matematicas y ciencias a nivel escolar y competitivo (GSM8K, MATH-500, MMLU-Pro).
- Capacidades de instruccion (IFEval) similares a las del Qwen3.5-4B base.
- Conversacional y compatible con plantillas de chat Jinja; soporta el parametro `enable_thinking` del modelo base (aunque se recomienda desactivado).
- Ejecucion offline con llama.cpp y servidor con API compatible con OpenAI.
- Funcionamiento en ingles.

## Casos de uso

- Preparacion de examenes CBSE de clases 10-12: dado un enunciado de libro o examen, el modelo devuelve el desarrollo breve y la respuesta en `\boxed{}`; consigue un 95,5 % en CBSE Class 12, adecuado para bancos de preguntas y simulacros corregibles automaticamente.
- Practica para JEE Main: con un 96,9 % en JEE Main abril 2026 y 91,8 % en examenes pasados, sirve para entrenadores de problemas competitivos en portatil sin conexion.
- Ejercicios tipo NCERT: con un 96,3 % en ejercicios NCERT, puede generar soluciones paso a paso para libros de texto y cuadernos de ejercicios.
- Correccion automatica de deberes: el formato `\boxed{}` facilita extraer y comparar la respuesta final de forma programatica en un pipeline de evaluacion.
- Ensenanza offline en aulas con conectividad limitada: 3,2 GB de memoria con contexto de 8.192 tokens permite ejecutarlo en portatiles con 8 GB o mas mediante llama.cpp o aplicaciones construidas sobre el.
- Prueba de razonamiento matematico general: con un 94,2 % en MATH-500 y un 76,9 % en MMLU-Pro, es valido para tareas de matematicas escolares y preguntas de opcion multiple a nivel general.
- Integracion como servicio local: el servidor `llama-server` expone una API compatible con OpenAI en `http://127.0.0.1:8080` para integrarlo en tutores o chatbots de fisica.

## Benchmarks y rendimiento

Resultados de fisica en el ajuste previsto (thinking desactivado, temperatura 0,7, top-p 0,8, maximo 2.048 tokens de respuesta, varias respuestas por pregunta):

| Modelo | NCERT (495) | CBSE 12 (222) | Sintetico NCERT (500) | JEE abril 2026 (167) | JEE pasados (800) |
|---|---|---|---|---|---|
| Qwen3.5-4B sin entrenar (bf16) | 88,6 | 89,9 | 93,1 | 87,9 | 85,0 |
| PhysicsReasoner-4B (bf16) | 96,7 | 94,5 | 98,7 | 96,7 | 91,8 |
| PhysicsReasoner-4B Q4_K_M (este repo) | 96,3 | 95,5 | 98,0 | 96,9 | 91,8 |
| PhysicsReasoner-2B Q5_K_M | 90,0 | 93,1 | 95,1 | 81,6 | 82,5 |

Capacidad general (bf16, prompts neutros, thinking desactivado, temperatura 0,7, top-p 0,8):

| Benchmark | Qwen3.5-4B | PhysicsReasoner-4B | Qwen3.5-2B | PhysicsReasoner-2B |
|---|---|---|---|---|
| GSM8K (1.319) | 93,1 | 95,2 (+2,1) | 79,8 | 89,2 (+9,3) |
| MATH-500 | 88,7 | 94,2 (+5,5) | 69,2 | 82,0 (+12,7) |
| MMLU-Pro (muestra de 1.400) | 72,1 | 76,9 (+4,8) | 50,0 | 60,9 (+10,8) |
| IFEval (prompt-level, estricto) | 82,6 | 82,0 (-0,6) | 68,6 | 63,6 (-5,0) |

## Requisitos de hardware

- Memoria para inferencia: aproximadamente 3,2 GB con contexto de 8.192 tokens en llama.cpp (archivo de 2,74 GB mas cache y buffers).
- CPU y portatiles: funciona en portatiles con 8 GB o mas; sobre Apple M5 (16 GB) con Metal rinde unos 900 tokens/s leyendo el prompt y 42 tokens/s escribiendo, con respuestas tipicas de 390-530 tokens en 9-13 segundos.
- GPU empresariales: la version bf16 (PhysicsReasoner-4B, 9,3 GB) esta pensada para vLLM y transformers en servidores con GPU.
- GPU de consumo: no se especifican modelos concretos; la version GGUF puede ejecutarse en GPU mediante offload (`-ngl 99`) en tarjetas con memoria suficiente para 3,2 GB de pesos y cache.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`), aplicaciones basadas en llama.cpp; la version bf16 con vLLM y transformers.
- El hermano PhysicsReasoner-2B-GGUF (Q5_K_M, 1,42 GB) rinde a 82 tokens/s en el mismo equipo, para maquinas mas modestas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision en fisica | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| PhysicsReasoner-4B Q4_K_M (este) | 4,2 B | 8.192 | NCERT 96,3 / JEE abril 2026 96,9 | Apache 2.0 | GGUF, llama.cpp |
| PhysicsReasoner-4B (bf16) | 4,2 B | 8.192 | NCERT 96,7 / JEE abril 2026 96,7 | Apache 2.0 | safetensors, vLLM/transformers |
| PhysicsReasoner-2B Q5_K_M | ~2 B | no disponible | NCERT 90,0 / JEE abril 2026 81,6 | Apache 2.0 | GGUF, llama.cpp |
| Qwen3.5-4B (sin entrenar) | 4,2 B | no disponible | NCERT 88,6 / JEE abril 2026 87,9 | no disponible | bf16 |

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente ingles, por lo que no se debe usar para fisica en castellano sin evaluar antes.
- Especializacion: el ajuste es exclusivamente en fisica y no se usaron datos de capacidad general; IFEval baja ligeramente (-0,6) frente al modelo base.
- Sesgos: al entrenarse con problemas de examenes indios (CBSE y JEE), el comportamiento puede estar sesgado a ese curriculo y a ese formato de respuesta.
- Riesgo de alucinacion: en calculos largos o problemas atipicos puede producir pasos plausibles pero erroneos; el formato `\boxed{}` facilita la comprobacion automatica pero no la garantiza.
- Pensamiento desactivado: se entrena y evalua con "thinking" apagado y una instruccion concreta; otros ajustes o sin la instruccion pueden degradar el rendimiento.
- Presupuesto de tokens: la evaluacion limita a 2.048 tokens de respuesta; respuestas mas largas no se evaluaron.
- Uso comercial: la licencia Apache 2.0 permite uso comercial, pero el modelo Base Qwen3.5-4B tiene su propia licencia, no indicada en la ficha.
- Descargas y likes nulos al publicarse (0/0) y creacion en diciembre de 2026: poca validacion comunitaria y sin pruebas independientes.
- No se indica contexto maximo real del modelo base; 8.192 tokens es solo la configuracion de evaluacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/rvbabu/PhysicsReasoner-4B-GGUF
- Modelo base en precision completa: https://huggingface.co/rvbabu/PhysicsReasoner-4B
- Hermano 2B GGUF: https://huggingface.co/rvbabu/PhysicsReasoner-2B-GGUF
- Hermano 2B bf16: https://huggingface.co/rvbabu/PhysicsReasoner-2B
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset: https://huggingface.co/datasets/TIGER-Lab/WebInstruct-verified
