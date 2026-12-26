# VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp

## Resumen

Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp es una cuantizacion en formato MLX del modelo ukisai/Swift-Qwen4-35B-A3B, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. La publica VeryBoringDataCo con la herramienta oMLX v0.8.6rc2 en su nivel oQ8e (oQ nivel 8 en modo enhanced), una cuantizacion de precision mixta guiada por una matriz de importancia. El checkpoint conserva la cabeza de prediccion multi-token (MTP) y la tabla de consulta n-gram sin cuantizar, y mantiene la torre de vision, por lo que el pipeline declarado es image-text-to-text.

El modelo esta pensado para inferencia en Apple silicon: los pesos se distribuyen en safetensors compatibles con MLX y el repositorio ocupa 80,0 GB en disco, de los cuales aproximadamente 26 GB corresponden a la tabla n-gram almacenada a la precision original. La cuantizacion solo modifica los pesos; no hay reentrenamiento ni otros cambios respecto al modelo base. La licencia es Apache 2.0, heredada del modelo original.

Su relevancia practica esta en ofrecer un nivel de cuantizacion casi sin perdida (8 bits con asignacion por tensor segun importancia) sobre un modelo MoE de la familia Qwen4 con capacidades multimodales, todo ejecutable en un Mac Studio con memoria unificada amplia. La evaluacion publicada, limitada al nivel oQ4e, reporta 84,3 % en GPQA Diamond, 57,1 % en LiveCodeBench v6 y 9,0 % en SimpleQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (etiqueta `qwen4_moe`) con torre de vision, cabeza MTP y tabla n-gram; cuantizada para MLX |
| Parametros totales | No disponible de forma verificada (el nombre indica 35B totales; el recuento no esta verificado) |
| Parametros activos | No disponible de forma verificada (el nombre indica A3B, unos 3B activos) |
| Longitud de contexto | No disponible; se han publicado pruebas de rendimiento con prompts de hasta 64K tokens |
| Tipos de cuantizacion | oQ8e (oQ nivel 8, variante enhanced con matriz de importancia), group size 64; niveles alternativos oQ2e a oQ8e en repositorios hermanos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (biblioteca `mlx`), tamano en disco 80,0 GB |

## Arquitectura y entrenamiento

El checkpoint deriva de ukisai/Swift-Qwen4-35B-A3B (revision `1b5a2e9eaf9d`), un fine-tune de Qwen/Qwen4-35B-A3B. La arquitectura de base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, ampliado con una torre de vision para entrada image-text-to-text, una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y una tabla de consulta n-gram que se conserva a precision de origen. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO en el modelo base.

La aportacion de este repositorio es exclusivamente de cuantizacion: oMLX v0.8.6rc2 aplica su cuantizador de precision mixta oQ en nivel oQ8e, usando una matriz de importancia para decidir que pesos mantienen mas precision. La calibracion emplea el conjunto integrado `oqe_code_multilingual` con muestras de 512 tokens, 128 solicitadas y ampliadas en pasos de 128 hasta 1.024 para cubrir todos los expertos, con semilla 4002 compartida por todos los niveles oQ del mismo modelo base. La asignacion de bits por tensor queda registrada en `config.json`. La tabla n-gram se escribe sin cuantizar en el dtype del checkpoint y representa unos 26 GB de cada build; oMLX puede mapearla desde disco en lugar de mantenerla en memoria.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (la evaluacion se hizo con thinking activado).
- Generacion y resolucion de codigo, con resultados medidos en LiveCodeBench v6.
- Entrada multimodal image-text-to-text gracias a la torre de vision incluida en el checkpoint.
- Decodificacion especulativa mediante la cabeza MTP preservada.
- Apoyo en la prediccion mediante tabla n-gram a precision original, con opcion de offload a SSD.
- Respuesta a preguntas factuales (SimpleQA), aunque con puntuacion baja en la evaluacion publicada.
- Capacidades multilingues: el conjunto de calibracion `oqe_code_multilingual` sugiere soporte de varios idiomas, pero no hay lista oficial de idiomas disponible.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede generar y revisar codigo en un flujo de desarrollo sobre Apple silicon, con 57,1 % en LiveCodeBench v6 como referencia de calidad en el nivel oQ4e y prefill de 9.152 tokens/s a 8K con una sola peticion.
- Razonamiento cientifico de alta exigencia: GPQA Diamond con un 84,3 % lo hace adecuado para analisis tecnico con verificación humana, en escenarios donde la confidencialidad exige ejecucion local.
- Procesamiento de imagenes con texto asociado: el pipeline image-text-to-text permite describir, resumir o extraer informacion de capturas, diagramas o documentos escaneados dentro de un flujo local.
- Analisis de documentos largos: con prompts de hasta 64K tokens soportados por el rendimiento medido (92 tokens/s de salida con un prompt de 64K en una peticion), sirve para resumen y extraccion sobre contratos o informes extensos, aceptando la caida de velocidad frente a contextos cortos.
- Servicio multiusuario en estacion de trabajo: con 8 peticiones en paralelo a 8K el sistema sostiene 338 tokens/s de salida y 45,7 GB de memoria pico, lo que permite atender a un pequeno equipo desde un unico Mac Studio de 256 GB.
- Despliegue con decodificacion especulativa: la cabeza MTP preservada permite acelerar la generacion en oMLX; util en entornos interactivos donde la latencia por token importa.
- Evaluacion y prototipado de cuantizacion: al existir los diez niveles oQ2e a oQ8e con la misma semilla de calibracion, el repositorio sirve para medir el compromiso entre precision y huella de memoria (de 55,5 GB en oQ2e a 80,0 GB en oQ8e) antes de fijar un checkpoint de produccion.

## Benchmarks y rendimiento

Evaluacion local del nivel oQ4e-ngram-mtp, no del oQ8e de este repositorio. Ajustes: thinking activado, temperatura 0, maximo de 250.000 tokens de salida, 4 peticiones en paralelo, oMLX con la tabla n-gram mapeada desde disco. Una respuesta que agota el limite de tokens cuenta como fallo. Una sola pasada; diferencias de pocos puntos entre pasadas son ruido.

| Benchmark | Puntuacion | Cortadas por limite | Minutos | Memoria pico | Tokens de salida |
|---|---|---|---|---|---|
| GPQA Diamond | 84,3 % | 8 de 198 | 121 | 81,7 GB | 3.130.783 |
| LiveCodeBench v6 | 57,1 % | 24 de 175 | 265 | 77,5 GB | 7.295.033 |
| SimpleQA (muestra de 300) | 9,0 % | 15 de 300 | 156 | 80,0 GB | 4.231.457 |

Rendimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, tabla n-gram mapeada desde disco, 1.024 tokens generados por peticion (la velocidad de salida incluye el procesamiento del prompt):

| Prompt | Peticiones paralelas | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 9.152 | 205 | 5,0 s | 41,9 GB |
| 8K | 4 | 7.918 | 305 | 13,4 s | 43,0 GB |
| 8K | 8 | 7.094 | 338 | 24,2 s | 45,7 GB |
| 16K | 1 | 9.645 | 174 | 5,9 s | 42,9 GB |
| 32K | 1 | 9.630 | 137 | 7,5 s | 44,3 GB |
| 64K | 1 | 9.944 | 92 | 11,1 s | 45,9 GB |
| 64K | 8 | 7.590 | 96 | 85,0 s | 64,7 GB |

## Requisitos de hardware

- Memoria: 80,0 GB de checkpoint en disco; con la tabla n-gram mapeada desde disco, la memoria pico medida en inferencia va de 41,9 GB (8K, 1 peticion) a 64,7 GB (64K, 8 peticiones) en una maquina de 256 GB de memoria unificada. Si la tabla n-gram se mantiene en memoria en lugar de mapearse, hay que sumar aproximadamente 26 GB.
- GPU recomendadas: Apple silicon con memoria unificada amplia; las mediciones publicadas corresponden a un Mac Studio con M5 Ultra y 256 GB. No hay datos para A100, H100 ni RTX 4090, y el formato MLX no es compatible con esos aceleradores sin reconvertir.
- GPU de consumo: cabe en equipos Apple de gama alta con al menos ~80 GB de memoria unificada si se mapea la tabla n-gram desde disco; en Mac con 64 GB o menos el margen es insuficiente segun las cifras medidas.
- Opciones de despliegue: oMLX v0.8.6rc2, que incluye el cargador para esta arquitectura; hace falta activar `trust_remote_code` porque el modelo trae tokenizer y procesador propios, y activar el offload a SSD de la tabla n-gram para no cargarla en memoria. Otros runtimes MLX no han sido probados.
- Latencia y throughput: prefill entre 7.094 y 9.944 tokens/s y salida entre 92 y 338 tokens/s segun longitud de prompt y paralelismo, con la caida mas pronunciada a 64K (92 tokens/s con una peticion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp (este) | 35B totales / 3B activos segun nombre, no verificado | No disponible | GPQA Diamond 84,3 % y LiveCodeBench v6 57,1 % medidos en oQ4e | Apache 2.0 | Hugging Face, formato MLX |
| ukisai/Swift-Qwen4-35B-A3B | Igual que el anterior (modelo base) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos segun nombre | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Niveles oQ2e a oQ6e del mismo modelo | Igual que este | No disponible | Solo oQ4e evaluado (tabla anterior) | Apache 2.0 | Hugging Face; tamanos de 55,5 a 71,8 GB |

## Limitaciones y advertencias

- El checkpoint solo se ha construido y probado con oMLX v0.8.6rc2; otros runtimes MLX no estan testeados y el formato MLX lo limita a Apple silicon.
- Solo se ha evaluado el nivel oQ4e, no el oQ8e de este repositorio; los numeros de benchmarks no son extrapolables a este nivel.
- SimpleQA con un 9,0 % indica una fiabilidad baja en preguntas factuales cerradas sin herramientas ni busqueda.
- En la evaluacion se cortaron por limite de tokens 8 de 198 preguntas de GPQA Diamond y 24 de 175 de LiveCodeBench v6, lo que penaliza la puntuacion.
- La tabla n-gram ocupa unos 26 GB; sin offload a SSD, el consumo de memoria aumenta de forma significativa y puede impedir la carga en equipos de memoria unificada ajustada.
- Requiere `trust_remote_code`, lo que implica ejecutar codigo de tokenizer y procesador proporcionado por el repositorio.
- Los datos de parametros (35B totales, 3B activos) provienen del nombre del modelo y no estan verificados por el recuento de Hugging Face.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento con tool calling o agentes; conviene evaluarlos antes de usar el modelo en produccion.
- El modelo base es un fine-tune comunitario (ukisai) de Qwen4-35B-A3B y no se documenta que cambios introduce ese fine-tune.
- Aunque la licencia es Apache 2.0, debe cumplirse lo estipulado en el archivo LICENSE del repositorio y en las condiciones del modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ8e-ngram-mtp
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oMLX: https://github.com/jundot/omlx
- Repositorios hermanos del mismo autor (niveles oQ): https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ2e-ngram-mtp , https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ4e-ngram-mtp , https://huggingface.co/VeryBoringDataCo/Swift-Qwen4-35B-A3B-oQ6e-ngram-mtp
