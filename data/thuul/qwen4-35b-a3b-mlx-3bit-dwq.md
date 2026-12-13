# Thuul/Qwen4-35B-A3B-mlx-3bit-dwq

## Resumen

Qwen4-35B-A3B-mlx-3bit-dwq es una cuantizacion de precision mixta, en formato MLX, del modelo Qwen/Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente Thuul. Esta pensada para ejecucion en Apple Silicon y emplea una estrategia de cuantizacion DWQ (distillation-weighted quantization): los expertos enrutados del bloque MoE se almacenan a 3 bits, el resto de componentes cuantizados a 6 bits y las tablas de lookup n-gram a 4 bits, con escalas de cuantizacion ajustadas por destilacion desde el build de 8 bits.

El objetivo es reducir el peso en disco y la memoria de inferencia manteniendo la calidad del modelo base. Segun las mediciones del autor, el modelo ocupa 16,12 GiB (frente a 21,77 GiB del build 4-bit de Unsloth y 19,22 GiB de un 4-bit estandar), con un pico de memoria medido de 19,7 GB en el motor Splash y 30,9 GB en mlx-lm sobre un MacBook Pro M4 Max de 128 GB. En siete pruebas de tarea, el autor no reporta perdida global de calidad frente a los builds de 4 bits, salvo un rendimiento en conocimiento ligeramente inferior al 4-bit de Unsloth.

Es relevante para quienes quieren ejecutar un modelo MoE de gran tamano en hardware Apple sin renunciar a un rendimiento cercano al de cuantizaciones de 4 bits, a cambio de asumir las limitaciones de un build experimental con muy poca validacion externa (0 descargas, 0 likes en el momento de la consulta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (qwen4_moe), cuantizada en MLX con precision mixta |
| Parametros totales | 55.964.573.296 (55,96 mil millones, segun safetensors) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en expertos enrutados, 6 bits en el resto de partes cuantizadas, 4 bits en tablas n-gram; escalas ajustadas por DWQ |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE): los bloques feed-forward se dividen en expertos enrutados de los que el router selecciona unos pocos por token. Esta publicacion no reentrena el modelo, sino que lo cuantiza en formato MLX para Apple Silicon con una estrategia de precision mixta: los expertos enrutados se guardan a 3 bits, el resto de componentes cuantizados a 6 bits y las tablas de lookup n-gram a 4 bits. Las escalas de cuantizacion se ajustaron mediante destilacion desde el build de 8 bits (DWQ), un proceso que busca minimizar la deriva de comportamiento respecto al modelo de mayor precision.

El autor indica que el ajuste por destilacion parece haber introducido un cambio de comportamiento en tool calls y coding agentico, con resultados por encima tanto del 4-bit de Unsloth como del build de 8 bits, que interpreta como un efecto del proceso de destilacion y no como una mejora real del modelo. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y conocimiento general, medido con MMLU en las pruebas del autor.
- Generacion de codigo en Python (MBPP) y TypeScript (HumanEval-TS).
- Tareas de frontend (56 tareas evaluadas por el autor).
- Tool calling / function calling, evaluado con una muestra de BFCL v3 (300 casos).
- Razonamiento matematico, evaluado con GSM8K.
- Coding agentico multi-paso (22 tareas x 5 ejecuciones en la evaluacion del autor).
- Modo thinking del modelo base, aunque todas las pruebas del autor se ejecutaron con thinking desactivado.
- Capacidades multilingues: no disponible en la informacion.

## Casos de uso

- Asistencia de codigo en local sobre Apple Silicon: el build cabe en un Mac de 128 GB con un pico de 19,7 GB en Splash, lo que permite autocompletado y generacion de funciones Python y TypeScript sin conexion a servicios en la nube.
- Agentes de tool calling en escritorio: los resultados de BFCL v3 (83,7 %) y coding agentico (92,7 %) lo hacen adecuado para orquestar llamadas a funciones en flujos de automatizacion local, con la cautela de que esas cifras proceden de una unica maquina y no estan replicadas.
- Prototipado de tareas frontend: la puntuacion de 85,7 % en tareas de frontend sugiere uso para generar componentes y corregir interfaces en un entorno de desarrollo local.
- Razonamiento matematico y resolucion de problemas: con 97,0 % en GSM8K, sirve para tutoria o verificacion de calculos en aplicaciones educativas ejecutadas en local.
- Evaluacion y comparacion de cuantizaciones: util para investigadores que quieran reproducir o contrastar los resultados del autor frente a builds de 4 y 8 bits en su propio hardware.
- Despliegue privado con requisitos de soberania del dato: al ser apache-2.0 y ejecutarse en local, encaja en entornos donde no se permite enviar datos a APIs externas, siempre que se validen las limitaciones del build.
- Investigacion sobre destilacion de cuantizacion: el propio autor pide evaluaciones neutrales e independientes, por lo que el modelo sirve como objeto de estudio del metodo DWQ.

## Benchmarks y rendimiento

Resultados reportados por el autor (MacBook Pro M4 Max, 128 GB, thinking desactivado; conocimiento en mlx-lm, resto en Splash; una ejecucion por prueba y build):

| Prueba | 8-bit | Unsloth 4-bit | 4-bit estandar | Quality (este build) | Compact |
|---|---:|---:|---:|---:|---:|
| Conocimiento, MMLU (2.000) | 82,7 % | 82,8 % | 79,0 % | 81,6 % | 77,3 % |
| Python, MBPP (427) | 81,5 % | 83,1 % | 82,0 % | 83,6 % | 76,1 % |
| TypeScript, HumanEval-TS (159) | 89,9 % | 88,1 % | 88,1 % | 88,1 % | 89,3 % |
| Tareas frontend (56) | 82,1 % | 80,4 % | 67,9 % | 85,7 % | 62,5 % |
| Tool calls, BFCL v3 (300) | 78,3 % | 79,0 % | 80,3 % | 83,7 % | 84,0 % |
| Matematicas, GSM8K (500) | 97,0 % | 96,4 % | 95,2 % | 97,0 % | 94,8 % |
| Coding agentico (110) | 81,8 % | 78,2 % | 78,2 % | 92,7 % | 81,8 % |
| Memoria pico, Splash (GB) | 40,5 | 25,7 | 23,0 | 19,7 | 15,6 |
| Memoria pico, mlx-lm (GB) | 70,8 | 41,5 | 34,3 | 30,9 | 26,9 |
| Decodificacion, Splash (tok/s) | 137,3 / 143,2 | 177,3 / 177,0 | 169,9 / 177,0 | 163,3 / 163,0 | 167,3 / 167,1 |
| Decodificacion, mlx-lm (tok/s) | 49,9 | 64,4 | 72,3 | 67,3 | 68,6 |

El autor advierte que, tras corregir por el numero de comparaciones, solo persisten los efectos mayores: Quality por encima del 4-bit estandar en conocimiento y coding agentico, y Compact por debajo del 4-bit de Unsloth en conocimiento y Python. La diferencia en conocimiento frente a Unsloth 4-bit es borderline (81,6 frente a 82,8 %, p 0,058). No se han publicado resultados de benchmarks independientes en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico medido de 19,7 GB en Splash (tablas n-gram transmitidas desde el SSD) y 30,9 GB en mlx-lm (tablas en memoria), sobre un Mac con 128 GB.
- Tamano en disco: 26,85 GiB (28,83 GB), compuesto por 16,12 GiB de modelo y 10,73 GiB de tablas n-gram.
- GPU recomendadas: Apple Silicon; las mediciones se hicieron en un MacBook Pro M4 Max con 128 GB. No hay datos para A100, H100 ni RTX 4090, y el formato MLX no esta pensado para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: motor Splash (requiere macOS 26.4 o superior) y mlx-lm (necesita un pull request no fusionado para cargar Qwen4, segun el autor).
- Latencia y throughput: 163,3 tok/s en Splash y 67,3 tok/s en mlx-lm en las mediciones del autor; el 8-bit alcanza 137,3 tok/s en Splash y 49,9 tok/s en mlx-lm (esta ultima cifra marcada como aproximada por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (MMLU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (Quality, 3-bit DWQ) | 55,96 mil millones | no disponible | 81,6 % | apache-2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B, build 4-bit de Unsloth | mismo modelo base | no disponible | 82,8 % | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B, 4-bit estandar | mismo modelo base | no disponible | 79,0 % | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B, 8-bit | mismo modelo base | no disponible | 82,7 % | apache-2.0 | Hugging Face |
| Build Compact 2-bit DWQ (mismo autor) | mismo modelo base | no disponible | 77,3 % | apache-2.0 | Hugging Face |

Las alternativas comparables son variantes de cuantizacion del mismo modelo base; no se dispone de datos de otros modelos MoE de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Todas las pruebas proceden de una unica maquina (MacBook Pro M4 Max, 128 GB) y de una sola ejecucion por prueba y build; el autor reconoce que las evaluaciones independientes son necesarias.
- Tras la correccion por comparaciones multiples, la mayoria de diferencias deja de ser significativa; solo persisten unos pocos efectos.
- El rendimiento en conocimiento es borderline inferior al 4-bit de Unsloth (p 0,058), por lo que no puede afirmarse equivalencia estricta.
- El modelo se evaluo con thinking desactivado; el comportamiento con thinking activado no esta documentado.
- El formato MLX limita el uso a Apple Silicon; no es desplegable en CUDA sin conversion.
- mlx-lm requiere un pull request no fusionado para cargar Qwen4; Splash exige macOS 26.4 o superior.
- El build tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad ni evaluaciones neutrales publicadas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; deben asumirse los del modelo base Qwen4-35B-A3B.
- Idiomas soportados no especificados; no se puede garantizar calidad multilingue mas alla de lo que herede el modelo base.
- Licencia apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thuul/Qwen4-35B-A3B-mlx-3bit-dwq
- Build Compact 2-bit del mismo autor: https://huggingface.co/Thuul/Qwen4-35B-A3B-mlx-2bit-dwq
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
