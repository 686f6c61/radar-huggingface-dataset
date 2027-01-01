# rvbabu/PhysicsReasoner-2B-GGUF

## Resumen

PhysicsReasoner-2B-GGUF es la version cuantizada en formato GGUF del modelo PhysicsReasoner-2B, desarrollado por el usuario rvbabu y afinado a partir de Qwen3.5-2B mediante aprendizaje por refuerzo (GRPO) sobre problemas de fisica con verificacion automatica y destilacion desde un modelo mayor. Su proposito es resolver problemas de fisica del curriculo indio (clases 10 a 12, examenes CBSE y similares) y de tipo competitivo JEE Main, devolviendo un razonamiento breve y la respuesta final dentro de `\boxed{}`.

El modelo tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones) y se distribuye en un unico archivo Q5_K_M con matriz de importancia (imatrix) de 1,42 GB, pensado para ejecutarse sin conexion en portatiles y dispositivos pequenos mediante llama.cpp y las aplicaciones construidas sobre el. Su relevancia actual radica en que combina razonamiento de dominio con un huella de memoria de unos 1,6 GB en contexto de 8.192 tokens, lo que permite inferencia local a 82 tokens/s en un Apple M5.

La evaluacion del autor muestra mejoras sustanciales frente al modelo base sin entrenar en conjuntos de fisica (por ejemplo, 90,0 % en ejercicios NCERT frente a 71,4 %) y tambien en razonamiento general (MATH-500 pasa de 69,2 a 82,0), a costa de una caida de 5 puntos en IFEval. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (heredada de Qwen3.5-2B); detalles internos no disponibles |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8.192 tokens (configuracion usada en evaluacion y ejemplos) |
| Tipos de cuantizacion | Q5_K_M con importance matrix (unico archivo publicado en este repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo completo en bf16 en `rvbabu/PhysicsReasoner-2B`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-2B, un transformer decoder de aproximadamente 1,88 mil millones de parametros con soporte de modo de razonamiento (thinking) desactivable mediante parametros de plantilla de chat. Sobre esa base, el autor aplico un proceso de ajuste en dos componentes declarados en la model card: aprendizaje por refuerzo con GRPO sobre problemas de fisica con comprobacion automatica y destilacion desde un modelo de mayor tamano. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del conjunto de RL ni si se emplearon tecnicas adicionales como DPO o RLHF clasico.

El conjunto de datos referenciado en las etiquetas es `TIGER-Lab/WebInstruct-verified`. El modelo se entreno y evaluo con el modo thinking desactivado y con una instruccion fija que pide razonamiento breve y respuesta final en `\boxed{}` (numero y unidad para resultados numericos, letra de opcion para preguntas tipo test, expresion para formulas). La cuantizacion Q5_K_M emplea una matriz de importancia (imatrix) generada durante el proceso de cuantizacion, lo que el autor indica que mantiene la precision del modelo completo dentro de 1,5 puntos.

## Capacidades

- Generacion de texto y razonamiento paso a paso breve orientado a problemas de fisica de nivel escolar y preuniversitario (clases 10 a 12, CBSE y JEE Main).
- Resolucion de problemas numericos con unidades y formato de respuesta consistente en `\boxed{}`.
- Respuesta a preguntas de opcion multiple devolviendo la letra de la opcion.
- Razonamiento matematico general (MATH-500: 82,0 %; GSM8K: 89,2 % en el modelo completo).
- Capacidades de seguimiento de instrucciones basicas, aunque con caida respecto al modelo base (IFEval: 63,6 frente a 68,6).
- Modo de razonamiento (thinking) controlable mediante `enable_thinking` en la plantilla de chat; el modelo esta entrenado y evaluado con thinking desactivado.
- Conversacion multi-turno mediante plantilla de chat compatible con llama.cpp (`--jinja`).
- Soporte de API compatible con OpenAI a traves de `llama-server`.
- No se declaran capacidades de tool calling, function calling, agentes, vision, audio ni multimodalidad en la informacion disponible.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Resolucion de problemas de fisica para estudiantes de clases 10 a 12 (CBSE y similares): el modelo recibe el enunciado con la instruccion de formato y devuelve razonamiento breve y respuesta en `\boxed{}`, con una precision declarada del 93,1 % en el conjunto CBSE Class 12.
- Preparacion de examenes JEE Main: con 81,6 % de acierto en el conjunto JEE Main April 2026, es adecuado para practicar ejercicios de opcion multiple y obtener la respuesta en formato de letra de opcion.
- Ejercicios de libros de texto NCERT: util para generar soluciones guiadas a ejercicios de fisica con 90,0 % de acierto en el conjunto NCERT de 495 preguntas.
- Tutorias sin conexion en portatiles o dispositivos pequenos: al ocupar 1,42 GB en disco y unos 1,6 GB en memoria con contexto de 8.192 tokens, se puede desplegar en un portatil con 8 GB de RAM y ejecutar con llama.cpp sin conexion a internet.
- Servidor local de preguntas y respuestas con API compatible con OpenAI: `llama-server --jinja -c 8192 -ngl 99` expone un endpoint HTTP y una interfaz web en localhost, adecuado para integrarlo en prototipos o herramientas de estudio propias.
- Generacion de bancos de ejercicios revisados: el modelo puede usarse para proponer soluciones y comprobar respuestas en formato `\boxed{}`, aprovechando su consistencia de formato para postprocesado automatico.
- Evaluacion comparativa de cuantizaciones: al existir tambien la version bf16 en `rvbabu/PhysicsReasoner-2B`, este GGUF permite medir el impacto de Q5_K_M en precision y velocidad (82 tokens/s en Apple M5).

## Benchmarks y rendimiento

Resultados de precision (% de respuestas correctas) con thinking desactivado, temperatura 0,7, top-p 0,8, maximo 2.048 tokens de respuesta y varias respuestas por pregunta:

| Modelo | NCERT (495) | CBSE Class 12 (222) | Synthetic NCERT-style (500) | JEE Main April 2026 (167) | JEE Main past papers (800) |
|---|---|---|---|---|---|
| Qwen3.5-2B sin entrenar (bf16) | 71,4 | 74,4 | 74,6 | 57,9 | 59,8 |
| PhysicsReasoner-2B (bf16) | 89,2 | 92,7 | 95,2 | 83,1 | 82,8 |
| PhysicsReasoner-2B Q5_K_M (este archivo) | 90,0 | 93,1 | 95,1 | 81,6 | 82,5 |
| PhysicsReasoner-4B Q4_K_M (hermano mayor) | 96,3 | 95,5 | 98,0 | 96,9 | 91,8 |

Capacidad general (modelo en bf16, prompts neutros, thinking desactivado, temperatura 0,7, top-p 0,8):

| Benchmark | Qwen3.5-2B sin entrenar | PhysicsReasoner-2B |
|---|---|---|
| GSM8K (1.319) | 79,8 | 89,2 (+9,3) |
| MATH-500 | 69,2 | 82,0 (+12,7) |
| MMLU-Pro (muestra de 1.400) | 50,0 | 60,9 (+10,8) |
| IFEval (nivel de prompt, estricto) | 68,6 | 63,6 (−5,0) |

El autor senala que las ganancias en GSM8K, MATH-500 y MMLU-Pro son estadisticamente significativas (intervalos bootstrap del 95 % emparejados) y que parte de la mejora en MATH-500 se explica porque el modelo base sin entrenar agota los tokens con mas frecuencia. No se han publicado resultados de benchmarks adicionales (HumanEval, por ejemplo) en la informacion disponible.

Rendimiento declarado en un Apple M5 con 16 GB usando llama.cpp y Metal: aproximadamente 2.200 tokens/s de lectura de prompt y 82 tokens/s de generacion; una respuesta tipica de unos 500 tokens tarda entre 6 y 8 segundos.

## Requisitos de hardware

- VRAM/RAM estimada en inferencia: unos 1,6 GB de memoria con el archivo Q5_K_M de 1,42 GB y contexto de 8.192 tokens (incluye cache y buffers de llama.cpp).
- GPU recomendadas: no se especifican GPU concretas; el autor reporta velocidades en Apple M5 (16 GB) con Metal.
- Cabe en GPU de consumo: si, al ocupar unos 1,6 GB es viable en tarjetas consumer con 4 GB o mas de VRAM, aunque no se publican mediciones especificas por GPU.
- Opciones de despliegue: llama.cpp (`llama-server` con API compatible con OpenAI y `llama-cli`), y aplicaciones construidas sobre llama.cpp. El formato GGUF no es directamente compatible con vLLM; para vLLM y transformers se recomienda la version bf16 `rvbabu/PhysicsReasoner-2B` (4,5 GB).
- Latencia y throughput: 82 tokens/s de generacion y ~2.200 tokens/s de prefill en Apple M5 con 16 GB; 6-8 segundos para una respuesta de unos 500 tokens. No hay mediciones publicadas para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NCERT / CBSE Class 12 | JEE Main Abril 2026 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PhysicsReasoner-2B-GGUF Q5_K_M | ~1,88 B | 8.192 | 90,0 / 93,1 | 81,6 | Apache 2.0 | GGUF en este repo; bf16 en repo hermano |
| PhysicsReasoner-4B-GGUF Q4_K_M | 4 B | No disponible (evaluado con 8.192) | 96,3 / 95,5 | 96,9 | Apache 2.0 | GGUF (2,74 GB) |
| Qwen3.5-2B | ~2 B | No disponible en la informacion proporcionada | 71,4 / 74,4 | 57,9 | No disponible en la informacion proporcionada | Modelo base enlazado por el autor |

El hermano mayor PhysicsReasoner-4B es claramente superior en JEE Main (96,9 frente a 81,6) a cambio del doble de memoria y menor velocidad (42 tokens/s frente a 82 en el mismo portatil). Frente al Qwen3.5-2B sin entrenar, el ajuste aporta entre 15 y 19 puntos en conjuntos de fisica. No se dispone de comparaciones con otros modelos de razonamiento fisico de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado para problemas de fisica y evaluado con una instruccion de formato concreta; en otros usos su comportamiento puede degradarse.
- Caida de 5 puntos en IFEval respecto al modelo base (63,6 frente a 68,6): no es un asistente generalista fiable para seguimiento estricto de instrucciones.
- Unico idioma declarado: ingles. No hay soporte verificado de espanol ni de otros idiomas.
- Modo thinking desactivado en entrenamiento y evaluacion; activarlo puede cambiar el formato de salida y el rendimiento, y no esta documentado.
- Riesgo de alucinacion inherente en la generacion de texto y en las respuestas a problemas fisicos; no se reportan tasas de alucinacion.
- La precision es notablemente inferior en JEE Main Abril 2026 (81,6 %) que en los conjuntos de libro de texto; para nivel competitivo el autor recomienda la version 4B.
- Sesgos conocidos no documentados en la informacion disponible; el curriculo objetivo es el indio (CBSE, JEE), por lo que puede no cubrir convenciones ni temarios de otros sistemas educativos.
- Compatibilidad limitada de formatos: solo Q5_K_M en este repo; no hay variantes Q4, Q8 ni f16 publicadas en el mismo.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B, que no se detalla en la informacion proporcionada.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/rvbabu/PhysicsReasoner-2B-GGUF
- Modelo en precision completa: https://huggingface.co/rvbabu/PhysicsReasoner-2B
- Hermano mayor en GGUF: https://huggingface.co/rvbabu/PhysicsReasoner-4B-GGUF
- Hermano mayor en precision completa: https://huggingface.co/rvbabu/PhysicsReasoner-4B
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento referenciado: https://huggingface.co/datasets/TIGER-Lab/WebInstruct-verified
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
