# nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ5e

## Resumen
Muse Glimmer 1.5 30B DoomQuant MLX oQ5e es una cuantizacion del modelo base `meta-models/Muse-Glimmer-1.5-30B`, realizada por `nexus-syntegra` mediante el metodo propietario DoomQuant y empaquetada en formato MLX para Apple Silicon. El modelo original es un modelo de lenguaje de 30.000 millones de parametros orientado a generacion de texto, razonamiento, conversacion y uso de herramientas (tool calling y function calling), con una ventana de contexto de 1.048.576 tokens.

La version `oQ5e` reduce el tamano del repositorio a 20,0 GB frente a los 59,55 GB del original (un 66 % menos), con un promedio de 5,75 bits por parametro. Segun la model card, coincide con la eleccion del siguiente token del modelo original en el 97,8 % de los casos y se espera que conserve en torno al 99 % de la puntuacion del original en pruebas cotidianas (matematicas, codigo, seguimiento de instrucciones, uso de herramientas y conocimiento general), con un intervalo estimado del 97 % al 100 %.

Su relevancia radica en que permite ejecutar un modelo de 30B con contexto de un millon de tokens en un Mac con chip Apple M1 o superior mediante `mlx-lm`, sin instalar componentes adicionales. La licencia es Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 30B (segun el nombre y el modelo base; recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | DoomQuant oQ5e, 6 bits, promedio de 5,75 bits por parametro |
| Idiomas soportados | ingles (probado en ingles; el autor del modelo base no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria mlx / mlx-lm) |

Datos adicionales del repositorio: tamano de 20,0 GB, pipeline `text-generation`, creado el 2027-01-01, 0 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base (tipo de transformer, atencion, capas, datos de entrenamiento, numero de tokens vistos, composicion del dataset ni si hubo RLHF o DPO). Tampoco se indica si el modelo es denso o de mezcla de expertos. Lo unico conocido es que el modelo base se distribuye como `meta-models/Muse-Glimmer-1.5-30B` y que la version original es capaz de chatear, leer imagenes, usar herramientas y razonar antes de responder, mientras que esta version cuantizada se etiqueta para chat, uso de herramientas y razonamiento (las etiquetas no mencionan vision).

El proceso de cuantizacion es el aporte tecnico de esta ficha. DoomQuant ajusta cada version al modelo concreto y al runtime que la ejecuta, optimizando primero la calidad, despues la velocidad y por ultimo el tamano. Los pesos resultantes son MLX estandar y `mlx-lm` los carga directamente. La validacion declarada se realizo sobre 266.799 tokens de texto ajenos al proceso de cuantizacion, midiendo la coincidencia del siguiente token (97,8 de cada 100) y una metrica propia de deriva de 5,15 (0 seria copia perfecta). La estimacion de rendimiento se apoya en datos publicados de 142 copias cuantizadas de 10 modelos de entre 1,9B y 35B parametros, con un error medio de 1,2 % de la puntuacion del original en validacion cruzada.

## Capacidades
- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento previo a la respuesta (modo de pensamiento, segun la model card; no se detalla el formato de etiquetas).
- Uso de herramientas y llamadas a funciones (tool calling y function calling), segun las etiquetas de la tarjeta.
- Capacidad de seguimiento de instrucciones, matematicas y codigo, inferida de la descripcion de las pruebas de evaluacion previstas.
- Contexto muy largo: hasta 1.048.576 tokens.
- Vision: la version original lee imagenes, pero esta cuantizacion no anuncia capacidad de vision en sus etiquetas ni en la tabla de especificaciones.
- Multilingue: solo ingles declarado y probado.

## Casos de uso
- Atencion al cliente automatizada en ingles: con 1.048.576 tokens de contexto, el modelo puede mantener historiales largos de conversacion multirritmo y documentacion de producto en la misma ventana sin recuperacion externa, lo que simplifica el diseno del sistema.
- Agentes con herramientas en local: las etiquetas declaran tool calling y function calling, de modo que encaja en orquestadores que necesitan elegir funciones, encadenar llamadas y razonar en varios pasos sobre un Mac de uso personal o de desarrollo.
- Asistente de programacion en estacion de trabajo Apple: la coincidencia del 97,8 % con el original en la prediccion del siguiente token sugiere que la generacion de codigo y las explicaciones mantienen calidad cercana al modelo completo, con un consumo de memoria muy inferior.
- Analisis de documentos extensos: informes, expedientes o transcripciones de cientos de miles de tokens caben en la ventana de contexto, permitiendo resumen, preguntas y extraccion estructurada sin troceado.
- Prototipado de aplicaciones de IA en local sin GPU: permite desarrollar y depurar flujos de chat y herramientas con `mlx-lm` en un portatil Apple antes de mover la carga a servidores.
- Evaluacion comparativa de cuantizaciones: investigadores interesados en el metodo DoomQuant pueden reproducir el analisis de deriva y coincidencia de siguiente token frente a las versiones `oQ3.5e`, `oQ4e` y `oQ6e` y frente al modelo original.
- Procesamiento por lotes de texto en ingles en un equipo de escritorio: el formato MLX y `mlx-lm` permiten scripts de generacion masiva sin dependencias de CUDA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye medidas de MMLU, HumanEval, GSM8K ni similares, ni para el modelo original ni para la cuantizacion. Solo se ofrece una estimacion propia:

| Metrica | Valor oQ5e | Valor original |
|---|---|---|
| Tamano de descarga | 20,01 GB | 59,55 GB |
| Coincidencia de siguiente token (de 100) | 97,8 | 100 |
| Deriva (metrica DoomQuant, menor mejor) | 5,15 | 0 |
| Bits promedio por parametro | 5,75 | 16 |
| Contexto (tokens) | 1.048.576 | 1.048.576 |
| Puntuacion esperada como porcentaje del original | ~99 % (intervalo 97-100 %) | 100 % |

La puntuacion esperada es una estimacion no medida en este archivo; el autor indica que la sustituira por medidas reales cuando las obtenga.

## Requisitos de hardware
- Ejecucion en Mac con chip Apple Silicon (M1 o superior) mediante `mlx-lm`; la model card no fija un minimo de memoria unificada. Con un archivo de 20,0 GB, un equipo con 32 GB de memoria unificada es el punto de partida razonable y 64 GB ofrece margen para el contexto largo, aunque este calculo no figura en la informacion proporcionada.
- GPU compatibles: no disponible. El formato MLX esta pensado para Apple Silicon; no se indican opciones para CUDA ni ROCm.
- vLLM, TGI y llama.cpp: no disponibles para este archivo (formato MLX). llama.cpp requiere GGUF, formato que no se ofrece en este repositorio.
- Las etiquetas mencionan cinco formatos de Muse Glimmer 1.5 30B DoomQuant en total (PC, Mac y servidor), pero solo se publican los enlaces de las variantes MLX `oQ3.5e`, `oQ4e` y `oQ6e`.
- Latencia y rendimiento (tokens por segundo): no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ5e | 30B (sin verificar) | 1.048.576 | MLX, ~5,75 bits/param, 20,01 GB | Apache 2.0 | Disponible |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ3.5e | 30B (sin verificar) | 1.048.576 | MLX | Apache 2.0 | Disponible; ~99 % (96-100 %) esperado |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e | 30B (sin verificar) | 1.048.576 | MLX | Apache 2.0 | Disponible; ~99 % (97-100 %) esperado |
| Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e | 30B (sin verificar) | 1.048.576 | MLX | Apache 2.0 | Disponible; ~99 % (97-100 %) esperado |
| meta-models/Muse-Glimmer-1.5-30B (original) | 30B | 1.048.576 | no indicado | Apache 2.0 | Disponible; 59,55 GB |

La model card afirma que esta version es un 4 % a 12 % mas pequena que los archivos de MLX publicados que se acercan mas al original en calidad, pero no da nombres ni cifras concretas, por lo que no se incluyen mas alternativas comparables.

## Limitaciones y advertencias
- El recuento de parametros no esta verificado y no debe usarse para inferir el tamano de pesos o la memoria necesaria.
- Solo se declara y prueba el ingles; el rendimiento en castellano no esta documentado.
- La calidad declarada es una estimacion del autor, no una medicion de benchmarks; un tipo de tarea concreto puede caer por debajo del 97 %.
- La cuantizacion introduce deriva de 5,15 y cambia aproximadamente 2 de cada 100 elecciones de siguiente token respecto al modelo original.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la tarjeta; son aplicables los riesgos generales de los modelos de lenguaje de 30B.
- Capacidad de vision: el modelo original lee imagenes, pero esta cuantizacion no la anuncia; conviene verificar que el runtime y los pesos conservan la torre de vision antes de asumirla.
- Restriccion de plataforma: los pesos MLX no sirven en GPU NVIDIA ni en servidores habituales; solo Apple Silicon o runtimes con soporte MLX.
- Licencia Apache 2.0: permite uso comercial y modificaciones, pero conviene revisar los terminos y la atribucion exigidos y confirmar la licencia del modelo base.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion de la comunidad es nula.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ5e
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Variante oQ3.5e: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ3.5e
- Variante oQ4e: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ4e
- Variante oQ6e: https://huggingface.co/nexus-syntegra/Muse-Glimmer-1.5-30B-DoomQuant-MLX-oQ6e
- Articulo arXiv citado por el autor: https://arxiv.org/abs/2605.12327
- Articulo arXiv citado por el autor: https://arxiv.org/abs/2606.19558
- Repositorio de evaluacion de cuantizacion: https://github.com/JAYANSHUBADLANI/llm-quantization-tradeoffs
- Referencia citada sobre cuantizaciones GGUF: https://huggingface.co/sliedes/Qwen3.5-4B-GGUF
