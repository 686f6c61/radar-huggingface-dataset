# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e

## Resumen

Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e es una copia cuantizada en formato MLX del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por `nexus-syntegra` bajo el metodo de cuantizacion propietario DoomQuant. El modelo esta disenado para ejecutarse en Macs con chips Apple Silicon (M1 o superior) mediante la libreria `mlx-lm`, y ocupa 17,40 GB frente a los 59,55 GB del modelo original, una reduccion del 71 %. El autor estima que conserva aproximadamente el 99 % de la puntuacion del original en pruebas cotidianas (matematicas, codigo, seguimiento de instrucciones, uso de herramientas y conocimiento general), con un margen mas probable entre el 97 % y el 100 %.

El modelo base esta orientado a chat, llamada a herramientas y razonamiento previo a la respuesta ("think before it answers"), con una ventana de contexto de 1.048.576 tokens. Esta variante `oQ4e` mantiene conversacion y tool calling pero, segun la tabla de la model card, no incluye lectura de imagenes (a diferencia del original, que si la soporta). La cuantizacion promedio es de 5,00 bits por parametro, con un 96,6 % de coincidencia en la prediccion del siguiente token respecto al original (metrica "same next word") y un valor de deriva de 12,8.

La relevancia actual radica en que permite ejecutar un modelo de 30.000 millones de parametros en hardware de consumo Apple con una perdida de calidad estimada muy baja, e integrado directamente en `mlx-lm` sin pasos adicionales de conversion. La model card advierte de que la cifra del 99 % es una estimacion basada en un metodo predictivo validado sobre 142 copias cuantizadas de 10 modelos, y que las puntuaciones medidas aun no se han publicado para este archivo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de tipo transformer, segun tag `muse_glimmer`; no se detalla) |
| Parametros totales | 30B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Cuantizacion MLX de 5 bits (5,00 bits por parametro de promedio); metodo DoomQuant, variante `oQ4e`; el autor publica tambien `oQ3.5e`, `oQ5e` y `oQ6e` en repos separados |
| Idiomas soportados | Ingles (probado en ingles; el modelo base no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX); tamano del repo 17,4 GB; libreria `mlx` |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base `meta-models/Muse-Glimmer-1.5-30B` (tipo de atencion, capas, cabezas, composicion del dataset o fases de RLHF/DPO). Lo unico confirmado es que el modelo esta pensado para chat, llamada a funciones y modo de razonamiento previo a la respuesta, y que el original soporta ademas lectura de imagenes, capacidad que esta copia cuantizada no conserva segun la tabla comparativa de la model card.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion DoomQuant, que segun el autor prioriza calidad, despues velocidad y por ultimo tamano, y trabaja cada version para el modelo y el runtime concretos. El autor reporta que el archivo se cargo y probo sobre 266.799 tokens de texto no visto durante la cuantizacion, con una deriva de 12,8 respecto al original y una tasa de coincidencia del 96,6 % en la eleccion del siguiente token. El modelo se carga directamente en `mlx-lm` sin pasos de conversion adicionales.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones.
- Razonamiento previo a la respuesta: la model card indica que el modelo esta hecho para "pensar antes de responder".
- Llamada a herramientas y funciones (tool calling y function calling), segun los tags del repositorio.
- Razonamiento matematico y generacion de codigo, segun las categorias de pruebas cotidianas que menciona el autor (matematicas, codigo, seguir instrucciones, usar herramientas, conocimiento general).
- Contexto muy largo: 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Multilingue: no disponible; solo se ha probado en ingles.
- Vision: no incluida en esta variante segun la tabla de la model card (el modelo base si lee imagenes).
- Audio: no disponible.
- Integracion nativa con `mlx-lm` y aplicaciones construidas sobre esa libreria.

## Casos de uso

- Asistente local en Mac para desarrolladores: el modelo se ejecuta en Apple Silicon con `mlx-lm` y 17,4 GB de pesos, lo que permite tener un asistente de chat y codigo en local sin depender de la nube.
- Analisis de documentos largos: con 1.048.576 tokens de contexto, puede ingerir repositorios completos, contratos extensos o transcripciones largas en una sola ventana y responder preguntas sobre ellos.
- Agentes con herramientas: el soporte de tool calling y function calling permite construir agentes que consulten APIs, ejecuten calculos o controlen flujos multi-paso en un entorno local.
- Razonamiento multi-paso: el modo de "pensar antes de responder" es adecuado para tareas de planificacion, resolucion de problemas matematicos y descomposicion de tareas complejas.
- Prototipado de aplicaciones de IA en macOS: al estar en formato MLX estandar, se integra en apps nativas de Apple sin capas de conversion ni dependencias extra.
- Pipelines de codigo locales: generacion y revision de codigo en estaciones de trabajo Apple sin enviar datos de codigo a servicios externos, con la calidad estimada en torno al 99 % del modelo original de 30B.
- Evaluacion comparativa de cuantizaciones: el autor publica cuatro variantes (`oQ3.5e`, `oQ4e`, `oQ5e`, `oQ6e`) para estudiar el equilibrio entre tamano y calidad en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que la estimacion de conservacion del 99 % de la puntuacion original (entre el 97 % y el 100 %) es una prediccion basada en un metodo validado sobre 142 copias cuantizadas de 10 modelos, y que las puntuaciones medidas aun no se han ejecutado sobre este archivo.

| Metrica reportada por el autor | oQ4e | Original |
|---|---|---|
| Coincidencia en siguiente token (de 100) | 96,6 | 100 |
| Deriva | 12,8 | 0 |
| Bits por parametro (promedio) | 5,00 | 16 |
| Contexto (tokens) | 1.048.576 | 1.048.576 |
| Tamano de descarga | 17,40 GB | 59,55 GB |
| Conservacion estimada de puntuacion | ~99 % (97 % - 100 %) | 100 % |

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 17,4 GB solo para los pesos en formato MLX; la memoria total necesaria sera mayor por la cache KV y el runtime (el dato exacto no esta disponible).
- GPU recomendadas: exclusivamente Apple Silicon (M1 o superior) segun la model card; no se indica soporte para GPUs NVIDIA o AMD.
- En GPU de consumo: no disponible para tarjetas grafica discretas; el modelo esta pensado para chips Apple con memoria unificada, donde encaja en configuraciones de 32 GB o mas.
- Opciones de despliegue: `mlx-lm` y aplicaciones construidas sobre esa libreria; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Bits/parametro | Tamano | Contexto | Conservacion estimada | Licencia | Plataforma |
|---|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e (este) | 30B | 5,00 | 17,40 GB | 1.048.576 | ~99 % del original | Apache 2.0 | Apple Silicon, mlx-lm |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ3.5e | 30B | No disponible | No disponible | 1.048.576 | ~99 % (96 % - 100 %) | Apache 2.0 | Apple Silicon |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ5e | 30B | No disponible | No disponible | 1.048.576 | ~99 % (97 % - 100 %) | Apache 2.0 | Apple Silicon |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e | 30B | No disponible | No disponible | 1.048.576 | ~99 % (97 % - 100 %) | Apache 2.0 | Apple Silicon |
| Muse-Glimmer-1.5-30B (original) | 30B | 16 | 59,55 GB | 1.048.576 | 100 % (referencia) | Apache 2.0 | No especificado |
| Sliedes/Qwen3.5-4B-GGUF | 4B | No disponible | No disponible | No disponible | No disponible | No disponible | GGUF |

No se dispone de datos de benchmarks medidos para comparar con modelos similares de otros fabricantes.

## Limitaciones y advertencias

- La conservacion de calidad del ~99 % es una estimacion del autor, no una medicion ejecutada sobre este archivo; el rango declarado es 97 % - 100 % y puede variar por tipo de tarea.
- La estimacion es un promedio sobre muchas pruebas; una tarea concreta puede rendir mejor o peor que esa cifra.
- Solo esta probado en ingles; el comportamiento en castellano u otros idiomas no esta validado.
- No incluye capacidad de vision, a diferencia del modelo base, por lo que no sirve para tareas con imagenes.
- Se ejecuta exclusivamente en Apple Silicon con `mlx-lm`; no es directamente portable a entornos CUDA sin conversion adicional.
- La licencia Apache 2.0 es permisiva, pero debe verificarse el cumplimiento de las condiciones del modelo base original.
- La cuantizacion de 5 bits introduce deriva (12,8) en la eleccion de tokens; para tareas de maxima precision conviene evaluar las variantes `oQ5e` o `oQ6e`.
- El recuento de parametros no esta verificado oficialmente y la arquitectura interna no se detalla en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos generativos; no hay datos especificos de evaluacion de alucinacion para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ3.5e
- Variante oQ5e: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ5e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper de referencia: https://arxiv.org/abs/2605.12327
- Paper de referencia: https://arxiv.org/abs/2606.19558
- Repositorio de evaluacion de cuantizacion: https://github.com/JAYANSHUBADLANI/llm-quantization-tradeoffs
- Comparativa GGUF de referencia: https://huggingface.co/sliedes/Qwen3.5-4B-GGUF
