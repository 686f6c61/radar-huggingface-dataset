# sermonis-ai/Qwen4-35B-A3B-oQ3h-mtp

## Resumen

Qwen4-35B-A3B-oQ3h-mtp es una cuantizacion mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo mixture-of-experts con 35.000 millones de parametros totales y 3.000 millones activos. Lo publica el usuario sermonis-ai en Hugging Face bajo licencia Apache 2.0, con el objetivo de reducir el peso del checkpoint original a unos 28,74 GiB (30,86 GB) para que pueda ejecutarse en Macs con memoria unificada relativamente modesta.

El checkpoint combina pesos cuantizados con codigos trellis oQh v2 en las proyecciones del decodificador, una tabla de n-gramas en 4 bits y un codificador de vision en BF16 sin cuantizar. Ademas conserva la cabeza nativa de prediccion multi-token (MTP), que permite decodificacion especulativa y mejora el rendimiento de generacion. La relevancia actual radica en que demuestra que un modelo MoE multimodal de 35B puede caber en un portatil de 24 GB de memoria unificada activando la descarga de la tabla de n-gramas a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE vision-language con Gated DeltaNet, Qwen Sparse Attention (QSA) y flujos residuales con compuerta; codificador de vision de 27 capas |
| Parametros totales | 35B (segun el nombre del modelo y la model card) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible (se mencionan sondas finitas a 16.384 y 32.768 tokens) |
| Tipos de cuantizacion | oQh v2 trellis (t3, t3p5, t4, t6) y afin mixta (8 bits grupo 64/128, 6 bits grupo 64, 4 bits grupo 32/64); tabla de n-gramas en afin 4 bits grupo 32; vision en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (7 shards, 22 archivos, 3.322 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal que combina Gated DeltaNet con Qwen Sparse Attention y flujos residuales con compuerta. Incluye una tabla de n-gramas de 20,48B parametros, un codificador de vision de 27 capas y una cabeza de prediccion multi-token de 0,859B parametros. Esta version cuantizada conserva la cabeza MTP nativa de una capa, con 22 modulos cuantizados (10 en 4 bits y 12 en 8 bits).

La cuantizacion oQ3h v2 aplica redondeo trellis oQh (LDLQ por bloques alrededor de la busqueda de tiles, rotacion de Hadamard con signo y una escala por fila) sobre 302 tensores del decodificador, con precision mixta guiada por sensibilidad y calibracion imatrix de Gram de entrada (1.024 muestras x 512 tokens, 788 entradas). El proceso se construyo con oMLX 0.8.7 (MLX 0.32.5, mlx-vlm 0.8.1) a partir del snapshot BF16 `c06f0c19d9411aba77f8d5948f69ae825c7161cb`, con un tiempo total de 21,4 horas. No se han publicado detalles sobre los datos de entrenamiento del modelo base (numero de tokens, composicion, uso de RLHF o DPO).

## Capacidades

- Generacion de texto y razonamiento en multiples dominios (codigo, ingles, multilingue, razonamiento, uso de herramientas).
- Procesamiento de imagenes y texto (pipeline image-text-to-text) mediante el codificador de vision de 27 capas.
- Soporte de tool calling y function calling, segun la model card y la evaluacion por dominio "tool".
- Capacidad multilingue (dominio "multilingual" evaluado en la calibracion).
- Decodificacion especulativa mediante la cabeza MTP nativa, con profundidades configurables (1, 2, 3 o adaptativa).
- Modo de razonamiento y etiquetas think segun la model card del modelo base (no detallado en esta ficha).
- Compatibilidad con Trust Remote Code para tokenizador, codificador de chat y procesador incluidos en el repositorio.

## Casos de uso

- Asistencia multimodal en local para Mac: el modelo permite procesar imagenes y texto en equipos Apple Silicon con 24 GB de memoria unificada activando la descarga de la tabla de n-gramas a SSD, con un peso activo medido de 17,08 GiB tras un forward.
- Generacion de codigo asistida con tool calling: el dominio "code" presenta un KL de 0,0204 frente al BF16, lo que indica una degradacion muy baja en tareas de programacion y lo hace adecuado para asistentes de codigo integrados en editores.
- Agentes multi-paso: la cabeza MTP y el soporte de function calling permiten construir flujos agenticos con varias llamadas a herramientas, con una aceptacion de borradores del 86,0% en profundidad 1.
- Atencion al cliente automatizada: el modelo soporta conversaciones multi-turno y contexto largo (sondas finitas a 16.384 y 32.768 tokens), adecuado para dialogos con historial extenso.
- Analisis de documentos con imagenes: el pipeline image-text-to-text permite extraer informacion de capturas, diagramas o documentos escaneados en entornos sin conexion.
- Despliegue en portatiles de desarrollo: con oMLX 0.8.6 o superior y SSD N-gram Offload, el modelo cabe en un MacBook de 24 GB, lo que facilita prototipado local de aplicaciones multimodales.
- Evaluacion de cuantizaciones: el checkpoint sirve como referencia para comparar tecnicas de cuantizacion trellis (oQ3h frente a oQ4e) en modelos MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card incluye mediciones de calidad frente al BF16 y de rendimiento de decodificacion:

| Comparacion frente a BF16 | oQ3h | oQ4e |
|---|---|---|
| PPL | 3,98073 vs 4,02204 (ratio 0,9897) | 4,02235 vs 4,02204 (ratio 1,0001) |
| KL(modelo ‖ BF16) | 0,12990 | 0,11910 |
| KL(BF16 ‖ modelo) | 0,12747 | 0,12244 |
| Concordancia top-1 con BF16 | 92,69% | 92,69% |

| Dominio | KL(oQ3h ‖ BF16) | Ratio PPL (oQ3h / BF16) |
|---|---|---|
| code | 0,0204 | 1,0061 |
| english | 0,2257 | 0,9508 |
| multilingual | 0,2388 | 0,9912 |
| reasoning | 0,0669 | 1,0052 |
| tool | 0,2241 | 0,9772 |

| Brazo MTP | Decode tok/s | End-to-end tok/s | Prefill tok/s | vs MTP off |
|---|---|---|---|---|
| off | 48,01 | 46,75 | 166,50 | +0,0% |
| adaptive (max 3) | 51,68 | 50,45 | 192,99 | +7,6% |
| fixed depth 1 | 60,38 | 58,71 | 190,69 | +25,8% |
| fixed depth 2 | 58,41 | 56,83 | 206,69 | +21,7% |
| fixed depth 3 | 50,53 | 49,33 | 210,71 | +5,3% |

Las mediciones se realizaron en un M2 Max con 96 GiB de memoria unificada, oMLX 0.8.7 y SSD n-gram offload activado, con 5 prompts x 512 tokens y 2 repeticiones en modo greedy.

## Requisitos de hardware

- Peso en memoria MLX: 28,74 GiB con la tabla de n-gramas residente; 17,08 GiB tras un forward (17,49 GiB pico) con SSD N-gram Offload activado.
- Memoria unificada recomendada: 24 GB de MacBook con SSD N-gram Offload (configuracion inferida, no probada en hardware de 24 GB); 96 GiB medidos en M2 Max.
- GPU compatibles: Apple Silicon (M2 Max probado); no se mencionan GPU NVIDIA ni CUDA.
- Despliegue: oMLX 0.8.6 o superior (probado con 0.8.7, HEAD-ac72c2f); requiere Trust Remote Code y, para ciertas funciones, xgrammar.
- Latencia y throughput: decode 48,01 tok/s sin MTP y hasta 60,38 tok/s con profundidad fija 1; prefill entre 166,50 y 210,71 tok/s segun el brazo MTP.
- La cache KV, las activaciones de vision y los buffers de runtime se suman a los pesos y crecen con contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Modelo base sin cuantizar; mayor peso en memoria |
| Qwen4-35B-A3B-oQ3h-mtp (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | Hugging Face | Cuantizacion oQh v2, 28,74 GiB, MTP nativo |
| Qwen4-35B-A3B-oQ4e | 35B totales / 3B activos | no disponible | Apache 2.0 | no disponible | Cuantizacion de mayor precision, PPL 4,02235 frente a BF16 |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador, codificador de chat y procesador son archivos Python del repositorio; el tokenizador importa xgrammar dentro de `init_xgrammar()`, por lo que hay que instalar oMLX con xgrammar o proporcionar un stub de importacion.
- Requiere oMLX 0.8.6 o superior (checkpoint oQh v2 con soporte trellis anadido despues de 0.8.5).
- La configuracion de 24 GB de memoria unificada es inferida a partir de mediciones de pesos y no se ha probado en hardware de 24 GB.
- Las mediciones de calidad se basan en 23 secuencias cortas y 2 largas retenidas (2.245 posiciones), no en un conjunto de benchmarks completo.
- La cuantizacion introduce divergencias frente al BF16: concordancia top-1 del 92,69% y KL de 0,12990.
- No se dispone de informacion sobre sesgos, idiomas soportados ni datos de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen4-35B-A3B.
- El uso de MTP puede provocar divergencias en generacion greedy cuando el margen top-1/top-2 del modelo sin MTP es cero.

## Enlaces

- Hugging Face: https://huggingface.co/sermonis-ai/Qwen4-35B-A3B-oQ3h-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
