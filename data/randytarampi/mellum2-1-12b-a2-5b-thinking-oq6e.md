# randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ6e

## Resumen

Mellum2.1-12B-A2.5B-Thinking-oQ6e es una cuantizacion de 6 bits en formato MLX del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, un modelo de lenguaje de tipo Mixture-of-Experts orientado a programacion y razonamiento. Lo publica el usuario randytarampi en Hugging Face y su proposito es reducir el peso del modelo original (24,30 GB en bfloat16) hasta 10,14 GB manteniendo la mayor parte de su calidad, de modo que pueda ejecutarse en equipos Apple Silicon con memoria unificada limitada.

El modelo base emplea una arquitectura MoE con 12B de parametros totales y 2,5B activos por token, 64 expertos (8 activos por token) y una ventana de contexto de 131.072 tokens. Genera su razonamiento en bloques delimitados por etiquetas think antes de emitir la respuesta final, lo que lo hace especialmente util para tareas de codigo que requieren analisis previo.

La relevancia de esta version concreta radica en que la cuantizacion oQ6e (mixed-precision affine con group_size=64, ponderacion de canales con imatrix y refitting de escalas por minimos cuadrados) consigue 10,14 GB con ~6,68 bits efectivos por peso, y en las pruebas del autor obtiene 159/164 en HumanEval base, por encima de las 156/164 del modelo BF16 original y de las 156/164 de la cuantizacion uniforme de 6 bits mlx-6bit-g64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 64 expertos y 8 activos por token |
| Parametros totales | 12B (segun el nombre del modelo base; dato sin verificar en el repo) |
| Parametros activos | 2,5B (segun el nombre del modelo base; dato sin verificar en el repo) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | oQ6e (6-bit mixed-precision affine, group_size=64, ~6,68 bits efectivos por peso) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx) |
| Tamano de pesos | 10,14 GB (9,44 GiB; 10.138.848.344 bytes) |
| Modelo base | JetBrains/Mellum2.1-12B-A2.5B-Thinking |
| Cuantizador | oMLX 0.8.8 (oQe) |
| Runtime minimo | oMLX >= 0.8.8, o mlx-lm >= 0.32.0 con transformers >= 5.11.0 |
| Tamano del repo | 10,1 GB |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer de tipo Mixture-of-Experts con 64 expertos, de los cuales 8 se activan por token, lo que da 12B de parametros totales y 2,5B activos. La ventana de contexto es de 131.072 tokens. El modelo esta especializado en tareas de codigo y emplea un modo de razonamiento explicito: antes de la respuesta final emite bloques delimitados por etiquetas think. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La cuantizacion la lleva a cabo oMLX 0.8.8 con el cuantizador oQe en precision mixta affine (group_size=64), con ponderacion de canales tipo imatrix sensible a activaciones, reajuste de escalas por minimos cuadrados y verificacion de salida por capa. Los routers MoE y las capas de normalizacion se mantienen en precision completa, y las capas mas sensibles de atencion y cabezas se promocionan a mayor precision. El resultado son 10,14 GB de pesos con ~6,68 bits efectivos. La configuracion de generacion fija bos_token_id=0 y eos_token_id=28 (etiqueta de fin de turno tipo im_end) y se genero con transformers_version 5.8.1.

## Capacidades

- Generacion de texto y razonamiento: emite analisis previo en bloques delimitados por etiquetas think antes de la respuesta final.
- Programacion: el modelo esta orientado a tareas de codigo; en HumanEval base obtiene 159/164 (97,0%) y en HumanEval+ 151/164 (92,1%) con decodificacion greedy y presupuesto de 8.192 tokens incluyendo razonamiento.
- Razonamiento multi-paso: el presupuesto de razonamiento de ~1.800-2.100 tokens en HumanEval+ indica capacidad de descomponer problemas antes de responder.
- Conversacion multi-turno: pipeline text-generation con plantilla de chat y tokens de control bos/eos definidos.
- Contexto largo: ventana de 131.072 tokens, con descenso moderado de velocidad de decodificacion a 16K (112,9 tok/s frente a 124,3 tok/s a 1K en M3 Max).
- Multilingue: limitado a ingles (en) segun la model card.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes: la model card menciona el uso en arneses agenticos como Pi, pero no detalla capacidades formales de agente.
- Vision o audio: no disponibles.

## Casos de uso

- Asistente de revision de codigo en local: con 10,14 GB de pesos y 131.072 tokens de contexto se pueden introducir modulos completos o varios ficheros en una sola prompt y pedir al modelo que senale bugs; el razonamiento previo en etiquetas think ayuda a justificar cada hallazgo, y el formato MLX permite ejecutarlo en un MacBook con 24 GB o mas de memoria unificada sin subir codigo a la nube.
- Generacion de codigo en pipelines de CI/CD: el modelo puede invocarse desde scripts en mlx-lm para generar parches o tests a partir de la salida de herramientas de analisis; su rendimiento en HumanEval+ (151/164) y HumanEval base (159/164) lo hace adecuado para tareas de generacion de funciones con tests de verificacion inmediata.
- Depuracion interactiva en entornos de desarrollo: para un caso como el ejemplo de la model card (detectar el error en una funcion de media), el bloque de razonamiento muestra la traza de analisis antes de la correccion, lo que sirve como explicacion didactica en herramientas de formacion o en revisiones de PR.
- Prototipado en estaciones de trabajo Apple Silicon: cualquier equipo con 24 GB o mas de memoria unificada (por ejemplo, Mac con M3 Max) puede alojar el modelo con pico de 11,33 GB a 16K de contexto, decodificando a 112-124 tok/s; encaja en flujos de desarrollo individuales sin GPU dedicada.
- Traduccion o explicacion de codigo (ingles): al estar entrenado solo en ingles, puede usarse para explicar en ingles funciones, mensajes de error o documentacion tecnica; no es adecuado para interfaces en castellano.
- Evaluacion y benchmarking reproducible: la ficha publica una tabla completa de comparativas MLX (BF16 frente a 6-bit uniforme, oQ4e, nvfp4, mxfp4, oQ3.5e) con protocolo greedy y presupuesto de 8.192 tokens, lo que permite reproducir y comparar cuantizaciones en tareas de generacion de codigo.
- Inferencia en entornos con memoria limitada: para Macs de 16 GB, los hermanos oQ4e (7,30 GB) y oQ3.5e (6,08 GB) cubren el mismo modelo con menos memoria, a costa de menor precision en HumanEval+.

## Benchmarks y rendimiento

Datos publicados en la model card con protocolo EvalPlus de 164 tareas, decodificacion greedy (temperature=0.0) y presupuesto de 8.192 tokens incluyendo razonamiento. Las columnas PP/TG indican tok/s de prefill y decodificacion medidas en un Apple M3 Max de 128 GB con oMLX 0.8.8.

| Build | Pesos | bpw efectivo | 1K PP / TG (tok/s) | 4K PP / TG (tok/s) | 16K PP / TG (tok/s) | Pico @16K | HumanEval | HumanEval+ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| JetBrains BF16 | 24,30 GB | 16,00 | 2273 / 69,5 | 2106 / 68,9 | 1868 / 65,6 | 25,42 GB | 156/164 (95,1%) | 153/164 (93,3%) |
| Thinking-oQ6e (este repo) | 10,14 GB | 6,68 | 2215 / 124,3 | 1999 / 122,3 | 1776 / 112,9 | 11,33 GB | 159/164 (97,0%) | 151/164 (92,1%) |
| mlx-6bit-g64 (imaadd05) | 9,87 GB | 6,50 | 1564 / 110,3 | 1558 / 101,1 | 1425 / 102,3 | 11,06 GB | 156/164 (95,1%) | 146/164 (89,0%) |
| Thinking-oQ4e | 7,30 GB | 4,80 | 2235 / 148,2 | 1936 / 147,5 | 1764 / 133,1 | 8,48 GB | 156/164 (95,1%) | 149/164 (90,9%) |
| mlx-nvfp4 (imaadd05) | 6,84 GB | 4,50 | 2136 / 144,5 | 1769 / 143,1 | 1635 / 132,6 | 8,03 GB | 153/164 (93,3%) | 147/164 (89,6%) |
| mlx-mxfp4 (randmaru) | 6,46 GB | 4,25 | 2313 / 154,7 | 2055 / 150,8 | 1815 / 138,8 | 7,65 GB | 154/164 (93,9%) | 149/164 (90,9%) |
| Thinking-oQ3.5e | 6,08 GB | 4,00 | 2324 / 170,0 | 2061 / 166,7 | 1822 / 147,3 | 7,27 GB | 155/164 (94,5%) | 145/164 (88,4%) |

No se han publicado en la informacion disponible resultados de MMLU, GSM8K u otros benchmarks fuera de EvalPlus.

## Requisitos de hardware

- VRAM o memoria unificada para inferencia: 10,14 GB de pesos (9,44 GiB); pico medido de 11,33 GB a 16K de contexto en Apple MLX.
- Memoria recomendada: 24 GB o mas de memoria unificada segun el autor.
- Equipos compatibles: el modelo esta en formato MLX, por lo que se ejecuta en Apple Silicon (M1, M2 y posteriores). La medicion publicada es en un Apple M3 Max de 128 GB con oMLX 0.8.8.
- Renderizado en GPU NVIDIA o consumer: no compatible de forma nativa con CUDA; no se dispone de datos de rendimiento en A100, H100 ni RTX 4090.
- Para Macs de 16 GB: el autor recomienda los hermanos Thinking-oQ4e (7,30 GB) o Thinking-oQ3.5e (6,08 GB).
- Opciones de despliegue: mlx-lm >= 0.32.0 (con transformers >= 5.11.0, necesario para la arquitectura mellum y el tokenizer), oMLX >= 0.8.8 y LM Studio. No hay pesos GGUF para llama.cpp, ni formato para vLLM o TGI en la informacion disponible.
- Latencia y throughput medidos (M3 Max, 128 GB, oMLX 0.8.8): 124,3 tok/s a 1K, 122,3 tok/s a 4K y 112,9 tok/s a 16K en decodificacion; prefill de 2215, 1999 y 1776 tok/s en los mismos contextos.
- Ajuste por contexto: el autor advierte que si se usa un limite de max_tokens hay que dejar margen para los bloques de razonamiento, en promedio ~1.800-2.100 tokens en HumanEval+.
- Parametros de muestreo recomendados: temperature=0.6, top_p=0.95, top_k=20 para chat interactivo, y temperature=1.0 en arneses agenticos como Pi.

## Comparativa con modelos similares

| Modelo | Pesos | bpw efectivo | Contexto | HumanEval | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Thinking-oQ6e (este repo) | 10,14 GB | 6,68 | 131.072 | 159/164 (97,0%) | 151/164 (92,1%) | Apache 2.0 | MLX (mlx-lm, oMLX, LM Studio) |
| MlX-6bit-g64 (imaadd05) | 9,87 GB | 6,50 | 131.072 | 156/164 (95,1%) | 146/164 (89,0%) | Apache 2.0 (heredada) | MLX |
| Thinking-oQ4e | 7,30 GB | 4,80 | 131.072 | 156/164 (95,1%) | 149/164 (90,9%) | Apache 2.0 | MLX |
| Thinking-oQ3.5e | 6,08 GB | 4,00 | 131.072 | 155/164 (94,5%) | 145/164 (88,4%) | Apache 2.0 | MLX |
| JetBrains BF16 | 24,30 GB | 16,00 | 131.072 | 156/164 (95,1%) | 153/164 (93,3%) | Apache 2.0 | Transformers |

Las alternativas comparadas son cuantizaciones del mismo modelo base, de modo que las diferencias se centran en precision, tamano y velocidad. El oQ6e iguala o supera al BF16 en HumanEval base y pierde 2 tareas en HumanEval+ a cambio de reducir el peso un 58% y multiplicar por 1,8 la decodificacion (124,3 frente a 69,5 tok/s a 1K). No hay datos disponibles de modelos de otros autores equivalentes en tamano y tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Idioma: solo ingles (en). No hay soporte declarado de castellano ni de otros idiomas.
- Alucinacion: no se publican tasas de alucinacion; como modelo de codigo, los resultados en HumanEval+ (88,4-93,3% segun cuantizacion) implican errores en un porcentaje no despreciable de tareas.
- Riesgo de truncado de razonamiento: si el limite de tokens es demasiado bajo, los bloques de razonamiento pueden consumir el presupuesto y el modelo no llegara a la respuesta; el autor recomienda dejar ~1.800-2.100 tokens adicionales en HumanEval+.
- Parametros de muestreo: el generation_config no incluye hiperparametros de muestreo, por lo que es obligatorio pasarlos explicitamente; usar los valores recomendados o los resultados pueden degradarse.
- Restriccion de plataforma: el formato MLX y la arquitectura mellum exigen versiones minimas (oMLX >= 0.8.8 o mlx-lm >= 0.32.0 con transformers >= 5.11.0); versiones anteriores fallaran al cargar el modelo.
- Licencia: Apache 2.0, permisiva para uso comercial; debe mantenerse la atribucion correspondiente.
- Recuento de parametros no verificado: la ficha advierte que los parametros (12B totales, 2,5B activos) proceden del nombre del modelo base y no se han verificado en este repositorio, por lo que no conviene inferir de ellos el tamano del fichero de pesos ni el consumo de VRAM.
- Fallback al modelo base: la cuantizacion no es reversible; para el BF16 original o para arquitecturas CUDA deben usarse los repositorios de JetBrains o las cuantizaciones MLX alternativas listadas.
- Origen de las mediciones: todos los benchmarks y velocidades se han medido en un unico equipo (Apple M3 Max de 128 GB) con oMLX 0.8.8; el rendimiento en otros chips Apple puede diferir y no hay datos en GPU NVIDIA.

## Enlaces

- Repositorio del modelo: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ6e
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Hermano 6-bit Instruct: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ6e
- Hermano 4-bit Thinking: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ4e
- Hermano 4-bit Instruct: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ4e
- Hermano 3,5-bit Thinking: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Thinking-oQ3.5e
- Hermano 3,5-bit Instruct: https://huggingface.co/randytarampi/Mellum2.1-12B-A2.5B-Instruct-oQ3.5e
- Cuantizacion 6-bit uniforme (imaadd05): https://huggingface.co/imaadd05/Mellum2.1-12B-A2.5B-Thinking-mlx-6bit-g64
- Cuantizacion NVFP4 (imaadd05): https://huggingface.co/imaadd05/Mellum2.1-12B-A2.5B-Thinking-mlx-nvfp4
- Cuantizacion MXFP4 (randmaru): https://huggingface.co/randmaru/Mellum2.1-12B-A2.5B-Thinking-mlx-mxfp4
- Repositorio oMLX: https://github.com/jundot/omlx
- Documentacion del cuantizador oQ: https://github.com/jundot/omlx/blob/main/docs/oQ_Quantization.md
- Estudio Mellum-MLX: https://github.com/imaddde867/mellum-mlx
- Referencia arXiv (segun tags y model card): arxiv:2605.31268 — no disponible como enlace directo en la informacion proporcionada
