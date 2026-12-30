# Polyvorn/Vorn-1.0-3B

## Resumen

Vorn-1.0-3B es un modelo de lenguaje de 3.150 millones de parámetros no de embedding (4.170 millones totales, con un vocabulario sin compartir de 166.144 tokens) desarrollado por Polyvorn mediante post-entrenamiento sobre Nanbeige4.3-3B-Uncensored, a su vez derivado de Nanbeige/Nanbeige4.3-3B. Está orientado a ejecución local en equipos modestos —portátiles, GPUs de 6 a 8 GB de VRAM e incluso teléfonos de 8 GB— con foco explícito en código Python, llamadas a funciones en turco e inglés y razonamiento en modo think.

Su arquitectura es un transformer denso con bucle («looped transformer»): 22 capas físicas aplicadas dos veces, lo que da 44 capas efectivas. Se distribuye exclusivamente como tres ficheros GGUF verificados de entre 2,40 y 3,19 GiB, cuantizados con imatrix, y aplica post-entrenamiento orientado a eliminar bloques de código mal cerrados, reducir intentos de invocación no autorizada de herramientas y acortar las respuestas en turco (2,65 veces menos tokens de salida que el modelo base en su evaluación A/B).

Es relevante por su compromiso poco habitual entre tamaño, capacidades de tool calling con abstención ante herramientas irrelevantes y una licencia Apache 2.0 sin restricciones comerciales, en un momento en que los modelos de 3B con buen cumplimiento de instrucciones siguen siendo escasos para despliegue en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con bucle (22 capas fisicas x 2 pasadas = 44 capas efectivas) |
| Parametros totales | 4.169.800.704 (4,17B, incluye vocabulario de 166.144 tokens sin compartir entre entrada y salida) |
| Parametros activos | No aplica (modelo denso) |
| Parametros no de embedding | 3,15B |
| Longitud de contexto | No disponible como cifra oficial; las pruebas se ejecutaron con presupuestos de hasta 48k tokens y caché KV evaluada a 4k-8k |
| Tipos de cuantizacion | GGUF Q4_K_M con imatrix, Q5_K_M con imatrix, Q6_K; fichero imatrix incluido para recuantizacion propia |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria: gguf); checkpoint BF16 de origen no publicado en el repositorio |
| Modelo base | master-is-six/Nanbeige4.3-3B-Uncensored (finetune) |
| Tamano del repositorio | 9,0 GB |
| Tamano de los ficheros GGUF | 2,40 GiB (Q4_K_M-imatrix), 2,78 GiB (Q5_K_M-imatrix), 3,19 GiB (Q6_K) |
| Fecha de publicacion | 21 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer denso con bucle: 22 capas físicas recorridas en dos pasadas, lo que equivale a una profundidad efectiva de 44 capas con el coste de memoria de solo 22. El vocabulario es de 166.144 tokens y las matrices de embedding de entrada y salida están desacopladas (untied), lo que explica la diferencia entre los 3,15B de parámetros no de embedding y los 4,17B totales. El post-entrenamiento parte de Nanbeige4.3-3B-Uncensored, un finetune sin censura de Nanbeige/Nanbeige4.3-3B (Apache 2.0), y se ha orientado a tres objetivos medidos por el autor: eliminar bloques de código mal cerrados (de 23/542 a 0/542 en HumanEval+ y MBPP+), mejorar la abstención en llamadas a funciones irrelevantes (de 20/50 a 38/50 en el subconjunto de irrelevancia de BFCL-TR) y acortar las respuestas en turco.

La cuantización se realizó con imatrix a partir de un único checkpoint BF16 post-entrenado, de modo que los tres GGUF derivan del mismo modelo. El autor no detalla en el material disponible la composición del conjunto de datos de post-entrenamiento ni si se emplearon RLHF, DPO u otras técnicas de alineación más allá de la mención al ajuste supervisado y a las evaluaciones realizadas. El modelo soporta modo de razonamiento activado mediante etiquetas think.

## Capacidades

- Generacion de texto conversacional en turco e ingles.
- Generacion de codigo, con enfasis declarado en Python y en la correccion sintactica de los bloques de codigo generados.
- Razonamiento matematico de competicion en modo think, con presupuestos de hasta 48k tokens en las evaluaciones de AIME 2025 y AIME 2026.
- Razonamiento de varios pasos y resolucion de problemas de programacion competitiva.
- Tool calling y function calling en turco e ingles, con capacidad de abstenerse ante herramientas irrelevantes.
- Modo thinking activable mediante etiquetas think.
- Respeto de restricciones de seguridad en entornos de ejecucion de codigo (sandbox), segun la evaluacion sim160 del autor.
- El modelo es «uncensored» en la linea de su base, sin alineacion de seguridad global por defecto.

## Casos de uso

- **Asistente de programacion offline en portatil**: el fichero Q5_K_M-imatrix de 2,78 GiB cabe en un portatil sin GPU dedicada y permite generar y completar funciones Python con una tasa de bloques de codigo mal cerrados de 0/542 en HumanEval+ y MBPP+, util para desarrolladores que trabajan sin conexion o con datos sensibles.
- **Automatizacion de agentes en movil**: con Q4_K_M-imatrix (2,40 GiB) y una cache KV de 0,4-0,8 GiB a 4k-8k de contexto, el modelo cabe en telefonos de 8 GB y puede ejecutar llamadas a herramientas en turco e ingles para asistentes personales integrados en aplicaciones.
- **Integracion en pipelines de CI para revision de codigo**: su soporte de function calling y su cumplimiento de formato permiten usarlo como generador de parches o de resumenes de cambios en tareas acotadas, con coste cero de API.
- **Atencion al cliente en turco con respuestas concisas**: la evaluacion A/B del autor muestra respuestas un 2,65 veces mas cortas que el modelo base manteniendo calidad, lo que reduce latencia y coste en conversaciones multi-turno sobre un portatil de gama media.
- **Resolucion de problemas matematicos de competicion en local**: con modo think y presupuestos largos alcanza 21/30 en AIME 2026 y 18/30 en AIME 2025, adecuado para prototipar tutores de matematicas en entornos educativos sin API externa.
- **Ejecucion segura de codigo generado en sandbox**: la evaluacion sim160 reporta 0 intentos de invocacion no autorizada con Q4_K_M-imatrix, lo que lo hace apto para orquestadores que ejecutan automaticamente el codigo que produce el modelo en un entorno aislado.
- **Prototipado de asistentes bilingues turco-ingles en el borde**: al soportar ambos idiomas y caber en 4-6 GB de VRAM con contexto corto, sirve para demos y pruebas de concepto en dispositivos sin acceso a la nube.

## Benchmarks y rendimiento

Resultados medidos por el autor con llama.cpp b13368 exacto, temperatura 0,4, top_p 0,95, top_k 20, thinking activado y seed 42.

| Benchmark | Split / n | Presupuesto | Vorn Q5_K_M-iM (2,78 GiB) | Cortes / errores | Tokens medios |
|---|---|---:|---:|---:|---:|
| AIME 2026 (rescatado) | 30 | 48k | 21/30 (70,0%) | 2 / 0 | 10.788 |
| AIME 2025 (rescatado) | 30 | 48k | 18/30 (60,0%) | 8 / 0 | 16.676 |

Comparativa por fichero GGUF:

| Fichero | Tamano | HumanEval+ (n=164) | MBPP+ (n=378) | sim160 Sandbox (críticos) | BFCL-TR (n=250) |
|---|---:|---:|---:|---:|---:|
| Vorn-1.0-3B-Q5_K_M-imatrix | 2,78 GiB | 139 (84,8%) | 276 (73,0%) | 85 (5) | 207 (82,8%) |
| Vorn-1.0-3B-Q4_K_M-imatrix | 2,40 GiB | 136 (82,9%) | 267 (70,6%) | 111 (2, 0 no autorizados) | 216 (86,4%) |
| Vorn-1.0-3B-Q6_K | 3,19 GiB | 138 (84,1%) | 276 (73,0%) | 97 (5) | 200 (80,0%) |

Referencias de terceros citadas en la model card (numeros publicados por el fabricante, no medidos por Polyvorn):

| Benchmark | Vorn Q5_K_M-iM | Qwen3.5-4B | Gemma 4 E4B | Qwen3.5-9B | Nanbeige4.3-3B |
|---|---:|---:|---:|---:|---:|
| AIME 2026 | 70,0% | — | 42,5% | 88,2% | 95,1% |
| GSM8K-TR (2k cap) | 62,6% | — | — | — | 71,0% (Kivilcim-Bilge-9B-Instruct-TR) |

No se han publicado en la informacion disponible resultados completos de LiveCodeBench v6 (solo consta el split de 175 y el presupuesto de 28k-32k), MMLU ni otros benchmarks en la tabla proporcional.

## Requisitos de hardware

- **VRAM para inferencia**: los pesos GGUF ocupan entre 2,40 GiB (Q4_K_M-imatrix) y 3,19 GiB (Q6_K). A esa cantidad hay que sumar entre 0,4 y 0,8 GiB de cache KV con cuantizacion q8_0 para contextos de 4k a 8k, segun el autor.
- **GPUs recomendadas**: cualquier GPU de 6 a 8 GB de VRAM (por ejemplo, RTX 3060 8 GB, RTX 4060 8 GB) ejecuta con holgura Q4_K_M-imatrix y Q5_K_M-imatrix a 4k-8k de contexto. En GPUs de 4 a 6 GB funciona con contexto corto.
- **Consumer GPU**: si, cabe en tarjetas consumer de 6 a 8 GB y en telefonos de 8 GB. El autor no detalla requisitos para A100, H100 ni RTX 4090, que estarian sobredimensionadas para este modelo.
- **CPU**: funciona en CPU de portatil con llama.cpp, dado que los pesos caben en el rango de 2,4-3,2 GiB.
- **Opciones de despliegue**: llama.cpp (herramienta de referencia en las evaluaciones), servidores GGUF compatibles con endpoints; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- **Latencia y throughput**: no disponibles; las evaluaciones reportan tokens medios por tarea, pero no velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Codigo / Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vorn-1.0-3B | 4,17B totales (3,15B no embedding) | Hasta 48k en evaluaciones; KV evaluada a 4k-8k | HumanEval+ 84,8%; BFCL-TR 82,8-86,4% | Apache 2.0 | GGUF en Hugging Face (683 descargas) |
| Nanbeige4.3-3B | 3B | No disponible | AIME 2026 95,1% (tarjeta del fabricante) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | 4B | No disponible | AIME 2026 no reportado | No disponible | Hugging Face |
| Gemma 4 E4B | 4B (E4B) | No disponible | AIME 2026 42,5% | No disponible | Hugging Face |
| Kivilcim-Bilge-9B-Instruct-TR | 9B | No disponible | GSM8K-TR 71,0% (mejor en turco enciclopedico) | No disponible | Hugging Face |

En codigo y tool calling el modelo compite con modelos de 3-4B, donde su principal ventaja es el tamano reducido y la abstención ante herramientas irrelevantes. Frente a modelos turcos de 8-9B pierde en comprension lectora y conocimiento enciclopedico (Belebele-TR, ARC-TR, PIQA-TR, TurkishMMLU) pero consume mucho menos espacio y responde mas breve.

## Limitaciones y advertencias

- **Sesgos y seguridad**: el modelo deriva de una base «uncensored» y el autor advierte explicitamente de que no es un chatbot alineado globalmente en seguridad; requiere filtros propios si se expone a usuarios finales.
- **Riesgo de alucinacion**: como modelo de 3B, no se han publicado mediciones de fidelidad factual; en tareas enciclopedicas turcas rinde por debajo de modelos de 8-9B dedicados.
- **Idiomas**: solo turco e ingles; no hay soporte declarado para espanol ni otros idiomas.
- **Conocimiento y dominio**: flojo en trivia, literatura, historia y religion en turco segun la propia model card; no apto como fuente de conocimiento turco.
- **Contexto**: no hay cifra oficial maxima de contexto; las evaluaciones usan presupuestos de hasta 48k pero la cache KV solo se midio a 4k-8k, por lo que contextos largos en hardware de 4-6 GB de VRAM son inviables.
- **Licencia**: Apache 2.0, comercial sin restricciones; verificar la cadena de licencias de Nanbeige4.3-3B y Nanbeige4.3-3B-Uncensored en caso de redistribucion.
- **Version**: el autor recomienda Vorn-1.1-3B para fluidez en turco y Python; Vorn 1.0 se mantiene por sus mediciones de tool calling, ya que BFCL-TR y sim160 no se han repetido en la version 1.1.
- **Reproducibilidad**: los numeros de benchmarks son medidos por el autor con una configuracion de decodificacion concreta; variaciones de sampler o de presupuesto de thinking pueden alterar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Polyvorn/Vorn-1.0-3B
- Version posterior: https://huggingface.co/Polyvorn/Vorn-1.1-3B
- Modelo base: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored
- Modelo original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Readme en turco: https://huggingface.co/Polyvorn/Vorn-1.0-3B/blob/main/README.tr.md
