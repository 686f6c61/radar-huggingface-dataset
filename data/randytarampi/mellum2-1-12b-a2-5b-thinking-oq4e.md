# randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ4e

## Resumen

Mellum2.1-12B-A2.5B-Thinking-oQ4e es una cuantizacion de 4 bits en formato MLX del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de codigo con arquitectura de mezcla de expertos (MoE) y modo de razonamiento explicito. El original cuenta con 12.000 millones de parametros totales y 2.500 millones activos por token, con 64 expertos de los que 8 se activan en cada paso, y una ventana de contexto de 131.072 tokens. Antes de responder, el modelo emite su razonamiento en etiquetas think.

La cuantizacion la firma el usuario randytarampi y se ha generado con la herramienta oMLX 0.8.8 (cuantizador oQe) en formato MLX estandar, de modo que pueda cargarse directamente en mlx-lm 0.32.0 o superior, oMLX 0.8.8 o superior y LM Studio. El resultado pesa 7,30 GB (4,80 bits efectivos por peso), frente a los 24,30 GB del original en bfloat16, y esta pensado para ejecutar un modelo de codigo de 12B en Macs con memoria unificada de 24 GB o mas, e incluso en equipos de 16 GB con ventanas de contexto moderadas.

Su relevancia practica radica en que conserva el rendimiento del original en HumanEval (156/164, 95,1%) y solo cede cuatro tareas en HumanEval+ (149/164, 90,9%), con una velocidad de decodificacion de 148,2 tokens por segundo a 1K de contexto en un Apple M3 Max. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE): 64 expertos, 8 activos por token |
| Parametros totales | 12B |
| Parametros activos | 2,5B |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ4e: 4 bits mixed-precision affine (group_size=64), imatrix con ponderacion de canales, reajuste de escalas por minimos cuadrados, routers y normas en precision completa, capas sensibles promovidas; ~4,80 bits efectivos por peso |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); tamano de pesos 7,30 GB |
| Modelo base | JetBrains/Mellum2.1-12B-A2.5B-Thinking (bfloat16, 24,30 GB) |
| Entorno minimo | mlx-lm >= 0.32.0 con transformers >= 5.11.0, u oMLX >= 0.8.8, o LM Studio |
| Tokens especiales | bos_token_id 0, eos_token_id 28 (fin de turno); transformers_version 5.8.1 en la configuracion |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos orientado a tareas de programacion, con 12B de parametros totales y 2,5B activos. Cada token atraviesa un router que selecciona 8 de los 64 expertos disponibles. El modelo incorpora un modo de razonamiento: genera un bloque interno delimitado por etiquetas think antes de emitir la respuesta final, lo que permite al usuario inspeccionar o descartar el proceso intermedio.

La cuantizacion es de tipo mixed-precision affine de 4 bits con grupos de 64 pesos. El proceso aplica ponderacion de canales con matriz de importancia (imatrix) consciente de la activacion, reajuste de escalas por minimos cuadrados y verificacion por capa de la salida. Los routers MoE y las capas de normalizacion se mantienen a precision completa, y las capas mas sensibles de atencion y cabeza se promocionan a mayor precision. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; la referencia arxiv:2605.31268 aparece en los metadatos del repositorio pero no se detalla su contenido en la informacion proporcionada.

## Capacidades

- Generacion de codigo en lenguaje natural e integracion en flujos de programacion asistida, con enfasis declarado en tareas de coding.
- Razonamiento explicito mediante bloques intermedios delimitados por etiquetas think antes de la respuesta final, util para depurar fallos y auditar decisiones.
- Resolucion de problemas de programacion en un solo turno, incluida la deteccion de errores en funciones sencillas (el ejemplo de la model card es localizar un fallo en una funcion mean).
- Generacion de texto conversacional segun la etiqueta del repositorio (text-generation, conversational).
- Contexto largo de hasta 131.072 tokens en el modelo base; la cuantizacion soporta en la practica ventanas de 1K, 4K y 16K segun los datos de rendimiento publicados.
- Idiomas: solo ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni multimodalidad en la informacion disponible.
- No se documentan capacidades de matematicas mas alla de las tareas de evaluacion HumanEval / HumanEval+.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede ejecutarse con mlx-lm u oMLX en un equipo Apple Silicon sin conexion a la nube, con un peso de 7,30 GB que cabe en 16 GB de memoria unificada en ventanas cortas y con holgura en 24 GB o mas. Es adecuado por su bajo consumo de memoria y su velocidad de decodificacion de ~148 tok/s a 1K.
- Revision de codigo y localizacion de errores: el modo de razonamiento permite mostrar el bloque interno delimitado por etiquetas think junto con la propuesta final, lo que facilita revisar por que el modelo ha sugerido un cambio concreto.
- Generacion de pruebas unitarias y parches en pipelines de desarrollo: con 131.072 tokens de contexto en el modelo base, se pueden pasar archivos completos o varios modulos para que el modelo proponga correcciones y pruebas; la evaluacion HumanEval+ (90,9%) indica que el modelo resuelve la mayoria de tareas con validacion adicional.
- Integracion en LM Studio para prototipado rapido: la cuantizacion es compatible con LM Studio directamente, lo que permite probar el modelo sin escribir codigo de carga.
- Educacion y formacion en programacion: el bloque de razonamiento explicito es util para mostrar a estudiantes como se descompone un problema antes de escribir la solucion.
- Inferencia en entornos con restricciones de memoria o privacidad: al ser un modelo cuantizado a 4 bits con licencia Apache 2.0, puede desplegarse en estaciones de trabajo con GPU de consumo o Macs sin depender de servicios externos, siempre que el idioma de trabajo sea ingles.
- Evaluacion comparativa interna de cuantizaciones: sirve como linea base 4-bit frente a oQ6e (10,14 GB) y oQ3.5e (6,08 GB) de la misma serie para medir el compromiso entre memoria y precision.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card de la cuantizacion. La evaluación es EvalPlus completa de 164 tareas (HumanEval y HumanEval+), con decodificacion greedy (temperature=0.0) y un presupuesto de 8.192 tokens que incluye el razonamiento. Los datos de tokens por segundo corresponden a un Apple M3 Max con 128 GB y oMLX 0.8.8; PP es prefill y TG es generacion.

| Build | Pesos | bpw ef. | 1K PP / TG (tok/s) | 4K PP / TG (tok/s) | 16K PP / TG (tok/s) | Pico a 16K | HumanEval | HumanEval+ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| JetBrains BF16 | 24,30 GB | 16,00 | 2273 / 69,5 | 2106 / 68,9 | 1868 / 65,6 | 25,42 GB | 156/164 (95,1%) | 153/164 (93,3%) |
| Thinking-oQ6e | 10,14 GB | 6,68 | 2215 / 124,3 | 1999 / 122,3 | 1776 / 112,9 | 11,33 GB | 159/164 (97,0%) | 151/164 (92,1%) |
| imaadd05 mlx-6bit-g64 | 9,87 GB | 6,50 | 1564 / 110,3 | 1558 / 101,1 | 1425 / 102,3 | 11,06 GB | 156/164 (95,1%) | 146/164 (89,0%) |
| **Thinking-oQ4e (este repo)** | **7,30 GB** | **4,80** | **2235 / 148,2** | **1936 / 147,5** | **1764 / 133,1** | **8,48 GB** | **156/164 (95,1%)** | **149/164 (90,9%)** |
| imaadd05 mlx-nvfp4 | 6,84 GB | 4,50 | 2136 / 144,5 | 1769 / 143,1 | 1635 / 132,6 | 8,03 GB | 153/164 (93,3%) | 147/164 (89,6%) |
| randmaru mlx-mxfp4 | 6,46 GB | 4,25 | 2313 / 154,7 | 2055 / 150,8 | 1815 / 138,8 | 7,65 GB | 154/164 (93,9%) | 149/164 (90,9%) |
| Thinking-oQ3.5e | 6,08 GB | 4,00 | 2324 / 170,0 | 2061 / 166,7 | 1822 / 147,3 | 7,27 GB | 155/164 (94,5%) | 145/164 (88,4%) |

Conclusiones de la comparativa: oQ4e iguala al BF16 en HumanEval base (156/164), supera a mlx-nvfp4 y a mlx-6bit-g64 en HumanEval+ y empata con mlx-mxfp4 (149/164) usando pesos afines estandar de grupo 64. En decodificacion es mas rapido que el BF16 (148,2 frente a 69,5 tok/s a 1K) y mantiene 133,1 tok/s a 16K con un pico de memoria de 8,48 GB. No se han publicado otros benchmarks (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada para inferencia: 7,30 GB de pesos; el pico medido a 16K de contexto en Apple M3 Max con oMLX es de 8,48 GB. A 1K y 4K el pico sera inferior pero no se proporciona el dato exacto.
- GPU y equipos recomendados: Apple Silicon con memoria unificada (M3 Max con 128 GB en las mediciones; recomendado por el autor para Macs de 24 GB o mas). El repo no incluye datos de rendimiento para GPU NVIDIA o AMD, porque el formato MLX esta orientado a Apple Silicon.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de 16 GB o mas (con ventana de contexto moderada); en 24 GB o mas, el autor lo recomienda como opcion diaria 4-bit. No hay datos sobre tarjetas NVIDIA consumer dado que el formato no es GGUF ni safetensors estandar de transformers.
- Opciones de despliegue: mlx-lm >= 0.32.0 con transformers >= 5.11.0, oMLX >= 0.8.8 y LM Studio. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: en M3 Max con oMLX 0.8.8, 148,2 tok/s de generacion a 1K, 147,5 a 4K y 133,1 a 16K; prefill de 2235, 1936 y 1764 tok/s respectivamente.
- Parametros de muestreo recomendados por JetBrains: temperature=0,6, top_p=0,95, top_k=20 para chat interactivo; temperature=1,0 en entornos agenticos como Pi. Reservar entre 1.800 y 2.100 tokens de presupuesto para el bloque de razonamiento en HumanEval+.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de comparaciones frente a modelos de otros desarrolladores. La comparativa realista es dentro de la propia serie de cuantizaciones del mismo modelo base:

| Build | Pesos | Licencia | Formato | HumanEval+ | Pico a 16K | Notas |
| :--- | :---: | :--- | :--- | :---: | :---: | :--- |
| Thinking-oQ4e (este repo) | 7,30 GB | Apache 2.0 | MLX safetensors | 149/164 (90,9%) | 8,48 GB | Opcion 4-bit recomendada por el autor |
| Thinking-oQ6e | 10,14 GB | Apache 2.0 | MLX safetensors | 151/164 (92,1%) | 11,33 GB | Mejor precision, mas memoria |
| Thinking-oQ3.5e | 6,08 GB | Apache 2.0 | MLX safetensors | 145/164 (88,4%) | 7,27 GB | Menor huella, peor precision |
| imaadd05 mlx-nvfp4 | 6,84 GB | Apache 2.0 (heredada) | MLX | 147/164 (89,6%) | 8,03 GB | Formato nvfp4 |
| randmaru mlx-mxfp4 | 6,46 GB | Apache 2.0 (heredada) | MLX | 149/164 (90,9%) | 7,65 GB | Empatado en precision, menor peso |
| JetBrains BF16 (original) | 24,30 GB | Apache 2.0 | safetensors | 153/164 (93,3%) | 25,42 GB | Referencia de maxima calidad |

Alternativas de otros proveedores para la misma tarea (generacion de codigo cuantizada en 4 bits): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo base esta entrenado y etiquetado solo para ingles; no hay soporte documentado de castellano.
- Alucinacion y errores de codigo: aunque el modelo emite razonamiento explicito, en HumanEval+ pierde 4 tareas respecto al BF16 original (149 frente a 153 de 164), por lo que la salida debe validarse en entornos de produccion.
- El bloque de razonamiento consume presupuesto de tokens (se estiman entre 1.800 y 2.100 tokens por tarea en HumanEval+); si se fija max_tokens bajo, la respuesta final puede quedar truncada.
- La cuantizacion no incluye hiperparametros de muestreo en generation_config.json, solo los token IDs de inicio y fin; es obligatorio pasar los parametros de muestreo explicitamente.
- Requiere versiones minimas de runtime: mlx-lm >= 0.32.0, oMLX >= 0.8.8, transformers >= 5.11.0 para el soporte de la arquitectura mellum y del tokenizador, o LM Studio. No funciona con cargadores estandar de transformers sin esa version.
- El formato es MLX, lo que limita su uso a Apple Silicon y herramientas compatibles; no es directamente desplegable en vLLM, llama.cpp, Ollama ni TGI segun la documentacion disponible.
- Las capacidades de tool calling, agentes y multimodalidad no estan documentadas; no asumirlas.
- Los datos de rendimiento corresponden a un Apple M3 Max con 128 GB; en Macs de 16 GB el contexto practico sera notablemente menor.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking, que tambien es Apache 2.0 segun los metadatos proporcionados.
- El numero de descargas y likes del repositorio es cero en el momento de los datos, por lo que no hay senal de uso en comunidad; el modelo es muy reciente (creado el 25 de diciembre de 2026).
- Se advierte que la operacion recomendada depende de la herramienta oMLX del autor de la cuantizacion; conviene verificar el proceso de cuantizacion en produccion.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ4e
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Cuantizacion 6 bits oQ6e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ6e
- Cuantizacion Instruct oQ6e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ6e
- Cuantizacion Instruct oQ4e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ4e
- Cuantizacion 3,5 bits oQ3.5e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ3.5e
- Cuantizacion Instruct oQ3.5e: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ3.5e
- Herramienta oMLX: https://github.com/jundot/omlx
- Documentacion del cuantizador oQe: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Investigacion Mellum-MLX: https://github.com/imaddde867/mellum-mlx
- Cuantizacion mlx-6bit-g64: https://huggingface.co/imaadd05/Mellum2.1-12B-A2.5B-Thinking-mlx-6bit-g64
- Cuantizacion mlx-nvfp4: https://huggingface.co/imaadd05/Mellum2.1-12B-A2.5B-Thinking-mlx-nvfp4
- Cuantizacion mlx-mxfp4: https://huggingface.co/randmaru/Mellum2.1-12B-A2.5B-Thinking-mlx-mxfp4
- Referencia arXiv: arxiv:2605.31268 (mencionada en los metadatos del repositorio; detalles no disponibles en la informacion proporcionada)
